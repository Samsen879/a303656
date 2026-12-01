from fractions import Fraction as F
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import os

# Recompute the column of exponents from the normalized source bounds.
H=F(1,400)
bc=F(51,100)*(2-F(1,20))+H/2
pa=F(52,100)*(2-F(1,12))+H/2
assert (bc,pa)==(F(3983,4000),F(2395,2400))
assert max(bc,pa)<1-F(1,500)
assert 2*F(52,100)-1+H+F(1,2)<F(2,3)
print("analytic error exponents",bc,pa)

u,v=map(prod,((5279,6947,27271),(5303,6959,27103)))
W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
def merge(a,W,b,m):
    assert gcd(W,m)==1
    return a+W*((b-a)*pow(W,-1,m)%m),W*m
r,mod=merge(*merge(a,W,t,v),s,u)
assert (r,mod)==(79437732488646653921067867092651,695751213980961072501899526205704)
for u,v,s,t in ((u,v,s,t),(v,u,t,s),(11,19,8,245)):
    if gcd(u*v,W)!=1:
        continue
    r,P=merge(*merge(a,W,t,v),s,u)
    j=(a-s)*pow(u,-1,W)%W
    d=(t-s)*pow(W*u,-1,v)%v
    for k in (-13,-1,0,1,5):
        T=r+k
        x=F(T-s,P)-F(d,v)-F(j*pow(v,-1,W),W)
        assert (x-F(T-r,P)).denominator==1
assert 1-2*F(1,100)/F(34,100)>0
print("CRT in opposite order, both reciprocal orientations and signed kernel margin verified")

home=Path.cwd()
os.chdir(home/"sources/2133")
raw=Path("wave247_graph_transfer.py").read_text()
ns={}
exec(raw.split("\ndef crt(x,y):",1)[0],ns)
A,A0,V,N=(ns[x] for x in ("A","A0","V","N"))
P,I,E,active=(ns[x] for x in ("P","I","E","active"))
mod=prod((*P,*I))
ct={}
for tag,c,k,d,R in ns["anchors"]:
    a=c*3**k
    b=A//a
    H=2*V-R
    moves=[]
    for idx,(q,_) in enumerate(active):
        for sign,body in ((1,A0//c),(-1,c)):
            if body%q:
                continue
            h=ns["c4"](q)
            while F(3)**h>q:
                h-=4
            while F(3)**(h+4)<=q:
                h+=4
            ratio=F(q)/F(3)**h
            tests=[ratio,ratio/81]
            fixed=all(A*(r*r+1)>H*r for r in tests)
            if sign<0:
                h,ratio=-h-4,81/ratio
            moves.append((idx,h,ratio,fixed,sign))
    for x,y in combinations(moves,2):
        if x[0]==y[0] or not (x[3] or y[3]):
            continue
        k1=k-x[1]-y[1]-4
        if not 0<k1<N:
            continue
        z=x[2]*y[2]/81
        # Height directly in the original squared divisors, via rational ratios.
        if a*a*z*z+F(b*b)/(z*z)>H:
            continue
        c1=c
        for index,_,_,_,sign in (x,y):
            move=active[index][0]
            c1=c1*move if sign==1 else c1//move
        assert A0%c1==0
        out=(pow(c1,2,mod)*pow(9,k1,mod)+pow(A0//c1,2,mod)*pow(9,N-k1,mod)+R)*pow(2,-1,mod)%mod
        assert all(out%p not in (1,p-1) for p in P)
        bad=any((out*out-pow(3,e,p))%p==0 for p in I for e in E)
        key=(x[3] and y[3],bad)
        ct[key]=ct.get(key,0)+1
assert ct=={(True,False):257,(True,True):434,(False,False):81,(False,True):205}
print("unordered native availability and direct squared-divisor scan",sum(ct.values()),ct[(True,False)]+ct[(False,False)])

# Group constraints implied by the independently pinned local tables.
assert {pow(4,n,5) for n in range(4) if n%2}=={4}
assert {pow(4,n,17)*pow(u,8,17)%17 for n in range(0,8,2) for u in range(1,17)}=={1,16}
assert not {1,16}&{3,6,8,9,10,12,13,15}
print("rational coupling power classes verified")
from functools import reduce
Acoeff=((501228532251972,1005558538971546),(7584175557,1956284379),
        (22030,2214),(73357241204652567645542560,-258332181548692548))
Bcoeff=((6212112102,6849037377),(316809549,354927825),(79153767,161030268))
assert reduce(gcd,(a*a+b*b for a,b in Acoeff))==2
assert reduce(gcd,(a*a+b*b for a,b in Bcoeff))==3**8*7**8
assert reduce(gcd,(x for pair in Bcoeff for x in pair))==3**4*7**4
print("primitive reduction exceptions for B: inert primes 3 and 7, each depth 4")
