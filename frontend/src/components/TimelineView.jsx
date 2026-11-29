import React from 'react';

export function TimelineView({ result }) {
  const events = result?.timeline || [
    { stage: "Admission & Assessment", title: "Emergency Presentation", text: "55yo male presenting with severe crushing substernal chest pain radiating to left arm. Troponin T 1.2 ng/mL.", time: "Day 1" },
    { stage: "Investigations", title: "Diagnostic ECG & Cardiac Enzymes", text: "ECG revealed ST-elevation in leads V1-V4. Diagnostic of acute NSTEMI/STEMI.", time: "Day 1" },
    { stage: "Treatment / Procedure", title: "Emergent Cardiac Catheterization", text: "Coronary angiography showed LAD occlusion. Successful drug-eluting stent placement.", time: "Day 2" },
    { stage: "Medication Titration", title: "Dual Antiplatelet Therapy (DAPT)", text: "Started on Aspirin 81mg, Metoprolol 25mg BID, Atorvastatin 80mg daily.", time: "Day 2" },
    { stage: "Clinical Response", title: "Lab Normalization & Stability", text: "Chest pain resolved completely. Troponin T trended down to 0.4.", time: "Day 3" },
    { stage: "Discharge & Follow-up", title: "Discharge Home", text: "Discharged home in stable condition. Scheduled for cardiology follow-up in 2 weeks.", time: "Day 4" }
  ];

  return (
    <div>
      <div className="clinical-card" style={{ marginBottom: '1.5rem' }}>
        <h2 style={{ fontSize: '1.1rem', color: 'var(--navy)' }}>📅 Clinical Event & Course Timeline</h2>
        <div style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
          Temporal extraction and ordering of clinical interventions, investigations, diagnoses, and hospital course milestones.
        </div>
      </div>

      <div className="clinical-card">
        <div className="timeline">
          {events.map((evt, idx) => (
            <div className="timeline-item" key={idx}>
              <div className="timeline-dot"></div>
              <div className="timeline-content">
                <div className="timeline-header">
                  <span style={{ color: 'var(--primary)', fontWeight: 700 }}>{evt.stage}</span>
                  <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{evt.time}</span>
                </div>
                <div style={{ fontSize: '0.95rem', fontWeight: 700, color: 'var(--navy)', margin: '0.25rem 0' }}>
                  {evt.title}
                </div>
                <div style={{ fontSize: '0.85rem', color: 'var(--text-main)', lineHeight: 1.5 }}>
                  {evt.text}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
