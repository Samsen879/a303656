from collections import Counter
from itertools import combinations_with_replacement, permutations, product

V = range(7)
perm = tuple(permutations(range(3)))
seen = set()
for H, exceptional in (((4,4),4), ((3,4),3)):
    for j in range(4):
        rows = [H+(exceptional if i==j else i,) for i in range(3)]
        for order in product(perm, repeat=3):
            C = [Counter(row[o[i]] for row,o in zip(rows,order))
                 for i in range(3)]
            for L in combinations_with_replacement(V,2):
                B = Counter((3,)+L+L)
                if not all(B[k]>=C[i][k] and (B[k]-C[i][k])%2==0
                           for i in (1,2) for k in V):
                    continue
                assert H==(3,4) and j<3 and L==(3,4)
                assert C[0][4]==1 and sorted(c[4] for c in C[1:])==[0,2]
                assert sorted(c[3] for c in C[1:])==[1,3]
                seen.add(j)
assert seen=={0,1,2}
for m in range(3):
    assert 6+(4-2*m)+m+3>8
    if m:
        assert 8+(4-2*m)+(m-1)>8
print("Both 29-adic hole partitions and the ramification budgets passed.")
