from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from hashlib import sha256

grid=10**18
x=2**98
z=x//16
w=1
hi=z
while hi-w>1:
    mid=(w+hi)//2
    if mid**5<=z**4:
        w=mid
    else:
        hi=mid
assert w**5<=z**4<(w+1)**5
q=(104*(z+w)+F(55*x,2))/69
assert F(x,2)-q>230 and x-2*q>230 and x-q>70
assert F(x,32)>100+10*2**33+220
assert z>=2**90 and F(69,100)*94>=64 and w>=isqrt(z)
assert F(51,10)**4*F(11*x,190)**7>(F(11,10)*10**12)**14
assert F(123,10)**2>F(51,50)*F(23,20)*128
C=F(2*x,3)
phi=F(193,100)*F(25*94,36)*(F(25,3)/C+F(1475,216)/C**2)
assert phi<F(1,16)
r=(24*(F(909,10*isqrt(isqrt(x**3)))+F(5,w)+F(5,4*z))+F(3936,25*z))*F(2500,24649)
r+=(20000*(1+F(25*98,18))+512)/C
eps=F(1,2**220)
beta=F(271772074279126736580-759407019371064967,10**24-291803558458345998)
top=F(8,225)*F(23,4)*beta/F(123,10)
for t,total in ((F(75,2**24),1316705246),(top,1300309350)):
    assert t<=top
    f=1+F(1,grid)
    sq=grid*f*(r+phi+3*eps)/t**2
    scale=2*grid*f/t
    extra=sq+3*eps*scale
    rad=F(225,10**6)*phi
    assert 0<(total-1-extra)/scale and ((total-1-extra)/scale)**2<rad<((total-extra)/scale)**2
    sq_up=-(-sq.numerator//sq.denominator)
    print("ledger",total,sq_up,876159341-sq_up)
assert F(45320038,469470048)<F(966,10000)

def profile(q, left, right):
    counts=[0]*q
    squared=[]
    for x in range(q):
        squared.append(x*x%q)
    for a in left:
        for b in right:
            for u in squared:
                for v in squared:
                    counts[(a+b+u+v)%q]+=1
    return [F(v,q*len(left)*len(right)) for v in counts]

def cycles(b,q):
    out=[]
    n=1
    while n not in out:
        out.append(n)
        n=n*b%q
    return out[out.index(n):]

def powers(b,limit):
    out=[]
    n=1
    while n<=limit:
        out.append(n)
        n*=b
    return out

def pos(x):
    return max(0,x)

for X, a, b in [(F(61,2),F(1,1764),F(182501,651085344)),
                 (F(201,2),-F(1,5292),-F(243973,1953256032))]:
    values=[]
    hist={}
    for q in (7,91):
        H=profile(q,cycles(3,q),cycles(5,q))
        J=profile(q,powers(3,X/4),powers(5,X/4))
        hist[q]=H,J
        values.append(sum((j-h)*pos(1-h) for j,h in zip(J,H))/q)
    assert values==[a,b]
    H,J=hist[91]
    H0,J0=hist[7]
    for c,h0 in enumerate(H0):
        row=H[c::7]
        assert sum(row)/13==h0 and sum(J[c::7])/13==J0[c]
        gap=sum(pos(1-h) for h in row)/13-pos(1-h0)
        assert 0<=gap<=sum(abs(h-h0) for h in row)/26
    print("conditional Jensen and signed modes",*values)

paths=[Path("sources")/p/"wave242_opp.py" for p in ("2107","2112")]
assert paths[0].read_bytes()==paths[1].read_bytes()
assert sha256(paths[0].read_bytes()).hexdigest()=="6c1aba2f5f73423c35024e587f3571ee2b580cfc201c5c102655d0d74f73bdb4"
# Stock labels from the independently checked source, with new ratio and allocation tests.
indices=(17,11,16,11,14,10,13,17)
pairs=[(i,j) for i,j in combinations(indices,2) if i!=j]
assert len(pairs)==26 and len({tuple(sorted(p)) for p in pairs})==15
for q, rho_candidates in [(40801,(-10,)),(651169,(-12,))]:
    possible=[k for k in range(-24,0,2) if F(5,17)<F(q,3**(-k))<F(17,5)]
    assert tuple(possible)==rho_candidates
assert sum((22256,-22248,-22244,22234))==-2
assert sum((22258,-22248,-22246,22236))==0
assert 52*14*786432==572522496
print("shared stock hash, quartet phase displacements and allocation counts verified")

# Independent CRT reconstruction by separating conjugate embeddings.
def residues(c,d,p,i):
    return ((c[0]+i*c[1])%p,(d[0]+i*d[1])%p)
def reconstruct(plus,minus,p,i):
    return ((plus+minus)*pow(2,-1,p)%p,(plus-minus)*pow(2*i,-1,p)%p)
lift=next(i for i in range(2,125,5) if (i*i+1)%125==0)
for c,d in [((68877,24750),(75002,33750)),((7252,69375),(30377,23125))]:
    for p,i,plus,minus in [(125,lift,(2,2),(2,2)),(17,4,(2,1),(1,12))]:
        assert residues(c,d,p,i)==plus and residues(c,d,p,-i)==minus
        assert reconstruct(plus[0],minus[0],p,i)==tuple(j%p for j in c)
        assert reconstruct(plus[1],minus[1],p,i)==tuple(j%p for j in d)
assert residues((68877,24750),(75002,33750),37,6)==(2,2)
assert residues((68877,24750),(75002,33750),37,-6)==(1,4)
assert residues((7252,69375),(30377,23125),37,6)==(0,0)
print("independent split CRT controls verified")
