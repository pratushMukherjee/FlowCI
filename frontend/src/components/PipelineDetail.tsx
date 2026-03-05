import React, { useEffect, useState } from 'react';
import type { Pipeline, Run } from '../types';
import { getPipeline, getRuns, triggerRun } from '../services/api';
import BuildLog from './BuildLog';

interface Props {
  pipelineId: string | null;
  onSelectRun: (runId: string) => void;
}

export default function PipelineDetail({ pipelineId, onSelectRun }: Props) {
  const [pipeline, setPipeline] = useState<Pipeline | null>(null);
  const [runs, setRuns] = useState<Run[]>([]);
  const [selectedRun, setSelectedRun] = useState<Run | null>(null);

  useEffect(() => {
    if (!pipelineId) return;
    getPipeline(pipelineId).then(setPipeline).catch(() => {});
    getRuns(pipelineId).then((d) => setRuns(d.runs)).catch(() => {});
    const t = setInterval(() => {
      getRuns(pipelineId).then((d) => setRuns(d.runs)).catch(() => {});
    }, 3000);
    return () => clearInterval(t);
  }, [pipelineId]);

  if (!pipelineId) {
    return (
      <div className="panel" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <p style={{ color: 'var(--dim)' }}>Select a pipeline to view details</p>
      </div>
    );
  }

  const handleTrigger = async () => {
    const run = await triggerRun(pipelineId);
    setRuns((prev) => [run, ...prev]);
    setSelectedRun(run);
    onSelectRun(run.id);
  };

  return (
    <div className="panel">
      {pipeline && (
        <div className="detail-header">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <h2>{pipeline.name}</h2>
            <button className="btn btn-primary" onClick={handleTrigger}>Run Pipeline</button>
          </div>
          <div className="info-row">
            <span className="label">Status:</span>
            <span className={`status status-${pipeline.status}`}>{pipeline.status}</span>
          </div>
          <div className="info-row">
            <span className="label">Language:</span> <span>{pipeline.language}</span>
            <span className="label" style={{ marginLeft: 16 }}>Branch:</span> <span>{pipeline.branch}</span>
          </div>
          {pipeline.steps.length > 0 && (
            <div className="info-row">
              <span className="label">Steps:</span>
              <span>{pipeline.steps.map((s) => s.name).join(' → ')}</span>
            </div>
          )}
        </div>
      )}

      <h3 className="section">Run History</h3>
      {runs.map((run) => (
        <div
          key={run.id}
          className="run-item"
          onClick={() => { setSelectedRun(run); onSelectRun(run.id); }}
        >
          <span className="run-num">#{run.run_number}</span>
          <span className={`status status-${run.status}`}>{run.status}</span>
          <span className="run-meta">
            {run.trigger} &middot; {run.duration_seconds ? `${run.duration_seconds}s` : '...'}
          </span>
        </div>
      ))}

      {runs.length === 0 && (
        <p style={{ fontSize: 13, color: 'var(--dim)' }}>No runs yet. Click "Run Pipeline" to start.</p>
      )}

      {selectedRun && selectedRun.log && (
        <>
          <h3 className="section">Build Log — Run #{selectedRun.run_number}</h3>
          <BuildLog log={selectedRun.log} stepResults={selectedRun.step_results} />
        </>
      )}
    </div>
  );
}
