def ft_harvest_total():
    i = 0
    total = 0
    while (i < 3):
        harvest = input(f"Day {i + 1} harvest: ")
        total += int(harvest)
        i += 1
    print(f"Total harvest: {total}")
