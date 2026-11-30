from fractions import Fraction

def v7(x):
    n = 0
    while x % 7 == 0:
        x //= 7
        n += 1
    return n

def trim(a):
    a = [x % 7 for x in a]
    while a and not a[-1]:
        a.pop()
    return a

def add(a, b):
    z = [0]*max(len(a), len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            z[i] += x
    return trim(z)

def mul(a,b):
    if not a or not b:
        return []
    z = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j] += x*y
    return trim(z)

def profile(f,k):
    data = [(v7(x)+k*i,i,x) for i,x in enumerate(f) if x]
    if not data:
        return None,[]
    weight = min(a for a,_,_ in data)
    z = [0]*len(f)
    for a,i,x in data:
        if a == weight:
            z[i] = x//7**v7(x)%7
    return weight,trim(z)

def pair(f,g,k):
    a,u = profile(f,k)
    b,v = profile(g,k)
    m = min(w for w in (a,b) if w is not None) if u or v else None
    return m,add(mul(u,u) if a == m else [],
                 mul(v,v) if b == m else [])

S = {i*i%7 for i in range(1,7)}

def square(f):
    d = len(f)-1
    if d%2 or f[-1] not in S:
        return False
    n = d//2
    a = [0]*n+[next(i for i in range(1,7) if i*i%7 == f[-1])]
    inv = pow(2*a[-1],-1,7)
    for j in range(n-1,-1,-1):
        a[j] = (f[n+j]-mul(a,a)[n+j])*inv%7
    return mul(a,a) == f

def gate(aux,k):
    a,u = pair(*aux[:2],k)
    b,v = pair(*aux[2:],k)
    wa = None if a is None else 2*a
    wb = None if b is None else k+2*b
    m = min(w for w in (wa,wb) if w is not None)
    j = add(u if wa == m else [], [0]+v if wb == m else [])
    assert j
    if k == 1:
        return bool(m%2) or square(mul([5],j))
    if k%2:
        return square(mul([2],j[1:])) if m%2 else True

    lo = next(i for i,c in enumerate(j) if c)
    hi = len(j)-1
    if k == 0:
        i0,c0,i1,c1 = 1,5,27,1
    elif k == 2:
        i0,c0,i1,c1 = 0,2,1,5
    else:
        i0,c0,i1,c1 = 0,2,0,2
    return ((lo+i0)%2 == 0 or c0*j[lo]%7 in S) and (
            (hi+i1)%2 == 0 or c1*j[-1]%7 in S)

def depths(aux):
    lines = []
    for e,(f,g) in enumerate((aux[:2],aux[2:])):
        for i in range(max(len(f),len(g))):
            cs = [v7(h[i]) for h in (f,g) if i < len(h) and h[i]]
            if cs:
                lines.append((2*i+e,2*min(cs)))
    checks = {0,1,2,3}
    for i,(m,b) in enumerate(lines):
        for n,c in lines[:i]:
            x = Fraction(c-b,m-n)
            if x >= 3 and m*x+b == min(l*x+a for l,a in lines):
                checks.add(x.numerator//x.denominator+1)
                if x.denominator == 1:
                    checks.add(x.numerator)
    assert len(checks) <= 16
    return sorted(checks)

t = 5**10
A = 3**540-3**113+7986363
N = t**27-t**20+A
C,r = divmod(N,441*39929)
assert r == 0 and C.bit_length() == 832 and C%7 == 1
assert N%343 == 98
assert (27*pow(t,26,7)-20*pow(t,19,7))%7 == 5

bad = [[0,0,1,1],[0,0,2],[7**4],[2*7**4]]
good = bad[:3]+[[0]]
assert depths(bad) == depths(good) == [0,1,2,3]
assert [gate(bad,k) for k in depths(bad)] == [True,True,True,False]
assert all(gate(good,k) for k in depths(good))
print("bad:", [(k,gate(bad,k)) for k in depths(bad)])
print("good:", [(k,gate(good,k)) for k in depths(good)])
