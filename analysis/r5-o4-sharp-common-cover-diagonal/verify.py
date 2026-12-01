from math import prod

def image(A, z, p):
    a,b,c,d = A
    x,y = (b,d) if z == p else (a+b*z,c+d*z)
    return y*pow(x,-1,p)%p if x%p else p

def sl(p):
    for a in range(1,p):
        ai = pow(a,-1,p)
        for b in range(p):
            for c in range(p):
                yield a,b,c,(1+b*c)*ai%p
    for b in range(1,p):
        for d in range(p):
            yield 0,b,-pow(b,-1,p)%p,d

def pair(p):
    r = next(r for r in range(p) if (r*r+1)%p == 0)
    return r,-r%p

for p in (5,13,17):
    e = [p-1 if z in pair(p) else -2 for z in range(p+1)]
    A = [[0]*(p+1) for _ in e]
    mass = variance = 0
    N = p*(p*p-1)
    for g in sl(p):
        perm = [image(g,z,p) for z in range(p+1)]
        f = sum(e[z]*e[perm[z]] for z in range(p+1))
        mass += f
        variance += f*f
        for z,j in enumerate(perm):
            A[j][z] += f
    assert mass == 0
    assert p*variance == N*sum(x*x for x in e)**2
    assert all(p*A[j][z] == N*e[j]*e[z]
               for j in range(p+1) for z in range(p+1))

def crt(residues, moduli):
    M = prod(moduli)
    return sum(a*(M//p)*pow(M//p,-1,p)
               for a,p in zip(residues,moduli))%M

for Z,alpha,m,(a,b,c,d) in (
    (97406569,73,97416721,(3735,9136,612,9851)),
    (94989637,181,95014261,(494,9735,941,9702)),
):
    A = (c+a,d+b,b-d,c-a)
    AJ = (A[1],-A[0],A[3],-A[2])
    assert Z<m<=Z+215444 and m%216 == alpha
    assert a*a+b*b == m and c*c+d*d == m+24
    for B in (A,AJ):
        u,v,w,x = B
        assert u*x-v*w == 24 and sum(z*z for z in B) == 4*m+48
    rows = []
    for p in (37,41):
        L = pair(p)
        src = tuple(image(A,z,p) for z in L)
        assert src == tuple(image(AJ,z,p) for z in L)
        assert sum(z in L for z in src) == sum(
            int(n%p == 0) + int(s%p == t%p == 0)
            for n,s,t in ((m,a,b),(m+24,c,d))
        )
        rows.append(next(g for g in sl(p)
                         if tuple(image(g,z,p) for z in src) == L))
    g = tuple(crt(col,(37,41)) for col in zip(*rows))
    assert (g[0]*g[3]-g[1]*g[2])%(37*41) == 1
    print(alpha,m,g)
