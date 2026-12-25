import { useEffect, useRef, useState } from "react";
import { createConversation, sendMessage } from "../api/chat";
import { getSettings, speak } from "../api/settings";

interface ChatEntry {
  role: "user" | "assistant";
  content: string;
}

export default function Nero() {
  const [conversationId, setConversationId] = useState<number | null>(null);
  const [messages, setMessages] = useState<ChatEntry[]>([]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);

  async function startConversation() {
    setError("");
    try {
      const conv = await createConversation();
      setConversationId(conv.id);
      setMessages([]);
    } catch {
      setError("Backend não conectado. Verifique se o NERO foi iniciado.");
    }
  }

  useEffect(() => {
    startConversation();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSend(e: React.FormEvent) {
    e.preventDefault();
    const text = input.trim();
    if (!text || !conversationId || sending) return;
    setSending(true);
    setError("");
    setMessages((prev) => [...prev, { role: "user", content: text }]);
    setInput("");
    try {
      const answer = await sendMessage(conversationId, { content: text });
      setMessages((prev) => [...prev, { role: "assistant", content: answer.answer }]);
    } catch (err) {
      setError((err as Error).message || "OpenCode não respondeu. Tente de novo.");
    } finally {
      setSending(false);
    }
  }

  async function handleSpeak(text: string) {
    try {
      const settings = await getSettings();
      await speak(text, settings.voice || undefined);
    } catch {
      setError("Voz indisponível. Verifique se o pyttsx3 está instalado.");
    }
  }

  return (
    <section>
      <h1>NERO</h1>
      <p className="muted">Converse com o assistente. Ele usa o contexto das suas tarefas.</p>
      {error && <p className="error">{error}</p>}
      <div className="chat-history">
        {messages.length === 0 && <p className="muted">Nenhuma mensagem ainda. Pergunte algo ao NERO.</p>}
        {messages.map((m, i) => (
          <div key={i} className={`chat-msg ${m.role}`}>
            <strong>{m.role === "user" ? "Você" : "NERO"}:</strong> {m.content}
            {m.role === "assistant" && (
              <button onClick={() => handleSpeak(m.content)}>Falar</button>
            )}
          </div>
        ))}
        <div ref={bottomRef} />
      </div>
      <form onSubmit={handleSend} className="task-form">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Escreva sua mensagem..."
          disabled={sending || !conversationId}
        />
        <button type="submit" disabled={sending || !conversationId}>
          {sending ? "Pensando..." : "Enviar"}
        </button>
        <button type="button" onClick={startConversation} disabled={sending}>
          Nova conversa
        </button>
      </form>
    </section>
  );
}
