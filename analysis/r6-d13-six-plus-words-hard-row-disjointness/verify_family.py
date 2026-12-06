from collections import Counter
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
import json

N = 22610
B,C = 3**92378,3**N
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
F = (73,1181,29,5501,53,956353,5301533)
E = (20748,45220,13260,184756,15708,20020,12540)
I = (7,11,19,23,31,101399)
assert all(all(p%k for k in range(2,isqrt(p)+1)) for p in F+I)

def div(n,d):
    q,r = divmod(n,d)
    assert r == 0
    return q

@cache
def phi(n):
    ds = sorted({k for j in range(1,isqrt(n)+1)
                 if n%j==0 for k in (j,n//j)})
    return div(3**n-1,prod(phi(k) for k in ds[:-1]))

def digest(n):
    return sha256(format(n,"x").encode()).hexdigest()

d = div(3**13*23676985187207678801*
        prod(phi(n) for n in (272,304,816,2448,2736,8208,139536)),
        1155979998277555969873265235621575441*5641553)
e = div(S,d)
D1 = div(e,prod(gcd(e,phi(n)) for n in (2736,139536)))
D1 *= prod(gcd(d,phi(n)) for n in (16,48,5168))
assert S%D1==0 and D1%3**22597==0 and D1%3**22598
core = 244739633*div(D1,gcd(D1,17*193*97*577*769)*3**22597)
h = 22603
D = core*3**h
T = div(S,D)
assert core%3
assert digest(D)=="049f233eb6e2e687eb93caf3ecf4bb521944079f04a34e8c7af99acf21a54b8f"

J = ((304,1,144),(432,-1,144),(912,-1,288),(2736,1,864),
     (5168,-1,2304),(7344,-1,2304),(15504,-1,4608),
     (46512,-1,13824),(139536,1,41472))
for i,(n,s,g) in enumerate(J):
    f = phi(n)
    assert g == sum(gcd(k,n)==1 for k in range(1,n+1))
    assert (T if s==1 else D)%f==0 and f%3
    assert all(gcd(f,phi(k))==1 for k,_,_ in J[:i])
    assert 999*3**g < 1000*f < 1001*3**g
    assert all(f*pow(3,-g,p)%p==1 for p in (13,19,73))
assert 100*999**9>98*1000**9 and 100*1000**9<102*999**9
cap = 26*(V-A)
assert 169*D*D*102**2*98**2+T*T*100**4 < cap*100**2*98**2
assert (D%13,D%19)==(2,5) and A%361==0 and A%19**3
U19 = (169*D*D+T*T)*pow(26,-1,19)%19
assert U19**2%19==11
assert [i for i,t in enumerate(E,1) if pow(3,t,19)==11]==[1,3,5,7]

menus = {}
for j,p in enumerate(F,1):
    assert S%p
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    if A%p:
        menus[p] = {(s-169*w*w-pow((A%p)*pow(w,-1,p),2,p))%p
                    for s in (-26,26) for w in range(1,p)}
    else:
        assert A%(p*p)
        menus[p] = None

def word(mask):
    chosen = [t for i,t in enumerate(J) if mask>>i&1]
    ell = h-sum(s*g for n,s,g in chosen)
    if not 0<ell<N:
        return
    w = core*3**ell
    for n,s,_ in chosen:
        w = w*phi(n) if s==1 else div(w,phi(n))
    return ell,w

ledger,seen = [],set()
for m in range(1<<len(J)):
    result = word(m)
    if result is None:
        continue
    ell,w = result
    assert w not in seen
    seen.add(w)
    w1 = div(S,w)
    R = 169*w*w+w1*w1
    assert R<cap and (w%13,w%19,w%73)==(2,5,D%73)
    bad = tuple(p for p in F if (
        R%p not in menus[p] if menus[p] is not None else
        all(pow((s-R)%p,(p-1)//2,p)!=1 for s in (-26,26))))
    assert 73 in bad
    ledger.append((m,ell,bad))
    if len(bad)==1:
        # One unit-slope root suffices for an exact row modulo p^2.
        # At most four lifts are forbidden by the valuation-one entries.
        for p in F[1:]:
            if A%p:
                g = (A%p)**2
                assert any((169*x*x+g*pow(x,-2,p)+R)%p in
                           (26%p,(-26)%p) and (169*x**4-g)%p
                           for x in range(1,p))
            else:
                assert any(pow((s-R)%p,(p-1)//2,p)==1 for s in (-26,26))

assert Counter(len(b) for _,_,b in ledger)=={1:6,2:25,3:19,4:8,5:1}
assert [m for m,_,b in ledger if len(b)==1]==[0,15,480,491,497,499]
assert next(b for m,_,b in ledger if m==3)==F[:5]
assert sha256(json.dumps(ledger,separators=(",",":")).encode()).hexdigest()==(
    "f1b0cd7b66d3490daca0a5b5f5203bdfda7522020ea9861617c15fe325a3c238")

def controls(a0):
    assert digest(a0)=="b39521a605fbc7b9dc221a01c1e364462bdaa985a10b02f74a3cdc9f18c247d5"
    b0 = div(A,a0)
    _,d3 = word(3)
    e3 = div(S,d3)
    R3 = 169*d3*d3+e3*e3
    for u,v,tag in ((4469,2603,3510504347),(19441,14255,2358305179)):
        assert gcd(u,v)==1 and b0%u==a0%v==0
        a = div(a0*u,v)
        b = div(A,a)
        x = div(3*b+2*e3-13*(3*a+2*d3),26)
        y = div(-2*b+3*e3-13*(-2*a+3*d3),26)
        U = B+2*(x*x+y*y)
        xy = ((x,y),(x+3*a,y-2*a),(x+2*d3,y+3*d3),
              (x+3*a+2*d3,y-2*a+3*d3))
        def normpair(i,j):
            s,t = xy[i]
            c,f = xy[j]
            return 4*((s*c-t*f)**2+(s*f+t*c)**2)
        assert [normpair(0,3),normpair(1,2)]==[U*U-B*B,U*U-C*C]
        assert 26*U==169*a*a+b*b+R3 and B<U<=V
        assert (U%64,U%3,U%2**32)==(27,2,tag)
        rows = []
        for j,p in enumerate(F,1):
            vals = [(U*U-pow(3,t,p*p))%(p*p) for t in E]
            if all(z and (z%p==0)==bool((i&j).bit_count()%2)
                   for i,z in enumerate(vals,1)):
                rows.append(p)
        inert = [(p,i) for p in I for i,t in enumerate(E,1)
                 if (U*U-pow(3,t,p))%p==0]
        assert rows==[]
        if u==4469:
            assert a%19 and inert==[]
        else:
            assert a%19==0 and a%361 and inert==[(19,i) for i in (1,3,5,7)]
        print(tag,10000*(25+U*U)//(25+B*B),rows,inert)
