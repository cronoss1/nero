import { useEffect, useState } from "react";
import { api, HomeSummary } from "../api/client";
import TaskCard from "../components/TaskCard";

export default function Home() {
  const [summary, setSummary] = useState<HomeSummary | null>(null);
  const [error, setError] = useState("");

  function load() {
    setError("");
    api.homeSummary()
      .then(setSummary)
      .catch(() => setError("Backend não conectado. Verifique se o NERO foi iniciado."));
  }

  useEffect(() => {
    load();
  }, []);

  if (error) {
    return (
      <section>
        <h1>Home</h1>
        <p className="error">{error}</p>
        <button onClick={load}>Tentar de novo</button>
      </section>
    );
  }
  if (!summary) return <p>Carregando...</p>;

  return (
    <section>
      <h1>Home</h1>
      <button onClick={load}>Atualizar</button>
      <p className="muted">
        {summary.counts.total} tarefa(s) · {summary.counts.pending} pendente(s) ·{" "}
        {summary.counts.in_progress} em andamento · {summary.counts.overdue} atrasada(s)
      </p>

      {summary.recommended && (
        <div className="recommended">
          <h2>Recomendado para agora</h2>
          <TaskCard task={summary.recommended} />
        </div>
      )}

      <h2>Pendentes</h2>
      {summary.pending.length === 0 ? (
        <p className="muted">Nenhuma tarefa pendente.</p>
      ) : (
        <div className="grid">{summary.pending.map((t) => <TaskCard key={t.id} task={t} />)}</div>
      )}

      <h2>Atrasadas</h2>
      {summary.overdue.length === 0 ? (
        <p className="muted">Nenhuma tarefa atrasada.</p>
      ) : (
        <div className="grid">{summary.overdue.map((t) => <TaskCard key={t.id} task={t} />)}</div>
      )}
    </section>
  );
}
