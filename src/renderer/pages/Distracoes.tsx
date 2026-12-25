import { useEffect, useState } from "react";
import {
  createDistraction,
  deleteDistraction,
  listDistractions,
  toggleDistraction,
  Distraction,
} from "../api/distractions";

export default function Distracoes() {
  const [items, setItems] = useState<Distraction[]>([]);
  const [type, setType] = useState<"site" | "programa">("site");
  const [value, setValue] = useState("");
  const [error, setError] = useState("");

  const load = () =>
    listDistractions()
      .then(setItems)
      .catch(() => setError("Backend não conectado."));

  useEffect(() => {
    load();
  }, []);

  async function handleCreate(e: React.FormEvent) {
    e.preventDefault();
    try {
      await createDistraction({ type, value: value.trim() });
      setValue("");
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function handleToggle(item: Distraction) {
    try {
      await toggleDistraction(item.id, !item.active);
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function handleDelete(item: Distraction) {
    if (!window.confirm(`Remover "${item.value}"?`)) return;
    try {
      await deleteDistraction(item.id);
      load();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  return (
    <section>
      <h1>Distrações</h1>
      <p className="muted">
        Sites usam o arquivo <code>hosts</code> e programas o Firewall. Abra o
        app como administrador para aplicar os bloqueios.
      </p>
      {error && <p className="error">{error}</p>}

      <form onSubmit={handleCreate} className="task-form">
        <select
          value={type}
          onChange={(e) => setType(e.target.value as "site" | "programa")}
          aria-label="Tipo"
        >
          <option value="site">Site</option>
          <option value="programa">Programa</option>
        </select>
        <input
          value={value}
          onChange={(e) => setValue(e.target.value)}
          placeholder={type === "site" ? "Ex.: youtube.com" : "Ex.: steam"}
          required
        />
        <button type="submit">Adicionar</button>
      </form>

      {items.length === 0 ? (
        <p className="muted">Nenhuma distração cadastrada.</p>
      ) : (
        <ul className="task-list">
          {items.map((item) => (
            <li key={item.id} className="task-row">
              <strong>{item.value}</strong>
              <span className="badge">{item.type}</span>
              <span className="badge">{item.active ? "ativo" : "inativo"}</span>
              <button onClick={() => handleToggle(item)}>
                {item.active ? "Desativar" : "Ativar"}
              </button>
              <button onClick={() => handleDelete(item)}>Remover</button>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
