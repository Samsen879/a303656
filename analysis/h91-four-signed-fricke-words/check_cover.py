from itertools import product
pts = set(product((1,4,7), repeat=2))
rows = ((3,-1,2),(7,-3,-2),(1,-1,-6),(2,-1,-2))
assert all(4*u+10*v==c for u,v,c in rows)
sets = [{(a,b) for a,b in pts if (u*a+v*b-c)%9==0} for u,v,c in rows]
assert sets == [{(1,1),(4,1),(7,1)}, {(4,1),(4,4),(4,7)}, {(1,7),(4,1),(7,4)}, {(1,4),(4,1),(7,7)}]
assert set.union(*sets) == pts
for i, S in enumerate(sets):
    assert len(S-set.union(*[x for j,x in enumerate(sets) if i!=j]))==2
for phase in (2,5,8):
    assert sum((a+b)%9==phase for a,b in set.union(*sets))==3
print("four exact affine lines cover all nine signatures; deletion of any row loses two")
