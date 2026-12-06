from collections import Counter
from hashlib import sha256
from math import gcd, isqrt

P = (3,7,11,19,23,31,43,47,59,67,71,79,83)
E = (2,9,5,7,4,3,3,3,3,3,3,3,3)
A = (5,79,0,4125,0,0,0,0,0,1,0,0,0)
H, F = 2**4096, 133**2

def prime(p):
    return p > 1 and all(p % d for d in range(2,isqrt(p)+1))

def domain(n):
    x, w = 3**5, []
    while x + 5**200 < n:
        y = 5**200
        while x+y < n:
            w.append(x+y)
            y *= 5**9
        x *= 3**18
    return sorted(w)

def crt(congruences):
    x,m = 0,1
    for a,q in congruences:
        x += m*((a-x)*pow(m,-1,q) % q)
        m *= q
    return x,m

def val(x,p):
    assert x
    e=0
    while x % p == 0:
        x //= p
        e += 1
    return e

def normmod(z,p,q):
    assert z % p
    for a in range(1,p):
        b = pow((z-a*a)%p,(p+1)//4,p)
        if (a*a+b*b-z)%p == 0:
            break
    else:
        raise AssertionError(p)
    m=p
    while m<q:
        a += m*(((z-a*a-b*b)//m)*pow(2*a,-1,p) % p)
        m *= p
    assert (a*a+b*b-z)%q == 0
    return a,b

W=domain(H)
w=W[21280]
assert W[0]==3**5+5**200 and w==3**2399+5**200
r,_=crt([(1,4)]+[(a,p**e) for p,e,a in zip(P,E,A)])
breaks=[H//2]+[s for s in W if H//2<s]+[H]
lo,hi=max(zip(breaks,breaks[1:]),key=lambda ab:ab[1]-ab[0])
lo+=(hi-lo)//3
U=[s for s in W[:21280] if all(val(r-s,p)%2==0 for p in (3,7,19))]
Q=[]
q=len(U)+1
for s in U:
    while q in P or q%4!=3 or not prime(q) or (s-w)%q==0:
        q+=1
    Q.append((s,q))
    q+=1

def target(w,Q):
    assert (r-w)%F==0
    specs=[(p,p**(e-2*(p in (7,19))),(r-w)//F) for p,e in zip(P,E)]
    specs += [(q,q,(s-w)*pow(F,-1,q)) for s,q in Q]
    rows=[(1,0,4)]+[(*normmod(z,p,q),q) for p,q,z in specs]
    a,D=crt((a,q) for a,b,q in rows)
    b,_=crt((b,q) for a,b,q in rows)
    z=max(0,(lo-w+F-1)//F-b*b)
    k=isqrt(z)
    k+=k*k<z
    a+=max(0,(k-a+D-1)//D)*D
    for _ in range(len(Q)+1):
        n=w+F*(a*a+b*b)
        if all((n-s)%(q*q) for s,q in Q):
            return n,133*a,133*b
        a+=D
    raise AssertionError

plus,minus=target(W[0],[]),target(w,Q)
n,m=plus[0],minus[0]
assert n!=m and len(str(n))==len(str(m))==1233
assert domain(n)==domain(m)==W and len(W)==len(set(W))==25056
for (N,a,b),s in ((plus,W[0]),(minus,w)):
    assert a*a+b*b==N-s and gcd(a,b)==133

qmap=dict(Q)
old=Counter()
for s in W[:21280]:
    p=next((p for p in (3,7,19) if val(m-s,p)%2),0)
    if p:
        old[p]+=1
    else:
        q=qmap.pop(s)
        assert prime(q) and q%4==3 and q>100 and val(m-s,q)==1
assert old=={3:10640,7:9308,19:1264} and len(Q)==68 and not qmap
assert max(q for _, q in Q)==911
x=bytes(val(n-s,p) for s in W for p in P)
assert x==bytes(val(m-s,p) for s in W for p in P) and len(x)==325728
assert sha256(x).hexdigest()=="3e53ead450acfedddfeb08bd8fcd92907087581b0f3888afe1b5d0a22aafa74f"
assert [sha256(str(N).encode()).hexdigest() for N in (n,m)] == [
    "bdaa5401f0858420a2d29450320862ae4635997b85088c0e16d7590a14b62b16",
    "61d5bb9d35c233963fc024a9b4f6198ea3b4e061a1a54fccd4b94b26630c261b",
]
