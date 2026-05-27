from ex0 import FlameFactory, AquaFactory, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    NormalStrategy,
    AgressiveStrategy,
    DefensiveStrategy,
    BattleStrategy
)


def print_opponents(opponents: list[tuple[CreatureFactory,
                                          BattleStrategy]]) -> None:
    list_opponents: list[str] = []
    for i in range(len(opponents)):
        factory, strategy = opponents[i]
        list_opponents.append("(" + str(factory.create_base()._name)
                              + "+" + str(type(strategy).__name__) + ")")
    print(f" [ {', '.join(list_opponents)} ]")
    print("*** Tournament ***")
    print(f"{len(list_opponents)} opponents involved")


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print_opponents(opponents)
    for i in range(len(opponents)):
        for j in range(i+1, len(opponents)):
            print("\n* Battle *")
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")
            try:
                strategy1.act(creature1)
                strategy2.act(creature2)
            except Exception as e:
                print(f"{e}")


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    healing_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()
    normal = NormalStrategy()
    agressive = AgressiveStrategy()
    defensive = DefensiveStrategy()
    print("Tournament 0 (basic)")
    battle([(flame_factory, normal), (healing_factory, defensive)])
    print("\nTournament 1 (error)")
    battle([(flame_factory, agressive), (healing_factory, defensive)])
    print("\nTournament 2 (multiple)")
    battle([(aqua_factory, normal), (healing_factory, defensive),
            (transform_factory, agressive)])
