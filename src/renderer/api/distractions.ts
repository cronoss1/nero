import { request } from "./client";

export interface Distraction {
  id: number;
  type: "site" | "programa";
  value: string;
  active: number;
}

export interface DistractionInput {
  type: "site" | "programa";
  value: string;
}

export function listDistractions(): Promise<Distraction[]> {
  return request<Distraction[]>("/distractions");
}

export function createDistraction(body: DistractionInput): Promise<Distraction> {
  return request<Distraction>("/distractions", {
    method: "POST",
    body: JSON.stringify(body),
  });
}

export function toggleDistraction(id: number, active: boolean): Promise<Distraction> {
  return request<Distraction>(`/distractions/${id}?active=${active}`, { method: "PUT" });
}

export function deleteDistraction(id: number): Promise<void> {
  return request<void>(`/distractions/${id}`, { method: "DELETE" });
}
