"""Testa todas as funções da Fase 1 em um único comando.

Uso (com o backend no ar via start.py):
    .venv\\Scripts\\python.exe testar_funcoes.py

Imprime PASS/FAIL por função e sai com código 0 se tudo passar.
"""

import json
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


def check(name: str, ok: bool, detail: str = "") -> bool:
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
    return ok


def main() -> int:
    results = []
    status, body = req("GET", "/health")
    results.append(check("health", status == 200 and body.get("status") == "ok"))

    status, task = req("POST", "/api/v1/tasks",
                       {"title": "Teste automático", "priority": "alta"})
    results.append(check("criar tarefa", status == 201, f"id={task.get('id')}"))
    task_id = task.get("id")

    status, _ = req("GET", f"/api/v1/tasks/{task_id}")
    results.append(check("buscar tarefa", status == 200))

    status, updated = req("PUT", f"/api/v1/tasks/{task_id}", {"status": "concluida"})
    results.append(check("concluir tarefa", status == 200
                         and updated.get("status") == "concluida"))

    status, summary = req("GET", "/api/v1/home/summary")
    results.append(check("resumo da Home", status == 200 and "counts" in summary))

    status, conv = req("POST", "/api/v1/chat/conversations")
    results.append(check("criar conversa", status == 201, f"id={conv.get('id')}"))
    status, answer = req(
        "POST", f"/api/v1/chat/conversations/{conv.get('id')}/messages",
        {"content": "Responda apenas: OK"})
    results.append(check("chat responde", status == 200
                         and answer.get("answer", "").strip() == "OK",
                         f"resposta={answer.get('answer')!r}"))

    status, plan = req("POST", f"/api/v1/planner/tasks/{task_id}/generate", {})
    results.append(check("planejador gera etapas", status == 201
                         and len(plan.get("steps", [])) > 0,
                         f"{len(plan.get('steps', []))} etapas"))

    status, _ = req("GET", "/api/v1/settings/opencode/status")
    results.append(check("OpenCode conectado", status == 200
                         and _.get("connected") is True))

    status, _ = req("POST", "/api/v1/voice/speak", {"text": ""})
    results.append(check("voz valida texto vazio", status == 422))

    status, shot = req("POST", "/api/v1/vision/capture")
    results.append(check("captura de tela", status == 200 and shot.get("size", 0) > 0,
                         f"{shot.get('size', 0)} bytes"))

    status, _ = req("DELETE", f"/api/v1/tasks/{task_id}")
    results.append(check("excluir tarefa", status == 204))

    print(f"\n{sum(results)}/{len(results)} testes passaram")
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
