# python3 -I -B -S code/phase_layers.py
"""Exact tests of the phase extraction inequalities, high contact, and 4-adic budget."""
from math import comb, factorial, gcd
from fractions import Fraction as F
from collections import Counter
from itertools import product
C=Counter()
# Validate the elimination of other blocks via rational majorants.
# r indexes degree and s is separation of two radial blocks.
for r,s in product(range(65),range(1,65)):
    lhs=F((26*s*(r+1)*2)**r,factorial(r))
    assert lhs<=(300*s)**r
    assert (300*s)**r * 16**s <= 2**(33*(r+1)*s)
    C['neighbors']+=1
# Contact is read from the low-order binomial coefficients, no floats.
def contact(tab,d):
    for k in range(160):
        c=sum(h*(-1)**a*comb(i*d,a)*comb(j*d,k-l-a)
              for (i,j,l),h in tab.items()
              for a in range(k-l+1))
        if c:return k
    raise AssertionError('raise truncation order')
def test(tab,d,b,B):
    assert all(v for v in tab.values())
    m=max(i+j for i,j,l in tab)
    r=max(l for i,j,l in tab)
    S=sum(abs(v) for v in tab.values())
    assert 1<= B<=m and 4<=b and 300*B*(r+1)*b*b<=d
    # h+ell+ln4 <= ln(4*S*(2*d)^r) <= bit_length <= d*B/(4*b*b)
    assert (4*S*(2*d)**r).bit_length()*4*b*b<=d*B
    T=contact(tab,d)
    assert b*T <=6*m*d
    C['large_d']+=1
    C['maxT']=max(C['maxT'],T)
    C['B>1']+=B>1
    C['r>0']+=r>0
    C['b>=16']+=b>=16
    C['beyond_one']+=S.bit_length()>1+d//3
for d,b,r in product([3**10,3**12,3**14],[4,8,16,32],[0,1,2,4,7]):
    B=min(12,d//(300*b*b*(r+1)))
    if B<1:continue
    for m in [max(B,2),max(B,6),max(B,15)]:
        tab={(m-j,j,l):(-1)**j*comb(m,j)*comb(r,l)
             for j in range(m+1) for l in range(r+1)}
        test(tab,d,b,B)
        assert contact(tab,d)==m
        tab={(i,i,r):(-1)**i*comb(m,i) for i in range(m+1)}
        test(tab,d,b,B)
        assert contact(tab,d)==2*m+r
# The first nonzero layer can have small coefficients and a huge tail.
d=3**11
B=d//4800
tab={(B,0,0):1,(0,B,0):-1,(0,0,0):1<<(d*B//80),(1,0,0):-(1<<(d*B//80))}
test(tab,d,4,B)
assert abs(tab[0,0,0])>2**(d//3)
# Use an exact function polynomial table with d small.
def evaluate(tab,d,n):
    return sum(c*n**l*(1-n)**(i*d)*(1+n)**(j*d) for (i,j,l),c in tab.items())
for d in range(1,63):
    g=gcd((-3)**d-1,5**d-1)
    while g%2==0:g//=2
    for m in (1,2,4,5):
        tab={(m-j,j,0):(-1)**j*comb(m,j) for j in range(m+1)}
        T=contact(tab,d)
        z=evaluate(tab,d,4)
        assert T==m and z and z%(4**T*g**m)==0
        assert abs(z)<=sum(abs(c)*3**(i*d)*5**(j*d) for (i,j,l),c in tab.items())
        C['divisions']+=1
        C['nontrivial']+=g>1
# Dimension calculation and exact kernel in the identity construction.
def one_identity(d,r):
    m=(8*d+r)//(r+1)
    N=m*d+r+1
    L=(r+1)*(m+1)*(m+2)//2
    assert L>=2*N
    B=2**(m*d+L.bit_length()+2)
    assert B**L > (1+B*L*2**(m*d+1))**N
    assert (L*B).bit_length()*(r+1)<=50*d*d
    C['dim']+=1
    if d>8:return
    piv={}
    for e in range(m+1):
        for j,l in product(range(e+1),range(r+1)):
            i=e-j
            row=[F(x**l*(1-x)**(i*d)*(1+x)**(j*d)) for x in range(N)]
            vec={(i,j,l):F(1)}
            for k in range(N):
                x=row[k]
                if not x:continue
                if k not in piv:
                    piv[k]=([y/x for y in row],{k1:t/x for k1,t in vec.items()})
                    break
                base,coeff=piv[k]
                row=[a-x*b for a,b in zip(row,base)]
                for k1,t in coeff.items():vec[k1]=vec.get(k1,F(0))-x*t
            else:
                assert vec[i,j,l] and all(evaluate(vec,d,x)==0 for x in range(N+2))
                C['identities']+=1
                return
    raise AssertionError()
for d in range(1,21):
    for r in range(d):one_identity(d,r)
print(dict(C))
