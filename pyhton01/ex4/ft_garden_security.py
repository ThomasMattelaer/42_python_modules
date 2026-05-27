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


def ft_garden_security() -> None:
    rose = Plant("rose", 15.0, 10)
    print(f""" === Garden Security System ===
Plant created: {rose.show()}\n""")
    rose.set_height(25.0)
    rose.set_age(30)
    print(f"""Height updated: {rose.get_height()}
Age updated: {rose.get_age()}\n""")
    rose.set_height(-1)
    rose.set_age(-5)
    print(f"\nCurrent  state: {rose.show()}")


if __name__ == "__main__":
    ft_garden_security()
