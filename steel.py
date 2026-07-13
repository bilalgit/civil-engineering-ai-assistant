import math


def calculate_bar_weight(diameter):
    """
    Returns unit weight of steel bar in kg/m.
    Formula: D² / 162
    """
    return round((diameter ** 2) / 162, 3)


def estimate_footing_reinforcement(length, width, spacing, diameter):
    """
    Estimate reinforcement for a footing.

    length, width : metres
    spacing : millimetres
    diameter : millimetres
    """

    # Convert dimensions to mm
    length_mm = length * 1000
    width_mm = width * 1000

    # Number of bars
    bars_length = math.ceil(length_mm / spacing) + 1
    bars_width = math.ceil(width_mm / spacing) + 1

    # Total steel length
    total_length = (
        bars_length * width +
        bars_width * length
    )

    # Unit weight
    unit_weight = calculate_bar_weight(diameter)

    # Total steel weight
    steel_weight = round(total_length * unit_weight, 2)

    return {
        "Bar Diameter (mm)": diameter,
        "Spacing (mm)": spacing,
        "Bars Along Length": bars_length,
        "Bars Along Width": bars_width,
        "Total Steel Length (m)": round(total_length, 2),
        "Unit Weight (kg/m)": unit_weight,
        "Steel Weight (kg)": steel_weight
    }