from math import gcd, prod

qs = (13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
      107,109,113,127,131,137,151,163,167,173,179,181,193,211,227,
      233,239,251,263,271,281,283,293,307,313,331,347,359,367,379,
      419,431,439,443,463,467,479,487,503,547,563,587,593,643,
      739,751,787,839,991,1051,1187,1423,1447,1451,1459,1543,1747,
      1879,2011,2083,2143,2179,2203,2243,2467,2539,3011,4007,4243,4259,17923)
d = prod(qs)
assert all(45*d//q > q**4 for q in qs)
phi = prod(q-1 for q in qs)
assert 8640*phi > 2**766 and 221**4 > 2**31 and 93*phi-9 > 2**760

for M, want in ((256,(1,128)), (81,(1,108)), (25,(5,25)), (11,(1,22))):
    def mul(u,v):
        a,b = u
        c,e = v
        return ((a*c-49284*b*e)%M, (a*e+b*c-356*b*e)%M)

    def sub(u,v):
        return tuple((a-b)%M for a,b in zip(u,v))

    def seq(t):
        a,b = (2%M,0),t
        start = a,b
        out = []
        while True:
            out.append(a)
            a,b = b,sub(mul(t,b),a)
            if (a,b) == start:
                return out

    def residue(vals):
        assert all(gcd(v,M) == 1 for v in vals)
        L = len(vals)
        w = [0]*L
        w[1%L] = 1
        for q in qs:
            z = [-v for v in w]
            for j,v in enumerate(w):
                z[(q*j)%L] += v
            w = z
        return prod(pow(v,e,M) for v,e in zip(vals,w))%M

    base = seq((38%M,0))
    P = seq(base[1728%len(base)])
    X = seq((0,1))
    assert (len(P),len(X)) == want
    assert residue([z-1 for z,_ in P]) == 1

    E5 = (1,4,-4,-1,1)
    E11 = (1,-12,12,43,-43,-34,34,10,-10,-1,1)
    for k,E in ((3,E5),(15,E5),(3,E11)):
        vals = []
        for j in range(len(X)):
            t = X[k*j%len(X)]
            z = (0,0)
            for c in reversed(E):
                z = mul(z,t)
                z = ((z[0]+c)%M,z[1])
            a,b = z
            vals.append((a*a-356*a*b+49284*b*b)%M)
        assert residue(vals) == 1

print("PASS literal primitive operands modulo the full progression")

