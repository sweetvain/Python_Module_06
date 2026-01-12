def validate_ingredients(ingredients: str) -> str:
    valid = {"fire", "water", "earth", "air"}
    ingredients_lower = ingredients.lower()
    is_valid = False
    for element in valid:
        if element in ingredients_lower:
            is_valid = True
            break
    if is_valid:
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
