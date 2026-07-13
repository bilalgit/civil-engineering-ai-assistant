from structural import estimate_footing
from boq import generate_footing_boq
from cost import estimate_footing_cost
from reports import generate_pdf_report

materials = estimate_footing(3, 2.5, 0.6, "M25")

boq = generate_footing_boq(3, 2.5, 0.6, "M25")

cost = estimate_footing_cost(3, 2.5, 0.6, "M25")

filename = generate_pdf_report(
    structure="Footing",
    grade="M25",
    dimensions={
        "Length": 3,
        "Width": 2.5,
        "Depth": 0.6
    },
    materials=materials,
    boq=boq,
    costs={
        "Cement": cost["Cement"],
        "Sand": cost["Sand"],
        "Aggregate": cost["Aggregate"],
        "Total": cost["Total"]
    }
)

print("PDF generated:", filename)