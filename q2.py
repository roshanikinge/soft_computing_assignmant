def min_max_composition(fuzzy_set, fuzzy_relation):
   
    
    ys = set(y for _, y in fuzzy_relation.keys())
    
    result = {}
    for y in ys:
    
        values = []
        for x in fuzzy_set:
            rel_val = fuzzy_relation.get((x, y), 0)
            values.append(min(fuzzy_set[x], rel_val))
        result[y] = max(values) if values else 0
    return result

def max_product_composition(fuzzy_set, fuzzy_relation):
   
    ys = set(y for _, y in fuzzy_relation.keys())
    
    result = {}
    for y in ys:
        values = []
        for x in fuzzy_set:
            rel_val = fuzzy_relation.get((x, y), 0)
            values.append(fuzzy_set[x] * rel_val)
        result[y] = max(values) if values else 0
    return result

def print_fuzzy_set(fuzzy_set):
    for k, v in sorted(fuzzy_set.items()):
        print(f"{k}: {v:.3f}")
    print()


A = {'x1': 0.3, 'x2': 0.7, 'x3': 1.0}

R = {
    ('x1', 'y1'): 0.5,
    ('x1', 'y2'): 0.2,
    ('x2', 'y1'): 0.8,
    ('x2', 'y2'): 0.6,
    ('x3', 'y1'): 0.4,
    ('x3', 'y2'): 0.9,
}

print("Fuzzy Set A:")
print_fuzzy_set(A)

print("Fuzzy Relation R:")
for (x, y), val in sorted(R.items()):
    print(f"({x}, {y}): {val:.3f}")
print()

print("Min-Max Composition (A o R):")
result_min_max = min_max_composition(A, R)
print_fuzzy_set(result_min_max)

print("Max-Product Composition (A o R):")
result_max_prod = max_product_composition(A, R)
print_fuzzy_set(result_max_prod)
