import alchemy.grimoire as grimoire


if __name__ == "__main__":
    print("=== Kaboom 0 ===")
    print("Using file grimoire directly")
    spell = "Fantasy"
    ingredients = "Earth, wind and fire"
    print("Testing record light spell: Spell recorded: " +
          f"{grimoire.light_spell_record(spell, ingredients)}")
