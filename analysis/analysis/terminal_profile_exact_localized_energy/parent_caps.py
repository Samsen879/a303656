from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod

@cache
def cycle(a,q):
    s,x={},1%q
    while x not in s:
        s[x]=len(s)
        x=x*a%q
    return tuple(s)[s[x]:]

@cache
def law(q):
    return Counter((x+y)%q for x in cycle(3,q) for y in cycle(5,q))

@cache
def norms(q):
    z=Counter(x*x%q for x in range(q))
    out=[0]*q
    for x,u in z.items():
        for y,v in z.items():
            out[(x+y)%q]+=u*v
    return out

@cache
def divisors(q):
    return [d for d in range(1,q+1) if q%d==0]

@cache
def primitive(q):
    p=law(q)
    return F(q*sum(v*v for v in p.values()),sum(p.values())**2)-sum(
        primitive(d) for d in divisors(q)[:-1])

def omitted(p):
    return sum(F(4 if d%4 == 0 else 1,(d*p)**2)*primitive(d*p)
               for d in divisors(216) if d%4!=2)

def profile(r):
    q=216*23*67
    base,left,right=norms(216),norms(23),norms(67)
    stock=[[0]*67 for _ in range(23)]
    for u,n in law(q).items():
        stock[u%23][u%67]+=n*base[(r-u)%216]
    mid=[[sum(left[(a-i)%23]*stock[i][j] for i in range(23))
          for j in range(67)] for a in range(23)]
    den=q*sum(law(q).values())
    return [F(sum(right[(b-j)%67]*v[j] for j in range(67)),den)
            for v in mid for b in range(67)]

def cost(values,p):
    h=sorted(values)
    n=len(h)
    assert F(h.count(0),n)<=p<1
    if F(h.count(0),n)==p:
        return F(0),0
    S=F(0)
    T=F(0)
    for k,v in enumerate(h,1):
        S+=v
        T+=v*v
        if k<=n*p:
            continue
        t=S/(k-n*p)
        if k==n or t<=h[k]:
            assert t>v
            return (t*S-T)/n,k
    raise AssertionError

b=F(730590323972772871,3220063*10**15)
g=F(155940044968311763172,216*3220063*10**15)
E7,E59=omitted(7),omitted(59)
assert (E7,E59)==(F(551,285768),F(3875,679184872))
q0=216*23*67
m=[F(sum(v*norms(216)[(r-a)%216] for a,v in law(216).items()),
     216*sum(law(216).values())) for r in range(216)]
univ=sum(x*x for x in m)*b/(216*(1-b))
assert univ<E7
assert 2*b/216<g
vals=[]
for r in (71,179):
    h=profile(r)
    assert sum(h)/len(h)==m[r]==F(5,6)
    z,k=cost(h,b)
    assert 0<z<=m[r]**2*b/(1-b)
    vals.append(z)
    print(r,min(h),h.count(min(h)),k,z,float(z))
upper=sum(vals)/216
assert upper<E59
P=(7,19,31,11,71,43,127,271,23,67)
assert [next(j for j in range(1,p) if pow(5,18*j,p)==1)
        for p in (43,127,271,23,67)]==[7,7,3,11,11]
ell=F(1,36)*F(1095*10*9,315*1155)*F(8,3)*prod(F(p+1,p) for p in P)
print('coarse-global', univ, E7)
print('two-slice energy', upper, E59)
print('localized sufficient threshold',ell,ell**2*b/(1-b))

def profile59(r):
    p,q=59,216*59
    stock=[0]*p
    for u,n in law(q).items():
        stock[u%p]+=n*norms(216)[(r-u)%216]
    return [F(sum(n*norms(p)[(j-i)%p] for i,n in enumerate(stock)),
              q*sum(law(q).values())) for j in range(p)]

for r in (71,179):
    hv=profile59(r)
    assert sum(hv)/59==F(5,6)
    local=sum((x-F(5,6))**2 for x in hv)/59
    assert local==F(625,169796218)
    assert ell**2*b/(1-b)<local<vals[0]
print('local omitted 59',local)
