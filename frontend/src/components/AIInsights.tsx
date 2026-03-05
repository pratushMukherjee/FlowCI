import React, { useEffect, useState } from 'react';
import type { AIAnalysis, AIOptimization } from '../types';
import { analyzeFailure, getOptimizations, getRun } from '../services/api';

interface Props {
  pipelineId: string | null;
  runId: string | null;
}

export default function AIInsights({ pipelineId, runId }: Props) {
  const [analysis, setAnalysis] = useState<AIAnalysis | null>(null);
  const [optimization, setOptimization] = useState<AIOptimization | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setAnalysis(null);
  }, [runId]);

  const handleAnalyze = async () => {
    if (!runId) return;
    setLoading(true);
    try {
      const run = await getRun(runId);
      const result = await analyzeFailure(runId, run.error_message, run.log);
      setAnalysis(result);
    } catch {
      setAnalysis({ root_cause: 'Analysis failed', suggested_fix: 'Try again later', confidence: 0, category: 'error' });
    }
    setLoading(false);
  };

  const handleOptimize = async () => {
    if (!pipelineId) return;
    setLoading(true);
    try {
      const result = await getOptimizations(pipelineId, []);
      setOptimization(result);
    } catch {
      setOptimization({ recommendations: ['Optimization service unavailable'], estimated_speedup: 'N/A' });
    }
    setLoading(false);
  };

  return (
    <div className="panel">
      <div className="panel-header">
        <h2>AI Insights</h2>
      </div>

      <div className="btn-group" style={{ marginBottom: 16 }}>
        <button className="btn btn-sm" onClick={handleAnalyze} disabled={!runId || loading}>
          {loading ? 'Analyzing...' : 'Analyze Failure'}
        </button>
        <button className="btn btn-sm" onClick={handleOptimize} disabled={!pipelineId || loading}>
          Optimize
        </button>
      </div>

      {analysis && (
        <div className="ai-card">
          <h3>Root Cause Analysis</h3>
          <p>{analysis.root_cause}</p>
          <h3 style={{ marginTop: 12 }}>Suggested Fix</h3>
          <p>{analysis.suggested_fix}</p>
          <div className="confidence">
            <span className="category-badge">{analysis.category}</span>
            {' '}Confidence: {(analysis.confidence * 100).toFixed(0)}%
          </div>
        </div>
      )}

      {optimization && (
        <div className="ai-card">
          <h3>Pipeline Optimization</h3>
          <ul>
            {optimization.recommendations.map((r, i) => (
              <li key={i}>{r}</li>
            ))}
          </ul>
          <p style={{ marginTop: 8, fontWeight: 600, color: 'var(--green)' }}>
            Estimated speedup: {optimization.estimated_speedup}
          </p>
        </div>
      )}

      {!analysis && !optimization && (
        <p style={{ fontSize: 13, color: 'var(--dim)' }}>
          Select a failed run and click "Analyze Failure" for AI-powered root cause analysis,
          or click "Optimize" for pipeline improvement suggestions.
        </p>
      )}
    </div>
  );
}
