"""Here: python3 -I -B -S code/overlap.py | cmp - code/receipts/overlap.txt"""
from fractions import Fraction as F
from math import prod,gcd,lcm,factorial,isqrt
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
from itertools import product,combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors,fac,logbounds
from anglealgebra import I,pieces
from linechoice import gamma16,direction

def constants():
    for a in (2**30,2**44,10**24):
        l,h=logbounds(a)
        assert l-logbounds(16)[1]>=16
        assert 32*h*h/a<F(1,1000) and 4*h/a<F(1,10**6)
        y=a**8
        assert (a//2)**12>y*factorial(12)
        x=2*y*y
        r=1+F(4*a,x)
        assert r*(F(1,a)*(1+F(1,a**4))+4*h/a**6+(1+F(1,a**4))*32*h*h/a**3)<=F(1,a)+F(1,100*a*a)
        assert r*2*(1+F(1,a**4))/(a-4*h)**2<F(201,100*a*a)
        assert 260+12*y*(a+2)+4*a**4*(a+14)<F(x,2*a*a)
        assert x//(a*a)>100*a>2*a+6+40*(a+2)
        assert F(a+2,x)<F(249,2000)
    count=0
    for i in range(101):
        beta=F(i,100);l=1-beta;rho=(1+l)/2
        P=l/(1+l);R=1/(1+l)
        assert 2*rho*P==l and 2*rho*R==1
        m100=2**(200-i)*F((200-i)**(200-i),(100-i)**(100-i)*100**100)
        assert 2**(200-i)<=m100<=4**(200-i)
        count+=1
    print("constants and beta grid",count,"PASS")

def local():
    checks=0
    for l in fk.primes_upto(211):
        if l==2:continue
        S=F(9,8)
        assert S**8<=l
        # Positive weights with S standing for l^s. Tests do not use real logs.
        for a in range(1,9):
            G=1+2*sum(S**(-i) for i in range(1,a+1))
            for h in range(a+1):
                A=sum(S**i*S**(-2*max(0,i-h)) for i in range(a+1))
                assert A<=S**h*G
                assert sum(S**i for i in range(a+1))<=S**a*G
                assert sum(pieces(l**i)[0]*I(l**i)/l**i/(1+(I(l)-1)/l if i else 1)
                           for i in range(h+1))==pieces(l**h)[2]
                checks+=1
    assert 6*F(5,3)+4*F(2,5)*F(5,3)**2<=26
    print("local powers and (1110)",checks,"PASS")

def small():
    num=0;expansions=0
    for q in (5,7,11,13,17,19,23):
        ds=[d for d in range(3,1300,2) if max(fac(d))==q]
        def low(d):
            while d%q==0:d//=q
            return d
        r={d:low(d) for d in ds}
        ps=[l for l in fk.primes_upto(q-1) if l>2]
        def S(n):return F(9,8)**sum(fac(n).values())
        def Z(l):return 1+I(l)*S(l)/(l-S(l))
        Z0=prod(Z(l) for l in ps)/F(q-1)
        for trial in range(2):
            U=defaultdict(F);blocks=defaultdict(F);ref=defaultdict(F);n0=defaultdict(F);n1=defaultdict(F)
            coarse=F(0)
            for d in ds:
                y=r[d];z=I(y)/d
                b=max(1,gcd(y,3*5*7 if trial else d//q))
                ks=prod(1+2*sum(S(l)**(-i) for i in range(1,h+1)) for l,h in fac(y).items())
                coarse+=z*ks*S(b)/S(y)
                for u in divisors(y):
                    n=y//u;f=S(gcd(u,b))/S(u)
                    U[u]+=z*f
                    v=S(n)*I(n)/((d//y)*n)
                    n0[u]+=v
                    n1[u]+=z*S(n)
                    blocks[u]+=(z*f)**2/v
                    ref[u]+=z*f*f/S(n)
                    expansions+=1
            # (2419) and (2427), independently truncated positive and infinite geometric sums.
            act=raw=fine=F(0)
            for u,b in U.items():
                j=pieces(u)[0]
                L=I(u)/u/prod((1+(I(l)-1)*S(l)/l for l in fac(u)),start=F(1))
                assert n0[u]<=Z0 and n1[u]<=Z0*L
                act+=j*b*b
                raw+=j*blocks[u]
                fine+=j*L*ref[u]
                num+=1
            assert act<=Z0*raw<=Z0*coarse
            assert act<=Z0*fine<=Z0*coarse
    print("finite Cauchy cells and summands",num,expansions,"PASS")

def common(p,t,D,r):
    cnt=Counter();b=1
    for l,j in fac(r).items():
        for i in range(1,j+1):
            d=l**i
            x=pow(9,D//d,p);y=pow(25,D//d,p)
            a=pow(9,D//d,t);w=pow(25,D//d,t)
            if pow(y,d//l,p)==1:x,y,a,w=y,x,w,a
            assert pow(y,d//l,p)!=1
            # List possible representatives of the first line at this small layer.
            cand=0;v=1
            while v!=x:
                cand+=1;v=v*y%p
                assert cand<d
            same=pow(w,cand,t)==a
            if i<=2:
                assert same==(direction(p,D,d,cnt)==direction(t,D,d,cnt))
            if not same:break
            b*=l
    return b,cnt["direct"]

def truepairs():
    src=Path('.work/selplus_4096_3_13.rows.csv')
    digest=Path('code/receipts/selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    assert sha256(src.read_bytes()).hexdigest()==digest
    tab=defaultdict(list)
    for line in src.open():
        p,q,h,g=map(int,line.split(','))
        assert 10**7<p<=2**43 and q<=31
        D=lcm(h,g)
        tab[D].append((p,q,h,g))
    print("rows by multiplicity",sorted(Counter(map(len,tab.values())).items()))
    assert min(tab)==107415 and sum(len(arr) for d,arr in tab.items() if d<=300001)==3
    hist=defaultdict(Counter)
    c=0
    for D,arr in sorted(tab.items()):
        for (p,q,h,g),(t,z,H,G) in combinations(arr,2):
            assert p!=t and q==z and D>300001
            r=D
            while r%q==0:r//=q
            b,m=common(p,t,D,r);c+=m
            assert r%b==0
            K=(D//gcd(h,g))*(D//gcd(H,G))
            V=gamma16(D,h,g)*gamma16(D,H,G)
            assert V*V<=K*256**2
            # (E^249) before taking the minimum with r^249.
            if r==b or K*256**2>=2**12*V**2:
                assert r<2**42 and 12*1000>42*249
                W=F(r**249)
            else:W=min(F(r**249),b**249*F(K*256**2,V**2)**1000)
            def choose(e,Q):
                # Count multiples of one eighth, including 0.
                return sum(Q**8>=D**(e*i) for i in range(8))
            for k in ("all","late" if min(p,t)>2**41 else "early" if max(p,t)<=2**41 else "cross"):
                hist[k]["pairs"]+=1
                hist[k]["prime"]+=int(b>1)
                hist[k]["same"]+=int(b==r)
                hist[k]["fullAxes"]+=int(K==1)
                hist[k]["B",choose(1,b)]+=1
                hist[k]["E",choose(249,W)]+=1
    for key in ("all","early","cross","late"):
        d=hist[key]
        print(key,*[d[h] for h in ("pairs","prime","same","fullAxes")],"b",*[d["B",i] for i in range(1,9)],"E",*[d["E",i] for i in range(1,9)])
    assert hist["all"]["pairs"]==1782
    print("small layers crosschecked",c,"PASS")

if __name__=="__main__":
    constants();local();small();truepairs();print("PASS")
