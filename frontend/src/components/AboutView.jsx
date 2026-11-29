import React from 'react';

export function AboutView() {
  const references = [
    { repo: "discharge_me", url: "https://github.com/ruiguo-bio/discharge_me", contribution: "PhysioNet Discharge Me! challenge dataset structure and baseline clinical note section parsing heuristics.", status: "Adapted" },
    { repo: "faithful-clinical-summarization", url: "https://github.com/PratypartyY2K/faithful-clinical-summarization", contribution: "Factual faithfulness verification paradigm using NLI entailment models for clinical claim extraction.", status: "Adapted" },
    { repo: "MO-GRPO-Med", url: "https://github.com/sqy941013/MO-GRPO-Med", contribution: "Multi-objective reward modeling concepts for balancing medical accuracy and sentence simplification.", status: "Adapted" },
    { repo: "patient_summaries_with_llms", url: "https://github.com/stefanhgm/patient_summaries_with_llms", contribution: "Patient-facing discharge translation evaluation protocols and readability metrics (Flesch-Kincaid / FKGL).", status: "Adapted" },
    { repo: "llm-discharge-summaries", url: "https://github.com/simonEllershaw/llm-discharge-summaries", contribution: "Extractive vs generative clinical summarization benchmark comparisons and prompt engineering patterns.", status: "Adapted" },
  ];

  const objectives = [
    { code: "O1", title: "Problem Definition & Baseline", desc: "Establishes clinical baseline summarization protocols and dataset validation against PhysioNet Discharge Me! benchmarks." },
    { code: "O2", title: "Reproducible Factual-Faithfulness Reference", desc: "Generates hospital-course summaries using Baseline A (Extractive) and Baseline B (Generative) evaluated under identical workload and protocols." },
    { code: "O3", title: "Controlled Reading-Level Patient Subsystem", desc: "Translates clinical summaries into patient-friendly instructions with target grade-level control (Grade 6.0–8.0) and zero medical advice invention." },
    { code: "O4", title: "Complete Integrated Prototype System", desc: "End-to-end integration spanning data preprocessing, evidence retrieval, verification, 3-state safety gate, and hospital-themed React frontend." },
    { code: "O5", title: "Independent Acceptance & Negative Validation", desc: "Rigorous KPI benchmark evaluation and negative testing against 5 key clinical risk scenarios (NT-1 to NT-5)." },
  ];

  return (
    <div>
      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)' }}>ℹ️ Research Methodology & Capstone Architecture</h2>
        <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
          HLTH-37 — Generating Hospital-Course Summaries and Patient-Facing Discharge Instructions.
        </div>
      </div>

      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <h3 style={{ fontSize: '1rem', color: 'var(--navy)', marginBottom: '1rem' }}>🎯 Core Research Objectives (O1 – O5)</h3>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          {objectives.map((o) => (
            <div key={o.code} style={{ display: 'flex', gap: '1rem', padding: '0.875rem', background: '#f8fafc', borderRadius: '0.5rem', border: '1px solid var(--border-color)' }}>
              <div style={{ background: 'var(--primary)', color: '#ffffff', width: '2.5rem', height: '2.5rem', borderRadius: '0.375rem', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: '800', flexShrink: 0 }}>
                {o.code}
              </div>
              <div>
                <div style={{ fontSize: '0.95rem', fontWeight: 700, color: 'var(--navy)' }}>{o.title}</div>
                <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>{o.desc}</div>
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="clinical-card">
        <h3 style={{ fontSize: '1rem', color: 'var(--navy)', marginBottom: '1rem' }}>📚 Research Reference Repositories & Traceability</h3>
        <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginBottom: '1rem' }}>
          The architecture adapts and synthesizes state-of-the-art methods from five key open-source research repositories:
        </p>

        <table className="clinical-table">
          <thead>
            <tr>
              <th>Repository Name</th>
              <th>Research Reference Link</th>
              <th>Adapted Components & Contribution</th>
              <th>Integration Status</th>
            </tr>
          </thead>
          <tbody>
            {references.map((r, i) => (
              <tr key={i}>
                <td style={{ fontWeight: 600 }}>{r.repo}</td>
                <td><a href={r.url} target="_blank" rel="noreferrer" style={{ color: 'var(--primary)', textDecoration: 'none' }}>{r.url}</a></td>
                <td>{r.contribution}</td>
                <td><span className="badge badge-supported">{r.status}</span></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
