from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if (operation == "add"):
        ops = add
    elif (operation == "multiply"):
        ops = mul
    elif (operation == "max"):
        ops = max
    elif (operation == "min"):
        ops = min
    else:
        raise ValueError("Unknow operation")
    return reduce(ops, spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    dict_enchantment: dict[str, Callable] = {}
    dict_enchantment["Fire"] = partial(base_enchantment, power=50,
                                       element="fire")
    dict_enchantment["Air"] = partial(base_enchantment, power=50,
                                      element="air")
    dict_enchantment["Ice"] = partial(base_enchantment, power=50,
                                      element="ice")
    return dict_enchantment


def enchant(power: int, element: str, target: str) -> str:
    return f"{element} enchantment hits {target} for {power}"


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n-1) + memoized_fibonacci(n-2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatch(spell) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def damage(damage) -> str:
        return f"Damage spell: {damage} damage"

    @dispatch.register(str)
    def enchantment(enchantment) -> str:
        return f"Enchantment: {enchantment}"

    @dispatch.register(list)
    def Multi_cast(spells) -> str:
        return f"Multi-cast: {len(spells)}"

    return dispatch


if __name__ == "__main__":
    print("\nTesting spell reducer...")
    list_test = [40, 20, 10, 30]
    print(f"Sum: {spell_reducer(list_test, 'add')}")
    print(f"Multiply: {spell_reducer(list_test, 'multiply')}")
    print(f"Max: {spell_reducer(list_test, 'max')}")
    print(f"Min: {spell_reducer(list_test, 'min')}")
    print("\nTesting partial enchantment...")
    fire_50 = partial_enchanter(enchant)
    print(fire_50["Ice"](target="Thomas"))
    print("\nTesting memorizing fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(memoized_fibonacci.cache_info())
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print("\nTesting spell dispatcher...")
    spell = spell_dispatcher()
    print(spell(10))
    print(spell("fire"))
    print(spell(["Hello", "wolrd", "42"]))
    print(spell(spell))
