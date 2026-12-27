"""Here: python3 -I -B -S code/twolevel.py | cmp - code/receipts/twolevel.txt"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod,factorial
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk
q,t=563,487
B=(1,3,13,15)
def I(d):
    return prod(F(4,3) if r<=31 else F(2) for r in fk.factorize(d))
def small():
    assert len(fk.primes_upto(31))==11 and 6**5<3*5**5
    assert sum(F(567,40)**i/factorial(i) for i in range(14))>(1+F(567,2))**2
    assert F(22)-F(819,8)<-80
    assert 6710886*693>4640000*1000
    assert F(2**15-16,14)<2340 and 2340*15*128<4640000
    assert sum(F(15)**i/factorial(i) for i in range(32))>1+4640000//2
    assert 24**14*5<32**14
    assert F(15,28)-F(5,12)+F(1,128)>F('.12')
    assert 13**25*8>14**25 and F(1,84)-F(1,128)>F(1,250)
    assert 399**250*2>400**250 and 32*14*400*2**24000<2**(6710886//250)
    print('constants ok')
def cosets(p,h,e):
    # Enumerate the whole cyclic subgroup and its residue classes.
    # The generator is just for this incidence test, not base 9 or 25.
    for a in range(2,p):
        w=pow(a,(p-1)//h,p)
        if all(pow(w,h//l,p)!=1 for l in fk.factorize(h)):break
    assert fk.order(w,p)==h
    c=[]
    x=1
    for i in range(h):
        c.append((x,i%e))
        x=x*w%p
    assert x==1 and len({x for x,_ in c})==h
    return c
def incidences():
    out=[]
    for b in B:
        p=2*q*t*b+1
        X=1<<(p.bit_length()-1)
        assert fk.is_inert(p) and t**5>X**2 and b**5<X
        for u,v in product((1,3),repeat=2):
            if b%u or b%v:continue
            assert max(u,v)**10<X
            e,f=b//u,b//v
            for swap in (0,1):
                h=(t if swap else q)*e
                g=(q if swap else t)*f
                A=cosets(p,h,(t if swap else 1)*e)
                C=dict(cosets(p,g,(1 if swap else t)*f))
                for z in (0,1,3,p-1,8,34):
                    pairs=[(i,C[(z-x)%p]) for x,i in A if (z-x)%p in C]
                    out.append((b,e,f,swap,z,pairs))
    return out
def checks(rows):
    selfpairs=cross=distinct=0
    for b,e,f,sw,z,U in rows:
        d=lcm(e,f)
        mu=F(len(U),q*t*e*f)
        for L in sorted(set(lcm(*C) for C in product(B,repeat=3))):
            a=e//gcd(L,e)
            c=f//gcd(L,f)
            n=b//gcd(L,b)
            C=Counter((i%gcd(e,L),j%gcd(f,L)) for i,j in U)
            hits=max(C.values(),default=0)
            assert hits**3<=27*q*t*a*c
            # Conditional mean <= bound (594), cubed.
            assert F(hits,q*t*a*c)**3<=F(27,(q*t)**2)*min(1,F(t,n**4))
            selfpairs+=1
        for r,g,k,sv,w,V in rows:
            if r==b and (e,f,sw,z)!=(g,k,sv,w):continue
            d2=lcm(g,k)
            mu2=F(len(V),q*t*g*k)
            x,y=gcd(e,g),gcd(f,k)
            def joint(x,y):
                c=Counter((a%x,h%y) for a,h in U)
                return F(x*y*sum(c[a%x,h%y] for a,h in V),(q*t)**2*e*f*g*k)
            c=I(lcm(d,d2))
            assert c*joint(x,y)<=I(d)*I(d2)*mu*mu2*x*y/I(gcd(d,d2))
            # Common t stays in the same axis only if orientations agree.
            K=joint(x*(t if sw==sv==1 else 1),y*(t if sw==sv==0 else 1))
            n=b//gcd(b,d2)
            assert (2*c*K)**4<=(2*mu2*I(d2)*I(n)/(q*n))**4*t
            cross+=1
            distinct+=int(sw!=sv)
    print('coset targets, hits, (594), ordered pairs, different axes',len(rows),sum(len(row[-1]) for row in rows),selfpairs,cross,distinct)
def multiplicity():
    C=Counter()
    for bs in product(B,repeat=6):
        L=1
        ls=[]
        for b in bs:
            ls.append(b//gcd(L,b))
            L=lcm(L,b)
        assert L==prod(ls)
        C[tuple(ls)]+=1
    def tau(x):return prod(a+1 for a in fk.factorize(x).values())
    for ls,n in C.items():
        assert I(prod(ls))*n<=prod(tau(x)**(6-i) for i,x in enumerate(ls))
    print('tuples, quotient tuples, max multiplicity',sum(C.values()),len(C),max(C.values()))
if __name__=='__main__':
    small()
    checks(incidences())
    multiplicity()
