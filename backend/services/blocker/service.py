"""Bloqueador de distrações: sites (hosts) e programas (processos).

Regras:
- Só funciona enquanto o NERO estiver em execução.
- Sites: redireciona domínios para 127.0.0.1 no arquivo hosts.
- Programas: verifica processos a cada 2 segundos e encerra os bloqueados.
- Ao encerrar, remove as regras. Na inicialização, verifica regras antigas.
"""

import ctypes
import os
import shutil
import subprocess
import threading
import time
from datetime import datetime, timezone
from urllib.parse import urlparse

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
MARKER = "# NERO-BLOCK"
_watcher_started = False


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def normalize_program(value: str) -> str:
    """Devolve o nome do programa em minúsculas, com .exe se faltar."""
    name = value.strip().lower().split("/")[-1].split("\\")[-1]
    if name and not name.endswith(".exe"):
        name += ".exe"
    return name


def find_program_path(name: str) -> str | None:
    """Acha o .exe: processo rodando, PATH ou pastas comuns."""
    import psutil

    for proc in psutil.process_iter(["name", "exe"]):
        if (proc.info.get("name") or "").lower() == name and proc.info.get("exe"):
            return proc.info["exe"]
    found = shutil.which(name)
    if found:
        return found
    for base in (r"C:\Program Files", r"C:\Program Files (x86)",
                 os.path.expandvars(r"%APPDATA%")):
        candidate = os.path.join(base, name)
        if os.path.isfile(candidate):
            return candidate
    return None


def _netsh(args: list[str], check: bool = True) -> None:
    subprocess.run(["netsh", "advfirewall", "firewall"] + args,
                   capture_output=True, text=True, timeout=15, check=check)


def block_program(name: str) -> bool:
    """Bloqueia a internet do programa via Firewall (precisa de admin)."""
    name = normalize_program(name)
    path = find_program_path(name)
    if not path:
        return False
    _netsh(["delete", "rule", f"name=NERO-BLOCK {name}"], check=False)
    _netsh(["add", "rule", f"name=NERO-BLOCK {name}", "dir=out",
            f"program={path}", "action=block", "enable=yes", "profile=any"])
    return True


def unblock_program(name: str) -> bool:
    """Remove a regra do Firewall do programa."""
    _netsh(["delete", "rule", f"name=NERO-BLOCK {normalize_program(name)}"],
           check=False)
    return True


def normalize_domain(value: str) -> str:
    """Aceita URL ou domínio e devolve só o domínio (ex.: youtube.com)."""
    text = value.strip().lower()
    if "://" in text:
        text = urlparse(text).hostname or text
    text = text.split("/")[0].split(":")[0]
    return text.removeprefix("www.").strip()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _active_programs() -> set[str]:
    from database.db import get_connection

    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT value FROM distractions WHERE type = 'programa' AND active = 1"
        ).fetchall()
    finally:
        conn.close()
    return {r["value"].strip().lower() for r in rows}


def start_watcher() -> None:
    """Vigia programas bloqueados em thread (só uma vez por processo)."""
    global _watcher_started
    if _watcher_started:
        return
    _watcher_started = True

    def _loop() -> None:
        import psutil

        while True:
            blocked = _active_programs()
            if blocked:
                for proc in psutil.process_iter(["name"]):
                    name = (proc.info.get("name") or "").lower()
                    if name in blocked:
                        try:
                            proc.kill()
                        except Exception:
                            pass
            time.sleep(2)

    threading.Thread(target=_loop, daemon=True).start()


def _read_hosts() -> str:
    try:
        with open(HOSTS_PATH, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def _write_hosts(content: str) -> None:
    with open(HOSTS_PATH, "w", encoding="utf-8") as f:
        f.write(content)


def block_site(domain: str) -> bool:
    """Adiciona um domínio (e www.) ao hosts. Retorna False se já estava."""
    domain = normalize_domain(domain)
    if not domain:
        return False
    content = _read_hosts()
    if f"127.0.0.1 {domain}" in content:
        return False
    lines = content.rstrip() + f"\n127.0.0.1 {domain} {MARKER}\n"
    if f"127.0.0.1 www.{domain}" not in content:
        lines += f"127.0.0.1 www.{domain} {MARKER}\n"
    _write_hosts(lines)
    subprocess.run(["ipconfig", "/flushdns"], capture_output=True, timeout=10)
    return True


def unblock_site(domain: str) -> bool:
    domain = normalize_domain(domain)
    content = _read_hosts()
    lines = [ln for ln in content.splitlines()
              if not (domain in ln and MARKER in ln)]
    if len(lines) == len(content.splitlines()):
        return False
    _write_hosts("\n".join(lines) + "\n")
    return True


def remove_all_blocks() -> int:
    """Remove todas as regras do NERO do hosts. Retorna quantas foram."""
    content = _read_hosts()
    lines = [ln for ln in content.splitlines() if MARKER not in ln]
    removed = len(content.splitlines()) - len(lines)
    if removed:
        _write_hosts("\n".join(lines) + "\n")
    return removed


def has_orphan_blocks() -> bool:
    return MARKER in _read_hosts()


def watch_processes(blocked: list[str], stop_flag: dict) -> None:
    """Encerra programas bloqueados enquanto o NERO estiver rodando."""
    import psutil

    while not stop_flag.get("stop"):
        for proc in psutil.process_iter(["name"]):
            if proc.info["name"] and proc.info["name"].lower() in blocked:
                try:
                    proc.kill()
                except Exception:
                    pass
        time.sleep(2)


def apply_all_active() -> None:
    """Aplica no sistema todos os bloqueios ativos do banco (hosts/Firewall)."""
    from database.db import get_connection

    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT type, value FROM distractions WHERE active = 1").fetchall()
    finally:
        conn.close()
    for row in rows:
        try:
            if row["type"] == "site":
                block_site(row["value"])
            else:
                block_program(row["value"])
        except Exception:
            pass  # sem admin: fica para a próxima inicialização elevada


def start_session(reason: str = "manual") -> int:
    from database.db import get_connection

    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO block_sessions (started_at, reason) VALUES (?, ?)",
            (_now(), reason),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def end_session(session_id: int) -> None:
    from database.db import get_connection

    conn = get_connection()
    try:
        conn.execute(
            "UPDATE block_sessions SET ended_at = ? WHERE id = ?",
            (_now(), session_id),
        )
        conn.commit()
    finally:
        conn.close()
