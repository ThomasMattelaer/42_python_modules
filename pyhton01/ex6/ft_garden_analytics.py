#
class Plant:
    class Stats:
        def __init__(self, grow: int = 0, age: int = 0, show: int = 0) -> None:
            self._grow = grow
            self._age = age
            self._show = show

        def display(self) -> str:
            return (f"Stats: {self._grow} grow," +
                    f"{self._age} age, {self._show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = round(height, 1)
        self._age = age
        self._stats = Plant.Stats()

    def show(self) -> str:
        self._stats._show += 1
        return (f"{self._name}: {self._height}cm, {self._age} days old")

    def show_stats(self) -> str:
        return self._stats.display()

    def grow(self, height: float) -> None:
        self._stats._grow += 1
        self._height += height

    def age(self, age: int) -> None:
        self._stats._age += 1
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

    @staticmethod
    def is_older_than_a_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls):  # type: ignore
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):

    def __init__(self, name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color

    def show(self) -> str:
        return super().show() + f"\n Color: {self._color}"

    def bloom(self) -> str:
        return f" {self._name} is blooming beautifully!"


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, number: int = 0, bloomed: bool = False) -> None:
        super().__init__(name, height, age, color)
        self._number = number
        self._bloomed = bloomed

    def show(self) -> str:
        if self._bloomed:
            bloom_status = f" {self._name} is blooming beautifully!"
        else:
            bloom_status = f" {self._name} has not bloomed yet"
        return (super().show()
                + f"\n{bloom_status}"
                + f"\n Seeds: {self._number}")

    def bloom(self) -> str:
        self._number += 42
        self._bloomed = True
        return super().bloom()


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self, grow: int = 0, age: int = 0,
                     show: int = 0, shade: int = 0) -> None:
            super().__init__(grow, age, show)
            self._shade = shade

        def display(self) -> str:
            return super().display() + f"\n {self._shade} shade"

    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree.Stats = Tree.Stats()

    def show(self) -> str:
        return super().show() + f"\n Trunk diameter: {self._trunk_diameter}"

    def show_stats(self) -> str:
        return self._stats.display()

    def produce_shade(self, length: float = 200.0, wide: float = 5.0) -> str:
        self._stats._shade += 1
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


def ft_garden_analytics() -> None:
    rose = Flower("rose", 15.0, 10, "red")
    print(f"""=== Garden statistics ===
=== Check year-old
Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}
Is 400 days more than a year? -> {Plant.is_older_than_a_year(400)}\n
=== Flower
{rose.show()}
 {rose._name} has not bloomed yet
[statistics for {rose._name}]
{rose.show_stats()}
[asking the {rose._name} to bloom]""")
    rose.grow(8)
    print(f"""{rose.show()}\n {rose._name} has is blooming beautifully
[statistics for {rose._name}]
{rose.show_stats()}""")
    oak = Tree("oak", 200.0, 365, 5.0)
    print(f"""\n=== Tree\n{oak.show()}\n[statistics for {oak._name}]
{oak.show_stats()}
[Asking the {oak._name} to produce shade]
{oak.produce_shade(oak._height, oak._trunk_diameter)}
[statistics for {oak._name}]
{oak.show_stats()}""")
    sunflower = Seed("sunflower", 80.0, 45, "yellow")
    print(f"""\n=== Seed\n{sunflower.show()}
[make sunflower grow, age and bloom]""")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    print(f"""{sunflower.show()}\n[statistics for {sunflower._name}]
{sunflower.show_stats()}""")
    anonymous = Plant.create_anonymous()  # type: ignore
    print(f"""\n===Anonymous\n{anonymous.show()}
[statistics for {anonymous._name}]
{anonymous.show_stats()}""")


if __name__ == "__main__":
    ft_garden_analytics()
