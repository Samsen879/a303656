from functools import cache
from math import isqrt

J = 78013467072450

def square(n):
    return isqrt(n)**2 == n

def squarefree(n):
    for p in range(2, isqrt(n)+1):
        while n % (p*p) == 0:
            n //= p*p
    return n

def good5(a):
    while a % 25 == 0:
        a //= 25
    return a % 5 in (1,4)

@cache
def unit(d):
    a0 = isqrt(d)
    m,b,a = 0,1,a0
    p0,p1,r0,r1 = 0,1,1,0
    while True:
        p0,p1 = p1,a*p1+p0
        r0,r1 = r1,a*r1+r0
        if p1*p1-d*r1*r1 == 1:
            return p1,r1
        m = b*a-m
        b = (d-m*m)//b
        a = (a0+m)//b

@cache
def seeds(d, delta):
    p,_ = unit(d)
    lim = delta*(isqrt(2*p)+1)//2+1
    out = []
    for r in range(d):
        if (r*r+delta*delta)%d:
            continue
        for x in range(-lim+(r+lim)%d,lim+1,d):
            z = x*x+delta*delta
            y = isqrt(z//d)
            if d*y*y == z:
                out.append((x,y))
    return out

def mul(a,b,d,q):
    x,y = a
    u,v = b
    return (x*u+d*y*v)%q, (x*v+y*u)%q

def power(a,n,d,q):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,d,q)
        a = mul(a,a,d,q)
        n //= 2
    return b

@cache
def period(d):
    a = unit(d)
    for k in range(1,26):
        if power(a,k,d,5) == (1,0):
            return k
    raise AssertionError("unit period missing")

count = active = num_seeds = 0
best = {26: None, 27: None}
for A in range(2,101):
    if square(A):
        continue
    for B in range(2,101):
        if square(B):
            continue
        h = isqrt(A*B-1)
        for C in range(-h,h+1):
            delta = isqrt(A*B-C*C)
            if delta*delta != A*B-C*C:
                continue
            count += 1
            if not good5(A):
                continue
            active += 1
            d = squarefree(B)
            a = unit(d)
            for seed in seeds(d,delta):
                num_seeds += 1
                P,q = period(d),5
                state = [n for n in range(P)
                         if mul(seed,power(a,n,d,q),d,q)[0] == C%q]
                for j in range(2,28):
                    if not state:
                        break
                    q *= 5
                    jump = power(a,P,d,q)
                    out = []
                    for n in state:
                        b = mul(seed,power(a,n,d,q),d,q)
                        for k in range(5):
                            if b[0] == C%q:
                                out.append(n+k*P)
                            b = mul(b,jump,d,q)
                    state,P = out,5*P
                    if j in best and state:
                        row = (min(state),A,B,C,delta,seed)
                        if best[j] is None or row < best[j]:
                            best[j] = row

assert (count,active,num_seeds) == (9422,2312,6372)
assert best[26] == (210982022836766,61,10,21,13,(-9,5))
assert best[27] == (600894240065324,29,65,-34,27,(216,27))
assert 3*J+14 <= 2*best[26][0]

assert 630**2+1248**2 == 1398**2
assert mul((6,6),power((9,4),2,5,10**12),5,10**12) == (3126,1398)

n = best[26][0]
q = 5**27
assert mul((-9,5),power((19,6),n,10,q),10,q)[0] == 21+4*5**26
print(count,active,num_seeds,best)
