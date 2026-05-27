def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients
    allowed = light_spell_allowed_ingredients()
    ingredients_lower = ingredients.lower()
    if (any(ingredient in ingredients_lower for ingredient in allowed)):
        return (ingredients + " - Valid")
    else:
        return (ingredients + " - Invalid")
