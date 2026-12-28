"""Here: python3 -I -B -S code/ratioheight.py | cmp - code/receipts/ratioheight.txt"""
from math import comb,gcd,ceil
from functools import cache
from fractions import Fraction as F
from itertools import combinations,product
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
from boxheight import steps,params

def logfloor(t,p):
    assert t>0 and p>1
    h=0
    while p**(h+1)<=t:h+=1
    return h
def narrow(k,U,p):
    return 1+(1+logfloor(k*max(U-1,1),p))//2
@cache
def bound(n,k,q,U,V):
    assert n>0 and k>=1 and q>=k and comb(q,k)>n and U>=1 and V>=1
    r=min(n,2*q-1)
    t=min(r,U)*V
    w=min(r,V)*U
    A=min(U,narrow(k,V,3))
    B=min(V,narrow(k,U,5))
    a=2*(q-1)*min(V,r)+bound(n,k,q,A,V) if A<U else t
    b=2*(q-1)*min(U,r)+bound(n,k,q,U,B) if B<V else w
    return min(U*V,t,w,a,b)
def grid(j,k):
    # Choose spans L3,L5 with both coefficients <=2^L.
    L=(j-2*k*(k+1))//(2*k*k)
    if L<0:return 0,0
    return 1+100*L//317,1+250*L//1161
def size(n,k):
    l=k-1;h=k
    while comb(h,k)<=n:h*=2
    while h-l>1:
        m=(l+h)//2
        if comb(m,k)>n:h=m
        else:l=m
    return h
def best(j,n,limit):
    v=[]
    for k in range(1,limit+1):
        U,V=grid(j,k)
        if not U:break
        q=size(n,k)
        cost=bound(n,k,q,U,V)
        v.append((F(cost,n*U*V),k,q,U,V,cost))
    return min(v)

def translation():
    # Include deliberately larger boxes, to test collisions and the colour map.
    panels=total=hit=duplicates=diffs=roots=sets=0
    for p in fk.inert_primes(7,257):
        h,g=fk.periods(p);n=gcd(h,g);D=h*g//n
        C={pow(9,i,p) for i in range(h)}&{pow(25,i,p) for i in range(g)}
        assert len(C)==n
        for c in product((0,1),repeat=2):
            panels+=1
            cnt=fk.fibre_counts(p,c);v=max(cnt[1:]);z=cnt.index(v,1)
            xs=[3**c[0]*pow(9,i,p)%p for i in range(h)]
            ys=[5**c[1]*pow(25,i,p)%p for i in range(g)]
            R={x*pow(y,-1,p)%p:(x,y) for x in xs for y in ys}
            S={x*pow(y,-1,p)%p for x in xs for y in ys if (x+y)%p==z}
            assert len(R)==D and len(S)==v
            mass=0
            for l,(key,(x,y)) in enumerate(R.items()):
                T={z*pow(y*t,-1,p)%p for t in C}
                U=4;V=3;seen=set();A=[]
                for a,b in product(range(U),range(V)):
                    u=x*pow(9,a,p)%p;w=y*pow(25,b,p)%p
                    k=u*pow(w,-1,p)%p
                    t=(key*9**a+25**b)%p
                    ok=k in S
                    assert ok==(t in T)
                    total+=1
                    if ok:
                        mass+=1;hit+=1
                        duplicates+=int(k in seen)
                        seen.add(k);A.append((a,b,t))
                # Products in the same coset have at most n colours; each
                # polynomial difference vanishes at the empirical shift.
                if l%5 or len(A)<2:continue
                for power in range(1,min(4,len(A))):
                    fam={};polys=[]
                    for B in combinations(A,power):
                        W=[1];m=1
                        for a,b,t in B:
                            m=m*t%p
                            W=[u*25**b+w*9**a for u,w in zip(W+[0],[0]+W)]
                        if m in fam:
                            coeff=[u-w for u,w in zip(W,fam[m])]
                            assert any(coeff)
                            assert sum(x*key**i for i,x in enumerate(coeff))%p==0
                            while not coeff[0]:coeff.pop(0)
                            while not coeff[-1]:coeff.pop()
                            diffs+=1;polys.append(coeff)
                        else:fam[m]=W
                    assert len(fam)<=n
                    if not polys:continue
                    sets+=1
                    d=polys[0]
                    for f in polys[1:]:
                        d=common(d,f)
                        if len(d)==1:break
                    if len(d)>1:
                        roots+=1
                        q=size(n,power)
                        assert len(A)<=bound(n,power,q,U,V)
            assert mass==v*U*V
    print('panels places hits repeated ratios differences systems common',panels,total,hit,duplicates,diffs,sets,roots)
    assert duplicates>0 and roots>0 and sets>roots
def common(f,g):
    a=list(map(F,f));b=list(map(F,g))
    while b:
        while len(a)>=len(b):
            m=a[-1]/b[-1];i=len(a)-len(b)
            for k,x in enumerate(b):a[k+i]-=m*x
            while a and not a[-1]:a.pop()
        a,b=b,a
    return a
def examples():
    for s,t,m in [(56,40,47),(64,48,53),(80,60,65),(128,96,106),(128,96,112),(256,172,211),(512,340,425)]:
        j=1<<s;n=2**t-1
        h=n*(2**m-1);g=n*(2**m+1);D=h*g//n
        assert gcd(h,g)==n and h%2 and g%2
        f,k,q,U,V,cost=best(j,n,2*t)
        assert comb(q,k)>n>=comb(q-1,k)
        assert 2*k*(k+1)+2*k*k*max(F(317*(U-1),100),F(1161*(V-1),250))<=j
        # Ratios to three earlier analytic bounds, in whole powers of two.
        b=F(steps(*params(j)),1)/params(j)[0]/params(j)[1]
        a=F('2.08')**3/(D*n)**2
        k0=4*F('.693')*(max(h,g).bit_length()-1)
        d=F(640000)*k0**6/(n*(F('.694')*j)**2)
        def saving(x):
            return (x.numerator//x.denominator).bit_length()-1
        print('s t m',s,t,m,'k q height',k,q,cost,'bits',
              saving(b/f),saving(a/f**3)//3,saving(d/f),saving(1/f/max(h,g)))
        assert f<d and f<1/max(h,g)
        if (s,t,m)==(128,96,112):
            # Direct gains for m_j in (1537), no need to construct p.
            gain=23520*j*j
            for val,powD in [(F(gain,D),3),(gain*f,3),(gain*b,3),(gain*d,3)]:
                x=val**25*D**powD
                print('log2 direct floor',saving(x)//25)
            print('log2 direct (165) floor',saving((gain**3*a)**25*D**9)//75)
def uniform():
    assert 8**8>20*7**7 and F(5,4)**24>193
    assert 23520*60*304 < 2**29 and 23520<2**18
    assert (2**29*36**6)**50<2**(169*18)  # .338*180
    cnt=0
    for s in list(range(180,241))+[256,512,1024,2048]:
        j=2**s
        for t in sorted(set([ceil(F(3*s,4)),s,13*s//5])):
            n=2**t
            k=t//4+1;q=8*k
            U,V=grid(j,k)
            b=bound(n,k,q,U,V)
            assert b<=304*k*k and 60*U*V*k**4>=j*j
            assert (23520*j*j*b)**250*j**103 <= (n*U*V)**250
            cnt+=1
    print('uniform endpoint tests',cnt)
if __name__=='__main__':
    translation()
    examples()
    uniform()
