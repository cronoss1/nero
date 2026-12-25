import { request } from "./client";

export interface Conversation {
  id: number;
  title: string;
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

export function createConversation(): Promise<Conversation> {
  return request<Conversation>("/chat/conversations", { method: "POST" });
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
