import React, { useEffect, useState } from 'react';
import type { Pipeline, PipelineCreate } from '../types';
import { getPipelines, createPipeline, deletePipeline } from '../services/api';

interface Props {
  selectedId: string | null;
  onSelect: (id: string) => void;
}

export default function PipelineList({ selectedId, onSelect }: Props) {
  const [pipelines, setPipelines] = useState<Pipeline[]>([]);
  const [showModal, setShowModal] = useState(false);
  const [form, setForm] = useState<PipelineCreate>({ name: '', language: 'python' });

  const load = () => {
    getPipelines().then((d) => setPipelines(d.pipelines)).catch(() => {});
  };

  useEffect(() => { load(); const t = setInterval(load, 5000); return () => clearInterval(t); }, []);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    await createPipeline({
      ...form,
      steps: [
        { name: 'Install', command: 'npm install', order: 0 },
        { name: 'Lint', command: 'npm run lint', order: 1 },
        { name: 'Test', command: 'npm test', order: 2 },
        { name: 'Build', command: 'npm run build', order: 3 },
      ],
    });
    setShowModal(false);
    setForm({ name: '', language: 'python' });
    load();
  };

  return (
    <div className="panel">
      <div className="panel-header">
        <h2>Pipelines</h2>
        <button className="btn btn-primary btn-sm" onClick={() => setShowModal(true)}>+ New</button>
      </div>

      {pipelines.map((p) => (
        <div
          key={p.id}
          className={`pipeline-item${p.id === selectedId ? ' active' : ''}`}
          onClick={() => onSelect(p.id)}
        >
          <div className="name">{p.name}</div>
          <div className="meta">
            <span className={`status status-${p.status}`}>{p.status}</span>
            {' '}&middot; {p.language} &middot; {p.branch}
          </div>
        </div>
      ))}

      {pipelines.length === 0 && (
        <p style={{ fontSize: 13, color: 'var(--dim)', textAlign: 'center', marginTop: 24 }}>
          No pipelines yet. Create one to get started.
        </p>
      )}

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <h2>Create Pipeline</h2>
            <form onSubmit={handleCreate}>
              <label>Name</label>
              <input value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} required placeholder="my-api-pipeline" />
              <label>Language</label>
              <select value={form.language} onChange={(e) => setForm({ ...form, language: e.target.value })}>
                <option value="python">Python</option>
                <option value="node">Node.js</option>
                <option value="go">Go</option>
                <option value="java">Java</option>
              </select>
              <label>Repository URL</label>
              <input value={form.repo_url || ''} onChange={(e) => setForm({ ...form, repo_url: e.target.value })} placeholder="https://github.com/user/repo" />
              <div className="btn-group">
                <button type="button" className="btn" onClick={() => setShowModal(false)}>Cancel</button>
                <button type="submit" className="btn btn-primary">Create</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
