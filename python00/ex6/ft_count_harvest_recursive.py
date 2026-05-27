def ft_count_harvest_recursive(i=0, days=0, first_call=True):
    if (first_call):
        days = input("Days until harvest: ")
    if (int(days) > 0):
        print(f"Day {i + 1}")
        ft_count_harvest_recursive(i+1, int(days)-1, first_call=False)
    else:
        print("Harvest time!")
