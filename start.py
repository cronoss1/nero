"""Launcher da Fase 1: sobe tudo em 1 terminal.

Uso:
    .venv\\Scripts\\python.exe start.py

Sobe o OpenCode (se ainda não estiver na porta 4096) e o backend
FastAPI em 127.0.0.1:8765. Ctrl+C encerra os dois.
"""

import subprocess
import sys
import time
import urllib.request

BASE_DIR = __file__.rsplit("\\", 1)[0] if "\\" in __file__ else "."
PORT = 4096


def _opencode_up() -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/api/model", timeout=2):
            return True
    except urllib.error.HTTPError:
        return True  # 401 = servidor no ar, só falta a senha
    except Exception:
        return False


def _backend_up() -> bool:
    try:
        with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=2):
            return True
    except Exception:
        return False


def main() -> None:
    if _backend_up():
        print("Backend já está rodando em http://127.0.0.1:8765")
        print("Use outro terminal para os testes (curl).")
        return
    proc = None
    if not _opencode_up():
        print("Subindo OpenCode...")
        proc = subprocess.Popen(
            ["opencode", "serve", "--port", str(PORT), "--service"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        for _ in range(15):
            if _opencode_up():
                break
            time.sleep(1)
    print("Backend em http://127.0.0.1:8765 (Ctrl+C para parar)")
    try:
        sys.path.insert(0, BASE_DIR)
        import uvicorn

        uvicorn.run("backend.main:app", host="127.0.0.1", port=8765)
    except KeyboardInterrupt:
        pass
    finally:
        if proc:
            proc.terminate()


if __name__ == "__main__":
    main()
