from math import gcd, isqrt

X,s,t,R = 442368,32,368,432
h,lo,hi = (t-s)//4,X//4,X//2
T = (hi-lo)//R

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def divs(n):
    for d in range(1,isqrt(n)+1):
        if n%d == 0:
            yield d
            if d*d != n:
                yield n//d

def pband(p):
    return X**2 < p**3 and p**10 <= X**7

def qband(q):
    return X < q**10 and q**5 <= X

b = bytearray(hi+1)
for a in range(isqrt(hi)+1):
    for c in range(a,isqrt(hi-a*a)+1):
        b[a*a+c*c] = 1

qs = [q for q in range(5,hi+1,4) if qband(q) and prime(q)]
# 5^5 > hi is false here; stop the all-integer list at the exact upper band.
all_qs = [q for q in range(1,20) if qband(q)]
assert 20**5 > X
occupied,source = set(),[]
for n in range(X+4,2*X+1,432):
    u,w = (n-t)//4,(n-s)//4
    if not (u>0 and lo<w<=hi):
        continue
    for p in divs(u):
        if not pband(p):
            continue
        k = u//p
        for q in all_qs:
            if w%q==0:
                occupied.add((k,w//q))
        if p%4==1 and prime(p) and b[k]:
            source.append((p,k,w))
target = [(q,m,q*m) for q in qs
          for m in range(lo//q+1,hi//q+1) if b[m]]

eq,crt = [0,0],[0,0]
for p,k,w in source:
    for q,m,z in target:
        if gcd(k,m)!=1:
            continue
        j = int((k,m) in occupied)
        eq[j] += z==w
        crt[j] += (z-w)%R==0
assert eq[0]==0
print(T,qs,len(source),len(target),eq,crt)
