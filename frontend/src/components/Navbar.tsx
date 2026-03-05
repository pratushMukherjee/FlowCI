import React from 'react';

export default function Navbar() {
  return (
    <nav className="navbar">
      <div style={{ display: 'flex', alignItems: 'center' }}>
        <h1>FlowCI</h1>
        <span className="badge">AI-Powered</span>
      </div>
      <span style={{ fontSize: 13, color: 'var(--dim)' }}>CI/CD Pipeline Dashboard</span>
    </nav>
  );
}
