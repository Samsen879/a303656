from math import isqrt

X, h, k = 2**22, 3**4+1, 3**12+1
a, p = 72, 223

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def norm(n):
    return any((b := isqrt(n-j*j))**2 == n-j*j
               for j in range(isqrt(n)+1))

assert k <= X//2 and (k-h)%864 == 0
assert norm(a) and a%9 == 0 and a%27 != 0
assert X**7 <= a**25 and a**250 <= X**71
assert prime(p) and p%4 == 3
assert X**351 <= p**1000 and p**200 <= X**71

hits = []
for q in range(p+4,(2*X-h)//(a*p)+1,4):
    n = h+a*p*q
    if n < X or n%24 != 10 or not prime(q):
        continue
    assert (n-k)%9 == 0 and (n-k)%27 != 0
    v = (n-k)//9
    hits.append(norm(v))
    if q in (491,503):
        print(q,n,n%864,v,int(norm(v)))
print(len(hits),sum(hits))
