export interface SourceMetadata {
  adapter: string;
  source_url: string;
  retrieved_at: string;
  content_sha256: string;
  raw_artifact_uri: string;
}

export interface Document {
  schema_version: "1";
  document_id: string;
  document_type: "recall";
  title: string;
  body: string;
  consequence: string | null;
  remedy: string | null;
  manufacturer: string | null;
  vehicle: { year: number; make: string; model: string };
  components: string[];
  published_at: string;
  source: SourceMetadata;
  extraction: { method: string; ocr_used: boolean; quality_score: number };
}

export interface SearchResponse {
  query: string;
  total: number;
  took_ms: number;
  hits: { document: Document; score: number; highlights: string[] }[];
  facets: Record<string, { value: string; count: number }[]>;
}

export interface IngestionReport {
  run_id: string;
  started_at: string;
  completed_at: string;
  discovered: number;
  indexed: number;
  failed: number;
  raw_artifact_uri: string;
}

export interface HealthResponse {
  status: "ok";
  search_backend: "memory" | "opensearch";
  documents: number;
}
