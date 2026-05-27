def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if (unit != "grams" and unit != "packets" and unit != "area"):
        unit = "Unknown unit type"
    seed_type = seed_type.capitalize()
    print(f"{seed_type}: {quantity} {unit} available")
