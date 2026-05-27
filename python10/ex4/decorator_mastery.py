from functools import wraps
from typing import Callable, Any
from time import time


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}")
        start = time()
        result = func(*args, **kwargs)
        end = time()
        duration = end - start
        print(f"Spell completed in {duration:.3f} seconds")
        return result
    return wrapper


@spell_timer
def Fireball() -> str:
    return "Fireball !"


def power_validator(min_power: int) -> Callable:
    def validate_power(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            power = kwargs.get('power') or args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return validate_power


@power_validator(min_power=10)
def lightning(target: str, power: int) -> str:
    return f"Lightning hits {target} for {power} damage"


def retry_spell(max_attempts: int) -> Callable:
    def attempts(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except ValueError:
                    print("Spell failed, retrying..." +
                          f"({attempt}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts"
        return wrapper
    return attempts


@retry_spell(max_attempts=3)
def unstable_spell() -> str:
    raise ValueError("Spell unstable !")


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if (all(x.isalpha() or x.isspace() for x in name) and len(name) >= 3):
            return True
        else:
            return False

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name.capitalize()} with {power}"
                + " power")


if __name__ == "__main__":
    print("\nTesting spell timer...")
    print(Fireball())
    print("\nTesting power validator...")
    print(lightning("Thomas", 50))
    print(lightning("Thomas", 5))
    print("\nTesting retry spell...")
    print(unstable_spell())
    print("\nTesting magic guide class...")
    print(MageGuild.validate_mage_name("test"))
    print(MageGuild.validate_mage_name("te"))
    guild = MageGuild()
    print(guild.cast_spell("lightning", power=50))
    print(guild.cast_spell("lightning", power=5))
