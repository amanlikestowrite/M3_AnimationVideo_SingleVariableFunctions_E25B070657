"""
generate_storyboard.py — Generate Storyboard_SingleVariableFunctions.pdf using ReportLab.

Contains the one-sentence learning objective and the 6-row storyboard table
matching the exact 6-scene structure of the animation video.
"""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from config import CONCEPT_TITLE, COURSE_NAME, LEARNING_OBJECTIVE, REPO_DIR, STUDENT_ID, STUDENT_NAME


def main() -> None:
    out_pdf = REPO_DIR / "Storyboard_SingleVariableFunctions.pdf"
    doc = SimpleDocTemplate(
        str(out_pdf),
        pagesize=landscape(A4),
        leftMargin=1.4 * cm,
        rightMargin=1.4 * cm,
        topMargin=1.2 * cm,
        bottomMargin=1.2 * cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom",
        parent=styles["Heading1"],
        fontSize=17,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=4,
    )
    meta_style = ParagraphStyle(
        "MetaCustom",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#334155"),
        spaceAfter=8,
    )
    obj_style = ParagraphStyle(
        "ObjCustom",
        parent=styles["Normal"],
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#0F172A"),
        backColor=colors.HexColor("#EFF6FF"),
        borderColor=colors.HexColor("#3B82F6"),
        borderWidth=1,
        borderPadding=8,
        spaceAfter=12,
    )
    cell_style = ParagraphStyle(
        "CellCustom",
        parent=styles["Normal"],
        fontSize=9.2,
        leading=12.5,
        textColor=colors.HexColor("#0F172A"),
    )
    hdr_style = ParagraphStyle(
        "HdrCustom",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.white,
        fontName="Helvetica-Bold",
    )

    rows_data = [
        (
            "1. Hook / Context\n(+ Opening Frame)",
            "Spark curiosity and motivate why functions and graphs matter.",
            "Opening frame (title, concept, Aman Sharma, URN E52B070657). Pose guiding question. Show a 'function machine' for f(x) = x² − 4x + 3 with x = 3 → 0. Contrast with a circle x² + y² = 9 failing the vertical line test (1 input → 2 outputs).",
            "~35 s",
        ),
        (
            "2. Concept\nIntroduction",
            "Define the concept, key notation, and learning goal.",
            "State formal definition: f assigns each input x in the domain to exactly one output f(x), illustrated with a mapping diagram. Define x, f(x), domain, range, and graph = {(x, f(x))}. Display the learning objective on screen.",
            "~40 s",
        ),
        (
            "3. Visual\nIntuition",
            "Build geometric understanding before algebraic manipulation.",
            "Draw colour-coded axes (x blue, f(x) orange). Populate table x = −1..5 → f(x) = 8, 3, 0, −1, 0, 3, 8 one point at a time. Connect into a smooth yellow parabola with a live ValueTracker readout. Sweep a vertical line to verify 1 intersection everywhere.",
            "~55 s",
        ),
        (
            "4. Worked\nExample",
            "Demonstrate why and how the math works step by step.",
            "On f(x) = x² − 4x + 3: factor to (x − 1)(x − 3) for roots x = 1, 3; evaluate f(0) = 3 for y-intercept; complete the square to (x − 2)² − 1 for vertex (2, −1); verify symmetry f(2 − t) = f(2 + t) with pairs (1, 0)↔(3, 0) and (0, 3)↔(4, 3); state domain (−∞, ∞) and range [−1, ∞).",
            "~75 s",
        ),
        (
            "5. Interpretation",
            "Connect algebra back to geometric meaning.",
            "Shade decreasing (−∞, 2) in pink and increasing (2, ∞) in green; mark global minimum −1 at x = 2 (no maximum). Project domain onto the blue x-axis and range onto the orange y-axis. Answer the Scene 1 guiding question.",
            "~40 s",
        ),
        (
            "6. Summary &\nCredits",
            "Reinforce takeaways and cite sources.",
            "Recap 3 core takeaways on screen. Closing frame: references (Manim Community docs, M3 textbook placeholder), programmatic NumPy ambient music credit (−25 dB), and full AI assistance disclosure.",
            "~30 s",
        ),
    ]

    table_rows = [
        [
            Paragraph("Scene", hdr_style),
            Paragraph("Purpose", hdr_style),
            Paragraph("Visual, Narration & Math Plan", hdr_style),
            Paragraph("Duration", hdr_style),
        ]
    ]
    for s, p, v, d in rows_data:
        table_rows.append(
            [
                Paragraph(s.replace("\n", "<br/>"), cell_style),
                Paragraph(p, cell_style),
                Paragraph(v, cell_style),
                Paragraph(d, cell_style),
            ]
        )

    table = Table(table_rows, colWidths=[3.4 * cm, 4.6 * cm, 16.5 * cm, 2.2 * cm], repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )

    story = [
        Paragraph(f"6-Scene Storyboard: {CONCEPT_TITLE}", title_style),
        Paragraph(f"{COURSE_NAME} • Student: {STUDENT_NAME} (URN: {STUDENT_ID})", meta_style),
        Paragraph(f"<b>Learning Objective:</b> {LEARNING_OBJECTIVE}", obj_style),
        table,
    ]
    doc.build(story)
    print(f"Generated {out_pdf}")


if __name__ == "__main__":
    main()
