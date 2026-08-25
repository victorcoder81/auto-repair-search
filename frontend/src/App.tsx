import { useEffect, useMemo, useState } from "react";
import {
  Activity,
  AlertTriangle,
  ArrowLeft,
  CheckCircle2,
  ChevronRight,
  Database,
  FileSearch,
  Filter,
  Gauge,
  RefreshCw,
  Search,
  ShieldCheck,
  Wrench,
  X,
} from "lucide-react";
import { getHealth, getLatestIngestion, searchDocuments, seedData } from "./api";
import type { Document, HealthResponse, IngestionReport, SearchResponse } from "./types";

const EMPTY: SearchResponse = { query: "", total: 0, took_ms: 0, hits: [], facets: {} };

export default function App() {
  const [query, setQuery] = useState("");
  const [filters, setFilters] = useState({ make: "", year: "", component: "" });
  const [data, setData] = useState<SearchResponse>(EMPTY);
  const [selected, setSelected] = useState<Document | null>(null);
  const [report, setReport] = useState<IngestionReport | null>(null);
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [refreshing, setRefreshing] = useState(false);

  const params = useMemo(() => {
    const next = new URLSearchParams();
    if (query.trim()) next.set("q", query.trim());
    Object.entries(filters).forEach(([key, value]) => value && next.set(key, value));
    return next;
  }, [query, filters]);

  useEffect(() => {
    const controller = new AbortController();
    const timeout = window.setTimeout(async () => {
      setLoading(true);
      setError("");
      try {
        const response = await searchDocuments(params);
        if (!controller.signal.aborted) setData(response);
      } catch (reason) {
        if (!controller.signal.aborted) setError(reason instanceof Error ? reason.message : "Search failed");
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }, 180);
    return () => {
      controller.abort();
      window.clearTimeout(timeout);
    };
  }, [params]);

  useEffect(() => {
    getLatestIngestion().then(setReport).catch(() => undefined);
    getHealth().then(setHealth).catch(() => undefined);
  }, []);

  async function refreshData() {
    setRefreshing(true);
    try {
      const nextReport = await seedData();
      setReport(nextReport);
      setData(await searchDocuments(params));
    } finally {
      setRefreshing(false);
    }
  }

  const hasFilters = Object.values(filters).some(Boolean);

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand"><div className="brand-mark"><Wrench size={18} /></div><span>Auto Repair Search</span></div>
        <nav aria-label="Primary"><button className="nav-item active"><FileSearch size={16} /> Search</button><button className="nav-item"><Activity size={16} /> Pipeline</button></nav>
        <div className="system-state"><span className="status-dot" /> {health?.search_backend === "opensearch" ? "OpenSearch" : "Memory"} <strong>{health?.documents ?? 0}</strong></div>
      </header>

      <main>
        <section className="search-band">
          <div className="search-inner">
            <div><p className="eyebrow">Automotive safety intelligence</p><h1>Find the evidence behind a repair risk.</h1></div>
            <label className="search-box"><Search size={21} /><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search brakes, fire risk, steering..." autoFocus />{query && <button aria-label="Clear search" onClick={() => setQuery("")}><X size={18} /></button>}<span className="key-hint">⌘ K</span></label>
            <div className="quick-searches"><span>Try</span>{["brake hose", "fire risk", "air bag"].map((value) => <button key={value} onClick={() => setQuery(value)}>{value}</button>)}</div>
          </div>
        </section>

        <section className="workspace">
          <aside className="filters-panel">
            <div className="panel-heading"><span><Filter size={16} /> Filters</span>{hasFilters && <button onClick={() => setFilters({ make: "", year: "", component: "" })}>Reset</button>}</div>
            <Facet title="Make" name="make" values={data.facets.make || []} selected={filters.make} onChange={(value) => setFilters({ ...filters, make: value })} />
            <Facet title="Year" name="year" values={data.facets.year || []} selected={filters.year} onChange={(value) => setFilters({ ...filters, year: value })} />
            <Facet title="Component" name="component" values={data.facets.component || []} selected={filters.component} onChange={(value) => setFilters({ ...filters, component: value })} />
            <div className="pipeline-card"><div className="pipeline-title"><Database size={16} /><span>Latest ingestion</span><CheckCircle2 size={15} className="success" /></div><div className="metric-row"><span>Indexed</span><strong>{report?.indexed ?? 6}</strong></div><div className="metric-row"><span>Failed</span><strong>{report?.failed ?? 0}</strong></div><div className="metric-row"><span>Source</span><strong>NHTSA fixture</strong></div><button onClick={refreshData} disabled={refreshing}><RefreshCw size={15} className={refreshing ? "spin" : ""} /> Refresh dataset</button></div>
          </aside>

          <div className="results-panel">
            <div className="results-heading"><div><h2>{loading ? "Searching…" : `${data.total} matching documents`}</h2><p>{data.took_ms} ms · normalized recall records</p></div><div className="trust-label"><ShieldCheck size={16} /> Source traceability enabled</div></div>
            {error && <div className="error-state"><AlertTriangle size={20} /><div><strong>Backend unavailable</strong><p>{error}. Start the API on port 8000.</p></div></div>}
            {!error && !loading && data.hits.length === 0 && <div className="empty-state"><Search size={28} /><h3>No matching documents</h3><p>Try a broader term or clear one of the filters.</p></div>}
            <div className="result-list">{data.hits.map(({ document, score, highlights }) => <ResultCard key={document.document_id} document={document} score={score} highlight={highlights[0]} onOpen={() => setSelected(document)} />)}</div>
          </div>
        </section>
      </main>
      {selected && <DocumentDrawer document={selected} onClose={() => setSelected(null)} />}
    </div>
  );
}

function Facet({ title, name, values, selected, onChange }: { title: string; name: string; values: { value: string; count: number }[]; selected: string; onChange: (value: string) => void }) {
  return <fieldset className="facet"><legend>{title}</legend>{values.slice(0, 6).map(({ value, count }) => <label key={value}><input type="radio" name={name} checked={selected === value} onChange={() => onChange(selected === value ? "" : value)} /><span>{value}</span><small>{count}</small></label>)}</fieldset>;
}

function ResultCard({ document, score, highlight, onOpen }: { document: Document; score: number; highlight?: string; onOpen: () => void }) {
  return <article className="result-card" onClick={onOpen}><div className="result-accent" /><div className="result-main"><div className="result-meta"><span className="doc-type">Recall</span><span>{document.published_at}</span><span>Campaign {document.document_id.split(":")[1]}</span></div><h3>{document.title}</h3><p>{highlight || document.body}</p><div className="tags">{document.components.map((value) => <span key={value}>{value}</span>)}</div></div><div className="score"><Gauge size={15} /><strong>{Math.round(score * 10)}</strong><span>match</span></div><button className="open-button" aria-label={`Open ${document.title}`}><ChevronRight size={20} /></button></article>;
}

function DocumentDrawer({ document, onClose }: { document: Document; onClose: () => void }) {
  return <div className="drawer-backdrop" onMouseDown={onClose}><aside className="drawer" onMouseDown={(event) => event.stopPropagation()}><div className="drawer-header"><button onClick={onClose}><ArrowLeft size={19} /> Back to results</button><span className="doc-type">Recall</span></div><div className="drawer-content"><p className="eyebrow">{document.vehicle.year} {document.vehicle.make} {document.vehicle.model}</p><h2>{document.title}</h2><div className="evidence-grid"><section><h3>Problem</h3><p>{document.body}</p></section><section><h3>Consequence</h3><p>{document.consequence}</p></section><section><h3>Remedy</h3><p>{document.remedy}</p></section></div><section className="provenance"><div className="section-title"><ShieldCheck size={18} /><h3>Source provenance</h3></div><dl><div><dt>Adapter</dt><dd>{document.source.adapter}</dd></div><div><dt>Extraction</dt><dd>{document.extraction.method} · {document.extraction.quality_score * 100}% quality</dd></div><div><dt>Raw artifact</dt><dd>{document.source.raw_artifact_uri}</dd></div><div><dt>SHA-256</dt><dd>{document.source.content_sha256}</dd></div></dl></section></div></aside></div>;
}
