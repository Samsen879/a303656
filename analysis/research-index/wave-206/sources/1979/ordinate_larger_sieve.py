from math import comb, factorial, gcd, isqrt
from fractions import Fraction as Q

def mul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] += a*b
    return h

def ev(f, x):
    y = 0
    for a in reversed(f):
        y = y*x + a
    return y

def der(f):
    return [i*f[i] for i in range(1, len(f))]

def det(a):
    sign, prev = 1, 1
    for i in range(len(a)-1):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                a[j][k], r = divmod(pivot*a[j][k]-a[j][i]*a[i][k], prev)
                assert r == 0
        prev = pivot
    return sign*a[-1][-1]

def res(f, g):
    return det([[0]*i+h+[0]*(n-1-i)
                for h, n in ((f, len(g)-1), (g, len(f)-1))
                for i in range(n)])

t = 5**10
A = 3**540 - 3**113 + 7986363
G = [A] + [0]*26 + [1]
G[20] = -1
J = [1262378016842056331057095518900, 11537212789122740103355209,
     96681450538372321944, 73537484158587515568781932781316410294422,
     1112708390335816053880288912559075518, 3232120046333129426631037033169,
     5381284837157576560703925766973939987866125002085904]
JX = [sum(comb(j,i)*J[j]*(-t)**(j-i) for j in range(i,7))
      for i in range(7)]
assert gcd(JX[0], t*A) == 75

def norm_j(k):
    a = [[0]*7 for _ in range(7)]
    for i in range(7):
        for j, v in enumerate(JX):
            a[(i+j)%7][i] += v*(k if i+j >= 7 else 1)
    return det(a)

# The resultant has degree six in k. Recover it by finite differences.
R, basis, vals = [Q(0)]*7, [1], [norm_j(k) for k in range(7)]
for j in range(7):
    for i, v in enumerate(basis):
        R[i] += Q(v*vals[0], factorial(j))
    vals = [b-a for a, b in zip(vals, vals[1:])]
    basis = mul(basis, [-j,1])
assert all(v.denominator == 1 for v in R)
R = list(map(int,R))
LM = mul([t**7,-1], [A**7]+[0]*19+
         [(-1)**(7-j)*comb(7,j) for j in range(8)])
P = mul(LM,R)
assert len(P) == 35 and R[-1] == J[-1]**7

p, x, k = 173, 136, 142
assert all(p%d for d in range(2,isqrt(p)+1))
assert P[-1]%p
m = p**3
r = res([a%m for a in P], [a%m for a in der(P)]) % m
assert r == 42*p**2
assert [a for a in range(p) if ev(R,a)%p == ev(LM,a)%p == 0] == [k]
assert pow(x,7,p) == k

def lift(f):
    a = ev(f,x)
    assert a%p == 0
    return (x-p*(a//p)*pow(ev(der(f),x),-1,p)) % p**2

assert (lift(G), lift(JX)) == (12765,29719)
assert (t-x)*ev(der(G),x)*ev(der(JX),x)%p == 143
assert pow(143,86,p) == p-1

# Primitive seventh roots times x give the other component.
assert pow(p,3,7) == 6 and pow(p,2,7) != 1 and p%7 != 1
u = [pow(x,6-i,p) for i in range(7)]

def reduce(f):
    f = [a%p for a in f]
    for i in range(len(f)-1,5,-1):
        for j in range(6):
            f[i-6+j] = (f[i-6+j]-f[i]*u[j])%p
    return (f[:6]+[0]*6)[:6]

def power(h,n):
    a = [1]
    while n:
        if n&1:
            a = reduce(mul(a,h))
        h = reduce(mul(h,h))
        n //= 2
    return a

h = reduce(mul([t,-1],mul(G,JX)))
assert power(h,(p**6-1)//2) == [1,0,0,0,0,0]

good, bad = [], []
for a in range(x,p*p,p):
    v, z = ev(G,a)//p%p, ev(JX,a)//p%p
    if v*z:
        row = good if pow((t-a)*v*z,86,p) == 1 else bad
        row.append(a)
assert (len(good),len(bad)) == (86,85)
assert x in good and pow(x,7,p*p) == 20902
assert bad[0] == 309 and pow(bad[0],7,p*p) == 4121
mass = (Q(len(good))+Q(1,p+1))/p
assert (mass,mass/p) == (Q(14965,30102),Q(14965,5207646))
print("D=2; depth-two counts 86/85/2;", mass, mass/p)

from fractions import Fraction as Q

def pmul(a,b,p):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] = (c[i+j]+x*y)%p
    return c

def trim(a,p):
    a = [x%p for x in a]
    while a and not a[-1]:
        a.pop()
    return a

def rem(a,b,p):
    a = trim(a,p)
    while len(a)>=len(b):
        i = len(a)-len(b)
        q = a[-1]*pow(b[-1],-1,p)%p
        for j,v in enumerate(b):
            a[i+j] = (a[i+j]-q*v)%p
        a = trim(a,p)
    return a

def power(a,n,b,p):
    c = [1]
    a = rem(a,b,p)
    while n:
        if n&1:
            c = rem(pmul(c,a,p),b,p)
        a = rem(pmul(a,a,p),b,p)
        n //= 2
    return c

densities = [Q(55,128),Q(1,8),Q(1,4),Q(1,8),Q(1,4),Q(1,16)]
assert 12/sum(1/v for v in densities) == Q(55,194)

counts = []
for p in (29,23,41,19,37):
    assert P[-1]%p and (P[0]%p != 0 if p!=37 else P[0]%p==0)
    a,b = trim(P,p),trim(der(P),p)
    while b:
        a,b = b,rem(a,b,p)
    assert len(a)==1

    H = pmul([t,-1],pmul(G,JX,p),p)
    f = next(f for f in range(1,7) if pow(p,f,7)==1)
    roots = {k:[] for k in range(1,p)}
    for x in range(1,p):
        roots[pow(x,7,p)].append(x)

    full,scalar = set(),set()
    for k,xs in roots.items():
        z = ev(P,k)%p
        if not z or pow(z,(p-1)//2,p)!=1:
            continue
        scalar.add(k)
        if any(pow(ev(H,x)%p,(p-1)//2,p)!=1 for x in xs):
            continue
        if f==1 and xs:
            ok = True
        elif f==1:
            ok = power(H,(p**7-1)//2,[-k]+[0]*6+[1],p)==[1]
        else:
            x, = xs
            # Quotient by X-x. Its other factors all have degree f.
            other = [pow(x,6-i,p) for i in range(7)]
            ok = power(H,(p**f-1)//2,other,p)==[1]
        if ok:
            full.add(k)
    if p==37:
        assert 12 in scalar-full and 13 in full
    counts.append((p,len(full),len(scalar)))

assert counts == [(29,13,13),(23,2,12),(41,5,20),(19,2,9),(37,3,12)]
print(counts)