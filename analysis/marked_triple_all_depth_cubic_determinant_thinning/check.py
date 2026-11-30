from fractions import Fraction
from itertools import permutations
from math import prod

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
a0,a1 = (7*nu+23)//24,13*nu//40
assert 3*(a1-1)<nu-nu//50-4 and nu//120>30
assert 100*(K+U)>99*C and 3**297>2*5**200
assert C//300>300 and 2**300>2*G
assert 10*3**16<9*5**11 and C>10000
assert 2**16*5**352*9**10000<10**10000
assert 3**10<5**7 and 24*126<100**3

def dif(m):
    M = G*m
    h = [(pow(3,a,M)+pow(5,b,M))%M
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%M,(h[1]-h[2])%M
    assert d%G==t%G==0
    return d//G,t//G

assert dif(3125)==(1875,704)

def root(s,n):
    M = 5**n
    d,t = dif(625*M)
    A = 1+s*s
    k,j = 0,1
    while j<M:
        j = 5 if j==1 else min(j*j,M)
        k = (k-(d//625+(t-A)*k+625*A*k*k)
             *pow(t-A+1250*A*k,-1,j))%j
    return k

def det(rows):
    return sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
               *prod(rows[i][p[i]] for i in range(4))
               for p in permutations(range(4)))

for a in (1,2,3):
    for s0,want in ((2,2),(3,3)):
        ss = [s0+i*5**a for i in range(4)]
        z = det([(1,s,s*s,root(s,3*a+1)) for s in ss])
        assert z%5**(6*a)==0
        assert z//5**(6*a)*pow(12,-1,5)%5==want  # Vandermonde at 0,1,2,3

def projection(r,m,l,mark):
    e = 1
    while r%(e*l)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    d,t = dif(M)
    p = r*pow(5,nu,M)%M
    inv = pow(p//e,-1,R)
    half = 0 if l==2 else pow(2,-1,m)
    count = 0
    for s in range(M):
        A = 1+s*s
        for k in range(M):
            f = (d+t*k+A*k*(k-1))%M
            if f%e:
                continue
            q = f//e*inv%R
            if l==2:
                if q%2 or (t-A)%2:
                    continue
                v,c = (q-p)//2,(t-A)//2
            else:
                v,c = (q-p)*half,(t-A)*half
            if ((c-s*(p+v)+A*k)**2+v*v)%m==mark:
                count += 1
                break
    return count,M

reads = ((64,2,16),(27,3,2),(103,103,0),
         (127,127,73),(131,131,0),(151,151,0))
extra = {14:7,22:11,46:23,104:13}
total = Fraction(0)
for r in (2,12,14,22,46,104):
    parts = [projection(r,m,l,n) for m,l,n in reads]
    if r in extra:
        l = extra[r]
        d,t = dif(l)
        count = sum(any((d+t*k+(1+s*s)*k*(k-1))%l==0
                        for k in range(l)) for s in range(l))
        parts.append((count,l))
    L,M = (prod(row[i] for row in parts) for i in (0,1))
    assert M<5**30
    total += Fraction(L,M)
    print(r,L,M)

assert total==Fraction(94178,53562339027)
assert 9*total<Fraction(1,60000)
print("PASS")
