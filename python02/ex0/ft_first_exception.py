def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int = int(temp_str)
    print(f"Temperature is now {temp_int}°C\n")
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    try:
        input_temperature("25")
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")


def ft_first_exception() -> None:
    test_temperature()
    print("All tests completed - program didn't crash")


if __name__ == "__main__":
    ft_first_exception()
