from math import gcd, isqrt, lcm

def factors(n):
    out, q = [], 2
    while q*q <= n:
        if n % q == 0:
            w = 1
            while n % q == 0:
                w *= q
                n //= q
            out.append((q,w))
        q += 1
    return out + ([(n,n)] if n > 1 else [])

def order(a,p):
    n = p-1
    for q,_ in factors(n):
        while n % q == 0 and pow(a,n//q,p) == 1:
            n //= q
    return n

def read(p,i,j):
    return (pow(3,630*i,p)+pow(5,5+90*j,p)) % p

caps = {17:[], 19:[]}
A = B = C = D = 1
for p in range(7,464,4):
    if p in (7,19,31,11,71) or any(p%d == 0 for d in range(2,isqrt(p)+1)):
        continue
    a,b = order(9,p),order(pow(5,18,p),p)
    if max([p]+[q*w for q,w in factors(a)+factors(b)]) > 463:
        continue
    a,b = a//gcd(a,315), b//gcd(b,5)
    A,B = lcm(A,a),lcm(B,b)
    group = [ell for ell in caps if a%ell == 0 or b%ell == 0]
    assert len(group) <= 1
    if not group:
        C,D = lcm(C,a),lcm(D,b)
        continue
    ell, = group
    x,y = a//gcd(a,ell),b//gcd(b,ell)
    hmax = 0
    for i in range(x):
        for j in range(y):
            h = [0]*p
            for u in range(i,a,x):
                for v in range(j,b,y):
                    h[read(p,u,v)] += 1
            hmax = max(hmax,max(h))
    caps[ell].append((p,hmax))

assert caps == {17:[(103,4),(239,6),(307,3),(443,17)],
                19:[(191,6),(419,4)]}
assert (C,D,A*B//(C*D)) == (6435,15015,104329)
print(caps, C, D, A*B//(C*D))
