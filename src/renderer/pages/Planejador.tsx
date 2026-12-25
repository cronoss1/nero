import { useEffect, useState } from "react";
import { api, Task } from "../api/client";
import { generatePlan, listPlansForTask, toggleStep, Plan } from "../api/planner";

export default function Planejador() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [taskId, setTaskId] = useState("");
  const [plans, setPlans] = useState<Plan[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    api.listTasks().then(setTasks).catch(() => setError("Backend não conectado."));
  }, []);

  async function loadPlans(id: number) {
    try {
      setPlans(await listPlansForTask(id));
    } catch {
      setError("Não foi possível carregar os planos.");
    }
  }

  async function handleGenerate() {
    if (!taskId) return;
    setLoading(true);
    setError("");
    try {
      await generatePlan(Number(taskId));
      await loadPlans(Number(taskId));
    } catch (err) {
      setError((err as Error).message || "OpenCode não respondeu. Tente de novo.");
    } finally {
      setLoading(false);
    }
  }

  async function handleToggle(stepId: number, done: boolean) {
    try {
      await toggleStep(stepId, done);
      if (taskId) await loadPlans(Number(taskId));
    } catch {
      setError("Não foi possível marcar a etapa.");
    }
  }

  const selected = plans[0];

  return (
    <section>
      <h1>Planejador</h1>
      {error && <p className="error">{error}</p>}
      <div className="task-form">
        <select
          value={taskId}
          onChange={(e) => {
            setTaskId(e.target.value);
            setPlans([]);
            if (e.target.value) loadPlans(Number(e.target.value));
          }}
          aria-label="Escolher tarefa"
        >
          <option value="">Escolha uma tarefa...</option>
          {tasks.map((t) => (
            <option key={t.id} value={t.id}>
              #{t.id} {t.title}
            </option>
          ))}
        </select>
        <button onClick={handleGenerate} disabled={!taskId || loading}>
          {loading ? "Gerando..." : "Gerar planejamento"}
        </button>
      </div>

      {tasks.length === 0 && <p className="muted">Nenhuma tarefa ainda. Crie uma na aba Tarefas.</p>}
      {taskId && plans.length === 0 && !loading && (
        <p className="muted">Nenhum plano para esta tarefa. Clique em "Gerar planejamento".</p>
      )}

      {selected && (
        <div>
          <h2>Plano #{selected.id}</h2>
          <p className="muted">
            {selected.steps.filter((s) => s.done).length} de {selected.steps.length} etapas concluídas
          </p>
          <ul className="task-list">
            {selected.steps.map((step) => (
              <li key={step.id} className="task-row">
                <input
                  type="checkbox"
                  checked={Boolean(step.done)}
                  onChange={(e) => handleToggle(step.id, e.target.checked)}
                  aria-label={`Marcar etapa ${step.position}`}
                />
                <strong>
                  {step.position}. {step.title}
                </strong>
                {step.instructions && <small>{step.instructions}</small>}
              </li>
            ))}
          </ul>
        </div>
      )}
    </section>
  );
}
