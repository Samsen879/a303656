"""Here: python3 -I -B -S code/closeswap.py | cmp - code/receipts/closeswap.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loghi,loglo
from orbitmatch import div,orbits,units
from moments import fk

R=5;U=9;Z=3;m=R*U
def constants():
    L=10000
    assert loghi(6)<L*F('.007')
    assert loghi(640*L**2)<L*F('.09')
    assert loghi(2*L)<L*F('.01')
    assert loghi(15*L**2)<F(L,80)
    assert F(1,5)-F(1,16)-F(1,80)==F(1,8)
    assert loglo(4)/18-(loghi(6)+1)/128-F(1,64)-F(1,32)>F(1,200)
    assert loghi(2)<F(256,200)
    assert F(2,L)<F(1,80)
    print("supply, layers, weight and prediction slack PASS")

def slope(p,q,choices):
    return [a for a in choices if pow(3,a*((p-1)//q),p)==pow(5,(p-1)//q,p)]
def residue_power(p,a,t):
    return pow(a,(p-1)//t,p)
def pair(p,r,b,eta,d):
    # First position acts by odd powers, exactly as in the small
    # projection of (3068).  Keep the order-3 projection.
    e=next(i for i in range(1,2*m,2) if i%U==1 and i%R==0)
    f=next(i for i in range(1,2*m,2) if i*b%U==eta and i%R==0)
    s,t=pow(3,e,p),pow(5,f,p)
    # At r, replace only 3-primary and 5-primary components.
    k=r-1
    while k%3==0:k//=3
    c=next(1+i*k for i in range(U) if eta*(1+i*k)%U==b)
    k=r-1
    while k%5==0:k//=5
    h=next(h for h in range(2,r) if residue_power(r,h,R)!=1)
    v=pow(h,k,r)
    u=3*v%r;w=pow(5,c,r)*pow(v,d,r)%r
    for q,x,y in ((p,s,t),(r,u,w)):
        for h in (2,Z):
            assert residue_power(q,x,h)==residue_power(q,3,h)
            assert residue_power(q,y,h)==residue_power(q,5,h)
    def read(q,x,y):
        return tuple(pow(pow(x,a,q)*pow(y,b,q),(q-1)//j,q)==1 for _,_,j,a,b in orbits(m))
    A=read(p,3,5);B=read(p,s,t);C=read(r,3,5);D=read(r,u,w)
    assert A!=B and A==D and B==C
    for q in div(m):assert (r-p)%(4*q)==0
    return len(A)

def main():
    A=[];B={z:[] for z in units(U)}
    for i in range(1,66000,2):
        p=2*m*i+1
        if not fk.is_prime(p):continue
        h,g=fk.periods(p);M=p//2
        if M//h%3==0 or M//g%3==0:continue
        b,=slope(p,U,units(U))
        if M//h%5:
            d,=slope(p,R,range(R))
            A.append((p,b,d))
        elif M//g%5==0:
            B[b].append(p)
    cnt=checks=0;maxgap=0;used=set();small=set()
    for p,b,d in A:
        eta=(b+Z)%U
        r=next((q for q in B[eta] if p<q and q not in used and (q-p)**5<p**4),None)
        if r is None:continue
        assert b!=eta and b%Z==eta%Z
        used.add(r)
        checks+=pair(p,r,b,eta,d)
        cnt+=1;maxgap=max(maxgap,r-p);small.add((b,eta))
    assert len(small)==6 and cnt>=20
    print("primes below",2*m*66000+1,"targets",len(A),"supply",sum(map(len,B.values())))
    print("matched changes",cnt,"max gap",maxgap,"slope pairs",len(small),"joint comparisons",checks,"PASS")
if __name__=='__main__':constants();main()
