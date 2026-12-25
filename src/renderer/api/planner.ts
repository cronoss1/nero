import { request } from "./client";

export interface PlanStep {
  id: number;
  plan_id: number;
  position: number;
  title: string;
  instructions: string;
  done: number;
}

export interface Plan {
  id: number;
  task_id: number;
  created_at: string;
  source?: string;
  steps: PlanStep[];
}

export function generatePlan(taskId: number, model?: string): Promise<Plan> {
  return request<Plan>(`/planner/tasks/${taskId}/generate`, {
    method: "POST",
    body: JSON.stringify(model ? { model } : {}),
  });
}

export function listPlansForTask(taskId: number): Promise<Plan[]> {
  return request<Plan[]>(`/planner/tasks/${taskId}`);
}

export function getPlan(planId: number): Promise<Plan> {
  return request<Plan>(`/planner/plans/${planId}`);
}

export function toggleStep(stepId: number, done: boolean): Promise<PlanStep> {
  return request<PlanStep>(`/planner/steps/${stepId}?done=${done}`, { method: "PUT" });
}
