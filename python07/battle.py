from ex0 import FlameFactory, AquaFactory, CreatureFactory


def createCreatures(factory: CreatureFactory) -> None:
    flaming = factory.create_base()
    pyrodon = factory.create_evolved()
    print(flaming.describe())
    print(flaming.attack())
    print(pyrodon.describe())
    print(pyrodon.attack())


def battle(aquafactory: CreatureFactory,
           flamefactory: CreatureFactory) -> None:
    flaming = flamefactory.create_base()
    aquabub = aquafactory.create_base()
    print(flaming.describe())
    print(" vs")
    print(aquabub.describe())
    print(" fight")
    print(flaming.attack())
    print(aquabub.attack())


if __name__ == "__main__":
    print("Testing factory")
    flamefactory = FlameFactory()
    aquafactory = AquaFactory()
    createCreatures(flamefactory)
    print("\nTesting factory")
    createCreatures(aquafactory)
    print("\nTesting battle")
    battle(aquafactory, flamefactory)
