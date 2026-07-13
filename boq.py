from structural import estimate_footing


def generate_footing_boq(length, width, depth, grade="M25"):
    """
    Generate a simple BOQ for an RCC footing.
    """

    materials = estimate_footing(length, width, depth, grade)

    volume = materials["Concrete Volume"]

    # Approximate excavation with 0.3 m working space
    excavation = round((length + 0.3) * (width + 0.3) * (depth + 0.1), 2)

    # Approximate PCC layer (100 mm thick)
    pcc = round(length * width * 0.10, 2)

    return {
        "Excavation": excavation,
        "PCC": pcc,
        "RCC": volume,
        "Cement": materials["Cement Bags"],
        "Sand": materials["Sand"],
        "Aggregate": materials["Aggregate"]
    }