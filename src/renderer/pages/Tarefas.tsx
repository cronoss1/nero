import { useEffect, useState } from "react";
import { api, Task } from "../api/client";

const PRIORITIES = ["urgente", "alta", "media", "baixa"] as const;
const STATUSES = ["pendente", "em_progresso", "concluida_com_contorno", "concluida"] as const;

export default function Tarefas() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");
  const [priority, setPriority] = useState<(typeof PRIORITIES)[number]>("media");
  const [dueDate, setDueDate] = useState("");
  const [error, setError] = useState("");

  const load = () => api.listTasks().then(setTasks).catch(() => setError("Backend não conectado."));
  useEffect(() => { load(); }, []);

  async function handleCreate(e: React.FormEvent) {
    e.preventDefault();
    if (!title.trim()) return;
    try {
      await api.createTask({ title: title.trim(), priority, due_date: dueDate || null });
      setTitle(""); setDueDate(""); load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function handleStatus(task: Task, status: (typeof STATUSES)[number]) {
    try {
      await api.updateTask(task.id, { status });
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function handleDelete(id: number) {
    if (!window.confirm("Excluir esta tarefa?")) return;
    try {
      await api.deleteTask(id);
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  return (
    <section>
      <h1>Tarefas</h1>
      {error && <p className="error">{error}</p>}

      <form onSubmit={handleCreate} className="task-form">
        <input
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Nova tarefa..."
          required
          autoFocus
        />
        <select value={priority} onChange={(e) => setPriority(e.target.value as typeof priority)}>
          {PRIORITIES.map((p) => <option key={p} value={p}>{p}</option>)}
        </select>
        <input type="date" value={dueDate} onChange={(e) => setDueDate(e.target.value)} />
        <button type="submit">Adicionar</button>
      </form>

      {tasks.length === 0 ? (
        <p className="muted">Nenhuma tarefa ainda.</p>
      ) : (
        <ul className="task-list">
          {tasks.map((t) => (
            <li key={t.id} className="task-row">
              <strong>{t.title}</strong>
              <span className={`badge priority-${t.priority}`}>{t.priority}</span>
              <span className="badge status">{t.status.replaceAll("_", " ")}</span>
              {t.due_date && <small>Prazo: {t.due_date}</small>}
              <select
                value={t.status}
                onChange={(e) => handleStatus(t, e.target.value as typeof t.status)}
                aria-label="Alterar status"
              >
                {STATUSES.map((s) => <option key={s} value={s}>{s}</option>)}
              </select>
              <button onClick={() => handleDelete(t.id)}>Excluir</button>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
