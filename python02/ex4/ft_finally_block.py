class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden Error") -> None:
        self._message = message
        super().__init__(self._message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        self._message = message
        super().__init__(self._message)


def water_plant(plant_name: str) -> None:
    if (plant_name == plant_name.capitalize()):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plants name to water: {plant_name}")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    print("Opening watering systems")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carots")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        return
    finally:
        print("Closing watering systems\n")
    print("Testing invalid plants...")
    print("Opening watering systems")
    try:
        water_plant("Tomato")
        water_plant("lettuce")
        water_plant("carots")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n.. ending tests and returning to main")
        return
    finally:
        print("Closing watering systems\n")


if __name__ == "__main__":
    test_watering_system()
    print("Cleanup always happens, even with errors !")
