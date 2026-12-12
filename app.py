import os
import re
from html import escape
from io import BytesIO

from flask import Flask, render_template, request, flash, send_file
from dotenv import load_dotenv
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable

from services.ai_service import generate_roadmap, AIServiceError

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "dev-only-change-me")


def markdown_to_pdf_story(text):
    """Convert the roadmap's common Markdown elements into ReportLab flowables."""
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="RoadmapTitle", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=19, leading=24, textColor=colors.HexColor("#082B60"),
        alignment=TA_CENTER, spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="RoadmapH1", parent=styles["Heading1"], fontSize=16, leading=20,
        textColor=colors.HexColor("#082B60"), spaceBefore=12, spaceAfter=7,
    ))
    styles.add(ParagraphStyle(
        name="RoadmapH2", parent=styles["Heading2"], fontSize=13, leading=17,
        textColor=colors.HexColor("#2563EB"), spaceBefore=10, spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="RoadmapH3", parent=styles["Heading3"], fontSize=11, leading=15,
        textColor=colors.HexColor("#334155"), spaceBefore=8, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="RoadmapBody", parent=styles["BodyText"], fontSize=9.5,
        leading=14, spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="RoadmapBullet", parent=styles["BodyText"], fontSize=9.5,
        leading=13, leftIndent=14, firstLineIndent=-8, spaceAfter=3,
    ))

    def inline_markup(value):
        value = escape(value, quote=False)
        value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
        value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", value)
        value = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", value)
        return value

    story = []
    paragraph_lines = []

    def flush_paragraph():
        if paragraph_lines:
            story.append(Paragraph(inline_markup(" ".join(paragraph_lines)), styles["RoadmapBody"]))
            paragraph_lines.clear()

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            flush_paragraph()
            continue

        heading = re.match(r"^(#{1,3})\s+(.*)$", line)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            style = {1: styles["RoadmapH1"], 2: styles["RoadmapH2"], 3: styles["RoadmapH3"]}[level]
            story.append(Paragraph(inline_markup(heading.group(2)), style))
            continue

        if re.match(r"^[-*_]{3,}$", line):
            flush_paragraph()
            story.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#CBD5E1"), spaceBefore=4, spaceAfter=8))
            continue

        bullet = re.match(r"^(?:[-*+]\s+|\d+[.)]\s+)(.*)$", line)
        if bullet:
            flush_paragraph()
            story.append(Paragraph("&#8226; " + inline_markup(bullet.group(1)), styles["RoadmapBullet"]))
            continue

        paragraph_lines.append(line)

    flush_paragraph()
    return story


@app.route("/", methods=["GET", "POST"])
def home():
    roadmap = None
    topic = ""
    level = "Beginner"

    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        level = request.form.get("level", "Beginner")

        if not topic:
            flash("Please enter a topic first.", "error")
        elif len(topic) > 120:
            flash("Please keep the topic under 120 characters.", "error")
        else:
            try:
                roadmap = generate_roadmap(topic, level)
            except AIServiceError as exc:
                flash(str(exc), "error")

    return render_template("index.html", roadmap=roadmap, topic=topic, level=level)


@app.route("/download-pdf", methods=["POST"])
def download_pdf():
    topic = request.form.get("topic", "Learning Roadmap").strip()[:120]
    roadmap = request.form.get("roadmap", "").strip()

    if not roadmap:
        flash("There is no response available to download.", "error")
        return render_template("index.html", roadmap=None, topic=topic, level="Beginner")

    pdf_buffer = BytesIO()
    document = SimpleDocTemplate(
        pdf_buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=f"{topic} - Learning",
        author="Learning Generator",
    )

    story = [
        Paragraph("Learning Roadmap", getSampleStyleSheet()["Title"]),
        Paragraph(f"Topic: {escape(topic)}", getSampleStyleSheet()["Heading2"]),
        Spacer(1, 8),
    ]
    story.extend(markdown_to_pdf_story(roadmap))
    document.build(story)
    pdf_buffer.seek(0)

    safe_topic = re.sub(r"[^A-Za-z0-9_-]+", "_", topic).strip("_") or "roadmap"
    return send_file(
        pdf_buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"{safe_topic}_roadmap.pdf",
    )


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "true").lower() == "true")
