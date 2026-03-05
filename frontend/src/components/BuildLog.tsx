import React from 'react';
import type { StepResult } from '../types';

interface Props {
  log: string;
  stepResults: StepResult[];
}

export default function BuildLog({ log, stepResults }: Props) {
  return (
    <div>
      {stepResults.length > 0 && (
        <div style={{ marginBottom: 8 }}>
          {stepResults.map((sr) => (
            <div key={sr.id} style={{ display: 'flex', gap: 8, alignItems: 'center', marginBottom: 4, fontSize: 13 }}>
              <span className={`status status-${sr.status}`}>{sr.status}</span>
              <span>{sr.step_name}</span>
              {sr.duration_seconds != null && (
                <span style={{ color: 'var(--dim)' }}>{sr.duration_seconds}s</span>
              )}
            </div>
          ))}
        </div>
      )}
      <div className="build-log">
        {log.split('\n').map((line, i) => (
          <div key={i} className={line.includes('[PASS]') ? 'log-pass' : line.includes('[FAIL]') ? 'log-fail' : ''}>
            {line}
          </div>
        ))}
      </div>
    </div>
  );
}
