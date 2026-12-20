# Recompute the modular facts about C = {0,1,4,6} mod 13 used in Theorem 1.
from itertools import combinations_with_replacement, permutations
C = [0, 1, 4, 6]
pos = sorted(b - a for a, b in combinations_with_replacement(C, 2) if b > a)
print("positive differences:", pos)
dirdiff = sorted((a - b) % 13 for a, b in permutations(C, 2))
print("directed nonzero differences mod 13:", dirdiff, "distinct:", len(set(dirdiff)) == len(dirdiff) == 12)
sums = {}
for a, b in combinations_with_replacement(C, 2):
    sums.setdefault((a + b) % 13, []).append((a, b))
print("unordered sums with repetition mod 13:", sorted(sums), "count", len(sums), "all unique:", all(len(v) == 1 for v in sums.values()))
# Do any sum residue and difference residue interact? (not needed, just recorded)
# Check smaller alternatives: is there any 4-set mod p < 13 with both properties?
# A 4-set has 12 directed differences, all nonzero, so p - 1 >= 12 is needed. We still test every p from 4.
for p in range(4, 14):
    ok = []
    from itertools import combinations
    for S in combinations(range(p), 4):
        dd = [(a - b) % p for a, b in permutations(S, 2)]
        ss = [(a + b) % p for a, b in combinations_with_replacement(S, 2)]
        if len(set(dd)) == 12 and len(set(ss)) == 10:
            ok.append(S)
    print(p, "4-sets with distinct directed differences and distinct sums:", ok[:3], len(ok))
    assert (len(ok) == 0) == (p < 13)
assert len(set(dirdiff)) == 12 and len(sums) == 10 and all(len(v) == 1 for v in sums.values())
print("all assertions passed")
