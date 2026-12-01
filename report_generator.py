
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(skills, recommendations):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.darkblue,
        fontSize=20,
        spaceAfter=20
    )

    story = []

    # Report title
    story.append(
        Paragraph("AI Resume Analysis Report", title_style)
    )

    story.append(Spacer(1, 15))

    # Technical skills
    story.append(
        Paragraph("Technical Skills Identified", styles["Heading2"])
    )

    if skills:
        skill_text = ", ".join(escape(str(s)) for s in skills)
    else:
        skill_text = "No technical skills identified."

    story.append(Paragraph(skill_text, styles["BodyText"]))

    story.append(Spacer(1, 20))

    # Job recommendations
    story.append(
        Paragraph("Top Job Recommendations", styles["Heading2"])
    )

    table_data = [
        ["Job Role", "Match Score"]
    ]

    for job in recommendations:
        table_data.append([
            Paragraph(escape(str(job["Job Role"])), styles["BodyText"]),
            f'{job["Match Score"]}%'
        ])

    table = Table(
        table_data,
        colWidths=[4 * inch, 1.5 * inch]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    story.append(table)
    story.append(Spacer(1, 20))

    # Matched and missing skills
    story.append(
        Paragraph("Skill Analysis and Learning Roadmap", styles["Heading2"])
    )

    for job in recommendations:

        story.append(
            Paragraph(
                escape(str(job["Job Role"])),
                styles["Heading3"]
            )
        )

        matched = ", ".join(
            escape(str(s)) for s in job["Matched Skills"]
        ) or "None"

        missing = job["Missing Skills"]

        story.append(
            Paragraph(f"<b>Matched Skills:</b> {matched}", styles["BodyText"])
        )

        story.append(Spacer(1, 5))

        story.append(
            Paragraph(
                f"<b>Missing Skills:</b> "
                f"{', '.join(escape(str(s)) for s in missing) or 'None'}",
                styles["BodyText"]
            )
        )

        story.append(Spacer(1, 8))

        if missing:
            story.append(
                Paragraph("<b>Learning Roadmap:</b>", styles["BodyText"])
            )

            for index, skill in enumerate(missing, start=1):
                story.append(
                    Paragraph(
                        f"{index}. Learn {escape(str(skill))} "
                        "and practise it with a small project.",
                        styles["BodyText"]
                    )
                )
        else:
            story.append(
                Paragraph(
                    "All required skills were matched.",
                    styles["BodyText"]
                )
            )

        story.append(Spacer(1, 15))

    # Build PDF
    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
