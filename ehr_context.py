def generate_risk_briefing(triage_result, patient_ehr):
    """
    Combines AI findings + patient history
    """

    briefing = f"""
Patient Summary:
- Age: {patient_ehr['age']}
- Gender: {patient_ehr['gender']}
- History: {', '.join(patient_ehr['history'])}

AI Findings:
- Condition: {triage_result['Detected Condition']}
- Risk Score: {triage_result['Risk Score']}%

Clinical Risk Briefing:
Based on imaging analysis and patient history,
this case is categorized as {triage_result['Priority Level']} priority.
Immediate medical attention is recommended.
"""

    return briefing.strip()
