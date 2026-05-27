from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self._name = name
        self._type = creature_type
        super().__init__()

    @abstractmethod
    def attack(self) -> str:
        ...

    def describe(self) -> str:
        return (f"{self._name} is a {self._type} type Creature")


class Flameling(Creature):
    def attack(self) -> str:
        return (f"{self._name} uses Ember!")


class Pyrodon(Creature):
    def attack(self) -> str:
        return (f"{self._name} uses Flamethrower!")


class Aquabub(Creature):
    def attack(self) -> str:
        return (f"{self._name} uses Water Gun!")


class Torragon(Creature):
    def attack(self) -> str:
        return (f"{self._name} uses Hydro Pump!")
