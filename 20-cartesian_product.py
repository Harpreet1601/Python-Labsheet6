# Create two sets
set1 = {1, 2}
set2 = {'a', 'b'}

# Cartesian product
cartesian_product = {(x, y) for x in set1 for y in set2}

print("Cartesian product:", cartesian_product)
