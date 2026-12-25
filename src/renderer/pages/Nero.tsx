import { useEffect, useRef, useState } from "react";
import {
  createConversation,
  deleteConversation,
  getMessages,
  listConversations,
  sendMessage,
  Conversation,
} from "../api/chat";
import { api, Task } from "../api/client";
import { getSettings, speak } from "../api/settings";

interface ChatEntry {
  role: "user" | "assistant";
  content: string;
}

export default function Nero() {
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const [messages, setMessages] = useState<ChatEntry[]>([]);
  const [input, setInput] = useState("");
  const [taskFilter, setTaskFilter] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);

  const taskTitle = (id: number | null) =>
    id ? tasks.find((t) => t.id === id)?.title || `Tarefa #${id}` : "Sem tarefa";

  async function loadHistory() {
    try {
      setConversations(await listConversations(taskFilter ? Number(taskFilter) : undefined));
    } catch {
      setError("Backend não conectado. Verifique se o NERO foi iniciado.");
    }
  }

  async function openConversation(id: number) {
    setError("");
    try {
      const msgs = await getMessages(id);
      setConversationId(id);
      setMessages(msgs.map((m) => ({ role: m.role, content: m.content })));
    } catch {
      setError("Não foi possível carregar a conversa.");
    }
  }

  async function startConversation() {
    setError("");
    try {
      const conv = await createConversation({
        task_id: taskFilter ? Number(taskFilter) : null,
      });
      setConversationId(conv.id);
      setMessages([]);
      await loadHistory();
    } catch {
      setError("Backend não conectado. Verifique se o NERO foi iniciado.");
    }
  }

  useEffect(() => {
    api.listTasks().then(setTasks).catch(() => {});
    loadHistory();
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
      const answer = await sendMessage(conversationId, {
        content: text,
        selected_task_id: taskFilter ? Number(taskFilter) : null,
      });
      setMessages((prev) => [...prev, { role: "assistant", content: answer.answer }]);
      loadHistory();
    } catch (err) {
      setError((err as Error).message || "OpenCode não respondeu. Tente de novo.");
    } finally {
      setSending(false);
    }
  }

  async function handleDelete(conv: Conversation) {
    if (!window.confirm(`Apagar a conversa "${conv.title}"?`)) return;
    try {
      await deleteConversation(conv.id);
      if (conversationId === conv.id) {
        setConversationId(null);
        setMessages([]);
      }
      await loadHistory();
    } catch {
      setError("Não foi possível apagar a conversa.");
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

      <div className="task-form">
        <select
          value={taskFilter}
          onChange={(e) => {
            setTaskFilter(e.target.value);
            setConversationId(null);
            setMessages([]);
            loadHistory();
          }}
          aria-label="Filtrar por tarefa"
        >
          <option value="">Todas as tarefas</option>
          {tasks.map((t) => (
            <option key={t.id} value={t.id}>
              #{t.id} {t.title}
            </option>
          ))}
        </select>
        <button type="button" onClick={startConversation} disabled={sending}>
          Nova conversa
        </button>
      </div>

      <h2>Histórico</h2>
      {conversations.length === 0 ? (
        <p className="muted">Nenhuma conversa ainda.</p>
      ) : (
        <ul className="task-list">
          {conversations.map((conv) => (
            <li key={conv.id} className="task-row">
              <button onClick={() => openConversation(conv.id)}>{conv.title}</button>
              <span className="badge">{taskTitle(conv.task_id)}</span>
              <span className="badge">{conv.message_count ?? 0} mensagem(ns)</span>
              <button onClick={() => handleDelete(conv)}>Apagar</button>
            </li>
          ))}
        </ul>
      )}

      <div className="chat-history">
        {messages.length === 0 && (
          <p className="muted">Nenhuma mensagem ainda. Pergunte algo ao NERO.</p>
        )}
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
      </form>
    </section>
  );
}
