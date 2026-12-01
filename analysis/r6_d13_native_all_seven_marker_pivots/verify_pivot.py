from pathlib import Path
from ast import literal_eval
from array import array
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import re

root = Path(__file__).resolve().parent
assert sha256((root/"axes.json").read_bytes()).hexdigest() == (
    "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88")
assert sha256((root/"verify_axes.py").read_bytes()).hexdigest() == (
    "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364")
src = run_path(str(root/"verify_axes.py"))
B,C,A,S,E,F = (src[k] for k in ("B","C","A","S","E","F"))
phi = cache(src["phi_at_3"])
V = isqrt(2*B*B+25)
P,Q = F[-2:]
pp,oo = (73,P,Q,13),(12,68,76,3)
assert all(pow(3,o,p)==1 and len({pow(3,h,p) for h in range(o)})==o
           for p,o in zip(pp,oo))
assert all((pow(3,e,p)==1)==bool((i&(F.index(p)+1)).bit_count()%2)
           for p in pp[:3] for i,e in enumerate(E,1))

def div(x,y):
    q,r = divmod(x,y)
    assert not r
    return q

orig = [(int(x["a_hex"],16),x["q"]*3**e*prod(phi(j) for j in x["J"]))
        for x,e in zip(src["axes"],(19486,21179))]

stock=[(int(x,16),k) for x,k in literal_eval((root/'compact_stock.txt').read_text())]
from bisect import bisect_left, bisect_right
from collections import defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from runpy import run_path

I = (7,11,19,23,31,101399)
P,Q = F[-2:]
pp = (73,P,Q)
assert sha256(repr([(format(z,"x"),k) for z,k in stock]).encode()).hexdigest() == (
    "15edcf142df14ecae89ec6c454b94c42979592785a1e66dc52c1c8e64185823f")
path = root/"compact_origin_certificate.py"
assert sha256(path.read_bytes()).hexdigest() == (
    "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d")
atoms = run_path(str(path))["atoms"]
assert all(gcd(z,prod(F)*2*3*13)==1 for z,k in atoms+stock if k==1)

def chi(z,p):
    v=pow(z%p,(p-1)//2,p)
    return -1 if v==p-1 else v

assert [(chi(A*pow(13,-1,p),p),chi(S*pow(13,-1,p),p)) for p in F] == [
    (0,-1),(-1,-1),(-1,1),(1,-1),(1,-1),(0,-1),(0,1)]
assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
           for j,p in enumerate(F,1) for i,e in enumerate(E,1))
assert all(len({pow(3,e,p*p) for i,e in enumerate(E,1)
                if (i&j).bit_count()%2})==4 for j,p in enumerate(F,1))
assert all((169*w*w+(S*pow(w,-1,128))**2)%128==26
           for w in range(1,128,2))

def window(Z,W):
    D=isqrt(W*W-676*Z*Z)
    return isqrt((W-D-1)//338)+1,isqrt((W+D)//338)

def part(st,x,y):
    num=[z for z,k in st if k==1 and y%z==0]
    den=[z for z,k in st if k==1 and x%z==0]
    assert len(num)+len(den)==sum(k==1 for z,k in st)
    for n in (0,1,2):
        yield (sorted(prod(t) for t in combinations(num,n)),
               sorted(prod(t) for t in combinations(den,n)))

def Mmod(a,b,u,v,p):
    r=u*pow(v,-1,p)%p
    return (169*(a%p)**2*r*r+(b%p)**2*pow(r,-2,p))%p

@cache
def pow3(h):
    return 3**h

def exps(c,lo,hi):
    h=max(1,(lo.bit_length()-c.bit_length())*63093//100000)
    T=c*pow3(h)
    while T<lo: h+=1; T*=3
    while h>1 and T//3>=lo: h-=1; T//=3
    while h<=22609 and T<=hi:
        yield T
        h+=1; T*=3

a,d=orig[0]
cases=(
    (53,(13,16),(3,36),(1,3),(2,4),19487,997513883,39),
    (53,(6,55),(27,33),(1,3),(10,32),21792,1730508123,49),
    (P,(14,32),(24,28),(5,7),(2,16),19492,4649947,360162),
)
mul=lambda st,idx: prod(st[i][0] for i in idx)
for p,up,down,qp,qm,h,tag,expected in cases:
    aa=div(a*mul(atoms,up),mul(atoms,down)); bb=div(A,aa)
    T=div(div(d,3**19486)*mul(stock,qp),mul(stock,qm))*3**h
    t=div(S,T)
    x=div(3*bb+2*t-13*(3*aa+2*T),26)
    y=div(-2*bb+3*t-13*(-2*aa+3*T),26)
    U=B+2*(x*x+y*y)
    assert 26*U==169*aa*aa+bb*bb+169*T*T+t*t
    Z=((x,y),(x+3*aa,y-2*aa),(x+2*T,y+3*T),(x+3*aa+2*T,y-2*aa+3*T))
    def G(i,j):
        r,s=Z[i]; u,v=Z[j]
        return 2*(r*u-s*v),2*(r*v+s*u)
    g,hp=G(0,3),G(1,2)
    assert [2*(r*r+s*s) for r,s in Z]==[U-B,U-C,U+C,U+B]
    assert [r*r+s*s for r,s in (g,hp)]==[U*U-B*B,U*U-C*C]
    assert tuple(v-u for u,v in zip(g,hp))==(24*aa*T,10*aa*T)
    assert (U%64,U%3,U%2**32)==(27,2,tag) and B<U<=V
    assert all((U*U-pow(3,e,q))%q for q in I for e in E)

    lifted={}
    for j,q in enumerate(F,1):
        r=[(U*U-pow(3,e,q*q))%(q*q) for e in E]
        lifted[q]=all(v and (v%q==0)==bool((i&j).bit_count()%2)
                      for i,v in enumerate(r,1))

    m=p*p
    c,e,X=(169,A*A,aa*aa) if aa%p else (1,169*A*A,bb*bb)
    Y=T*T
    x0,y0=X%p,Y%p
    xi,eta=(X%m-x0)//p,(Y%m-y0)//p
    N0=(c*x0+e*pow(x0,-1,m)+169*y0+S*S*pow(y0,-1,m))%m
    eps=1 if N0%p==26 else -1
    b0=div(N0-26*eps,p)
    alpha,beta=(c-e*pow(x0,-2,p))%p,(169-S*S*pow(y0,-2,p))%p
    digit=(b0+alpha*xi+beta*eta)*pow(26,-1,p)%p
    j=F.index(p)+1
    ban={div(pow(3,t0,m)-1,p)*pow(2*eps,-1,p)%p
         for i,t0 in enumerate(E,1) if (i&j).bit_count()%2}
    assert digit==expected and U%m==(eps+p*digit)%m
    assert lifted[p]==(digit not in ban)==(tag!=1730508123)
    if p==53:
        assert (x0,y0,alpha,beta)==(28,9,0,38)
    print("EXACT_CARRY",tag,p,digit,lifted[p])
