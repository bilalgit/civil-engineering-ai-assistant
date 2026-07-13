from mcp.server.fastmcp import FastMCP
from boq import generate_footing_boq
from cost import estimate_footing_cost
from steel import estimate_footing_reinforcement

from structural import (
    estimate_footing,
    estimate_slab,
    estimate_beam,
    estimate_column,
)

from calculations import calculate_concrete_volume

from materials import (
    calculate_bricks,
    calculate_cement_bags,
    calculate_sand,
    calculate_aggregate,
    calculate_steel_weight,
    estimate_materials
)

# Create MCP Server
mcp = FastMCP("Civil Engineering AI Assistant")


# ---------------------------------------------------
# Concrete Volume
# ---------------------------------------------------
@mcp.tool()
def concrete_volume(length: float, width: float, depth: float):
    """
    Calculate concrete volume.
    """

    volume = calculate_concrete_volume(length, width, depth)

    return f"Concrete volume required: {volume:.2f} m³"


# ---------------------------------------------------
# Brick Quantity
# ---------------------------------------------------
@mcp.tool()
def brick_quantity(length: float, height: float):
    """
    Estimate brick quantity.
    """

    bricks = calculate_bricks(length, height)

    return f"Approximate bricks required: {bricks}"


# ---------------------------------------------------
# Cement Bags
# ---------------------------------------------------
@mcp.tool()
def cement_bags(volume: float, grade: str = "M20"):
    """
    Estimate cement bags.
    """

    bags = calculate_cement_bags(volume, grade)

    return f"Estimated cement required: {bags} bags"


# ---------------------------------------------------
# Sand Quantity
# ---------------------------------------------------
@mcp.tool()
def sand_quantity(volume: float):
    """
    Estimate sand quantity.
    """

    sand = calculate_sand(volume)

    return f"Estimated sand required: {sand} m³"


# ---------------------------------------------------
# Aggregate Quantity
# ---------------------------------------------------
@mcp.tool()
def aggregate_quantity(volume: float):
    """
    Estimate aggregate quantity.
    """

    aggregate = calculate_aggregate(volume)

    return f"Estimated aggregate required: {aggregate} m³"


# ---------------------------------------------------
# Steel Weight
# ---------------------------------------------------
@mcp.tool()
def steel_weight(length: float, diameter: float):
    """
    Calculate reinforcement steel weight.
    """

    weight = calculate_steel_weight(length, diameter)

    return f"Steel weight: {weight} kg"


# ---------------------------------------------------
# Complete Material Estimator
# ---------------------------------------------------
@mcp.tool()
def material_estimator(volume: float, grade: str = "M20"):
    """
    Estimate all concrete materials.
    """

    result = estimate_materials(volume, grade)

    return (
        f"Concrete Volume : {result['Concrete Volume (m³)']} m³\n"
        f"Cement Bags     : {result['Cement Bags']}\n"
        f"Sand            : {result['Sand (m³)']} m³\n"
        f"Aggregate       : {result['Aggregate (m³)']} m³"
    )


# ---------------------------------------------------
# Footing Estimator
# ---------------------------------------------------
@mcp.tool()
def footing_estimator(length: float, width: float, depth: float, grade: str = "M20"):
    """
    Estimate footing materials.
    """

    result = estimate_footing(length, width, depth, grade)

    return (
        f"Footing Material Estimation\n\n"
        f"Concrete Volume : {result['Concrete Volume']} m³\n"
        f"Cement Bags     : {result['Cement Bags']}\n"
        f"Sand            : {result['Sand']} m³\n"
        f"Aggregate       : {result['Aggregate']} m³"
    )

# ---------------------------------------------------
# Slab Estimator
# ---------------------------------------------------

@mcp.tool()
def slab_estimator(length: float, width: float, thickness: float, grade: str = "M20"):

    result = estimate_slab(length, width, thickness, grade)

    return (
        f"Slab Material Estimation\n\n"
        f"Concrete Volume : {result['Concrete Volume']} m³\n"
        f"Cement Bags     : {result['Cement Bags']}\n"
        f"Sand            : {result['Sand']} m³\n"
        f"Aggregate       : {result['Aggregate']} m³"
    )

# ---------------------------------------------------
# Beam Estimator
# ---------------------------------------------------
@mcp.tool()
def beam_estimator(length: float, width: float, depth: float, grade: str = "M20"):

    result = estimate_beam(length, width, depth, grade)

    return (
        f"Beam Material Estimation\n\n"
        f"Concrete Volume : {result['Concrete Volume']} m³\n"
        f"Cement Bags     : {result['Cement Bags']}\n"
        f"Sand            : {result['Sand']} m³\n"
        f"Aggregate       : {result['Aggregate']} m³"
    )

# ---------------------------------------------------
# Column Estimator
# ---------------------------------------------------
@mcp.tool()
def column_estimator(length: float, width: float, height: float, grade: str = "M20"):

    result = estimate_column(length, width, height, grade)

    return (
        f"Column Material Estimation\n\n"
        f"Concrete Volume : {result['Concrete Volume']} m³\n"
        f"Cement Bags     : {result['Cement Bags']}\n"
        f"Sand            : {result['Sand']} m³\n"
        f"Aggregate       : {result['Aggregate']} m³"
    )

@mcp.tool()
def footing_boq(length: float,
                width: float,
                depth: float,
                grade: str = "M25"):
    """
    Generate a BOQ for an RCC footing.
    """

    boq = generate_footing_boq(length, width, depth, grade)

    return (
        "RCC FOOTING BOQ\n\n"
        f"Excavation : {boq['Excavation']} m³\n"
        f"PCC         : {boq['PCC']} m³\n"
        f"RCC         : {boq['RCC']} m³\n"
        f"Cement      : {boq['Cement']} Bags\n"
        f"Sand        : {boq['Sand']} m³\n"
        f"Aggregate   : {boq['Aggregate']} m³"
    )

@mcp.tool()
def footing_cost(length: float,
                 width: float,
                 depth: float,
                 grade: str = "M25"):
    """
    Estimate footing material cost.
    """

    result = estimate_footing_cost(length, width, depth, grade)

    materials = result["Materials"]

    return (
        "FOOTING COST ESTIMATION\n\n"

        f"Concrete Volume : {materials['Concrete Volume']} m³\n\n"

        f"Cement Cost     : ₹{result['Cement']}\n"
        f"Sand Cost       : ₹{result['Sand']}\n"
        f"Aggregate Cost  : ₹{result['Aggregate']}\n\n"

        f"TOTAL COST      : ₹{result['Total']}"
    )
@mcp.tool()
def footing_reinforcement(
    length: float,
    width: float,
    spacing: float,
    diameter: int,
):
    """
    Estimate reinforcement for an RCC footing.

    Parameters:
    length - footing length in metres
    width - footing width in metres
    spacing - reinforcement spacing in mm
    diameter - bar diameter in mm
    """

    return estimate_footing_reinforcement(
        length,
        width,
        spacing,
        diameter
    )       
# ---------------------------------------------------
# Run Server
# ---------------------------------------------------
if __name__ == "__main__":
    print("Civil Engineering AI Assistant Started...")
    mcp.run()