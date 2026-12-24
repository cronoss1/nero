"""NERO no terminal: menu interativo da Fase 1.

Uso:
    .venv\\Scripts\\python.exe nero.py

Sobe o OpenCode e o backend se preciso, depois mostra o menu:
tarefas, planejador, chat e distrações. Ctrl+C sai.
"""

import json
import subprocess
import sys
import time
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8765"


def req(method: str, path: str, body: dict | None = None):
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(
        BASE + path, data=data, method=method,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
    except Exception as exc:
        return 0, {"detail": str(exc)}


def _up(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=2):
            return True
    except urllib.error.HTTPError:
        return True
    except Exception:
        return False


def ensure_services() -> list:
    procs = []
    if not _up("http://127.0.0.1:4096/api/model"):
        print("Subindo OpenCode...")
        procs.append(subprocess.Popen(
            ["opencode", "serve", "--port", "4096", "--service"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        for _ in range(15):
            if _up("http://127.0.0.1:4096/api/model"):
                break
            time.sleep(1)
    if not _up(f"{BASE}/health"):
        print("Subindo backend...")
        procs.append(subprocess.Popen(
            [sys.executable, "-m", "backend.main"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        for _ in range(15):
            if _up(f"{BASE}/health"):
                break
            time.sleep(1)
    if not _up(f"{BASE}/health"):
        print("Backend não subiu. Rode: .venv\\Scripts\\python.exe start.py")
        sys.exit(1)
    return procs


def show_tasks() -> None:
    _, tasks = req("GET", "/api/v1/tasks")
    if not tasks:
        print("Nenhuma tarefa ainda.")
        return
    for t in tasks:
        prazo = f"  prazo: {t['due_date']}" if t.get("due_date") else ""
        print(f"  #{t['id']}  [{t['status']}] {t['title']} "
              f"({t['priority']}){prazo}")


def create_task() -> None:
    title = input("Título da tarefa: ").strip()
    if not title:
        print("Título vazio, cancelado.")
        return
    priority = input("Prioridade (urgente/alta/media/baixa) [media]: ").strip() or "media"
    due = input("Prazo (AAAA-MM-DD, vazio = sem prazo): ").strip() or None
    status, task = req("POST", "/api/v1/tasks",
                       {"title": title, "priority": priority, "due_date": due})
    print("Criada!" if status == 201 else f"Erro: {task.get('detail')}")


def complete_task() -> None:
    show_tasks()
    raw = input("ID da tarefa para concluir (vazio = voltar): ").strip()
    if not raw:
        return
    status, _ = req("PUT", f"/api/v1/tasks/{raw}", {"status": "concluida"})
    print("Concluída!" if status == 200 else "ID não encontrado.")


def plan_task() -> None:
    show_tasks()
    raw = input("ID da tarefa para planejar (vazio = voltar): ").strip()
    if not raw:
        return
    status, plan = req("POST", f"/api/v1/planner/tasks/{raw}/generate", {})
    if status != 201:
        print(f"Erro: {plan.get('detail')}")
        return
    print(f"Plano #{plan['id']} gerado com {len(plan['steps'])} etapas:")
    for step in plan["steps"]:
        print(f"  {step['position']}. {step['title']}")
        if step.get("instructions"):
            print(f"     {step['instructions']}")


def chat() -> None:
    _, conv = req("POST", "/api/v1/chat/conversations")
    print("Conversa aberta. Digite sua mensagem (vazio = voltar).")
    while True:
        text = input("Você: ").strip()
        if not text:
            return
        status, answer = req(
            "POST", f"/api/v1/chat/conversations/{conv['id']}/messages",
            {"content": text})
        print(f"NERO: {answer.get('answer') or answer.get('detail')}")


def distractions() -> None:
    _, items = req("GET", "/api/v1/distractions")
    if items:
        for item in items:
            print(f"  #{item['id']}  [{item['type']}] {item['value']} "
                  f"({'ativo' if item['active'] else 'inativo'})")
    else:
        print("Nenhuma distração cadastrada.")
    value = input("Novo site ou programa (vazio = voltar): ").strip()
    if not value:
        return
    kind = input("Tipo (site/programa) [site]: ").strip() or "site"
    status, item = req("POST", "/api/v1/distractions",
                        {"type": kind, "value": value})
    print("Cadastrado!" if status == 201 else f"Erro: {item.get('detail')}")


def main() -> None:
    procs = ensure_services()
    try:
        while True:
            print("\n=== NERO (terminal) ===")
            print("1. Ver tarefas   2. Criar tarefa   3. Concluir tarefa")
            print("4. Planejar tarefa   5. Conversar com o NERO")
            print("6. Distrações   0. Sair")
            choice = input("Escolha: ").strip()
            if choice == "0":
                break
            if choice == "1":
                show_tasks()
            elif choice == "2":
                create_task()
            elif choice == "3":
                complete_task()
            elif choice == "4":
                plan_task()
            elif choice == "5":
                chat()
            elif choice == "6":
                distractions()
            else:
                print("Opção inválida.")
    except KeyboardInterrupt:
        print("\nSaindo...")
    finally:
        for proc in procs:
            proc.terminate()


if __name__ == "__main__":
    main()
