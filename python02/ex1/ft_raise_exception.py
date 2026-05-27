def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int = int(temp_str)
    if (temp_int > 40):
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    if (temp_int < 0):
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    print(f"Temperature is now {temp_int}°C\n")
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for temp in ["-50", "100", "25", "abc"]:
        try:
            input_temperature(temp)
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash")


if __name__ == "__main__":
    test_temperature()
