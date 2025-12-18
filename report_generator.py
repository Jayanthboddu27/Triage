def generate_radiology_report(triage_result, patient_ehr):
    report = f"""
RADIOLOGY REPORT (AI DRAFT)

Patient Age: {patient_ehr['age']}
Clinical History: {', '.join(patient_ehr['history'])}

Findings:
Imaging indicates {triage_result['Detected Condition']}.

Impression:
Risk score suggests {triage_result['Priority Level']} priority.
Immediate clinical correlation is advised.

Note:
This is an AI-generated preliminary report.
Final validation required by radiologist.
"""

    return report.strip()
