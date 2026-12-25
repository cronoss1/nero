import { request } from "./client";

export type Settings = Record<string, string>;

export interface OpenCodeModel {
  id: string;
  name: string;
  provider: string;
}

export interface OpenCodeStatus {
  connected: boolean;
  models: OpenCodeModel[];
}

export function getSettings(): Promise<Settings> {
  return request<Settings>("/settings");
}

export function setSetting(key: string, value: string): Promise<{ key: string; value: string }> {
  return request<{ key: string; value: string }>(`/settings/${key}`, {
    method: "PUT",
    body: JSON.stringify({ value }),
  });
}

export function opencodeStatus(): Promise<OpenCodeStatus> {
  return request<OpenCodeStatus>("/settings/opencode/status");
}

export function speak(text: string, voice?: string): Promise<{ ok: boolean }> {
  return request<{ ok: boolean }>("/voice/speak", {
    method: "POST",
    body: JSON.stringify({ text, voice: voice || undefined }),
  });
}
