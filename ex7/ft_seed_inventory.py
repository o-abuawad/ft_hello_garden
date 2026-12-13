def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    if unit not in ("packets", "grams", "area"):
        return
    if seed_type not in ("carrot", "tomato", "lettuce"):
        return

    sec_part = unit
    if unit == "packets":
        sec_part = "packets available"
    elif unit == "grams":
        sec_part = "grams total"
    elif unit == "area":
        sec_part = "square meters"

    if seed_type == "tomato":
        print(f"Tomato seeds: {quantity} {sec_part}")
    elif seed_type == "carrot":
        print(f"Carrot seeds: {quantity} {sec_part}")
    elif seed_type == "lettuce":
        print(f"Lettuce seeds: {quantity} {sec_part}")
