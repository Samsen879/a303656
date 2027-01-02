"""Here: python3 -I -B -S code/omegac.py | cmp - code/receipts/omegac.txt"""
from fractions import Fraction as F
from itertools import product
from math import prod,lcm,comb,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,mu
from roughorder import ln,B,up
from complement import loglo,loghi,ehi

def const():
    m=2**16
    S=T=0
    for p in fk.primes_upto(m):
        a,b=ln(p)
        S+=up(b,p)
        assert S<=a+F('1.3')*B
        if p>2:T+=up(B,p-1)
    assert F(T,B)<F('2.441')
    u=loglo(m)
    e=F('2.441')-loglo(u)+1/u+F('.45')/(16*u)*(5+4/u)+F(1,m)
    assert e<F('.15') and F('.15')+loghi(2)<F('.85')
    assert F('1.3')/4<F(1,3)
    t=128
    assert t*(1+t//8)**2< F('2.7')**28
    assert 193*32*ehi(F(1,2))<2**14
    assert 448*ehi(F('2.55')+1/(2*loglo(128)))<2**14
    assert 4*loghi(128)<128 and 4*loghi(4)-3<3
    assert F(5*4*2**14,2**63)<F(1,2**44)
    assert F(6,2**44)+F(1,2**55)<F('.000000000000650')
    u=loglo(3)
    assert 2/u+1/u**2<4
    t=1024;L=loghi(t)
    assert 2**44*96*102*t**11*(1+L)**2*(1+3*L)**4<F('2.7')**(t//3)
    assert 2**70*t**3*(1+L)**3*(1+3*L)**4<F('2.7')**(t//2)
    print("prime sum, two sieve tails, rounding, high powers PASS")
    def I(x):
        return 1-x+x*loglo(x)
    for L,E in ((512,(-181,805,-73,205,1115)),(2048,(-50,945,58,336,1245)),
                (65536,(-2,997,106,384,1293))):
        z=(70*loghi(2)+7*loghi(1+L))/L
        R=[F(),I(F(1,L)),min(I(F(1,2)),I(F(3,2))),
           min(I(F(1,4)),I(F(2))),I(F(3))]
        for r,e in zip(R,E):assert (r-z)*1000>=e,(L,r-z,e)
        print("L",L,"exponents x1000",*E)

def masks():
    tests=pairs=0
    family=(2,3,5,7,11)
    x=600
    for D in (3,7,15,55,105):
        exact=[c for c in range(1,x+1) if 2*D*c+1>11 and fk.is_prime(2*D*c+1)]
        for v in (F(0),F(1,3),F(1,2),F(1)):
            avg=prod_avg=0
            for vct in product((0,1),repeat=len(family)):
                price=prod((1-v if on else v for on in vct),start=F(1))
                if not price:continue
                R={p:on+int(2*D%p!=0) for p,on in zip(family,vct)}
                q=[p for p in family if R[p]]
                r=[p for p,on in zip(family,vct) if on]
                bound=29
                ds=[d for d in range(1,bound+1) if mu(d) and set(fac(d))<=set(q)]
                g={d:F(prod(R[p] for p in fac(d)),d) for d in ds}
                h={d:prod((F(R[p],p-R[p]) for p in fac(d)),start=F(1)) for d in ds}
                G=sum(h.values())
                weights={d:sum(h[e]*mu(e//d)*mu(e) for e in ds if e%d==0)/g[d]/G for d in ds}
                assert weights[1]==1 and max(map(abs,weights.values()))<=1
                assert G*sum(weights[d]*weights[e]*g[d]*g[e]/g[gcd(d,e)] for d in ds for e in ds)==1
                J=prod(1-F(R[p],p) for p in family)
                coeff=sum(F(R[p],p) for p in family)
                assert 0<G*J<=1 and coeff>=0
                assert J<=prod((1-F(1,p) for p in family if 2*D%p))*prod(1-F(1,p) for p in r)
                avg+=price*sum(all(c%p for p in r) for c in exact)
                prod_avg+=price*prod(1-F(1,p) for p in r)
                tests+=1;pairs+=len(ds)**2
            assert avg==sum(v**sum(c%p==0 for p in family) for c in exact)
            assert prod_avg==prod(1-(1-v)/p for p in family)
    print("random residue masks",tests,"quadratic terms",pairs,"PASS")

def binomial():
    tests=0
    for u in (3,21,1155,3**6*7*11*13,3*5*7*11*13*17*19*23*29*31):
        p=list(fac(u));k=len(p)
        for r in range(1+3*k//4):
            from itertools import combinations
            a=sum(prod(m)**8<=u**7 for m in combinations(p,r))
            assert a*7>=comb(k,r)
            tests+=1
    print("subset truncations",tests,"PASS")

def axes():
    tests=0
    for d in range(3,1000,2):
        f=fac(d)
        h=[1]
        for p,a in f.items():h=[b*p**j for b in h for j in range(a+1)]
        n=0
        for i,j in product(h,repeat=2):
            if lcm(i,j)!=d:continue
            n+=1;tests+=1
            assert max(i,j)**2>=d and max(i,j)>=max(p**a for p,a in f.items())
            assert min(i,j)**3*max(i,j)<=(i*j)**2
        assert n==prod(2*a+1 for a in f.values())
    w=2802785;D=w*3**1278
    a,b=ln(D)
    t=a//B;U=up(ln(b//B+1)[1],B)
    assert t>=1024 and 3*w<=t**3
    r=2**70*3*w*(1+U)**3*(1+up(ln(w)[1],B))**4
    H=D//r
    assert H*H>=D
    print("axis pairs",tests,"example at D=2802785*3^1278: floor t",t,"lg H lower",H.bit_length()-1)
if __name__=="__main__":
    const();masks();binomial();axes()
