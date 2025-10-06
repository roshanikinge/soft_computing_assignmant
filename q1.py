def fuzzy_union(A, B):
    return {x: max(A.get(x, 0), B.get(x, 0)) for x in set(A) | set(B)}

def fuzzy_intersection(A, B):
    return {x: min(A.get(x, 0), B.get(x, 0)) for x in set(A) & set(B)}

def fuzzy_complement(A):
    return {x: 1 - A[x] for x in A}

def fuzzy_algebraic_product(A, B):
    return {x: A.get(x, 0) * B.get(x, 0) for x in set(A) & set(B)}

def fuzzy_cartesian_product(A, B):
    return {(x, y): min(A[x], B[y]) for x in A for y in B}

def print_fuzzy_set(fuzzy_set):
    for k, v in sorted(fuzzy_set.items()):
        print(f"{k}: {v:.2f}")
    print()


A = {'a': 0.2, 'b': 0.7, 'c': 1.0}
B = {'a': 0.5, 'b': 0.4, 'c': 0.9}

print("Fuzzy Set A:")
print_fuzzy_set(A)

print("Fuzzy Set B:")
print_fuzzy_set(B)


print("Union (A ∪ B):")
print_fuzzy_set(fuzzy_union(A, B))

print("Intersection (A ∩ B):")
print_fuzzy_set(fuzzy_intersection(A, B))

print("Complement (~A):")
print_fuzzy_set(fuzzy_complement(A))

print("Algebraic Product (A * B):")
print_fuzzy_set(fuzzy_algebraic_product(A, B))

print("Cartesian Product (A × B):")
cartesian = fuzzy_cartesian_product(A, B)
for (x, y), v in sorted(cartesian.items()):
    print(f"({x}, {y}): {v:.2f}")
