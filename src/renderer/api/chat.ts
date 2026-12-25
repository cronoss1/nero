import { request } from "./client";

export interface Conversation {
  id: number;
  title: string;
  task_id: number | null;
  created_at?: string;
  message_count?: number;
}

export interface ChatMessage {
  id: number;
  role: "user" | "assistant";
  content: string;
  created_at: string;
}

export interface MessageInput {
  content: string;
  selected_task_id?: number | null;
  model?: string | null;
}

export interface ChatAnswer {
  conversation_id: number;
  answer: string;
}

export function createConversation(body?: {
  title?: string;
  task_id?: number | null;
}): Promise<Conversation> {
  return request<Conversation>("/chat/conversations", {
    method: "POST",
    body: JSON.stringify(body || {}),
  });
}

export function listConversations(taskId?: number): Promise<Conversation[]> {
  const qs = taskId ? `?task_id=${taskId}` : "";
  return request<Conversation[]>(`/chat/conversations${qs}`);
}

export function getMessages(conversationId: number): Promise<ChatMessage[]> {
  return request<ChatMessage[]>(`/chat/conversations/${conversationId}/messages`);
}

export function deleteConversation(conversationId: number): Promise<void> {
  return request<void>(`/chat/conversations/${conversationId}`, { method: "DELETE" });
}

export function sendMessage(
  conversationId: number,
  body: MessageInput,
): Promise<ChatAnswer> {
  return request<ChatAnswer>(`/chat/conversations/${conversationId}/messages`, {
    method: "POST",
    body: JSON.stringify(body),
  });
}
