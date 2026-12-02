from array import array
from fractions import Fraction as F
from math import isqrt, factorial

B, Y, J, V = 2**26, 35801, 180, 10**30
N = B//2
prime = bytearray(b"\1")*N
prime[0] = 0
fac = array("H", [0])*(N//2)
for q in range(3, isqrt(B)+1, 2):
    if prime[q//2]:
        k = q*q//2
        prime[k::q] = bytes((N-1-k)//q+1)
        if k < len(fac):
            fac[k::q] = array("H", [q])*((len(fac)-1-k)//q+1)

def factors(n):
    while n > 1:
        p = fac[n//2] or n
        yield p
        while n % p == 0:
            n //= p

def orders(p):
    a = b = (p-1)//2
    for q in factors(a):
        while a % q == 0 and pow(9,a//q,p) == 1:
            a //= q
        while b % q == 0 and pow(5**18,b//q,p) == 1:
            b //= q
    return a,b

def up(n,d): return -(-n//d)
def ceil(q): return up(q.numerator,q.denominator)
def rt(q):
    G = 10**40
    return F(isqrt(q.numerator*G*G//q.denominator)+1,G)

c = F(99,100)*F(693147,10**6)*2**61
a,b = F(91,100)*c,F(621,1000)*c
lam = F(8,225)/F(5008291,10**6)
assert lam*F(13,100)==F(41600,45074619)
prior = F(277,1000)*F(2484485959,10**9)**2/lam**2
A = 1/(1-F(291803558458345998,10**24))
al = A-1
be = A*F(271772074279126736580-759407019371064967,10**24)
F0 = (al*al*F(7,20)+2*al*be*F(31,100)+be*be*F(277,1000)
      +F(1123,200)*F(4*11**11,13**13)*F(13,100)**9)/lam**2
mark = F(7,9)*(F(81,85)**2+F(1109,520200))

def add(t,s,off,n,d):
    for j,v in enumerate(s):
        t[min(J,j+off)] += up(n*v,d)

def conv(t,s):
    out = [0]*(J+1)
    for j,v in enumerate(t):
        if v:
            add(out,s,j,v,V)
    return out

old, new = [V]+[0]*J, [0]*(J+1)
e, E = [V]+[0]*8, [ceil(V*F0)]+[0]*9
H = count = 0
for p in range(7,B+1,4):
    if not prime[p//2]:
        continue
    off = ((((p-1)//2)**2)-1).bit_length()
    if p <= Y:
        add(old,old[:],off,1,p)
        continue
    count += 1
    new[off] += up(V,p)
    v = up(V,p-1)
    r,s = orders(p)
    rho = min(up(V*p,max(r,s)),
              V+up(V*p*(p-s),r*r*s),
              V+up(V*p*(p-r),s*s*r))
    k = up(prior.numerator*rho,prior.denominator*(p-1)**2)
    for j in range(9):
        E[j+1] += up(k*e[j],V)
    for j in range(8,0,-1):
        e[j] += up(e[j-1]*v,V)
    H += v

assert count == 1977401 and H < V
test = E[:9]+[E[9]+ceil(2*F(E[1],factorial(9))*F(H,V)**9)]

def energy(row):
    e3 = e5 = v3 = v5 = F(0)
    for j,n in enumerate(row):
        if not n:
            continue
        K = rt(F(2**j)) if j < J else None
        f = F(n,V)*F(47,16)*F(18,17)
        for e in range(4):
            for i in range(2):
                g = f/3**e/5**i
                d3 = 1/a if K is None else min(1/a,4*K/a**2)
                d5 = 1/b if K is None else min(1/b,4*3**max(0,e-1)*K/b**2)
                e3 += g*(d3+(e+e*e)/a**2)
                e5 += g*(d5+(i+i*i)/b**2)
                v3 += g*e*e
                v5 += g*i*i
    return (rt(F(3,2)*(e3+e5))+rt(2*v3)/a+rt(2*v5)/b)**2

rows = [old]
for j in range(1,9):
    rows.append([up(x,j) for x in conv(rows[-1],new)])
rows.append([0]*J+[ceil(F(2*sum(old),factorial(9))*F(sum(new),V)**9)])
D = [energy(row) for row in rows]
f = 1+F(1,10**18)
low = ceil(2*f*10**18*sum(rt(mark*F(u,V)*v) for u,v in zip(test,D)))
assert low == 72300716
assert 10*f*F(1,2**220)*(F(45074619,41600)**2
                        +128*F(45074619,41600)) < F(1,10**18)
print('certified low block',low)
