// TypeScript interfaces matching backend Pydantic schemas

export interface Pipeline {
  id: string;
  name: string;
  repo_url: string;
  branch: string;
  language: string;
  status: 'idle' | 'running' | 'success' | 'failed';
  created_at: string;
  updated_at: string;
  steps: PipelineStep[];
}

export interface PipelineStep {
  id: string;
  name: string;
  command: string;
  order: number;
}

export interface PipelineCreate {
  name: string;
  repo_url?: string;
  branch?: string;
  language?: string;
  steps?: { name: string; command: string; order: number }[];
}

export interface Run {
  id: string;
  pipeline_id: string;
  run_number: number;
  status: 'queued' | 'running' | 'success' | 'failed' | 'cancelled';
  trigger: string;
  started_at: string | null;
  finished_at: string | null;
  duration_seconds: number | null;
  log: string;
  error_message: string;
  created_at: string;
  step_results: StepResult[];
}

export interface StepResult {
  id: string;
  step_name: string;
  status: 'pending' | 'running' | 'success' | 'failed' | 'skipped';
  log: string;
  duration_seconds: number | null;
}

export interface AIAnalysis {
  root_cause: string;
  suggested_fix: string;
  confidence: number;
  category: string;
}

export interface AIOptimization {
  recommendations: string[];
  estimated_speedup: string;
}

export interface HealthStatus {
  status: string;
  service: string;
  version: string;
  db_connected: boolean;
  cache_connected: boolean;
}
