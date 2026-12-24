"""Bloqueador de distrações: sites (hosts) e programas (processos).

Regras:
- Só funciona enquanto o NERO estiver em execução.
- Sites: redireciona domínios para 127.0.0.1 no arquivo hosts.
- Programas: verifica processos a cada 2 segundos e encerra os bloqueados.
- Ao encerrar, remove as regras. Na inicialização, verifica regras antigas.
"""

import os
import time
from datetime import datetime, timezone

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
MARKER = "# NERO-BLOCK"


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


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
    """Adiciona um domínio ao hosts. Retorna False se já estava bloqueado."""
    domain = domain.strip().lower().lstrip("www.")
    if not domain:
        return False
    content = _read_hosts()
    if f"127.0.0.1 {domain}" in content:
        return False
    _write_hosts(content.rstrip() + f"\n127.0.0.1 {domain} {MARKER}\n")
    return True


def unblock_site(domain: str) -> bool:
    domain = domain.strip().lower().lstrip("www.")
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
