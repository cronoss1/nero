const BASE = "http://127.0.0.1:8765/api/v1";

export async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) {
    const data = await res.json().catch(() => ({}));
    throw new Error(data.detail || `Erro ${res.status}`);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

export const api = {
  health: () => fetch("http://127.0.0.1:8765/health").then((r) => r.json()),
  listTasks: (status?: string, priority?: string) => {
    const params = new URLSearchParams();
    if (status) params.set("status", status);
    if (priority) params.set("priority", priority);
    const qs = params.toString();
    return request<Task[]>(`/tasks${qs ? `?${qs}` : ""}`);
  },
  createTask: (body: TaskInput) =>
    request<Task>("/tasks", { method: "POST", body: JSON.stringify(body) }),
  updateTask: (id: number, body: Partial<TaskInput> & { status?: string }) =>
    request<Task>(`/tasks/${id}`, { method: "PUT", body: JSON.stringify(body) }),
  deleteTask: (id: number) =>
    request<void>(`/tasks/${id}`, { method: "DELETE" }),
  homeSummary: () => request<HomeSummary>("/home/summary"),
};

export interface Task {
  id: number;
  title: string;
  description: string;
  priority: "urgente" | "alta" | "media" | "baixa";
  status: "pendente" | "em_progresso" | "concluida_com_contorno" | "concluida";
  start_date: string | null;
  due_date: string | null;
  created_at: string;
  updated_at: string;
}

export interface TaskInput {
  title: string;
  description?: string;
  priority?: Task["priority"];
  start_date?: string | null;
  due_date?: string | null;
}

export interface HomeSummary {
  pending: Task[];
  in_progress: Task[];
  overdue: Task[];
  urgent: Task[];
  recommended: Task | null;
  counts: { pending: number; in_progress: number; overdue: number; total: number };
}
