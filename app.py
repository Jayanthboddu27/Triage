import gradio as gr

# -----------------------------
# Mock backend functions (replace later)
# -----------------------------
def run_ai_triage(image, view_type):
    if image is None:
        return "❌ No image uploaded", "—", "—"

    triage = "🔴 STAT – High Risk (92%)"
    briefing = (
        "45-year-old male.\n"
        "History of smoking.\n"
        "Chest X-ray suggests possible pneumothorax.\n"
        "Immediate radiologist review recommended."
    )
    report = (
        "Findings:\n"
        "- Reduced lung markings on right side\n"
        "- Suspicious pleural line\n\n"
        "Impression:\n"
        "Features suggestive of pneumothorax.\n"
        "Clinical correlation advised."
    )

    if view_type == "Patient View":
        return (
            "⚠️ Urgent Attention Needed",
            "Your scan shows signs that need immediate doctor review.",
            "A medical professional will guide you shortly."
        )

    return triage, briefing, report


# -----------------------------
# UI Layout
# -----------------------------
with gr.Blocks(theme=gr.themes.Soft(), title="AI Medical Triage System") as demo:

    gr.Markdown(
        """
        # 🏥 AI-Powered Medical Triage & Radiology Assistant  
        **Instant Critical Detection • Smart Risk Briefing • Automated Reporting**
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 📤 Upload Medical Image")
            image_input = gr.Image(
                type="pil",
                label="Upload CT / X-ray / MRI (PNG / JPG)",
                height=320
            )

            view_selector = gr.Radio(
                ["Doctor View", "Patient View"],
                label="👤 Select View",
                value="Doctor View"
            )

            run_btn = gr.Button(
                "🚨 Run AI Triage",
                variant="primary"
            )

        with gr.Column(scale=2):
            with gr.Tabs():

                # ---------------- Doctor View ----------------
                with gr.Tab("🧑‍⚕️ Doctor Dashboard"):
                    with gr.Row():
                        with gr.Column():
                            gr.Markdown("### 🚦 Triage Status")
                            triage_output = gr.Markdown(
                                value="—",
                                elem_classes="card"
                            )

                        with gr.Column():
                            gr.Markdown("### 🧠 AI Risk Briefing")
                            briefing_output = gr.Textbox(
                                lines=6,
                                interactive=False,
                                placeholder="AI-generated clinical context will appear here"
                            )

                    gr.Markdown("### 📝 Draft Radiology Report")
                    report_output = gr.Textbox(
                        lines=10,
                        interactive=False,
                        placeholder="Auto-generated report draft"
                    )

                # ---------------- Patient View ----------------
                with gr.Tab("🧑‍🤝‍🧑 Patient View"):
                    gr.Markdown("### 🩺 Scan Result Summary")
                    patient_triage = gr.Markdown("—")

                    gr.Markdown("### 📌 What This Means")
                    patient_briefing = gr.Textbox(
                        lines=4,
                        interactive=False
                    )

                    gr.Markdown("### 📞 Next Steps")
                    patient_next = gr.Textbox(
                        lines=3,
                        interactive=False
                    )

    # ---------------- Actions ----------------
    run_btn.click(
        fn=run_ai_triage,
        inputs=[image_input, view_selector],
        outputs=[
            triage_output,
            briefing_output,
            report_output
        ]
    )

    run_btn.click(
        fn=run_ai_triage,
        inputs=[image_input, view_selector],
        outputs=[
            patient_triage,
            patient_briefing,
            patient_next
        ]
    )

    gr.Markdown(
        """
        ---
        ⚠️ **Disclaimer:**  
        This system assists medical professionals.  
        Final diagnosis must be made by a certified clinician.
        """
    )

demo.launch()
