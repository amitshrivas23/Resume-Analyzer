from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm


def generate_pdf_report(
    output_path,
    filename,
    score,
    ats_score,
    skills,
    matched_skills,
    missing_skills,
    suggestions
):

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm
    )


    styles = getSampleStyleSheet()

    story = []


    # -----------------------------------------------------
    # TITLE
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "Resume Analyzer Report",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 15))


    story.append(
        Paragraph(
            f"<b>Resume:</b> {filename}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))


    # -----------------------------------------------------
    # SCORES
    # -----------------------------------------------------

    score_table = Table(
        [
            ["Resume Score", f"{score}/100"],
            ["ATS Score", f"{ats_score}/100"]
        ],
        colWidths=[
            80 * mm,
            50 * mm
        ]
    )


    score_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, -1),
                colors.lightgrey
            ),

            (
                "GRID",
                (0, 0),
                (-1, -1),
                1,
                colors.black
            ),

            (
                "FONTNAME",
                (0, 0),
                (-1, -1),
                "Helvetica-Bold"
            ),

            (
                "ALIGN",
                (0, 0),
                (-1, -1),
                "CENTER"
            ),

            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                12
            ),

            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                10
            ),

            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                10
            )
        ])
    )


    story.append(score_table)

    story.append(Spacer(1, 20))


    # -----------------------------------------------------
    # SKILLS
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "<b>Detected Skills</b>",
            styles["Heading2"]
        )
    )


    if skills:

        story.append(
            Paragraph(
                ", ".join(skills),
                styles["Normal"]
            )
        )

    else:

        story.append(
            Paragraph(
                "No skills detected.",
                styles["Normal"]
            )
        )


    story.append(Spacer(1, 15))


    # -----------------------------------------------------
    # MATCHED SKILLS
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "<b>Matched Skills</b>",
            styles["Heading2"]
        )
    )


    if matched_skills:

        story.append(
            Paragraph(
                ", ".join(matched_skills),
                styles["Normal"]
            )
        )

    else:

        story.append(
            Paragraph(
                "No matched skills found.",
                styles["Normal"]
            )
        )


    story.append(Spacer(1, 15))


    # -----------------------------------------------------
    # MISSING SKILLS
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "<b>Missing Skills</b>",
            styles["Heading2"]
        )
    )


    if missing_skills:

        story.append(
            Paragraph(
                ", ".join(missing_skills),
                styles["Normal"]
            )
        )

    else:

        story.append(
            Paragraph(
                "No missing skills found.",
                styles["Normal"]
            )
        )


    story.append(Spacer(1, 15))


    # -----------------------------------------------------
    # SUGGESTIONS
    # -----------------------------------------------------

    story.append(
        Paragraph(
            "<b>Suggestions</b>",
            styles["Heading2"]
        )
    )


    if suggestions:

        for suggestion in suggestions:

            story.append(
                Paragraph(
                    "• " + suggestion,
                    styles["Normal"]
                )
            )

            story.append(
                Spacer(1, 5)
            )

    else:

        story.append(
            Paragraph(
                "No suggestions.",
                styles["Normal"]
            )
        )


    document.build(story)