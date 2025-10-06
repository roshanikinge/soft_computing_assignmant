def fuzzy_union(A, B):
    return {x: max(A.get(x, 0), B.get(x, 0)) for x in set(A) | set(B)}

def fuzzy_intersection(A, B):
    return {x: min(A.get(x, 0), B.get(x, 0)) for x in set(A) & set(B)}

def fuzzy_complement(A):
    return {x: 1 - A[x] for x in A}

def check_de_morgans_law(A, B):
    left1 = fuzzy_complement(fuzzy_union(A, B))
    right1 = fuzzy_intersection(fuzzy_complement(A), fuzzy_complement(B))

    left2 = fuzzy_complement(fuzzy_intersection(A, B))
    right2 = fuzzy_union(fuzzy_complement(A), fuzzy_complement(B))

    return left1, right1, left2, right2

def print_fuzzy_set(label, fuzzy_set):
    print(label)
    for x, val in sorted(fuzzy_set.items()):
        print(f"  {x}: {val:.3f}")
    print()


A = {'a': 0.3, 'b': 0.7, 'c': 1.0}
B = {'a': 0.6, 'b': 0.4, 'c': 0.8}

left1, right1, left2, right2 = check_de_morgans_law(A, B)

print_fuzzy_set("Complement of (A ∪ B):", left1)
print_fuzzy_set("Complement of A ∩ Complement of B:", right1)

print_fuzzy_set("Complement of (A ∩ B):", left2)
print_fuzzy_set("Complement of A ∪ Complement of B:", right2)


def approx_equal(set1, set2, tol=1e-6):
    keys = set(set1) | set(set2)
    return all(abs(set1.get(k,0) - set2.get(k,0)) < tol for k in keys)

print("De Morgan's First Law holds:", approx_equal(left1, right1))
print("De Morgan's Second Law holds:", approx_equal(left2, right2))
