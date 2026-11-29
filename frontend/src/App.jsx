import React, { useState, useEffect } from 'react';

import { Navbar } from './components/Navbar';
import { DashboardView } from './components/DashboardView';
import { PatientRecordView } from './components/PatientRecordView';
import { GenerateView } from './components/GenerateView';
import { EvidenceView } from './components/EvidenceView';
import { InstructionsView } from './components/InstructionsView';
import { VerificationView } from './components/VerificationView';
import { SafetyGateView } from './components/SafetyGateView';
import { TimelineView } from './components/TimelineView';
import { EvaluationView } from './components/EvaluationView';
import { SystemStatusView } from './components/SystemStatusView';
import { AboutView } from './components/AboutView';

import { buildPatientAnalysis } from './utils/patientAnalysis';

const SAMPLE_FALLBACK_RECORDS = [
  {
    hadm_id: 100001,
    subject_id: 101,
    chief_complaint: "Chest pain",
    brief_hospital_course: "55yo male admitted for NSTEMI, underwent LAD stenting on hospital day 2.",
    discharge_instructions: "Take aspirin daily and avoid heavy lifting. Follow up with cardiology in 2 weeks.",
    discharge_notes: "CHIEF COMPLAINT: Chest pain.\nHISTORY OF PRESENT ILLNESS: 55yo male presents with severe crushing chest pain radiating to left arm. Started 2 hours prior to admission.\nHOSPITAL COURSE: Patient admitted for NSTEMI. Underwent cardiac catheterization on day 2. Stent placed in LAD.\nMEDICATIONS: Aspirin 81mg, Metoprolol 25mg, Atorvastatin 80mg.\nLABS: Troponin T 1.2 on admission, decreased to 0.4.\nIMAGING: Chest X-ray clear. Echocardiogram showed EF 45%.\nDISCHARGE CONDITION: Stable.\nFOLLOW-UP: Cardiology clinic in 2 weeks.\nDISCHARGE INSTRUCTIONS: Take aspirin daily. Do not lift heavy objects."
  },
  {
    hadm_id: 100002,
    subject_id: 102,
    chief_complaint: "Shortness of breath",
    brief_hospital_course: "65yo female admitted for COPD exacerbation, treated with steroids and bronchodilators.",
    discharge_instructions: "Continue your prednisone taper and use your albuterol inhaler as prescribed.",
    discharge_notes: "CHIEF COMPLAINT: Shortness of breath.\nHISTORY OF PRESENT ILLNESS: 65yo female with COPD presents with worsening dyspnea and productive cough for 3 days.\nHOSPITAL COURSE: Admitted for COPD exacerbation. Treated with IV steroids and nebulizers. Transitioned to PO prednisone on day 4.\nMEDICATIONS: Albuterol inhaler, Prednisone 40mg.\nLABS: WBC 12.5, normal electrolytes.\nIMAGING: Chest X-ray showed hyperinflation but no focal consolidation.\nDISCHARGE CONDITION: Improved, breathing comfortably on room air.\nFOLLOW-UP: PCP in 1 week.\nDISCHARGE INSTRUCTIONS: Continue prednisone taper. Use inhaler as needed."
  },
  {
    hadm_id: 100003,
    subject_id: 101,
    chief_complaint: "Abdominal pain",
    brief_hospital_course: "55yo male admitted for acute appendicitis, underwent uncomplicated laparoscopic appendectomy.",
    discharge_instructions: "Keep your surgical incisions clean. Take Tylenol or Advil for pain.",
    discharge_notes: "CHIEF COMPLAINT: Abdominal pain.\nHISTORY OF PRESENT ILLNESS: 55yo male returns with right lower quadrant abdominal pain and fever.\nHOSPITAL COURSE: Diagnosed with acute appendicitis. Underwent laparoscopic appendectomy on day 1. Recovered well.\nMEDICATIONS: Acetaminophen 500mg, Ibuprofen 400mg.\nLABS: WBC 15.0 on admission, down to 8.5 at discharge.\nIMAGING: CT Abdomen showed inflamed appendix.\nDISCHARGE CONDITION: Stable, tolerating regular diet.\nFOLLOW-UP: General Surgery clinic in 2 weeks.\nDISCHARGE INSTRUCTIONS: Keep incisions clean and dry. Avoid strenuous activity."
  },
  {
    hadm_id: 100004,
    subject_id: 103,
    chief_complaint: "Left leg swelling",
    brief_hospital_course: "70yo male admitted with left leg DVT, started on anticoagulation with Apixaban.",
    discharge_instructions: "Take your blood thinner (Eliquis) twice daily. Elevate your left leg.",
    discharge_notes: "CHIEF COMPLAINT: Left leg swelling.\nHISTORY OF PRESENT ILLNESS: 70yo male with recent knee surgery presents with left calf swelling and pain.\nHOSPITAL COURSE: Ultrasound confirmed DVT. Started on Heparin drip, transitioned to Eliquis.\nMEDICATIONS: Apixaban 5mg BID.\nLABS: Creatinine 1.1, Hgb 13.5.\nIMAGING: Left lower extremity ultrasound positive for DVT in popliteal vein.\nDISCHARGE CONDITION: Stable, pain controlled.\nFOLLOW-UP: PCP in 2 weeks.\nDISCHARGE INSTRUCTIONS: Take Eliquis exactly as prescribed. Elevate leg when sitting."
  },
  {
    hadm_id: 100005,
    subject_id: 104,
    chief_complaint: "Confusion and fever",
    brief_hospital_course: "80yo female admitted for E. coli urosepsis, treated with IV Ceftriaxone with good response.",
    discharge_instructions: "Please ensure you finish all of your oral antibiotics as prescribed.",
    discharge_notes: "CHIEF COMPLAINT: Confusion and fever.\nHISTORY OF PRESENT ILLNESS: 80yo female brought in from nursing home with altered mental status and fever of 101.5F.\nHOSPITAL COURSE: Diagnosed with urosepsis. Treated with IV Ceftriaxone for 5 days. Mental status returned to baseline.\nMEDICATIONS: Cephalexin 500mg PO QID for 7 more days.\nLABS: Urinalysis positive for LE and Nitrites. Blood cultures grew E. coli.\nIMAGING: CT Head negative for acute pathology.\nDISCHARGE CONDITION: Returned to baseline mental status.\nFOLLOW-UP: Return to SNF.\nDISCHARGE INSTRUCTIONS: Finish the entire course of antibiotics."
  },
  {
    hadm_id: 100006,
    subject_id: 105,
    chief_complaint: "Palpitations",
    brief_hospital_course: "45yo female admitted for new onset atrial fibrillation, rate controlled and spontaneously converted to NSR.",
    discharge_instructions: "Take your medications. Return to the emergency room if you feel your heart racing again.",
    discharge_notes: "CHIEF COMPLAINT: Palpitations.\nHISTORY OF PRESENT ILLNESS: 45yo female presents with rapid heart rate and lightheadedness.\nHOSPITAL COURSE: EKG showed Atrial Fibrillation with RVR. Rate controlled with IV Diltiazem. Converted to normal sinus rhythm spontaneously on day 2.\nMEDICATIONS: Metoprolol 25mg BID, Eliquis 5mg BID.\nLABS: Thyroid panel normal. Trop negative.\nIMAGING: Echocardiogram normal structurally.\nDISCHARGE CONDITION: Normal sinus rhythm, asymptomatic.\nFOLLOW-UP: Cardiology in 1 month.\nDISCHARGE INSTRUCTIONS: Take metoprolol for heart rate control. Go to ER if palpitations return."
  },
  {
    hadm_id: 100007,
    subject_id: 106,
    chief_complaint: "Weakness on right side",
    brief_hospital_course: "60yo male admitted for acute left MCA ischemic stroke, treated with tPA with good recovery.",
    discharge_instructions: "Take your stroke prevention medications daily. Follow up with neurology and physical therapy.",
    discharge_notes: "CHIEF COMPLAINT: Weakness on right side.\nHISTORY OF PRESENT ILLNESS: 60yo male developed sudden onset right-sided weakness and aphasia 1 hour prior to arrival.\nHOSPITAL COURSE: Code stroke called. CT head negative for bleed. Received tPA. Symptoms significantly improved by day 3.\nMEDICATIONS: Aspirin 81mg, Atorvastatin 40mg.\nLABS: Lipid panel: LDL 130.\nIMAGING: MRI Brain showed small acute ischemic infarct in left MCA territory.\nDISCHARGE CONDITION: Mild residual right arm weakness.\nFOLLOW-UP: Neurology in 1 month, start physical therapy.\nDISCHARGE INSTRUCTIONS: Take aspirin and statin daily. Attend physical therapy sessions."
  },
  {
    hadm_id: 100008,
    subject_id: 107,
    chief_complaint: "Worsening cough and fever",
    brief_hospital_course: "30yo female admitted for community acquired pneumonia, responded well to IV antibiotics.",
    discharge_instructions: "Finish your antibiotics. Drink plenty of fluids and rest.",
    discharge_notes: "CHIEF COMPLAINT: Worsening cough and fever.\nHISTORY OF PRESENT ILLNESS: 30yo female with no past medical history presents with 5 days of high fever, productive cough, and pleuritic chest pain.\nHOSPITAL COURSE: Diagnosed with right lower lobe pneumonia. Required 2L oxygen initially. Treated with IV Rocephin and Azithromycin. Weaned off oxygen on day 3.\nMEDICATIONS: Azithromycin 250mg PO.\nLABS: WBC 14.2 on admission.\nIMAGING: Chest X-ray showed right lower lobe consolidation.\nDISCHARGE CONDITION: Stable, breathing easily on room air.\nFOLLOW-UP: PCP in 1-2 weeks.\nDISCHARGE INSTRUCTIONS: Complete antibiotic course. Rest and stay hydrated."
  },
  {
    hadm_id: 100009,
    subject_id: 108,
    chief_complaint: "Bloody stools",
    brief_hospital_course: "50yo male admitted for lower GI bleed secondary to diverticulosis, successfully treated with colonoscopic clipping.",
    discharge_instructions: "Eat a high fiber diet. Return immediately to the emergency room if you have more bloody stools.",
    discharge_notes: "CHIEF COMPLAINT: Bloody stools.\nHISTORY OF PRESENT ILLNESS: 50yo male presents with 2 episodes of large volume bright red blood per rectum.\nHOSPITAL COURSE: Admitted to ICU for GI bleed. Underwent colonoscopy which showed actively bleeding diverticulum. Clipped successfully. Monitored for 48 hours with no further bleeding.\nMEDICATIONS: Pantoprazole 40mg daily.\nLABS: Hgb dropped from 12 to 8, received 2 units pRBCs.\nIMAGING: CT abdomen/pelvis showed diverticulosis.\nDISCHARGE CONDITION: Hemodynamically stable, no further bleeding.\nFOLLOW-UP: GI clinic in 4 weeks.\nDISCHARGE INSTRUCTIONS: High fiber diet. Return to ER for any further bleeding or dizziness."
  },
  {
    hadm_id: 100010,
    subject_id: 102,
    chief_complaint: "Fall and hip pain",
    brief_hospital_course: "65yo female admitted for left hip fracture after mechanical fall, underwent left hemiarthroplasty.",
    discharge_instructions: "Follow your hip precautions. Take pain medication as needed and your blood thinner daily.",
    discharge_notes: "CHIEF COMPLAINT: Fall and hip pain.\nHISTORY OF PRESENT ILLNESS: 65yo female (same subject as 102) tripped on a rug at home, fell onto left hip, unable to bear weight.\nHOSPITAL COURSE: X-ray confirmed left femoral neck fracture. Underwent left hemiarthroplasty on hospital day 1. Cleared by physical therapy for discharge to rehab.\nMEDICATIONS: Oxycodone 5mg PRN pain, Lovenox 40mg daily.\nLABS: Hgb 10.5 post-op.\nIMAGING: Left hip X-ray showed femoral neck fracture. Post-op films show good hardware placement.\nDISCHARGE CONDITION: Stable, discharging to subacute rehab.\nFOLLOW-UP: Orthopedics in 2 weeks.\nDISCHARGE INSTRUCTIONS: Adhere to hip precautions as taught by PT. Continue blood thinner for DVT prophylaxis."
  }
];

export default function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [records, setRecords] = useState(SAMPLE_FALLBACK_RECORDS);
  const [currentPatient, setCurrentPatient] = useState(SAMPLE_FALLBACK_RECORDS[0]);
  const [inputText, setInputText] = useState(SAMPLE_FALLBACK_RECORDS[0].discharge_notes);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(() => buildPatientAnalysis(SAMPLE_FALLBACK_RECORDS[0]));
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch('/api/v1/patients')
      .then(res => res.json())
      .then(data => {
        if (Array.isArray(data) && data.length > 0) {
          fetch(`/api/v1/patients/${data[0].hadm_id}`)
            .then(r => r.json())
            .then(fullData => {
              setRecords(data);
              setCurrentPatient(fullData);
              setInputText(fullData.discharge_notes);
              setResult(buildPatientAnalysis(fullData));
            })
            .catch(() => {});
        }
      })
      .catch(() => {});
  }, []);

  const handleSelectPatient = (hadmId) => {
    const fallback = records.find(r => r.hadm_id === hadmId) || SAMPLE_FALLBACK_RECORDS.find(r => r.hadm_id === hadmId);
    if (fallback && fallback.discharge_notes) {
      setCurrentPatient(fallback);
      setInputText(fallback.discharge_notes);
      setResult(buildPatientAnalysis(fallback));
    }
    fetch(`/api/v1/patients/${hadmId}`)
      .then(res => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then(fullData => {
        if (fullData && fullData.discharge_notes) {
          setCurrentPatient(fullData);
          setInputText(fullData.discharge_notes);
          setResult(buildPatientAnalysis(fullData));
        }
      })
      .catch(() => {});
  };

  const handleAnalyze = async (baselineMode = 'b') => {
    if (!inputText.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await fetch('/api/v1/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          discharge_notes: inputText,
          hadm_id: String(currentPatient?.hadm_id || "demo-100001"),
          config_overrides: { baseline: baselineMode }
        })
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status} ${response.statusText}`);
      }

      const data = await response.json();
      setResult(buildPatientAnalysis(currentPatient, data, baselineMode));
    } catch (err) {
      console.warn("Using patient-specific analysis fixture due to backend state:", err);
      const effectivePatient = currentPatient
        ? { ...currentPatient, discharge_notes: inputText }
        : { hadm_id: 999999, discharge_notes: inputText };
      setResult(buildPatientAnalysis(effectivePatient, null, baselineMode));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-shell">
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} />

      <div className="main-wrapper">
        <header className="top-bar">
          <div className="page-title">
            {activeTab === 'dashboard' && '🏥 Command-Center Dashboard'}
            {activeTab === 'patient-record' && '📋 Patient EHR Record View'}
            {activeTab === 'generate' && '⚡ Hospital Course Generator'}
            {activeTab === 'evidence' && '🔍 Factual Evidence & Source Map'}
            {activeTab === 'instructions' && '🗣️ O3 Controlled Patient Translation'}
            {activeTab === 'verification' && '✓ Verification & Quality Control'}
            {activeTab === 'safety-gate' && '🛡️ 3-State Safety Gate'}
            {activeTab === 'timeline' && '📅 Clinical Course Event Timeline'}
            {activeTab === 'evaluation' && '📊 Research Evaluation & KPIs'}
            {activeTab === 'system-status' && '⚙️ System Status & Reproducibility'}
            {activeTab === 'about' && 'ℹ️ Research Methodology & Repositories'}
          </div>

          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <span className="demo-badge-top">DEVELOPMENT / DEMO DATA</span>
            <div className="clinical-disclaimer">
              <span>⚠️</span> Research Prototype — Not for Clinical Decision-Making
            </div>
          </div>
        </header>

        <main className="content-body">
          {activeTab === 'dashboard' && (
            <DashboardView
              records={records}
              onSelectPatient={(id) => { handleSelectPatient(id); setActiveTab('patient-record'); }}
              result={result}
            />
          )}

          {activeTab === 'patient-record' && (
            <PatientRecordView
              records={records}
              currentPatient={currentPatient}
              onSelectPatient={handleSelectPatient}
              onNavigateToGenerate={() => setActiveTab('generate')}
            />
          )}

          {activeTab === 'generate' && (
            <GenerateView
              inputText={inputText}
              setInputText={setInputText}
              onAnalyze={handleAnalyze}
              loading={loading}
              result={result}
              error={error}
            />
          )}

          {activeTab === 'evidence' && (
            <EvidenceView result={result} />
          )}

          {activeTab === 'instructions' && (
            <InstructionsView result={result} />
          )}

          {activeTab === 'verification' && (
            <VerificationView result={result} />
          )}

          {activeTab === 'safety-gate' && (
            <SafetyGateView result={result} />
          )}

          {activeTab === 'timeline' && (
            <TimelineView result={result} />
          )}

          {activeTab === 'evaluation' && (
            <EvaluationView />
          )}

          {activeTab === 'system-status' && (
            <SystemStatusView />
          )}

          {activeTab === 'about' && (
            <AboutView />
          )}
        </main>
      </div>
    </div>
  );
}
