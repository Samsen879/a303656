# Independent (Claude) checks for #208 controls, triage V numbers, and #212 low-prime phase facts.
from fractions import Fraction as Fr
from itertools import product
from math import gcd

def eventual_cycle(A,q):
    seq=[];pos={};x=1%q;i=0
    while x not in pos:
        pos[x]=i;seq.append(x);x=x*A%q;i+=1
    return seq[pos[x]:]
def law(A,B,q):
    ca,cb=eventual_cycle(A,q),eventual_cycle(B,q)
    P=[Fr(0)]*q;w=Fr(1,len(ca)*len(cb))
    for x in ca:
        for y in cb: P[(x+y)%q]+=w
    return P
def nu(q):
    cnt=[0]*q
    for u in range(q):
        for v in range(q): cnt[(u*u+v*v)%q]+=1
    return [Fr(c,q) for c in cnt]
def H(A,B,q):
    P,N=law(A,B,q),nu(q)
    return [sum(P[b]*N[(a-b)%q] for b in range(q)) for a in range(q)]
def norm2(h): return sum(x*x for x in h)/len(h)
def w(d): return 1 if d%2 else (4 if d%4==0 else 0)
def fourier_side(A,B,q):
    # sum_{d|q} w(d) E_d / d^2 with E_d computed directly from primitive characters (cmath-free: via collision sums + Mobius)
    divs=[d for d in range(1,q+1) if q%d==0]
    rho={d:sum(x*x for x in law(A,B,d)) for d in divs}
    E={}
    for d in divs:
        E[d]=d*rho[d]-sum(E[k] for k in divs if d%k==0 and k<d)
    return sum(Fr(w(d),d*d)*E[d] for d in divs)
res={}
for (A,B) in [(3,5),(7,13)]:
    for q in [4,20,24,120]:
        h=H(A,B,q); res[(A,B,q)]=(norm2(h),min(h))
        assert norm2(h)==fourier_side(A,B,q)
    print((A,B),{q:(str(res[(A,B,q)][0]),str(res[(A,B,q)][1])) for q in [4,20,24,120]},
          ' 120-24 increase =',res[(A,B,120)][0]-res[(A,B,24)][0])
# Triage V numbers: ||f20||^2/pi^2=207/200, min f20/pi=4/5, ||f120||^2/pi^2=107/96, min f120/pi=7/15
assert res[(3,5,20)]==(Fr(207,200),Fr(4,5)) and res[(3,5,120)]==(Fr(107,96),Fr(7,15))
# #212 low-prime facts, independent implementation
def kernel(p,e,m):
    M=p**e;c=0
    sq=[x*x%M for x in range(M)]
    from collections import Counter
    C=Counter(sq)
    return Fr(sum(C[x]*C[(m-x)%M] for x in C),M)
assert all(kernel(2,e,m)==2 for e in (3,4,5,6) for m in range(2**e) if m%8 in (1,2))
assert all(kernel(3,e,m)==Fr(4,3) for e in (3,4,5) for m in range(3**e) if m%3 or m%27 in (9,18))
assert all(kernel(p,e,m)>=Fr(p-1,p) for p in (5,13,17,29) for e in (1,2) for m in range(p**e))
# phase choice: for every n mod 216 some (c mod 2, d mod 18) works with residual 1/2 mod 8 and v3 in {0,2}
cnt={}
for n in range(216):
    k=0
    for c,d in product(range(2),range(18)):
        s8=(pow(3,c,8)+pow(5,d,8))%8      # 3^c mod 8 depends on c mod 2 only
        r27=(n-pow(5,d,27))%27            # 3^c = 0 mod 27 in the eventual cycle
        ok8=(n-s8)%8==(1 if n%2 else 2); ok27=(r27%3!=0) or r27 in (9,18)
        k+=ok8 and ok27
    cnt[k]=cnt.get(k,0)+1
print('phase counts per cell:',cnt)
assert min(cnt)>=1 and cnt=={2:72,9:144}
print('coefficient (1/36)*2*(4/3) =',Fr(1,36)*2*Fr(4,3))
