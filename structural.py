from calculations import calculate_concrete_volume
from materials import (
    calculate_cement_bags,
    calculate_sand,
    calculate_aggregate,
)


def estimate_footing(length, width, depth, grade="M20"):
    """
    Estimate materials required for a footing.
    """

    volume = calculate_concrete_volume(length, width, depth)

    return {
        "Type": "Footing",
        "Concrete Volume": round(volume, 2),
        "Cement Bags": calculate_cement_bags(volume, grade),
        "Sand": calculate_sand(volume),
        "Aggregate": calculate_aggregate(volume),
    }


def estimate_slab(length, width, thickness, grade="M20"):
    """
    Estimate materials required for a slab.
    """

    volume = calculate_concrete_volume(length, width, thickness)

    return {
        "Type": "Slab",
        "Concrete Volume": round(volume, 2),
        "Cement Bags": calculate_cement_bags(volume, grade),
        "Sand": calculate_sand(volume),
        "Aggregate": calculate_aggregate(volume),
    }


def estimate_beam(length, width, depth, grade="M20"):
    """
    Estimate materials required for a beam.
    """

    volume = calculate_concrete_volume(length, width, depth)

    return {
        "Type": "Beam",
        "Concrete Volume": round(volume, 2),
        "Cement Bags": calculate_cement_bags(volume, grade),
        "Sand": calculate_sand(volume),
        "Aggregate": calculate_aggregate(volume),
    }


def estimate_column(length, width, height, grade="M20"):
    """
    Estimate materials required for a column.
    """

    volume = calculate_concrete_volume(length, width, height)

    return {
        "Type": "Column",
        "Concrete Volume": round(volume, 2),
        "Cement Bags": calculate_cement_bags(volume, grade),
        "Sand": calculate_sand(volume),
        "Aggregate": calculate_aggregate(volume),
    }