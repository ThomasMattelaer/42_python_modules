def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: '* ' + x + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda x: x['power'])['power']
    min_power = min(mages, key=lambda x: x['power'])['power']
    avg_power = round(sum(list(map(lambda x: x['power'], mages)))
                      / len(mages), 2)
    return {"max_power": max_power, "min_power": min_power,
            "avg_power": avg_power}


if __name__ == "__main__":
    artifacts = [
        {"name": "Fire Staff", "power": 92, "type": "test"},
        {"name": "Crystal Orb", "power": 85, "type": "test2"},
        {"name": "Heal", "power": 12, "type": "test3"}
        ]
    spells = ["fireball", "heal", "shield"]
    sorting = artifact_sorter(artifacts)
    power_filtering = power_filter(artifacts, 12)
    spell_transformering = spell_transformer(spells)
    stats = mage_stats(artifacts)
    print("Testing artifact sorter...")
    print(f"{sorting[0]['name']} ({sorting[0]['power']} power) comes before " +
          f"{sorting[1]['name']} ({sorting[1]['power']} power)\n")
    print("Testing spell transformer...")
    for spell in spell_transformering:
        print(f" {spell}", end="")
    print("\n")
