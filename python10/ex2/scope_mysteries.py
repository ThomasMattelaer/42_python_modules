from typing import Callable, Any


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    power = initial_power

    def add_power(amount: int) -> int:
        nonlocal power
        power += amount
        return power
    return add_power


def enchantment_factory(enchantment_type: str) -> Callable:
    word = enchantment_type

    def new_item(item_name: str) -> str:
        return word + " " + item_name
    return new_item


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key: str, value: Any) -> None:
        memory[key] = value

    def recall(key: str) -> Any:
        return (memory.get(key, "Memory not found"))

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter = mage_counter()
    print(counter())
    print(counter())
    print(counter())
    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(accumulator(20))
    print(accumulator(30))
    print(accumulator(10))
    print("\nTesting enchantment factory...")
    flaming = enchantment_factory("flaming")
    print(flaming("sword"))
    print(flaming("shield"))
    print("\nTesting memory vault...")
    vault = memory_vault()
    vault['store']('secret', 42)
    vault['store']('name', 'Gandalf')
    print(vault['recall']('secret'))
    print(vault['recall']('name'))
    print(vault['recall']('unknown'))
