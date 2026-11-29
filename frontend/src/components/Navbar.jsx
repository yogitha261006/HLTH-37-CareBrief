import React from 'react';

const NAV_ITEMS = [
  { id: 'dashboard', label: 'Dashboard', icon: '🏥' },
  { id: 'patient-record', label: 'Patient Record', icon: '📋' },
  { id: 'generate', label: 'Generate Summary', icon: '⚡' },
  { id: 'evidence', label: 'Evidence View', icon: '🔍' },
  { id: 'instructions', label: 'Patient Instructions', icon: '🗣️' },
  { id: 'verification', label: 'Verification', icon: '✓' },
  { id: 'safety-gate', label: 'Safety Gate', icon: '🛡️' },
  { id: 'timeline', label: 'Event Timeline', icon: '📅' },
  { id: 'evaluation', label: 'Evaluation & KPIs', icon: '📊' },
  { id: 'system-status', label: 'System Status', icon: '⚙️' },
  { id: 'about', label: 'About / Research', icon: 'ℹ️' },
];

export function Navbar({ activeTab, setActiveTab }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <div className="brand-title">
          <div className="brand-icon">✚</div>
          <div>
            <div>CareBrief</div>
            <div className="brand-subtitle">Clinical Discharge Intelligence</div>
          </div>
        </div>
      </div>

      <nav className="sidebar-nav">
        {NAV_ITEMS.map((item) => (
          <button
            key={item.id}
            className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
            onClick={() => setActiveTab(item.id)}
          >
            <span className="nav-icon">{item.icon}</span>
            <span>{item.label}</span>
          </button>
        ))}
      </nav>

      <div className="sidebar-footer">
        <div>HLTH-37 Capstone System</div>
        <div>v1.0.0 (Research Build)</div>
      </div>
    </aside>
  );
}
