import runpy
from pathlib import Path
base=Path(__file__).parent
fixed=runpy.run_path(str(base/'verify_fixed.py'))
globals().update(runpy.run_path(str(base/'verify_family.py')))
a0=fixed["a6"]
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

P,Q = F[-2:]
masks = (0,15,480,491,497,499)
required = F[1:]
assert F == (73,1181,29,5501,53,P,Q)

def div(n,d):
    q,r = divmod(n,d)
    assert r == 0
    return q

def sha(n):
    return sha256(format(n,"x").encode()).hexdigest()

assert sha(a0)=="b39521a605fbc7b9dc221a01c1e364462bdaa985a10b02f74a3cdc9f18c247d5"
b0 = div(A,a0)
assert a0%19==b0%19==0 and a0%361 and b0%361
av = (5,7,37,103,137,229,409,433,613,919,1021,1597,1871,2161,2281,
      2851,3877,12853,15121,27361,30091,31769,34511,54163,68477,78031)
bv = (41,109,307,457,647,757,761,2053,3079,3673,6481,7753,8209,13339,
      17443,19441,19927,25309,28729,53923,61561,139537,248749,279073,
      302329,363889)
assert a0%prod(av)==b0%prod(bv)==0
assert gcd(prod(av),prod(bv))==1
assert gcd(prod(av)*prod(bv),2*3*13*19*73*P*Q)==1
assert all(gcd(x,y)==1 for seq in (av,bv)
           for i,x in enumerate(seq) for y in seq[:i])

sections = {}
for m in masks:
    ell,d = word(m)
    e = div(S,d)
    R = 169*d*d+e*e
    W = 26*V-R
    delta = isqrt(W*W-676*A*A)
    L,H = isqrt((W-delta-1)//338)+1,isqrt((W+delta)//338)
    assert R%128==26 and 8*e*pow(b0,-1,13)%13==12

    # Menus for (v/u)^2. At a hard prime one coefficient vanishes.
    roots = {}
    for p in required:
        j = F.index(p)+1
        assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
                   for i,t in enumerate(E,1))
        c,g = 169*(a0%p)**2%p,(b0%p)**2%p
        if c and g:
            roots[p] = {r*r%p for r in range(1,p)
                        if (c*pow(r,-2,p)+g*r*r+R)%p
                           in (26%p,(-26)%p)}
        else:
            assert bool(c) != bool(g)
            z = set()
            for sign in (-26,26):
                t = (sign-R)%p
                if t:
                    x = t*pow(g,-1,p)%p if g else c*pow(t,-1,p)%p
                    if pow(x,(p-1)//2,p)==1:
                        z.add(x)
            roots[p] = z
    sections[m] = d,e,R,L,H,roots

for p in (P,Q):
    assert len({(s-R)%p for _,_,R,_,_,_ in sections.values()
                for s in (-26,26)})==12

def selected(seq,code):
    while code:
        bit = code&-code
        yield seq[bit.bit_length()-1]
        code -= bit

def check(m,u,v):
    d,e,R,L,H,_ = sections[m]
    a = div(a0*u,v)
    b = div(A,a)
    assert L<=a<=H and (a%19 or a%361==0)
    x = div(3*b+2*e-13*(3*a+2*d),26)
    y = div(-2*b+3*e-13*(-2*a+3*d),26)
    U = B+2*(x*x+y*y)
    z = ((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
    assert [2*(r*r+s*s) for r,s in z]==[U-B,U-C,U+C,U+B]
    def normpair(i,j):
        r,s = z[i]
        t,w = z[j]
        return 4*((r*t-s*w)**2+(r*w+s*t)**2)
    assert (normpair(0,3),normpair(1,2))==(U*U-B*B,U*U-C*C)
    assert 26*U==169*a*a+b*b+R and B<U<=V and (U%64,U%3)==(27,2)
    rows = []
    for j,p in enumerate(F,1):
        vals = [(U*U-pow(3,t,p*p))%(p*p) for t in E]
        if all(z and (z%p==0)==bool((i&j).bit_count()%2)
               for i,z in enumerate(vals,1)):
            rows.append(p)
    inert = all((U*U-pow(3,t,p))%p for p in I for t in E)
    return U,tuple(rows),inert

for m,k,c,d,tag in ((497,2,10106430,19705846,272944667),
                    (15,0,21802645,56464201,908399387)):
    u = (19 if k==2 else 1)*prod(selected(bv,c))
    v = (19 if k==0 else 1)*prod(selected(av,d))
    U,rows,inert = check(m,u,v)
    assert (U%2**32,rows,inert)==(tag,(29,P,Q),True)
    print("physical",m,k,tag,U%29**2,U%P**2,U%Q**2)


print("PASS hard-row target sets disjoint and both literal integer controls")
