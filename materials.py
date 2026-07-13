"""
materials.py

Material estimation functions for Civil Engineering AI Assistant.
"""

def calculate_bricks(length, height):
    """
    Estimate the number of bricks required for a wall.

    Assumption:
    50 bricks per square metre.
    """

    wall_area = length * height
    bricks = wall_area * 50

    return int(round(bricks))


def calculate_cement_bags(volume, grade="M20"):
    """
    Estimate cement bags required.

    Assumptions:
    M20 = 8 bags/m³
    M25 = 9 bags/m³
    M30 = 10 bags/m³
    """

    grade = grade.upper()

    if grade == "M20":
        bags_per_m3 = 8
    elif grade == "M25":
        bags_per_m3 = 9
    elif grade == "M30":
        bags_per_m3 = 10
    else:
        raise ValueError("Supported grades: M20, M25, M30")

    return round(volume * bags_per_m3, 2)


def calculate_sand(volume):
    """
    Estimate sand quantity.

    Approximation:
    0.42 m³ sand per 1 m³ concrete.
    """

    sand = volume * 0.42

    return round(sand, 2)


def calculate_aggregate(volume):
    """
    Estimate aggregate quantity.

    Approximation:
    0.84 m³ aggregate per 1 m³ concrete.
    """

    aggregate = volume * 0.84

    return round(aggregate, 2)


def calculate_steel_weight(length, diameter):
    """
    Calculate reinforcement steel weight.

    Formula:
    Weight (kg) = (D² / 162) × Length

    D = Diameter in mm
    Length = metres
    """

    weight = (diameter ** 2 / 162) * length

    return round(weight, 2)


def estimate_materials(volume, grade="M20"):
    """
    Estimate all concrete materials together.
    """

    return {
        "Concrete Volume (m³)": round(volume, 2),
        "Cement Bags": calculate_cement_bags(volume, grade),
        "Sand (m³)": calculate_sand(volume),
        "Aggregate (m³)": calculate_aggregate(volume),
    }