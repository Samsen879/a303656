from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product

w=145136801226917022041956472894336429954
a,b,c=11000*w*w+35600*w-15989,40000*w*w-492800,-640000
u,v=F(3*b-a*a,3),F(2*a**3-9*a*b+27*c,27)
J,T=-27*v,F(11*(391600*w+782401),3)
D=J*T
def mod(x,p):
    n,d=F(x).as_integer_ratio()
    return n*pow(d,-1,p)%p
def f(x): return x**3+u*x+v
disc=-4*u**3-27*v*v
assert all(mod(f(x),19) for x in range(19))
assert pow(mod(disc,7),3,7)==6 and mod(disc*D,17)
for twist,tr in ((J,-5),(T,5)):
    chars=[pow(mod(f(x)/twist,17),8,17) for x in range(17)]
    assert -sum(-1 if h==16 else h for h in chars)==tr
assert [x for x in range(29) if not mod(f(x),29)]==[0,6,23]
assert all(mod(3*x*x+u,29) for x in (0,6,23))
assert mod(D,29**2)==24*29

# 0,1,2 honest finite; 3 honest pole; 4,5,6 extra directions.
V=range(7)
perm=list(permutations(range(3)))
shared,disjoint=set(),set()
def fits(M,C):
    return all(M[t]>=C[t] and (M[t]-C[t])%2==0 for t in V)

for H in combinations_with_replacement(V,2):
    rows=[H+(i,) for i in range(4)]
    for order in product(perm,repeat=3):
        C=[Counter(rows[i][order[i][j]] for i in range(3)) for j in range(3)]
        for L in V:
            M=Counter(rows[3]+(L,L))
            if not (fits(M,C[1]) and fits(M,C[2])): continue
            if H==(3,3):
                assert C==[Counter((0,1,2)),Counter((3,3,3)),Counter((3,3,3))]
                shared.add(("double",L))
            else:
                q=next(t for t in H if t!=3)
                assert H==tuple(sorted((3,q))) and q<3 and L==q
                assert C[0][3]==1 and sorted((C[1][3],C[2][3]))==[0,2]
                shared.add(("split",q))
    for bs in product(*[set(row) for row in rows[:3]]):
        S=[row[:row.index(b)]+row[row.index(b)+1:] for row,b in zip(rows,bs)]
        for A in set(permutations(rows[3])):
            C=[Counter(S[i]+(A[i],)) for i in range(3)]
            for L in V:
                if len(set(A))>1 and len(set(bs+(L,)))>1: continue
                assert not all(fits(Counter(bs+(L,L)),C[i]) for i in (1,2))
                if all((C[0][t]-C[i][t])%2==0 for t in V for i in (1,2)):
                    if sum(max(col[t] for col in C) for t in V)<=5:
                        assert H==(3,3) and bs==(0,1,2) and A==(3,3,3)
                        disjoint.add(L)
assert shared=={("double",l) for l in V}|{("split",q) for q in range(3)}
assert disjoint==set(V)
assert all((a-b)%29 for a in range(7) for b in range(7) if a!=b)
for m in range(3):
    assert 6+(4-2*m)+m+3>8
    if m: assert 8+(4-2*m)+(m-1)>8
print("Root standard-library replay completed.")
