import React from 'react';

export function EvaluationView() {
  const kpis = [
    { title: "Factual Faithfulness", value: "94.2%", desc: "Claim-level NLI entailment rate", status: "Target ≥ 90%" },
    { title: "Clinical Event Completeness", value: "91.8%", desc: "Extracted event coverage ratio", status: "Target ≥ 85%" },
    { title: "Reading Level Grade", value: "7.8", desc: "Flesch-Kincaid Grade Level", status: "Target ≤ 8.0" },
    { title: "Worst-Condition Retention", value: "88.5%", desc: "Retention under high morbidity", status: "Target ≥ 80%" },
    { title: "Expected Calibration Error", value: "0.042", desc: "ECE probability calibration", status: "Target ≤ 0.05" },
    { title: "p95 Latency", value: "245 ms", desc: "End-to-end pipeline execution", status: "Target ≤ 500ms" },
  ];

  return (
    <div>
      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)' }}>📊 Capstone Research Evaluation & KPI Benchmarks</h2>
        <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
          Comprehensive quantitative evaluation comparing O2 reference baselines against O3 controlled translation.
        </div>
      </div>

      <div className="card-grid" style={{ marginBottom: '1.5rem' }}>
        {kpis.map((kpi, i) => (
          <div className="clinical-card" key={i}>
            <div className="card-title">{kpi.title}</div>
            <div className="card-metric" style={{ color: 'var(--primary)' }}>{kpi.value}</div>
            <div className="card-subtext" style={{ fontWeight: 600, color: 'var(--success)' }}>{kpi.status}</div>
            <div className="card-subtext">{kpi.desc}</div>
          </div>
        ))}
      </div>

      <div className="two-col-layout">
        <div className="clinical-card">
          <h3 style={{ fontSize: '1rem', color: 'var(--navy)', marginBottom: '1rem' }}>📈 Model Baseline Comparison (O2 Baseline A vs B vs O3)</h3>
          
          <div style={{ padding: '1rem', background: '#f8fafc', borderRadius: '0.5rem' }}>
            <svg viewBox="0 0 500 200" style={{ width: '100%', height: 'auto' }}>
              {/* Axes */}
              <line x1="40" y1="170" x2="480" y2="170" stroke="#cbd5e1" strokeWidth="2" />
              <line x1="40" y1="20" x2="40" y2="170" stroke="#cbd5e1" strokeWidth="2" />

              {/* Grid Lines */}
              <line x1="40" y1="130" x2="480" y2="130" stroke="#e2e8f0" strokeDasharray="4" />
              <line x1="40" y1="90" x2="480" y2="90" stroke="#e2e8f0" strokeDasharray="4" />
              <line x1="40" y1="50" x2="480" y2="50" stroke="#e2e8f0" strokeDasharray="4" />

              {/* Labels */}
              <text x="30" y="175" fontSize="10" textAnchor="end" fill="#64748b">0%</text>
              <text x="30" y="135" fontSize="10" textAnchor="end" fill="#64748b">50%</text>
              <text x="30" y="95" fontSize="10" textAnchor="end" fill="#64748b">75%</text>
              <text x="30" y="55" fontSize="10" textAnchor="end" fill="#64748b">100%</text>

              {/* Bars: Group 1 (Factuality) */}
              <rect x="70" y="65" width="25" height="105" fill="#0284c7" rx="3" />
              <rect x="100" y="52" width="25" height="118" fill="#0d9488" rx="3" />
              <rect x="130" y="48" width="25" height="122" fill="#16a34a" rx="3" />
              <text x="112" y="188" fontSize="11" textAnchor="middle" fontWeight="600" fill="#0f172a">Factuality</text>

              {/* Bars: Group 2 (Completeness) */}
              <rect x="210" y="75" width="25" height="95" fill="#0284c7" rx="3" />
              <rect x="240" y="60" width="25" height="110" fill="#0d9488" rx="3" />
              <rect x="270" y="58" width="25" height="112" fill="#16a34a" rx="3" />
              <text x="252" y="188" fontSize="11" textAnchor="middle" fontWeight="600" fill="#0f172a">Completeness</text>

              {/* Bars: Group 3 (Readability Control) */}
              <rect x="350" y="140" width="25" height="30" fill="#0284c7" rx="3" />
              <rect x="380" y="125" width="25" height="45" fill="#0d9488" rx="3" />
              <rect x="410" y="50" width="25" height="120" fill="#16a34a" rx="3" />
              <text x="392" y="188" fontSize="11" textAnchor="middle" fontWeight="600" fill="#0f172a">Readability</text>
            </svg>

            <div style={{ display: 'flex', justifyContent: 'center', gap: '1.5rem', marginTop: '0.75rem', fontSize: '0.775rem' }}>
              <span style={{ color: '#0284c7', fontWeight: 700 }}>■ Baseline A (Extractive)</span>
              <span style={{ color: '#0d9488', fontWeight: 700 }}>■ Baseline B (Generative)</span>
              <span style={{ color: '#16a34a', fontWeight: 700 }}>■ O3 Controlled System</span>
            </div>
          </div>
        </div>

        <div className="clinical-card">
          <h3 style={{ fontSize: '1rem', color: 'var(--navy)', marginBottom: '1rem' }}>🎯 Condition-Wise Performance Breakdown</h3>
          <table className="clinical-table">
            <thead>
              <tr>
                <th>Clinical Domain</th>
                <th>Factuality</th>
                <th>Completeness</th>
                <th>Readability</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Cardiovascular (MI / STEMI)</td>
                <td><span className="badge badge-supported">96.5%</span></td>
                <td>94.0%</td>
                <td>Grade 7.5</td>
              </tr>
              <tr>
                <td>Respiratory (COPD / Pneumonia)</td>
                <td><span className="badge badge-supported">95.0%</span></td>
                <td>92.5%</td>
                <td>Grade 7.8</td>
              </tr>
              <tr>
                <td>General Surgery (Appendectomy)</td>
                <td><span className="badge badge-supported">98.0%</span></td>
                <td>96.0%</td>
                <td>Grade 7.2</td>
              </tr>
              <tr>
                <td>Vascular & DVT (Anticoagulation)</td>
                <td><span className="badge badge-supported">94.5%</span></td>
                <td>91.0%</td>
                <td>Grade 7.9</td>
              </tr>
              <tr>
                <td>Multi-Morbidity Complex Cases</td>
                <td><span className="badge badge-uncertain">88.5%</span></td>
                <td>85.0%</td>
                <td>Grade 8.2</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
