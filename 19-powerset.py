# Create a set
my_set = {1, 2, 3}

# Find power set
from itertools import chain, combinations

power_set = list(chain.from_iterable(combinations(my_set, r) for r in range(len(my_set) + 1)))

print("Power set:", power_set)
