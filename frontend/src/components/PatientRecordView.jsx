import React, { useState } from 'react';

export function PatientRecordView({ records, currentPatient, onSelectPatient, onNavigateToGenerate }) {
  const [selectedTab, setSelectedTab] = useState('full-text');

  if (!currentPatient && records.length > 0) {
    currentPatient = records[0];
  }

  const notesText = currentPatient?.discharge_notes || "";

  return (
    <div>
      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <span className="card-title">Select Clinical EHR Fixture Record:</span>
            <select
              className="form-select"
              style={{ width: '320px', marginLeft: '1rem', display: 'inline-block' }}
              value={currentPatient?.hadm_id || ''}
              onChange={(e) => onSelectPatient(Number(e.target.value))}
            >
              {records.map((r) => (
                <option key={r.hadm_id} value={r.hadm_id}>
                  HADM {r.hadm_id} (Subject {r.subject_id}) — {r.chief_complaint}
                </option>
              ))}
            </select>
          </div>

          <button className="btn-primary" onClick={onNavigateToGenerate}>
            ⚡ Send to Summary Generator →
          </button>
        </div>
      </div>

      {currentPatient && (
        <div className="two-col-layout">
          <div className="clinical-card">
            <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)', marginBottom: '1rem' }}>
              👤 Patient & Admission Profile
            </h2>
            <table className="clinical-table">
              <tbody>
                <tr>
                  <td style={{ fontWeight: 600, width: '140px' }}>HADM ID</td>
                  <td>{currentPatient.hadm_id}</td>
                </tr>
                <tr>
                  <td style={{ fontWeight: 600 }}>Subject ID</td>
                  <td>{currentPatient.subject_id}</td>
                </tr>
                <tr>
                  <td style={{ fontWeight: 600 }}>Chief Complaint</td>
                  <td style={{ color: 'var(--primary)', fontWeight: 600 }}>{currentPatient.chief_complaint}</td>
                </tr>
                <tr>
                  <td style={{ fontWeight: 600 }}>Admission Status</td>
                  <td><span className="badge badge-supported">Discharged Home</span></td>
                </tr>
                <tr>
                  <td style={{ fontWeight: 600 }}>Data Provenance</td>
                  <td><span className="badge badge-uncertain">SYNTHETIC / DEMO FIXTURE</span></td>
                </tr>
              </tbody>
            </table>

            <h3 style={{ fontSize: '0.95rem', color: 'var(--navy)', marginTop: '1.5rem', marginBottom: '0.5rem' }}>
              Reference Brief Hospital Course
            </h3>
            <div style={{ padding: '0.875rem', background: '#f1f5f9', borderRadius: '0.5rem', fontSize: '0.875rem' }}>
              {currentPatient.brief_hospital_course || "No brief course recorded."}
            </div>

            <h3 style={{ fontSize: '0.95rem', color: 'var(--navy)', marginTop: '1rem', marginBottom: '0.5rem' }}>
              Reference Discharge Instructions
            </h3>
            <div style={{ padding: '0.875rem', background: '#f1f5f9', borderRadius: '0.5rem', fontSize: '0.875rem' }}>
              {currentPatient.discharge_instructions || "No reference instructions recorded."}
            </div>
          </div>

          <div className="clinical-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
              <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)' }}>📄 Source Clinical Note</h2>
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                <button
                  className={`btn-primary ${selectedTab === 'full-text' ? '' : 'btn-outline'}`}
                  style={{ padding: '0.25rem 0.625rem', fontSize: '0.75rem' }}
                  onClick={() => setSelectedTab('full-text')}
                >
                  Full Note Text
                </button>
              </div>
            </div>

            <div
              style={{
                fontFamily: 'monospace',
                fontSize: '0.825rem',
                backgroundColor: '#0f172a',
                color: '#e2e8f0',
                padding: '1.25rem',
                borderRadius: '0.5rem',
                whiteSpace: 'pre-wrap',
                maxHeight: '480px',
                overflowY: 'auto',
                lineHeight: 1.6,
              }}
            >
              {notesText}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
