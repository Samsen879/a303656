from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def source_image(p):
    s=p-1
    actual={}
    for i in range(2*p+1):
        for j in range(2*p+1-i):
            u,a=divmod(i,p)
            v,b=divmod(j,p)
            # Reduced restrictions h1=-x and h2=-p^(s-1)y.
            weight=a+s*b+(s-1)*v
            if weight<s:
                key=(a+u,b+v)
                actual[key]=min(weight,actual.get(key,s))
    assert actual==({(m,0):0 if m<=2 else m-1 for m in range(p)}|{(0,1):s-1,(1,1):s-1})
    return actual

def decode(p,mod,scale,ask):
    pairs=[(ask(i,0),ask(i,1)) for i in range(p)]
    diffs=[(b-a)%mod for a,b in pairs]
    b,c=next((b,c) for b,c in product(range(p),repeat=2) if
             sum(v!=(scale*((b+c*i)%p)) for i,v in enumerate(diffs))<=1)
    a=[]
    for i,(u,v) in enumerate(pairs):
        slope=scale*((b+c*i)%p)
        if (v-slope)%mod==u:
            a.append(u)
        else:
            a.append((ask(i,2)-2*slope)%mod)
    return a,b,c

def exhaustive(p,mod,scale,intr,b,c,errors):
    counts=Counter()
    for bad,error in [(-1,0),*product(range(2*p),errors)]:
        queries=[]
        def ask(i,y):
            result=(intr[i]+scale*((b+c*i)%p)*y+(error if len(queries)==bad else 0))%mod
            assert (i,y) not in queries and i+y<=2*p
            queries.append((i,y))
            return result
        assert decode(p,mod,scale,ask)==(intr,b,c)
        counts[len(queries)]+=1
    return counts

def coding():
    for p in (5,7,11,13):
        source_image(p)
    assert exhaustive(5,5,1,[4,3,0,2,1],2,4,range(1,5))=={10:1,11:40}
    p=5
    mod=625
    scale=125
    intr=[(12+31*i+112*i*i+25*3*i**3+125*2*i**4)%mod for i in range(p)]
    counts=exhaustive(p,mod,scale,intr,2,4,range(1,mod))
    assert counts=={10:1,11:6240}
    # Last-response transcript ambiguity, even when the two y queries repeat.
    classes=[i for i in range(p) for _ in range(2)]
    transcript=[0]*(2*p-1)+[scale]
    j=classes[-1]
    assert sum(x!=0 for x in transcript)==1
    assert sum(x!=(scale if i==j else 0) for x,i in zip(transcript,classes))==1
    p3=[0,1,0]
    assert sum(x!=0 for x in p3)==sum(x!=i for i,x in enumerate(p3))==1
    print("full module up to all 624 nonzero errors per node",sorted(counts.items()),"socle and p=3 ambiguity PASS")

def affine_cells():
    expected=[875,659,443,227,11,1307,1091]
    checks=0
    for a in range(7):
        n0=(11+216*((a-11)*pow(216,-1,7)%7))%1512
        assert n0==expected[a]
        c=4 if a else 6
        labels=[3**(c+6*i)+5**d for i,d in product(range(9),(5,23))]
        assert len(set(labels))==18 and len(list((s,t) for s,t in product(labels,repeat=2) if s!=t))==306
        for label in labels:
            assert (n0-label)%9==0 and ((n0-label)//9)%24==5 and gcd(((n0-label)//9),168)==1
        for s,t in product(labels[:4],repeat=2):
            if s==t:
                continue
            h=(s-t)//9
            C,R=next((u,v) for u,v in product((11,19,23,31,43,47,59,67),repeat=2)
                     if u!=v and gcd(u*v,h)==1)
            pstar=pow(C,-1,168)*((n0-s)//9)%168
            rstar=pow(R,-1,168)*((n0-t)//9)%168
            r20=pow(R,-1,168*C)*(h+C*pstar)%(168*C)
            p0=(R*r20-h)//C
            for j in (-1,0,1,4):
                p,r=p0+168*R*j,r20+168*C*j
                n=s+9*C*p
                assert R*r-C*p==h and n%1512==n0 and n==t+9*R*r
                assert p%168==pstar and r%168==rstar
            assert pstar%4==rstar%4==3
            checks+=1
    assert (5**23-5**5)%81 in (27,54)
    print("seven CRT cells",expected,"actual-affine congruence checks",checks)

def local_reference():
    for ell in (5,13,17,29,37):
        a=F(1,ell)
        clean=[]
        for h in (0,1):
            subtotal=F()
            for C,R in product(range(ell),repeat=2):
                if (C==R==0) or (h==0 and C*R==0):
                    continue
                # Choose a point on R*v-C*u=h and count forbidden j roots.
                u,v=next((u,v) for u,v in product(range(ell),repeat=2) if (R*v-C*u-h)%ell==0)
                nu=sum((u+R*j)%ell==0 or (v+C*j)%ell==0 for j in range(ell))
                assert nu==(1 if C*R*h==0 else 2)
                subtotal+=F(1,ell**2)*(1-nu*a)/(1-a)**2
            clean.append(subtotal)
        assert clean==[1-a,1]
    # Exact exponent bookkeeping in units of 1/1000.
    C=(130+55,135+60)
    R=(220+330,230+340)
    assert C==(185,195) and R==(550,570)
    assert (1000-C[1],1000-C[0])==(805,815)
    assert (1000-R[1],1000-R[0])==(430,450)
    assert (1000-C[1]-R[1],1000-C[0]-R[0])==(235,265)
    assert 4*50<235
    print("split local factors, exponent bounds and endpoint sieve budget PASS")

if __name__=="__main__":
    coding()
    affine_cells()
    local_reference()
