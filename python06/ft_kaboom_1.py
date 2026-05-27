

if __name__ == "__main__":
    print("=== Kaboom  1===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    import alchemy.grimoire.dark_spellbook as grimoire
    spell = "Fantasy"
    ingredients = "Earth, wind and fire"
    print("Testing record light spell: Spell recorded: " +
          f"{grimoire.dark_spell_record(spell, ingredients)}")
