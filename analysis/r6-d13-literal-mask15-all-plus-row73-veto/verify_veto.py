import runpy
from pathlib import Path
D=Path(__file__).parent
globals().update({k:v for k,v in runpy.run_path(str(D/'verify.py')).items() if not k.startswith('__')})
dw=d15
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod
from pathlib import Path
import re

def div(x, y):
    q, r = divmod(x, y)
    assert r == 0
    return q

def digest(x):
    return sha256(format(x, "x").encode()).hexdigest()

assert digest(a) == "97361a440781b0191895936437e7d79e2204da0eecbdccdb87d098ded35d24d2"
assert digest(dw) == "373650816c0029a0151ec53ca09d9c2b40484218a0f478fc30be370495af1093"
B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
V = isqrt(2*B*B+25)
F = (73,1181,29,5501,53,956353,5301533)
E = (20748,45220,13260,184756,15708,20020,12540)
I = (7,11,19,23,31,101399)
b = div(A, a)
M = 169*a*a+b*b
assert A%73 == 0 and A%73**2 and (a%73,b%73,S%73) == (0,2,9)

def read(a, d):
    b, t = div(A,a), div(S,d)
    x = div(3*b+2*t-13*(3*a+2*d),26)
    y = div(-2*b+3*t-13*(-2*a+3*d),26)
    z = ((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
    U = B+2*(x*x+y*y)
    assert [2*(r*r+s*s) for r,s in z] == [U-B,U-C,U+C,U+B]
    def g(i,j):
        r,s = z[i]
        h,k = z[j]
        return 2*(r*h-s*k),2*(r*k+s*h)
    g0,g1 = g(0,3),g(1,2)
    assert [r*r+s*s for r,s in (g0,g1)] == [U*U-B*B,U*U-C*C]
    assert tuple(v-u for u,v in zip(g0,g1)) == (24*a*d,10*a*d)
    assert 26*U == 169*a*a+b*b+169*d*d+t*t
    assert B < U <= V and (U%64,U%3) == (27,2)
    assert all((U*U-pow(3,e,p))%p for p in I for e in E)
    rows = []
    for j,p in enumerate(F,1):
        r = [(U*U-pow(3,e,p*p))%(p*p) for e in E]
        if all(v and (v%p==0)==bool((i&j).bit_count()%2)
               for i,v in enumerate(r,1)):
            rows.append(p)
    return U,tuple(rows)

u, rows = read(a,dw)
assert (u%2**32,rows) == (649240347,F[1:])
d1 = div(dw*1981703105982814843334309489,193*3**52)
u, rows = read(div(229*a,613),d1)
assert (u%2**32,u%73**2,rows) == (400792091,4746,(73,))
assert digest(u) == "49d883c41eae6700d51e016f83d059bd2ee253190c061e878ee16f3520a49acb"

p = 73
sq = {x*x%p for x in range(1,p)}
assert {29,30,33,40}.isdisjoint(sq)
assert [pow(3,e,p) for e in E] == [1,8,1,8,1,8,1]
assert len({pow(3,e,p*p) for e in E[::2]}) == 4
R = Counter((169*x*x+(9*pow(x,-1,p))**2)%p for x in range(1,p))
classes = {m:R[(26-m)%p]+R[(-26-m)%p] for m in sq}
assert {m for m,k in classes.items() if k} == {3,8,9,16,23,24,35,38,49,50,57,64,65,70}
assert {m for m,k in classes.items() if k==8} == {35,38}
assert all(k in (0,4,8) for k in classes.values()) and classes[4]==0

import json
stock=[(int(z,16),cap) for z,cap in json.loads(Path(__file__).with_name('plus_stock.json').read_text())]
assert len(stock)==33 and stock[0]==(17,2)
assert all(k==1 for _,k in stock[1:])
assert all(gcd(x,y)==1 for (x,_),(y,_) in combinations(stock,2))
assert prod(z**k for z,k in stock)==div(S,3**22610)
assert digest(prod(z for z,_ in stock))=="304f33c41e018e6962e1f65d312484ededfada38cf86cfa79151be807767ddb4"

J, orders = (1181,5501,956353,5301533,13),(20,44,68,76,3)
menus = []
for p in J[:-1]:
    j = F.index(p)+1
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))
    m,n = M%p,S*S%p
    Y = {y for y in range(1,p) if (y*(169*y+m)+n)%p in (26*y%p,-26*y%p)}
    menus.append({x for x in range(1,p) if x*x%p in Y})
menus.append({2})
assert [len(K) for K in menus]==[4,4,8,8,1]
assert all(pow(3,k,p)==1 for p,k in zip(J,orders))
T = list(product(*({pow(x,k,p) for x in K} for p,k,K in zip(J,orders,menus))))
assert len(T)==64

def words(block):
    L = [((1,)*5,0)]
    for i,(z,k) in enumerate(block):
        W = [tuple(pow(z,n*o,p) for p,o in zip(J,orders)) for n in range(k+1)]
        L = [(tuple(x*y%p for x,y,p in zip(key,w,J)),code|(n<<(2*i)))
             for key,code in L for n,w in enumerate(W)]
    return L

L,R = stock[:16],stock[16:]
left,right = words(L),words(R)
assert (len(left),len(right))==(98304,131072)
index = {}
for key,i in left:
    index.setdefault(key,[]).append(i)
hits = []
for y,j in right:
    inv = [pow(t,-1,p) for t,p in zip(y,J)]
    for q in T:
        k = tuple(t*s%p for t,s,p in zip(q,inv,J))
        hits.extend((i,j) for i in index.get(k,()))
assert hits==[(1074091286,1364201473)]

def decode(block, code):
    return prod(z**(code>>(2*i)&3) for i,(z,k) in enumerate(block))

i,j = hits[0]
assert decode(L,i)*decode(R,j)*3**22027==dw
w = 26*V-M
r = isqrt(w*w-676*S*S)
lo,hi = isqrt((w-r-1)//338)+1,isqrt((w+r)//338)
assert lo<=dw<=hi<3*lo
print("Both integer controls, all 73 classes, and the unique six-row plus core verified")
