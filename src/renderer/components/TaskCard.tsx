import { Task } from "../api/client";

const PRIORITY_LABEL: Record<Task["priority"], string> = {
  urgente: "Urgente",
  alta: "Alta",
  media: "Média",
  baixa: "Baixa",
};

export default function TaskCard({ task }: { task: Task }) {
  return (
    <article className="task-card">
      <div className="task-card-header">
        <span className={`badge priority-${task.priority}`}>
          {PRIORITY_LABEL[task.priority]}
        </span>
        <span className="badge status">{task.status.replaceAll("_", " ")}</span>
      </div>
      <h3>{task.title}</h3>
      {task.description && <p>{task.description}</p>}
      {task.due_date && <small>Prazo: {task.due_date}</small>}
    </article>
  );
}
