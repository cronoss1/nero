import { useEffect, useState } from "react";
import { getSettings, opencodeStatus, setSetting, OpenCodeStatus } from "../api/settings";

export default function Configuracoes() {
  const [status, setStatus] = useState<OpenCodeStatus | null>(null);
  const [model, setModel] = useState("");
  const [voice, setVoice] = useState("");
  const [personality, setPersonality] = useState("");
  const [saved, setSaved] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    opencodeStatus()
      .then(setStatus)
      .catch(() => setError("Não foi possível verificar o OpenCode."));
    getSettings()
      .then((s) => {
        setModel(s.model || "");
        setVoice(s.voice || "");
        setPersonality(s.personality || "");
      })
      .catch(() => setError("Backend não conectado."));
  }, []);

  async function handleSave(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setSaved(false);
    try {
      await setSetting("model", model);
      await setSetting("voice", voice);
      await setSetting("personality", personality);
      setSaved(true);
    } catch (err) {
      setError((err as Error).message);
    }
  }

  return (
    <section>
      <h1>Configurações</h1>
      {error && <p className="error">{error}</p>}
      {saved && <p className="muted">Salvo.</p>}

      <h2>OpenCode</h2>
      {!status ? (
        <p>Verificando...</p>
      ) : (
        <p className="muted">
          {status.connected ? "Conectado" : "Desconectado"} · {status.models.length} modelo(s) disponível(is)
        </p>
      )}

      <form onSubmit={handleSave} className="task-form">
        <select
          value={model}
          onChange={(e) => setModel(e.target.value)}
          aria-label="Modelo principal"
        >
          <option value="">Modelo padrão do OpenCode</option>
          {status?.models.map((m) => (
            <option key={m.id} value={m.id}>
              {m.name || m.id}
            </option>
          ))}
        </select>
        <input
          value={voice}
          onChange={(e) => setVoice(e.target.value)}
          placeholder="Voz (ex.: David, Hazel)"
        />
        <input
          value={personality}
          onChange={(e) => setPersonality(e.target.value)}
          placeholder="Personalidade (tom do assistente)"
        />
        <button type="submit">Salvar</button>
      </form>
      <p className="muted">
        Sem chaves de API: toda a inteligência vem do OpenCode, com as
        assinaturas que você já paga.
      </p>
    </section>
  );
}
