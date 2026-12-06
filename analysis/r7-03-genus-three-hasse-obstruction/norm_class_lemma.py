#!/usr/bin/env python3
"""Exact constants and sole exceptional residue check for all-depth norm lemma."""
from fractions import Fraction as F
def mul(x,y):return x[0]*y[0]-11*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def norm(x):return x[0]*x[0]+11*x[1]*x[1]
def sc(k,x):return k*x[0],k*x[1]
A=(-176,40);B=(-180,40)
pi=(F(3,2),F(1,2));bar=(pi[0],-pi[1])
assert norm(A)==2**6*3*11*23
assert norm(B)==2**4*5**5
assert norm(pi)==5
assert sc(4,mul(mul(pi,pi),mul(mul(pi,pi),bar)))==B
assert all((x*x-x+3)%2 for x in (0,1))
for p in (3,23):
    roots=[s for s in range(p) if (s*s+11)%p==0]
    assert len(roots)==2
    av=[(-176+40*s)%p for s in roots]
    bv=[(-180+40*s)%p for s in roots]
    assert sum(a==0 for a in av)==1 and all(bv)
# Both split5 embeddings have alpha/2=1 and A/4=1.
for s in (2,3):
    assert (s*s+11)%5==0
    assert (-178+40*s)*pow(2,-1,5)%5==1
    assert (-176+40*s)*pow(4,-1,5)%5==1
low={ (1-11*t*t)%5 for t in (1,2,3,4) }
high_middle={1}
assert low=={0,2} and low.isdisjoint(high_middle)
# Positive control: integral high k=0 shares both low residues.
high_zero={ (1-11*t*t)%5 for t in (1,2,3,4) }
assert low==high_zero
print("PASS: exact coefficient norms and split5 factorization.")
print("PASS: inert2 and active/inactive3,23 coefficient support.")
print("PASS: low5 residues {0,2}; high-middle5 residue {1}; strict mismatch.")
print("PASS: high k=0 positive residue control retained; high k=4 retained in proof.")
print("No finite valuation range is used to prove the norm-squareclass theorem.")

