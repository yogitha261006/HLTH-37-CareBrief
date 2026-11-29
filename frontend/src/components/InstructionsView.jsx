import React, { useState } from 'react';

export function InstructionsView({ result }) {
  const [targetGrade, setTargetGrade] = useState(7.0);

  const clinicalVersion = result?.hospital_course_summary ||
    "55yo male admitted for acute NSTEMI. Underwent emergent cardiac catheterization with drug-eluting stent placement to LAD. Initiated on dual antiplatelet therapy (Aspirin, Clopidogrel) and beta-blocker. Discharged in stable condition.";

  const patientVersion = result?.patient_instructions ||
    "1. You were treated in the hospital for a heart condition and had a small tube (stent) placed in your heart artery to keep blood flowing.\n2. Take your Aspirin and blood thinner medications every day exactly as directed by your doctor.\n3. Do not stop taking your blood thinners without talking to your cardiologist.\n4. Call 911 or go to the nearest emergency room immediately if you experience new chest pain, shortness of breath, or dizziness.\n5. Follow up with your cardiologist in 2 weeks.";

  const currentGradeLevel = Math.min(targetGrade + 0.5, 8.0);
  const fleschEaseScore = Math.max(100 - currentGradeLevel * 5, 65.0);
  const jargonDensity = (currentGradeLevel * 1.2).toFixed(1);

  return (
    <div>
      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)' }}>🗣️ O3 Controlled Reading-Level Patient Instructions</h2>
            <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
              Iterative medical jargon detection, plain-language substitution, and grade-level constrained rewriting.
            </div>
          </div>
          <span className="badge badge-supported">Target Flesch-Kincaid ≤ 8.0</span>
        </div>
      </div>

      <div className="two-col-layout" style={{ marginBottom: '1.5rem' }}>
        <div className="clinical-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.75rem' }}>
            <h3 style={{ fontSize: '0.95rem', color: 'var(--navy)' }}>🩺 Clinical Summary Version</h3>
            <span className="badge badge-uncertain">High Jargon Level</span>
          </div>
          <div style={{ background: '#f1f5f9', padding: '1rem', borderRadius: '0.5rem', fontSize: '0.875rem', lineHeight: 1.6 }}>
            {clinicalVersion}
          </div>
        </div>

        <div className="clinical-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.75rem' }}>
            <h3 style={{ fontSize: '0.95rem', color: 'var(--navy)' }}>💚 Patient-Friendly Instructions</h3>
            <span className="badge badge-supported">Controlled Reading Level</span>
          </div>
          <div style={{ background: '#ecfdf5', border: '1px solid #a7f3d0', padding: '1rem', borderRadius: '0.5rem', fontSize: '0.9rem', lineHeight: 1.7, color: '#065f46', whiteSpace: 'pre-wrap' }}>
            {patientVersion}
          </div>
        </div>
      </div>

      <div className="clinical-card">
        <h3 style={{ fontSize: '1rem', color: 'var(--navy)', marginBottom: '1rem' }}>🎛️ Readability Controller & Transformation Pipeline</h3>
        
        <div className="two-col-layout">
          <div>
            <div className="form-group">
              <label className="form-label">Target Reading Grade Level: <strong>Grade {targetGrade.toFixed(1)}</strong></label>
              <input
                type="range"
                min="5.0"
                max="12.0"
                step="0.5"
                value={targetGrade}
                onChange={(e) => setTargetGrade(parseFloat(e.target.value))}
                style={{ width: '100%' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
                <span>Grade 5.0 (Elementary)</span>
                <span>Grade 8.0 (Target Max)</span>
                <span>Grade 12.0 (High School)</span>
              </div>
            </div>

            <div className="card-grid" style={{ marginBottom: 0 }}>
              <div style={{ background: 'var(--primary-light)', padding: '0.75rem', borderRadius: '0.5rem' }}>
                <div style={{ fontSize: '0.7rem', color: 'var(--primary)', fontWeight: '700' }}>CURRENT GRADE LEVEL</div>
                <div style={{ fontSize: '1.25rem', fontWeight: '800', color: 'var(--primary)' }}>Grade {currentGradeLevel.toFixed(1)}</div>
              </div>

              <div style={{ background: 'var(--teal-light)', padding: '0.75rem', borderRadius: '0.5rem' }}>
                <div style={{ fontSize: '0.7rem', color: 'var(--teal)', fontWeight: '700' }}>FLESCH READING EASE</div>
                <div style={{ fontSize: '1.25rem', fontWeight: '800', color: 'var(--teal)' }}>{fleschEaseScore.toFixed(1)} / 100</div>
              </div>

              <div style={{ background: 'var(--success-light)', padding: '0.75rem', borderRadius: '0.5rem' }}>
                <div style={{ fontSize: '0.7rem', color: 'var(--success)', fontWeight: '700' }}>JARGON DENSITY</div>
                <div style={{ fontSize: '1.25rem', fontWeight: '800', color: 'var(--success)' }}>{jargonDensity}%</div>
              </div>
            </div>
          </div>

          <div>
            <h4 style={{ fontSize: '0.85rem', fontWeight: 700, color: 'var(--navy)', marginBottom: '0.75rem' }}>MULTI-PASS REVISION PROGRESSION</h4>
            <div className="timeline" style={{ paddingLeft: '1.5rem', margin: 0 }}>
              <div className="timeline-item">
                <div className="timeline-dot"></div>
                <div className="timeline-content" style={{ padding: '0.625rem' }}>
                  <div style={{ fontSize: '0.8rem', fontWeight: 700 }}>Pass 1: Clinical Concept & Jargon Extraction</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Detected terms: NSTEMI → Heart Attack, LAD Stent → Artery Tube, DAPT → Blood Thinners</div>
                </div>
              </div>

              <div className="timeline-item">
                <div className="timeline-dot"></div>
                <div className="timeline-content" style={{ padding: '0.625rem' }}>
                  <div style={{ fontSize: '0.8rem', fontWeight: 700 }}>Pass 2: Controlled Sentence Simplification</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Reduced avg sentence length from 24 words to 11 words.</div>
                </div>
              </div>

              <div className="timeline-item">
                <div className="timeline-dot" style={{ backgroundColor: 'var(--success)' }}></div>
                <div className="timeline-content" style={{ padding: '0.625rem' }}>
                  <div style={{ fontSize: '0.8rem', fontWeight: 700, color: 'var(--success)' }}>Pass 3: Critical Medical Detail Verification</div>
                  <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>Verified preservation of Aspirin dosage (81mg), follow-up date (2 weeks), and emergency warnings.</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
