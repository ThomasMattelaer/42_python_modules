from typing import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)
    return combined


def fireball(target: str, power: int) -> str:
    return f"Fireball attacks {target} for {power} damages"


def heal(target: str, power: int) -> str:
    return (f"Heal restores {target} for {power} HP")


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def evolved_spell(target: str, power: int) -> str:
        evolved = base_spell(target, power * multiplier)
        return evolved
    return evolved_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def true_spell(target: str, power: int) -> str:
        if condition(target, power):
            conditionned = spell(target, power)
        else:
            conditionned = "Spell fizzled"
        return conditionned
    return true_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequenced_spell(target: str, power: int) -> list[str]:
        sequenced_list = []
        for spell in spells:
            sequenced_list.append(spell(target, power))
        return sequenced_list
    return sequenced_spell


if __name__ == "__main__":
    combined = spell_combiner(fireball, heal)
    print(combined("Thomas", 50))
    print(combined("Charlie", 70))
    megafireball = power_amplifier(fireball, 5)
    print(megafireball("John", 50))
