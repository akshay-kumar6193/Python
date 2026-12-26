# Immmutable data structure
# a tuple is required (or strongly preferred) whenever you need an ordered, immutable collection—most strictly as dictionary keys or set elements
empty_tuple = ()
empty_tuple = tuple()
tup = (1, 2, 3, 4, 5)
nested_tuple = ((1, 2,3,5),(4, 5, 6, 7),(8, 9, 10, 11))
print(nested_tuple)
print(f"First Element: {nested_tuple[0]}")
print(f"First to third: {nested_tuple[0:3]}")
print(f"Last Element: {nested_tuple[-1:]}")