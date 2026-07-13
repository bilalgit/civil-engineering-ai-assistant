from steel import estimate_footing_reinforcement

result = estimate_footing_reinforcement(
    length=3,
    width=2.5,
    spacing=150,
    diameter=16
)

print(result)