from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm
from runpy import run_path

with redirect_stdout(StringIO()):
    v = run_path("sources/pr-213/verify_nine.py")
R,M = v["R"],v["M"]
assert (2*R)%7==0 and (2*R)%5!=0

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

def roots(a,p):
    assert p%4==3
    b=pow(a%p,(p+1)//4,p)
    if (b*b-a)%p:
        assert pow(a%p,(p-1)//2,p)==p-1
        return set()
    return {b,(-b)%p}

def branches(p,theta,s):
    assert (theta*theta-250)%p==0 and (s*s+11)%p==0
    outputs = []
    for sign in (1,-1):
        u2=(-44+sign*10*s)%p
        branch = []
        for u,V in product(roots(u2,p),roots(u2-1,p)):
            Z=V*pow(theta,-1,p)%p
            assert (u*u-250*Z*Z)%p==1 and (100*Z**4+36*Z*Z+5)%p==0
            branch.append((u,Z,(u+V)%p))
        assert len(set(branch)) in (0,4)
        outputs.append(branch)
    assert len(set(outputs[0]+outputs[1]))==sum(map(len,outputs))
    return outputs

p0=967751
assert prime(p0) and gcd(p0-1,2*M)==350 and p0%8==7
assert (p0-1)%6125==0 and gcd(p0,lcm(8,2*M,625,343)*250*3036*3125*11)==1
theta,s=439796,83456
parts=branches(p0,theta,s)
assert [len(a) for a in parts]==[4,4]
xi=[]
for group,target in zip(parts,((912199,57538),(316544,860485))):
    value, = [a for u,z,a in group if (u,z)==target]
    xi.append(value)
eta=(19+6*theta*pow(5,-1,p0))%p0
assert [[pow(a,(p0-1)//l,p0) for a in xi+[eta]] for l in (5,7)] == [
    [383152,383152,531657],[685,685,685]]
# Independent square-class control at the two distinct primes over 23.
ss=[r for r in range(23) if (r*r+11)%23==0]
assert len(ss)==2
assert {tuple(((-44+sign*10*r)%23)==0 for sign in (1,-1)) for r in ss}=={
    (True,False),(False,True)}
assert 3036%23==0 and 3036%(23*23)!=0 and 3125%23!=0

counts=Counter()
outer=0
for A in range(0,125,5):
    c = 5 if A%25==0 else 10
    f = 1 if A==0 else 2
    root_mult = 2 if A%25==0 else 1
    five_mult = 2 if A==0 else 1
    counts[(2*root_mult,five_mult,root_mult,0)] += 2*f*6*(c-f)
    outer += 6125**2-(6125-c*7)**2
assert counts=={(2,1,1,0):3840,(4,1,2,0):288,(4,2,2,0):48}
assert outer==19189625 and sum(counts.values())==4176
print("Independent same-root combinatorics",sorted(counts.items()),outer,25*6125**2)

p=271847185751
T=22191607
assert prime(p) and prime(T) and (p-1)==12250*T and gcd(p-1,2*M)==350
theta=pow(250,(p+1)//4,p)
s=min(roots(-11,p))
eta=(19+6*theta*pow(5,-1,p))%p
start=pow(eta,10*R,p)
step=pow(eta,10*M,p)
assert step!=1 and pow(step,T,p)==1
out=[]
parts=branches(p,theta,s)
assert sorted(map(len,parts))==[0,4]
for u,z,x in sum(parts,[]):
    y=x*pow(start,-1,p)%p
    if pow(y,(p-1)//350,p)==1:
        out.append((u,z,*[pow(y,e,p) for e in ((p-1)//1750,(p-1)//2450,T)]))
assert sorted(out)==[(146496998237,84270634282,93690417645,3550065613,201643725157),
                     (146496998237,187576551469,1,213040056535,317845921)]
print("Independent whole quartic negative control",list(map(len,parts)),sorted(out))
