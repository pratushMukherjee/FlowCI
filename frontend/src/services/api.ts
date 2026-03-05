// Typed API client for FlowCI backend

import type {
  Pipeline,
  PipelineCreate,
  Run,
  AIAnalysis,
  AIOptimization,
  HealthStatus,
} from '../types';

const BASE = '/api/v1';

async function request<T>(path: string, opts?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    headers: { 'Content-Type': 'application/json' },
    ...opts,
  });
  if (res.status === 204) return null as T;
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Request failed' }));
    throw new Error(err.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

// Pipelines
export const getPipelines = () =>
  request<{ pipelines: Pipeline[]; total: number }>(`${BASE}/pipelines`);

export const getPipeline = (id: string) =>
  request<Pipeline>(`${BASE}/pipelines/${id}`);

export const createPipeline = (data: PipelineCreate) =>
  request<Pipeline>(`${BASE}/pipelines`, {
    method: 'POST',
    body: JSON.stringify(data),
  });

export const deletePipeline = (id: string) =>
  request<void>(`${BASE}/pipelines/${id}`, { method: 'DELETE' });

// Runs
export const getRuns = (pipelineId: string) =>
  request<{ runs: Run[]; total: number }>(`${BASE}/pipelines/${pipelineId}/runs`);

export const getRun = (runId: string) =>
  request<Run>(`${BASE}/runs/${runId}`);

export const triggerRun = (pipelineId: string) =>
  request<Run>(`${BASE}/pipelines/${pipelineId}/runs`, { method: 'POST' });

export const cancelRun = (runId: string) =>
  request<Run>(`${BASE}/runs/${runId}/cancel`, { method: 'POST' });

// AI
export const analyzeFailure = (runId: string, error: string, log: string) =>
  request<AIAnalysis>(`${BASE}/ai/analyze`, {
    method: 'POST',
    body: JSON.stringify({ run_id: runId, error_message: error, log }),
  });

export const getOptimizations = (pipelineId: string, steps: string[]) =>
  request<AIOptimization>(`${BASE}/ai/optimize`, {
    method: 'POST',
    body: JSON.stringify({ pipeline_id: pipelineId, steps }),
  });

// Health
export const getHealth = () => request<HealthStatus>('/health');
