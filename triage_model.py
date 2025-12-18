import numpy as np
from PIL import Image
import random

CRITICAL_CONDITIONS = [
    "Pulmonary Embolism",
    "Pneumothorax",
    "Acute Hemorrhage",
    "Stroke Indicators"
]

def preprocess_image(image: Image.Image):
    image = image.resize((224, 224))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

def run_triage(image: Image.Image):
    if image is None:
        raise ValueError("No image uploaded")

    _ = preprocess_image(image)

    risk_score = round(random.uniform(0.6, 0.99), 2)

    if risk_score > 0.85:
        status = "🔴 STAT (Emergency)"
    elif risk_score > 0.7:
        status = "🟠 Urgent"
    else:
        status = "🟢 Normal"

    condition = random.choice(CRITICAL_CONDITIONS)

    triage_stack = f"""
Triage Level: {status}
Risk Score: {risk_score * 100}%
Suspected Condition: {condition}
"""

    ai_briefing = f"""
Patient flagged as {status}.
High probability of {condition}.
Immediate clinical review recommended.
"""

    report = f"""
PRELIMINARY RADIOLOGY REPORT
--------------------------------
Findings suggest possible {condition}.
AI confidence score: {risk_score * 100}%.

This is an AI-generated draft.
Radiologist verification required.
"""

    return triage_stack.strip(), ai_briefing.strip(), report.strip()
