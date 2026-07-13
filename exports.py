import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font


def generate_excel_report(structure, grade, dimensions, materials, boq, costs):
    # Create output folder
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, "outputs")
    os.makedirs(output_dir, exist_ok=True)

    filename = os.path.join(
        output_dir,
        f"{structure}_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    )

    wb = Workbook()

    # ------------------------
    # Sheet 1 : Materials
    # ------------------------
    ws = wb.active
    ws.title = "Materials"

    ws["A1"] = "Material"
    ws["B1"] = "Quantity"

    ws["A1"].font = Font(bold=True)
    ws["B1"].font = Font(bold=True)

    row = 2
    for key, value in materials.items():
        ws.cell(row=row, column=1).value = key
        ws.cell(row=row, column=2).value = value
        row += 1

    # ------------------------
    # Sheet 2 : BOQ
    # ------------------------
    ws2 = wb.create_sheet("BOQ")

    ws2["A1"] = "Item"
    ws2["B1"] = "Quantity"

    ws2["A1"].font = Font(bold=True)
    ws2["B1"].font = Font(bold=True)

    row = 2
    for key, value in boq.items():
        ws2.cell(row=row, column=1).value = key
        ws2.cell(row=row, column=2).value = value
        row += 1

    # ------------------------
    # Sheet 3 : Cost
    # ------------------------
    ws3 = wb.create_sheet("Cost")

    ws3["A1"] = "Material"
    ws3["B1"] = "Cost (Rs.)"

    ws3["A1"].font = Font(bold=True)
    ws3["B1"].font = Font(bold=True)

    row = 2
    for key, value in costs.items():
        ws3.cell(row=row, column=1).value = key
        ws3.cell(row=row, column=2).value = value
        row += 1

    # ------------------------
    # Sheet 4 : Summary
    # ------------------------
    ws4 = wb.create_sheet("Summary")

    ws4["A1"] = "Civil Engineering AI Assistant"
    ws4["A1"].font = Font(size=16, bold=True)

    ws4["A3"] = "Structure"
    ws4["B3"] = structure

    ws4["A4"] = "Concrete Grade"
    ws4["B4"] = grade

    row = 6

    for key, value in dimensions.items():
        ws4.cell(row=row, column=1).value = key
        ws4.cell(row=row, column=2).value = value
        row += 1

    ws4.cell(row=row + 1, column=1).value = "Generated On"
    ws4.cell(row=row + 1, column=2).value = datetime.now().strftime("%d-%m-%Y %H:%M")

    wb.save(filename)

    return filename