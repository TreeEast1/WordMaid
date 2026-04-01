const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8000/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers || {})
    },
    cache: "no-store"
  });
  if (!response.ok) {
    const text = await response.text();
    throw new Error(text || "Request failed");
  }
  return response.json() as Promise<T>;
}

export async function fetchTemplates() {
  return request<any[]>("/templates");
}

export async function fetchTemplate(id: string) {
  return request<any>(`/templates/${id}`);
}

export async function parseDocument(documentId: string) {
  return request<any>(`/documents/${documentId}/parse`);
}

export async function diagnoseDocument(documentId: string, templateId?: string | null, rules?: unknown) {
  return request<any>(`/documents/${documentId}/diagnose`, {
    method: "POST",
    body: JSON.stringify({ template_id: templateId, rules })
  });
}

export async function repairDocument(documentId: string, templateId?: string | null, rules?: unknown) {
  return request<any>(`/documents/${documentId}/repair`, {
    method: "POST",
    body: JSON.stringify({ template_id: templateId, rules })
  });
}

export async function fetchTaskLogs(documentId?: string) {
  const suffix = documentId ? `?document_id=${documentId}` : "";
  return request<any[]>(`/documents/tasks/logs${suffix}`);
}

export async function createTemplate(payload: unknown) {
  return request<any>("/templates", { method: "POST", body: JSON.stringify(payload) });
}

export async function deleteTemplate(templateId: string) {
  return request<any>(`/templates/${templateId}`, { method: "DELETE" });
}

export async function uploadDocument(file: File) {
  const formData = new FormData();
  formData.append("file", file);
  const response = await fetch(`${API_BASE}/documents/upload`, {
    method: "POST",
    body: formData
  });
  if (!response.ok) {
    throw new Error(await response.text());
  }
  return response.json();
}

export function buildDownloadUrl(documentId: string, kind: "fixed" | "diagnosis" | "changes") {
  return `${API_BASE}/documents/${documentId}/download?kind=${kind}`;
}
