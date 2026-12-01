"""Direct CRT norm convolution and exact threshold cost in two slices."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod

@cache
def cycle(a,q):
    x=1
    seen={}
    while x not in seen:
        seen[x]=len(seen)
        x=x*a%q
    return tuple(seen)[seen[x]:]

@cache
def law(q):
    return Counter((x+y)%q for x,y in product(cycle(3,q),cycle(5,q)))

base=216
sq=Counter(x*x%base for x in range(base))
norm=[0]*base
for x,y in product(sq,repeat=2):
    norm[(x+y)%base]+=sq[x]*sq[y]

def base_num(r):
    return sum(n*norm[(r-s)%base] for s,n in law(base).items())

P=[F(base_num(r),base*sum(law(base).values())) for r in range(base)]
assert Counter(P)=={F(7,12):36,F(5,6):72,F(13,12):36,F(4,3):72}

def one(r,p):
    c=law(base*p)
    s=[0]*p
    for k,n in c.items():
        s[k%p]+=n*norm[(r-k)%base]
    t=sum(s)
    den=base*p*sum(c.values())
    out=[F((p+1)*t-p*c,den) for c in s]
    assert sum(out)/p==P[r]
    return sum((x-P[r])**2 for x in out)/p

E7,E59=(sum(one(r,p) for r in range(base))/base for p in (7,59))
assert (E7,E59)==(F(551,285768),F(3875,679184872))
assert [one(r,59) for r in (71,179)]==[F(625,169796218)]*2
b=F(730590323972772871,3220063*10**15)
g=F(155940044968311763172,216*3220063*10**15)
assert 2*b/216<g
coarse=sum(x*x for x in P)*b/(216*(1-b))
assert coarse==F(1594950707264504155,6529350239342928460656)<E7
print("global coarse cost and omitted energy",coarse,E7)

def joint(r):
    p,l=23,67
    q=base*p*l
    c=law(q)
    A=Counter()
    B=Counter()
    C=Counter()
    for s,n in c.items():
        v=n*norm[(r-s)%base]
        i,j=s%p,s%l
        A[i]+=v
        B[j]+=v
        C[i,j]+=v
    t=(p+1)*(l+1)*sum(C.values())
    den=q*sum(c.values())
    return [F(t-p*(l+1)*A[i]-l*(p+1)*B[j]+p*l*C[i,j],den)
            for i,j in product(range(p),range(l))]

def cut(h,p):
    # Inverse survival slope for each value block in increasing order.
    H=Counter(h)
    n=len(h)
    active=0
    mass=F(0)
    for x,y in zip(sorted(H),sorted(H)[1:]+[None]):
        mass+=H[x]*x
        active+=H[x]
        if active<=n*p: continue
        t=mass/(active-n*p)
        if x<t and (y is None or t<=y): break
    else: raise AssertionError("threshold not found")
    z=[max(F(0),1-x/t) for x in h]
    assert sum(z)==n*p
    return sum(x*x*u/(1-u) for x,u in zip(h,z) if x)/n,active,t

costs=[]
for r in (71,179):
    h=joint(r)
    assert len(h)==1541 and sum(h)/len(h)==P[r]==F(5,6)
    assert min(h)==F(456530,559383) and h.count(min(h))==90
    cost,k,t=cut(h,b)
    assert k==99 and cost==F(8580619043945312497040271091,56565033709213294052378457559396)
    costs.append(cost)
    print("slice threshold and cost",r,t,cost,k)
assert sum(costs)/216<E59
rows=(7,19,31,11,71,43,127,271,23,67)
assert base*prod(rows)==1586215633700434968
for p,k in zip(rows[-5:],(7,7,3,11,11)):
    assert next(i for i in range(1,p) if pow(5,18*i,p)==1)==k
    if p in (23,67):
        assert next(i for i in range(1,p) if pow(5,18*105*i,p)==1)==11
ell=F(1,36)*F(1095*10*9,315*1155)*F(8,3)*prod(F(p+1,p) for p in rows)
assert ell*ell*b/(1-b)<F(625,169796218)<costs[0]
print("fine two-slice cost upper, global omitted lower, zero mass",sum(costs)/216,E59,2*b/216)
print("localized cost floor and energy floor",ell*ell*b/(1-b),one(71,59))

# Every eligible frozen phase has positive low kernel, and on the
# worst slices the kernel is exactly 8/3.
for r in range(base):
    low=[]
    for c,d in product(range(2),range(18)):
        n8=(r-pow(3,c,8)-pow(5,d,8))%8
        n27=(r-pow(5,d,27))%27
        if n8 in (0,1,2,4,5) and (n27%3 or n27 in (9,18)):
            low.append(F(norm[((n27-n8)*pow(8,-1,27)%27)*8+n8],base))
    assert low and min(low)>0
    if r in (71,179):
        assert set(low)=={F(8,3)}
for p in rows[:5]:
    assert pow(3,2*315,p)==pow(5,18*5,p)==1
for p in rows[5:8]:
    assert pow(3,2*315,p)==1
print("all 216 frozen low-phase eligibility cells and physical base periods checked")
