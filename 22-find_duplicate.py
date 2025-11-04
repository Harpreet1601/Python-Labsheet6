# Create a list
my_list = [1, 2, 2, 3, 4, 4, 5]

# Find duplicates
seen = set()
duplicates = set()

for item in my_list:
    if item in seen:
        duplicates.add(item)
    else:
        seen.add(item)

print("Duplicate elements:", duplicates)
