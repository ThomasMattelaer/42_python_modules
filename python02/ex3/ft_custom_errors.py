class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden Error") -> None:
        self._message = message
        super().__init__(self._message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        self._message = message
        super().__init__(self._message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        self._message = message
        super().__init__(self._message)


def test_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    try:
        print("Testing PlantError...")
        raise PlantError("The tomato plant is wilting\n")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    try:
        print("Testing WaterError...")
        raise WaterError("Not enough water in the tank !\n")
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    try:
        print("Testing catching all garden errors...")
        raise PlantError("The tomato plant is wilting")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as e:
        print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    test_errors()
    print("\nAll custom error types work correctly!")
