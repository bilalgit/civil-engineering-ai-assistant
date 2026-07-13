import json
from structural import estimate_footing


def load_rates():
    with open("rates.json", "r") as file:
        return json.load(file)


def estimate_footing_cost(length, width, depth, grade="M25"):

    materials = estimate_footing(length, width, depth, grade)

    rates = load_rates()

    cement_cost = materials["Cement Bags"] * rates["cement_bag"]
    sand_cost = materials["Sand"] * rates["sand_m3"]
    aggregate_cost = materials["Aggregate"] * rates["aggregate_m3"]

    total = cement_cost + sand_cost + aggregate_cost

    return {
        "Cement": round(cement_cost, 2),
        "Sand": round(sand_cost, 2),
        "Aggregate": round(aggregate_cost, 2),
        "Total": round(total, 2)
    }