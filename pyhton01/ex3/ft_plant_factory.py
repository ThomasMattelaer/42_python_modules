class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self.height = round(height, 2)
        self._age = age

    def show(self) -> str:
        return (f"{self.name}: {self.height}cm, {self._age} days old")

    def grow(self, height: float = 0.8) -> None:
        self.height = round((self.height + height), 2)

    def age(self, age: int = 1) -> None:
        self._age += age


def ft_plant_factory() -> None:
    rose = Plant("rose", 25.0, 30)
    oak = Plant("oak", 200.0, 365)
    cactus = Plant("cactus", 5.0, 90)
    sunflower = Plant("sunflower", 80.0, 45)
    fern = Plant("fern", 15.0, 120)
    print(f""" === Plant Factory Output ===
Created: {rose.show()}
Created: {oak.show()}
Created: {cactus.show()}
Created: {sunflower.show()}
Created: {fern.show()}
    """)


if __name__ == "__main__":
    ft_plant_factory()
