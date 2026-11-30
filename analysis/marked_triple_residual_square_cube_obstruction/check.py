from itertools import product
from math import gcd, isqrt, prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
rs = (2,12,14,22,46,104)
marks = ((64,2,16),(27,3,2),(103,103,0),
         (127,127,73),(131,131,0),(151,151,0))
mods = [m for m,_,_ in marks]

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

def projection(r,m,l,N):
    e = 1
    while r%(l*e)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    p = r*pow(5,nu,M)%M
    inv = pow(p//e,-1,R)
    d,t = dif(M)
    out = set()
    for s in range(0,M,2 if l==2 else 1):
        A = 1+s*s
        c = (t-A)//2 if l==2 else (t-A)*pow(2,-1,m)
        if A%m in out:
            continue
        for k in range(M):
            q,z = divmod((d+k*t+k*(k-1)*A)%M,e)
            if z:
                continue
            q = q*inv%R
            if l==2 and (q-p)%2:
                continue
            V = (q-p)//2 if l==2 else (q-p)*pow(2,-1,m)
            a = c-s*(p+V)+A*k
            if (a*a+V*V)%m==N:
                out.add(A%m)
                break
    return out

tab = {r:[projection(r,*row) for row in marks] for r in rs}

def sq(x,l):
    if l==64:
        return {1:1,5:-1}[x%8]
    y = pow(x,(l-1)//2,l)
    assert y in (1,l-1)
    return 1 if y==1 else -1

i4 = (0,2,4,5)
S = set()
for r in rs:
    for v in product(*[{sq(x,mods[i]) for x in tab[r][i]} for i in i4]):
        S.add(v)
        S.add(tuple(a*b for a,b in zip(v,(-1,-1,1,1))))
assert set(product((-1,1),repeat=4))-S == {
    (1,1,1,1),(-1,-1,1,1)}
assert 397==6**2+19**2
assert tuple(sq(397,mods[i]) for i in i4)==(-1,-1,1,1)

cl,ex = (9,103,151),(2,34,50)
idx = ({1:0,4:1,7:2},{1:0,46:1,56:2},{1:0,32:1,118:2})
def cu(x,i):
    return idx[i][pow(x,ex[i],cl[i])]

assert tuple(cu(5,i) for i in range(3))==(2,2,1)
U3 = set()
for r in rs:
    assert {x%9 for x in tab[r][1]}=={1,8}
    U3.update((cu(a,1),cu(b,2)) for a,b in product(tab[r][2],tab[r][5]))
assert set(product(range(3),repeat=2))-U3=={(0,2)}
for d,x,y in ((89,5,8),(97,4,9),(221,10,11)):
    assert d==x*x+y*y and gcd(x,y)==1
    a,b,c = (cu(d,i) for i in range(3))
    assert ((b-a)%3,(c+a)%3)==(0,2)

def orbit(l):
    x,out = 1,{}
    while x not in out:
        out[x] = len(out)
        x = x*5%l
    return out

orb = [orbit(l) for l in mods]
periods = [len(o) for o in orb]
assert periods==[16,18,102,42,65,75]

def fits(B):
    for r in rs:
        classes = [{o.get(a*pow(B,-1,l)%l) for a in A}-{None}
                   for l,o,A in zip(mods,orb,tab[r])]
        for m in product(*classes):
            if all((m[i]-m[j])%gcd(periods[i],periods[j])==0
                   for i in range(6) for j in range(i)):
                return True
    return False

def primitive_norm(B):
    for x in range(isqrt(B)+1):
        y = isqrt(B-x*x)
        if x*x+y*y==B and gcd(x,y)==1:
            return True
    return False

for B in range(1,113,4):
    if gcd(B,5*prod(mods))==1 and primitive_norm(B):
        assert not fits(B)

word = [113*pow(5,2875661,l)%l for l in mods]
assert word==[5,1,18,65,53,73]
assert all(a in row for a,row in zip(word,tab[22]))
print(len(S),len(U3),113,word)
