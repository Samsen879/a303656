"""Here: python3 -I -B -S code/directions.py"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from resolution import logbounds,fk,fac,divisors

def constants():
    v=10**60
    l,u=logbounds(v)
    assert 138<l<u<139
    # a <=13 L, s<=2 L, T>=V/(20000L)
    assert 200*l*l<v//20000
    assert isqrt(v)>3*(260000*139**2)**2
    assert v//(20000*139)>200*139
    assert 100*v**3<3**(200*138//20)
    assert F(54,v**4)+F(54,3**(200*138//2))<1/F(v**3)
    assert F(10,isqrt(v))<F(1,1000)
    assert F(20,isqrt(v))<F(1,5)
    assert F(3,2)**5>3
    mass=F(7,27)*F(13,25)-F(16,9*v**3)
    assert F(4,3)*mass*F(37,49)**2>F(10249,10**5)
    assert F(1024,189)*(1-F(1,v**3))-F(13,10**6)>F(541797,10**5)
    assert 2*F(46,1000)*(F(1024,189)*(1-F(1,v**3))-F(12,10**6))-F(14,10**5)**2>F(49,100)
    print("spacing, exclusions, prices PASS")

def rows():
    # Work only with the original two local residues and their common projection.
    X=1<<40
    primes=fk.primes_upto(isqrt(X//315)+1)
    used=set()
    for c,D in enumerate((315,945,1575)):
        want={t for t in range(D) if gcd(t,D)==1 and t//3%3==c}
        assert len(want)*3==sum(gcd(t,D)==1 for t in range(D))
        k=(X//(2*D))|1
        while want:
            k+=2
            M=D*k;p=2*M+1
            assert X<p<=2*X
            if k in used or not fk.is_prime(k) or not fk.is_prime(p):continue
            if not all(pow(z,M,p)==1 and all(gcd(pow(z,M//r,p)-1,p)==1
                        for r in (3,5,7,k)) for z in (9,25)):continue
            x=pow(9,k,p);y=pow(25,k,p)
            w=next((t for t in sorted(want) if pow(x,t,p)==y),None)
            if w is None:continue
            assert all(k%r for r in primes if r*r<=k)
            assert fk.is_inert(p) and fk.periods(p)==(M,M)
            used.add(k);want.remove(w)
            E=k*pow(k,-1,2*D)
            A=pow(3,E,p);B=pow(5,E,p)
            assert E%(2*D)==1 and E%k==0
            assert pow(A,D,p)==p-1 and pow(B,D,p)==1
            assert pow(A,2*w,p)==pow(B,2,p)
            yield p,D,k,w,E,A,B

def coverage(tab):
    L=lcm(*(D for _,D,*z in tab));r=L//7
    masks=[0]*(r*r);checks=0
    for p,D,k,t,E,A,B in tab:
        rr=D//7
        sol={pow(B,2*b,p):b for b in range(D)}
        assert len(sol)==D
        for a in range(D):
            b=sol[-pow(A,2*a+1,p)%p]
            assert (2*a+1-2*t*b)%D==0
            checks+=1
            mask=1<<(a%7*7+b%7)
            for i in range(a%rr,r,rr):
                for j in range(b%rr,r,rr):
                    masks[i*r+j]|=mask
    full=0;total=0
    for z,h in enumerate(masks):
        a,b=divmod(z,r)
        if gcd((2*a+1)*b,15)==1:
            assert h.bit_count()==37
            full+=1
        total+=h.bit_count()**2
    assert full==r*r*F(4,9)*F(16,25)
    print('fibre points',checks,'cells',len(masks),'unit pairs',full,
          'Haar cost',F(4*total,3*len(masks)*49**2))

def mixed(tab):
    changed=set();vectors=agree=split=allct=diff=0
    for p,D,k,t,E,A,B in tab:
        M=D*k
        for i in range(-3,4):
            for j in range(-3,4):
                if gcd(i,j)!=1:continue
                vectors+=1
                b=pow(9,i,p)*pow(25,j,p)%p
                proj=pow(A,2*i,p)*pow(B,2*j,p)%p
                assert pow(b,E,p)==proj
                d=D//gcd(D,i+t*j)
                assert pow(proj,d,p)==1 and all(pow(proj,d//l,p)!=1 for l in fac(d))
                dh=d if pow(b,d,p)==1 else d*k
                assert pow(b,dh,p)==1 and all(pow(b,dh//l,p)!=1 for l in fac(dh))
                for v in (1,3,5,7,9,15,D,2*D,D*k,k,3*k):
                    # v divides p-1 for all these v. (Z1) at m=v has
                    # f = vh/gcd(vh,p-1) by the binomial lifting formula (odd vh/g).
                    assert (p-1)%v==0
                    f=v*dh//gcd(v*dh,p-1)
                    fn=v*d//gcd(v*d,p-1)
                    assert pow(p,f,v*dh)==1%(v*dh) and all(pow(p,f//l,v*dh)!=1 for l in fac(f))
                    assert pow(p,fn,v*d)==1%(v*d) and all(pow(p,fn//l,v*d)!=1 for l in fac(fn))
                    assert f%fn==0
                    if gcd(v,k)==1:
                        assert f==fn and pow(b,(p-1)//v,p)==pow(proj,(p-1)//v,p)
                        agree+=1
                    if f!=fn:diff+=1
                    if fn==1<f:
                        assert (v,i,j) not in changed
                        changed.add((v,i,j));split+=1
                    allct+=1
    print("primitive pairs",vectors,"mixed local",allct,"unchanged tests",agree,
          "Euler changes",diff,"split changes",split)

def prune():
    # A smaller exponent grid, with two exclusions for short linear forms.
    # Count separately by the mixed order d, using residues mod 3 and mod 5.
    F0=3;a=3;T=5;W=2;U=5
    Ds=[3**i*5**k*7 for i,k in ((5,5),(8,5),(5,8))]
    def good(t,l):
        return all((x+t*y)%pow(l,b) for b,w in ((a,W),(T,U))
                   for x in range(-w,w+1) for y in range(-w,w+1)
                   if gcd(x,y)==1)
    tot=bad=checks=0
    cells=Counter()
    for c,D in enumerate(Ds):
        H=3**T;K=5**T
        x0=[x for x in range(H) if x%3 and x//(3**a)%F0==c]
        y0=[y for y in range(K) if y%5]
        xs=[x for x in x0 if good(x,3)]
        ys=[y for y in y0 if good(y,5)]
        bad+=len(x0)*len(y0)-len(xs)*len(ys)
        tot+=len(x0)*len(y0)
        assert xs and ys and len(xs)<len(x0) and len(ys)<len(y0)
        for i in range(-U,U+1):
            for j in range(-U,U+1):
                if gcd(i,j)!=1:continue
                L=Counter(gcd(H,i+j*x) for x in xs)
                R=Counter(gcd(K,i+j*y) for y in ys)
                Z=Counter(gcd(7,i+j*z) for z in range(1,7))
                for u,c1 in L.items():
                    for v,c2 in R.items():
                        for w,c3 in Z.items():
                            d=D//(u*v*w)
                            ct=c1*c2*c3*(D//(H*K*7))
                            assert d%15==0
                            if max(abs(i),abs(j))<=W:
                                assert u<3**a and v<5**a
                                cells[i,j,d]+=ct
                                assert cells[i,j,d]<=d//F0
                            checks+=1
    print('screened unit classes',tot,'excluded',bad,'mixed order groups',checks,
          'short order cells',len(cells))

if __name__=='__main__':
    constants();prune()
    r=list(rows())
    h=sha256()
    for u in r:h.update((','.join(map(str,u))+'\n').encode())
    print("labels",len(r),h.hexdigest())
    assert len(r)==432
    coverage(r);mixed(r)
