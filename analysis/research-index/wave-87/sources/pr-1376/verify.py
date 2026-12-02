from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def squarefree_factors(n):
    out = []
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return None
            out.append(p)
    if n > 1:
        out.append(n)
    return out

def admissible(D):
    d = D//2
    ps = squarefree_factors(d)
    if D % 24 != 14 or ps is None:
        return False
    if any(p in (2,3,11) or pow(11, (p-1)//2, p) != 1 for p in ps):
        return False
    ds = [1]
    for p in ps:
        ds += [a*p for a in ds]
    return any(a % 4 == 1 and (d//a) % 8 == 7
               and pow(a,5,11) == 1 and pow(d//a,5,11) == 10
               for a in ds)

def cf(D):
    a0 = isqrt(D)
    m, d, a = 0, 1, a0
    h0, h, k0, k = 0, 1, 1, 0
    while True:
        h0, h = h, a*h+h0
        k0, k = k, a*k+k0
        yield h, k, h*h-D*k*k
        m = d*a-m
        d = (D-m*m)//d
        a = (a0+m)//d

def mul(a, b, D, q):
    x, y = a
    z, w = b
    return (x*z+D*y*w) % q, (x*w+y*z) % q

def pw(a, n, D, q):
    b = (1, 0)
    while n:
        if n & 1:
            b = mul(b, a, D, q)
        a = mul(a, a, D, q)
        n //= 2
    return b

def gate(D, unit, seed, p):
    assert p > 5 and all(p % d for d in range(2, isqrt(p)+1))
    assert pw(beta, 4*M, 250, p) == (1, 0)
    X = ((pw(beta,4*R,250,p)[0]-1)*pow(10,-1,p)+9) % p
    start = v = tuple(t % p for t in seed)
    j, accepted = 0, []
    while True:
        z = (X*X-4*D*v[1]*v[1]) % p
        if z == 0 or pow(z,(p-1)//2,p) == 1:
            accepted.append(j)
        j += 1
        v = mul(v, unit, D, p)
        if v == start:
            return j, accepted

old = [14,158,254,302,518,542,830,878,1070,1214,1310,1358,
       1406,1670,1838,1934]
cert = {
    2126:((8069,175),(23,)), 2198:((47,1),(367,)),
    2270:((14341,301),(37,)), 2390:((49,1),(17,211)),
    2462:((4813,97),(7,)), 2534:((188519,3745),(137,)),
    2630:((359,7),(29,)), 2654:((41564548181,806812475),(17,)),
    2798:((53,1),(7,)), 2894:((269,5),(7,)),
    2942:((178613,3293),(71,)), 3182:((59963,1063),(503,)),
    3206:((2095,37),(47,)), 3326:((496867685,8615483),(23,)),
    3470:((59,1),(7,)), 3518:((109021603,1838081),(23,)),
    3590:(None,()), 3710:((61,1),(67,)), 3998:((760717,12031),(29,)),
}
assert [D for D in range(14,4311,24) if admissible(D)] == (
    old + list(cert) + [4310])
assert pw(beta,R,250,132) == pw(beta,M,250,132) == (1,0)

for D, (seed, ps) in cert.items():
    a, b = next((h,k) for h,k,norm in cf(D) if norm == 1)
    cap = isqrt(11*(2*a-2)//(4*D))
    seeds = []
    for h, k, norm in cf(D):
        if k > cap:
            break
        if norm == 11:
            seeds.append((h,k))
    assert seeds == ([] if seed is None else [seed])
    gates = [gate(D,(a,b),seed,p) for p in ps]
    if len(gates) == 1:
        assert gates[0][1] == []
    elif len(gates) == 2:
        (L,A), (T,B) = gates
        assert A and B and all((r-s) % gcd(L,T) for r in A for s in B)
    else:
        assert not seeds
    print(D, gates)

q = 4259**2
assert pw(beta,M,250,q) == (1,0)
y, w = pw(beta,R,250,q)
Z = 2*y*w % q
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
print("19 new classes excluded; next admissible 4310")
