from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def write_pdf(report: dict, path: str):
    pdf = canvas.Canvas(path, pagesize=letter)
    width, height = letter
    y = height - 50
    pdf.setTitle("AI Interviewer Report")
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "AI Interviewer Report")
    y -= 35
    pdf.setFont("Helvetica", 11)
    lines = [
        f"Candidate: {report['candidate_name']}",
        f"Target role: {report['target_role']}",
        f"Overall score: {report['overall_score']} / 100",
        f"Status: {report['completion_status']}",
        "",
        "Overall assessment:",
        report.get("overall_assessment", ""),
    ]
    for line in lines:
        for chunk in [line[i:i + 95] for i in range(0, len(line), 95)] or [""]:
            pdf.drawString(50, y, chunk)
            y -= 16
            if y < 50:
                pdf.showPage()
                y = height - 50
    pdf.drawString(50, y, "AI feedback is practice guidance, not a validated hiring assessment.")
    pdf.save()
