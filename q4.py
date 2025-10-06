def lambda_cut(fuzzy_set, lam):
   
    return {x for x, membership in fuzzy_set.items() if membership >= lam}

A = {'a': 0.2, 'b': 0.5, 'c': 0.8, 'd': 1.0, 'e': 0.3}

lambda_level = 0.5
cut_set = lambda_cut(A, lambda_level)

print(f"Lambda-cut (λ={lambda_level}) of fuzzy set A:")
print(cut_set)
