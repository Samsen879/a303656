from math import isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def sqrt5(x, p):
    x %= p
    z = pow(x, (p+3)//8, p)
    if z*z % p != x:
        z = z*pow(2, (p-1)//4, p) % p
    return min(z, p-z) if z*z % p == x else None

def horner(coeffs, z, p):
    t = 0
    for c in coeffs:
        t = (t*z+c) % p
    return t

G = (1,0,356,0,49286,0,356,0,1)
Gp = tuple(c*(8-i) for i,c in enumerate(G[:-1]))

def rows():
    for ell in filter(prime, range(2,4001)):
        if ell in (2,5):
            yield ell,1721,231,814,217
            continue
        for p in range(4*ell+1,20_000_000,8*ell):
            if not prime(p):
                continue
            a,b,c = (sqrt5(t,p) for t in (10,11,-11))
            if None in (a,b,c):
                continue
            roots = set()
            for s in (c,-c):
                u,v = sqrt5(-176+40*s,p),sqrt5(-180+40*s,p)
                if None not in (u,v):
                    roots.update((x+y)*((p+1)//2)%p
                                 for x in (u,-u) for y in (v,-v))
            good = [z for z in roots if z and horner(Gp,z,p)
                    and pow(z,(p-1)//ell,p)!=1]
            if good:
                yield ell,p,a,b,min(good)
                break
        else:
            raise ValueError(ell)

witnesses = list(rows())
assert len(witnesses)==550
print('ell p sqrt10 sqrt11 z')
for ell,p,a,b,z in witnesses:
    assert prime(p) and (p-1)%ell==0
    assert (a*a%p,b*b%p)==(10,11) and 0<z<p
    assert horner(G,z,p)==0 and horner(Gp,z,p)!=0
    assert pow(z,(p-1)//ell,p)!=1
    print(ell,p,a,b,z)
