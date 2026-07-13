from structural import estimate_footing
from boq import generate_footing_boq
from cost import estimate_footing_cost
from exports import generate_excel_report

structure = "Footing"
grade = "M25"

dimensions = {
    "Length (m)": 3,
    "Width (m)": 2.5,
    "Depth (m)": 0.6
}

materials = estimate_footing(3, 2.5, 0.6, "M25")
boq = generate_footing_boq(3, 2.5, 0.6, "M25")
costs = estimate_footing_cost(3, 2.5, 0.6, "M25")

filename = generate_excel_report(
    structure,
    grade,
    dimensions,
    materials,
    boq,
    costs
)

print("Excel generated successfully!")
print(filename)