import type { HealthResponse, IngestionReport, SearchResponse } from "./types";

export async function getHealth(): Promise<HealthResponse> {
  const response = await fetch("/api/health");
  if (!response.ok) throw new Error("Health endpoint is unavailable");
  return response.json();
}

export async function searchDocuments(params: URLSearchParams): Promise<SearchResponse> {
  const response = await fetch(`/api/search?${params}`);
  if (!response.ok) throw new Error("Search service is unavailable");
  return response.json();
}

export async function getLatestIngestion(): Promise<IngestionReport | null> {
  const response = await fetch("/api/ingestion/latest");
  if (!response.ok) throw new Error("Pipeline status is unavailable");
  return response.json();
}

export async function seedData(): Promise<IngestionReport> {
  const response = await fetch("/api/ingestion/seed", { method: "POST" });
  if (!response.ok) throw new Error("Could not refresh demo data");
  return response.json();
}
