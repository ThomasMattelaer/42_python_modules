from abc import ABC, abstractmethod
from ex1.capabilities import HealCapability, TransformCapability
from ex0.creatures import Creature


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        ...

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, Creature)):
            return True
        return False

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AgressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, TransformCapability)):
            return True
        return False

    def act(self, creature: Creature) -> None:
        if (isinstance(creature, TransformCapability)):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())
        else:
            raise Exception(("Battle error, aborting tournament: Invalid " +
                             f"Creature {creature._name} for this aggressive "
                             + "strategy"))


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if (isinstance(creature, HealCapability)):
            return True
        return False

    def act(self, creature: Creature):
        if (isinstance(creature, HealCapability)):
            print(creature.attack())
            print(creature.heal())
        else:
            print("Battle error, aborting tournament: Invalid Creature " +
                  f"{creature._name} for this defensive strategy")
