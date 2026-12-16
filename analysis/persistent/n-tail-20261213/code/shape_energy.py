# Here: python3 -I -B -S code/shape_energy.py
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import gcd,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log, lift
c=Counter()

def det(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def times(i,a):return (i*a[0],i*a[1])
def plus(a,b):return (a[0]+b[0],a[1]+b[1])

def geometry(X,g,h):
    T=[sub(v,w) for v,w in combinations(X,2)]
    s=abs(det(g,h))
    assert s and gcd(*(det(v,w) for v,w in combinations(T,2)))==s
    u=max(T,key=lambda v:dot(v,v))
    l=dot(u,u)
    b=max(abs(det(v,w)) for v,w in combinations(T,2))
    d=max(map(sum,X))
    assert b%s==0
    def scalar(a,z):
        return dot(u,a)*dot(u,z)*b*b+det(u,a)*det(u,z)*l*l
    for _ in range(100):
        if scalar(g,g)>scalar(h,h):g,h=h,g
        if 2*abs(scalar(g,h))<=scalar(g,g):break
        k=round(Q(scalar(g,h),scalar(g,g)))
        h=sub(h,times(k,g))
    else:raise AssertionError
    a0=max(abs(det(t,h)) for t in T)
    b0=max(abs(det(g,t)) for t in T)
    assert a0%s==b0%s==0 and abs(det(g,h))==s
    assert max(a0,b0)<=3*d*s and a0*b0<=3*b*s
    for z in T:
        i,j=det(z,h)//det(g,h),det(g,z)//det(g,h)
        assert plus(times(i,g),times(j,h))==z
    c['lattices']+=1;c['nontrivial']+=s>1
    c['thin']+=b*8<d*d
    c['large slope']+=abs(g[1])>10 or abs(h[1])>10
    return a0//s,b0//s

def fourier(v,w,C):
    # C-X^v-X^w, C>2. Sum both signs for each term in log.
    a,b=[max(x,y) for x,y in zip(v,w)]
    d=max(a,b);t=log(C)+1+log(2*d)
    r=1-Q(1,2*d)
    E=Q(0);A=Q(0);f={}
    for l in range(1,25):
        for i in range(l+1):
            x,y=plus(times(i,v),times(l-i,w))
            u=Q(comb(l,i),2*l*C**l)
            E+=2*u*u*(Q(x,a)*(1-Q(1,2*a))**x+Q(y,b)*(1-Q(1,2*b))**y)
            m=gcd(x,y);R=max(x,y)//m
            A+=4*max(x,y)*r**max(x,y)*u*u
            k=(x//m,y//m)
            assert (k,m) not in f
            f[k,m]=u
    assert lift(E)<2*t
    assert lift(A)<4*d*t
    for k in set(k for k,m in f):
        R=max(k);G=[(m,u) for (j,m),u in f.items() if k==j]
        partial=sum(2*u*r**(R*m) for m,u in G)
        assert R*partial**2<=sum(r**(R*m)/m for m,u in G)*sum(4*R*m*r**(R*m)*u*u for m,u in G)
        c['rays']+=1
    c['terms']+=2*len(f)
    c['fourier']+=1

def cyclo():
    vec=[(i,j) for i in range(1,8) for j in range(1,7) if gcd(i,j)==1]
    for t in [1,3,6,9,13,len(vec)]:
        P={(0,0):1}
        for i,j in vec[:t]:
            Z=Counter()
            for z,v in P.items():
                Z[plus(z,(i,0))]+=v
                Z[plus(z,(0,j))]-=v
            P={z:v for z,v in Z.items() if v}
        a,b=map(max,zip(*P));d=max(a,b);J=log(2*d)
        T=J+1
        # Specialization of each primitive binomial gives sup log 2.
        assert sum(max(z) for z in vec[:t])*(log(2)-Q(1,2))*(log(2)-Q(1,2))<4*d*T*J
        L=log(sum(map(abs,P.values())))
        assert L*L*L<512*a*b*T
        assert t**3<256**3*a*b*T
        c['products']+=1

def main():
    for v,w in combinations([(0,1),(1,0),(2,1),(2,3),(9,1),(11,5),(1,8)],2):
        if det(v,w):
            fourier(v,w,3)
            fourier(v,w,6)
    for g,h in combinations([(0,1),(1,0),(1,1),(1,2),(2,3),(5,4),(8,3),(9,1),(1,24),(1,51),(51,52)],2):
        if not det(g,h):continue
        for i,j in product([1,4,33,123],[1,5,11]):
            X=list(set([(0,0),g,h,times(i,g),times(j,h),plus(times(i,g),times(j,h))]))
            geometry(X,g,h)
    cyclo()
    for a,b,A in product([1,2,7,21],[1,3,5,13],[1,3,7]):
        # Lower Riemann sum for an exponential integral, majorized by the integrated bound.
        E=Q(0)
        for k in range(A+1,20*A+1):
            z=((1+Q(1,a))**k-1)*((1+Q(1,b))**k-1)
            assert z>=Q(k*k,a*b)
            E+=1/z
        assert E<Q(a*b,A)
        c['parameters']+=1
    assert 32*Q(22,7)<128 and Q(8,3)<3
    for K in [3**16,2**26,2**40,2**100]:
        assert 80001<K and 4*768<K
        assert 25+768*(3+3*K)<10000*K
        assert 4*K**16<K**100
        assert 10**6*768*10000*K**16<K**20
        assert 3*10**55*K**26<K**34
        assert K**1000<3**(K//1000) if K==3**16 else K.bit_length()*1000<K//1000
        c['starts']+=1
    print(dict(c))
if __name__=='__main__':main()
