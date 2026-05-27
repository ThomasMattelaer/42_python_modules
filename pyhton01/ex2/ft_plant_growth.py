class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self._age} days old")

    def grow(self, height: float = 0.8) -> None:
        self.height += height

    def age(self, age: int = 1) -> None:
        self._age += age


def ft_plant_growth() -> None:
    i = 0
    rose = Plant("rose", 25, 30)
    start = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        rose.grow(0.8)
        rose.age(1)
        rose.show()
        i += 1
    print(f"Growth this week: {round((rose.height - start), 2)}cm")


if __name__ == "__main__":
    ft_plant_growth()
