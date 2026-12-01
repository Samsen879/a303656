"""Independent digit, quotient, and reciprocal-torsion arithmetic."""
from ast import Assign, literal_eval, parse
from math import comb, gcd, isqrt, prod
from pathlib import Path

# Use the binomial expansion of the private step at p=23.
L,p=2940465204810,23
step=(p-1)*9*(43*59*127)**2
m=p**3
d=(pow(3,L*step,m)-1)%m
assert d%p==0 and d%p**2
a=pow(3,10,m)
def diff(k):
    return (p-a*(k*d+comb(k,2)*d*d))%m
matched=[j for j in range(p) if diff(j)%p**2==0]
assert matched==[9]
bad=[j for j in range(p) if diff(9+p*j)==0]
assert bad==[16]
assert sum(diff(9+p*j)%p**2==0 and diff(9+p*j)!=0 for j in range(p))==22
print("private digit via binomial expansion",matched,bad)

# Enumerate the parity-restricted order classes and compare with
# the coset criterion after shifting both orientations.
F=(73,1181,29,5501,53,956353,5301533)
E=(20748,45220,13260,184756,15708,20020,12540)
orders=(3,5,7,11,13,17,19)
assert 30*2**36==2061584302080
assert gcd(prod(orders),2)==1
for p,ell in zip(F,orders):
    perms=[pow(9,k,p) for k in range(2*ell)]
    assert len(set(perms))==2*ell and pow(9,2*ell,p)==1
    for side in (-1,1):
        for eta in (0,1):
            for b in (2,3,5,p-1):
                coset=b*b*perms[eta]%p
                members={coset*pow(81,k,p)%p for k in range(ell)}
                for root in perms+[b*b%p,1,0]:
                    if not root:
                        continue
                    assert (root in members)==(pow(root,ell,p)==pow(coset,ell,p))
                phase=[(22610-k if side==-1 else k)%ell for k in range(eta,2*ell,2)]
                assert len(set(phase))==ell
    idx=F.index(p)+1
    assert all((pow(3,e,p)==1)==bool((j&idx).bit_count()%2) for j,e in enumerate(E,1))
print("seven literal quotient orders and common parity validated")

# Compute the reciprocal resultant directly over Z/(2447^2)
# by Sylvester elimination with unit pivots.
cs,=[literal_eval(n.value) for n in parse(Path("sources/2100/verify.py").read_text()).body
     if isinstance(n,Assign) and getattr(n.targets[0],"id",None)=="cs"]
t=5**10
g=[comb(27,k)*t**(27-k)-(comb(20,k)*t**(20-k) if k<=20 else 0) for k in range(28)]
g[0]+=3**540-3**113+7986363
p=2447
m=p*p
a=-g[0]*cs[0]
def recip(q):
    return [c*pow(a,k,m)*pow(q[0],-1,m)%m for k,c in enumerate(q)]
J,G=recip(cs),recip(g)
def resultant(a,b):
    d,e=len(a)-1,len(b)-1
    M=[[0]*i+a+[0]*(e-1-i) for i in range(e)]
    M += [[0]*i+b+[0]*(d-1-i) for i in range(d)]
    det=1
    for k in range(d+e-1):
        i=next(j for j in range(k,d+e) if M[j][k]%p)
        if i!=k:
            det=-det
            M[k],M[i]=M[i],M[k]
        x=M[k][k]
        det=det*x%m
        for i in range(k+1,d+e):
            u=M[i][k]*pow(x,-1,m)%m
            M[i][k:]=[(v-u*w)%m for v,w in zip(M[i][k:],M[k][k:])]
    return det*M[-1][-1]%m
rr=resultant(J,G)
assert rr%p==0 and rr!=0
D=13*17*39929
assert D==(-903)**2+2830**2 and cs[0]//D==isqrt(cs[0]//D)**2
print("reciprocal Sylvester resultant and scalar norm",rr,D)
