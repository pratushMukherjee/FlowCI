import React, { useState } from 'react';
import Navbar from './components/Navbar';
import PipelineList from './components/PipelineList';
import PipelineDetail from './components/PipelineDetail';
import AIInsights from './components/AIInsights';

export default function App() {
  const [selectedPipelineId, setSelectedPipelineId] = useState<string | null>(null);
  const [selectedRunId, setSelectedRunId] = useState<string | null>(null);

  return (
    <div className="app">
      <Navbar />
      <main className="main-grid">
        <PipelineList
          selectedId={selectedPipelineId}
          onSelect={(id) => {
            setSelectedPipelineId(id);
            setSelectedRunId(null);
          }}
        />
        <PipelineDetail
          pipelineId={selectedPipelineId}
          onSelectRun={setSelectedRunId}
        />
        <AIInsights pipelineId={selectedPipelineId} runId={selectedRunId} />
      </main>
    </div>
  );
}
