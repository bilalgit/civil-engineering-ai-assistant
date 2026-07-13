from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os
from datetime import datetime


def generate_pdf_report(
    structure,
    grade,
    dimensions,
    materials,
    boq,
    costs
):
    """
    Generates a professional PDF report.
    """

    os.makedirs("outputs", exist_ok=True)

    filename = f"outputs/{structure}_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # --------------------------
    # Title
    # --------------------------

    elements.append(
        Paragraph("<b>CIVIL ENGINEERING AI ASSISTANT</b>", styles["Title"])
    )

    elements.append(
        Paragraph("Material Estimation Report", styles["Heading2"])
    )

    elements.append(Spacer(1, 0.25 * inch))

    # --------------------------
    # Project Details
    # --------------------------

    elements.append(
        Paragraph("<b>Project Details</b>", styles["Heading2"])
    )

    project_data = [
        ["Structure", structure],
        ["Concrete Grade", grade],
        ["Length (m)", dimensions["Length"]],
        ["Width (m)", dimensions["Width"]],
        ["Depth (m)", dimensions["Depth"]],
    ]

    table = Table(project_data)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 0.25 * inch))

    # --------------------------
    # Materials
    # --------------------------

    elements.append(
        Paragraph("<b>Material Estimation</b>", styles["Heading2"])
    )

    material_data = [
        ["Material", "Quantity"],
        ["Concrete Volume", f"{materials['Concrete Volume']} m³"],
        ["Cement Bags", materials["Cement Bags"]],
        ["Sand", f"{materials['Sand']} m³"],
        ["Aggregate", f"{materials['Aggregate']} m³"],
    ]

    table = Table(material_data)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 0.25 * inch))

    # --------------------------
    # BOQ
    # --------------------------

    elements.append(
        Paragraph("<b>Bill of Quantities</b>", styles["Heading2"])
    )

    boq_data = [
        ["Item", "Quantity"],
        ["Excavation", f"{boq['Excavation']} m³"],
        ["PCC", f"{boq['PCC']} m³"],
        ["RCC", f"{boq['RCC']} m³"],
    ]

    table = Table(boq_data)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.beige),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 0.25 * inch))

    # --------------------------
    # Cost Summary
    # --------------------------

    elements.append(
        Paragraph("<b>Cost Summary</b>", styles["Heading2"])
    )

    cost_data = [
        ["Material", "Cost"],
        ["Cement", f"₹ {costs['Cement']}"],
        ["Sand", f"₹ {costs['Sand']}"],
        ["Aggregate", f"₹ {costs['Aggregate']}"],
        ["TOTAL", f"₹ {costs['Total']}"],
    ]

    table = Table(cost_data)

    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgreen),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 0.3 * inch))

    # --------------------------
    # Notes
    # --------------------------

    elements.append(
        Paragraph("<b>Notes</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            "• Quantities are approximate.<br/>"
            "• Verify with structural drawings before execution.<br/>"
            "• Material wastage is not included.",
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 0.2 * inch))

    elements.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Italic"]
        )
    )

    doc.build(elements)

    return filename