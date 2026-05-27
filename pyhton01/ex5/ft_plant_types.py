class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = round(height, 1)
        self._age = age

    def show(self) -> str:
        return (f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self, height: float) -> None:
        self._height += height

    def age(self, age: int) -> None:
        self._age += age

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
        else:
            print(f"""{self._name}: Error, height can't be negative
Height update rejected""")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._age = age
        else:
            print(f"""{self._name}: Error, age can't be negative
Age update rejected""")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age)


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color

    def show(self) -> str:
        return super().show() + f"\n Color: {self._color}"

    def bloom(self) -> str:
        return f"{self._name} is blooming beautifully!"


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def show(self) -> str:
        return super().show() + f"\n Trunk diameter: {self._trunk_diameter}cm"

    def produce_shade(self, length: float = 200.0, wide: float = 5.0) -> str:
        return (f"Tree {self._name} now produces a shade of "
                + f"{round(length, 1)}cm long and {round(wide,1)}cm wide")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self._nutritional_value = nutritional_value
        self._harvest_season = harvest_season.capitalize()

    def show(self) -> str:
        return (super().show()
                + f"\n Harvest season: {self._harvest_season}"
                + f"\n Nutritional value: {self._nutritional_value}")

    def age(self, age: int) -> None:
        super().age(age)
        self._nutritional_value += 10

    def grow(self, height: float) -> None:
        super().grow(height)
        self._nutritional_value += 10


def ft_plant_types() -> None:
    rose = Flower("rose", 15.0, 10, "red")
    print(f"""=== Garden Plant Types ===\n=== Flower
{rose.show()}
 {rose._name} has not bloomed yet
[asking the rose to bloom]
{rose.show()}
 {rose.bloom()}""")
    oak = Tree("oak", 200.0, 365, 5.0)
    print(f"""\n=== Tree\n{oak.show()}\n[asking the oak to produce shade]
{oak.produce_shade(oak._height, oak._trunk_diameter)}""")
    tomato = Vegetable("tomato", 5.0, 10, "april", 0)
    print(f"""\n=== Vegetable\n{tomato.show()}
[make tomato grow and age for 20 days]""")
    tomato.grow(42)
    tomato.age(20)
    print(f"""{tomato.show()}""")


if __name__ == "__main__":
    ft_plant_types()
