"""Independent exhaustive finite arithmetic control on the CRT lemma."""
from fractions import Fraction as F
from math import gcd,lcm
from runpy import run_path
m=run_path('h91_two_row_overlap_digits.py')
def depth(x,p):
    if x==0:
        return 999
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k
for p,q,d,e,roots,up in [(3,13,2,12,[(0,2),(1,5)],[(0,0),(2,6),(5,9)]),
                          (3,19,2,18,[(0,7),(1,4)],[(0,7),(3,11),(5,9)]),
                          (7,13,4,12,[(0,7),(3,4)],[(0,7),(3,11),(7,9)])]:
    g=gcd(d,e)
    s=depth(e,p)
    for pc,qc in ((1,1),(3,1),(3,3)):
        mod=lcm(d*p**pc,e*q**qc)
        by_digit=0
        for a,alpha in roots:
            for b,beta in up:
                if (a-b)%g:
                    continue
                j=depth(b-alpha,p)
                w=m['odd_weight'](p,s,pc) if j>=s else int(j%2==0 and j+1<=pc)
                by_digit+=w*m['odd_weight'](q,cap=qc)*F(g,d*e)
        brute=sum(any(t%d==a and depth(t-alpha,p)%2==0 and depth(t-alpha,p)<pc for a,alpha in roots)
                   and any(t%e==b and depth(t-beta,q)%2==0 and depth(t-beta,q)<qc for b,beta in up)
                   for t in range(mod))
        assert F(brute,mod)==by_digit
print('PASS: exhaustive synthetic two-row CRT with 0, 1 and 2 shared lower-prime lift digits')
