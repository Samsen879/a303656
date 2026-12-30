"""Here: python3 -I -B -S code/threechain.py | cmp - code/receipts/threechain.txt"""
from fractions import Fraction as F
from math import ceil,lcm,gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loglo,loghi,ehi

def constants():
    # n above L +/- L^.75.  Let Z be sqrt(L).
    Z=1024
    assert loghi(2**19)+2*loghi(Z)+F(Z,1024)<F(Z,8)
    assert F(1,1024)+F(2,Z)<F(1,8)
    assert F('.36')*F(2,3)**2*F(100,101)>F('.15')
    assert F(32,2**16)<F('.001')
    assert F('.15')-F('.001')-F(1,32)>F('.1')
    assert 1/(2*loghi(3))>F('.31')
    assert 2*F('.301')*F(4,3)/101<F('.008')
    assert F(4,3)*F(1,5)**2>F(1,25)
    assert F(4,3)*F(1,5)**2==F(4,75)
    assert F(4*2,2**16)+F('.6684')<F('.70')
    assert (F('.36')-F('.857')/101-F(15,1024))/F('.365')>F('.92')
    assert loglo(3)>1 and loghi(3)<F('1.1')
    print("prime supply, factor cut, trace change, true and altered fees PASS")

def power(x,C,D):
    assert C%2 and D%2 and gcd(C,D)==1
    u=C*(x*pow(C,-1,D)%D)
    if u%2==0:u+=C*D
    assert u%2==1 and u%C==0 and (u-x)%D==0
    return u

def supply(a,R=5,Z=9):
    D=3**a
    rec={}
    for b in range(20*D+1,60*D,2):
        C=R*b
        if C%3==0:continue
        p=2*C*D+1
        if not fk.is_prime(p):continue
        h,g=fk.periods(p)
        if h%D or g%D or (D*C//h)%R==0:continue
        assert p%12==7 and pow(3,C*D,p)==p-1
        q=pow(9,C,p);v=pow(25,C,p)
        assert pow(q,D,p)==pow(v,D,p)==1
        m=1
        for j in range(D):
            if m==v:break
            m=m*q%p
        assert m==v and j%3
        rec.setdefault(j%Z,[]).append((p,C,j,h,g))
    return rec

def check():
    R,Z=5,9
    bans=[]
    tot=F()
    shadow=F()
    largest=3**6
    seen=[set() for i in range(largest)]
    checks=roots=0
    for a in range(3,7):
        D=3**a
        tab=supply(a,R,Z)
        assert set(tab)=={i for i in range(Z) if i%3}
        n=min(D//12,ceil((F('.3')-tot)*D))
        slack=min(map(len,tab.values()))
        unit=[i for i in range(D) if i%3 and all(i%m!=j for m,j in bans)]
        assert len(unit)==D*(F(2,3)-tot) and len(unit)>=n
        for z in unit[:n]:
            p,C,b,h,g=tab[z%Z].pop()
            u=power(1,C,D)
            v=power(z*pow(b,-1,D)%D,C,D)
            assert u%Z==v%Z==1 and u%R==0
            s,t=pow(3,u,p),pow(5,v,p)
            assert pow(s,D,p)==p-1 and pow(s,2*D//3,p)!=1
            assert pow(t,2,p)==pow(s,2*z,p)
            assert pow(3,2*D*C//R,p)!=1 and pow(s,2*D*C//R,p)==1
            # All y modulo D, x=2a+1, y=2b. Verify unique solution.
            r={(-s*pow(s,2*i,p))%p:i for i in range(D)}
            assert len(r)==D
            for j in range(D):
                i=r[pow(t,2*j,p)]
                assert (2*i+1-2*j*z)%D==0
                roots+=1
            for y in range(largest):
                seen[y].update(range((z*y)%D,largest,D))
            old=lcm(h,g)
            assert old%(R*D)==0
            I=prod(F(4,3) if q<=31 else F(2) for q in fk.factorize(old))
            shadow+=I/old
            checks+=1
            bans.append((D,z))
            tot+=F(1,D)
        print("a",a,"min group supply",slack,"selected",n,"cumulative",tot)
    assert F('.3')<=tot<F('.302')
    hits=sum(len(v) for v in seen)
    hits0=sum(len(v) for y,v in enumerate(seen) if y%3)
    assert F(hits0,largest**2)==F(2,3)*tot
    assert F(4,3)*F(hits,largest**2)**2>F(1,25)
    print("small panel",checks,"root identities",roots,
          "unit-y hits",hits0,"total hits",hits,"all pairs",largest**2,
          "true 1st moment upper x1e6",ceil(shadow*10**6))
    print("small example uses R=5, not the asymptotic R>=101 bound")

if __name__=='__main__':constants();check()
