from math import gcd, isqrt

def root(n):
    if n < 0:
        return None
    d = isqrt(n)
    return d if d*d == n else None

def D(u,v):
    x = u**4+12*u**3*v+24*u*u*v*v+28*u*v**3+11*v**4
    return 15*x*x-14*(u*u+u*v-v*v)**4

def direct(m,n):
    a,b = m+n,m-n
    return all(root(k*(k*a**4-16*m*n*b*b)) is not None
               for k in (15,75))

def descent(H):
    M = isqrt(4*H-1)
    out, counts = set(), [0,0,0]
    for u in range(M+1):
        for v in range(0 if u==0 else -M, M+1):
            g = abs(u*u+u*v-v*v)
            if gcd(u,v)!=1 or g%2!=1 or g>2*H:
                continue
            counts[0] += 1
            d = root(D(u,v))
            if d is None:
                continue
            counts[1] += 1
            for z in {g*g-d,g*g+d}:
                b = root(z//2) if z%2==0 else None
                if b is None:
                    continue
                counts[2] += 1
                for e in (0,1):
                    for a in {g<<e,-(g<<e)}:
                        for B in {b<<e,-(b<<e)}:
                            m,n = (a+B)//2,(a-B)//2
                            if (a+B)%2==0 and m and abs(m)<=H and 1<=n<=H and gcd(m,n)==1:
                                assert direct(m,n)
                                out.add((m,n))
    return out,counts

assert descent(4096) == ({(1,1)},[12518,2,4])
assert descent(64)[0] == {(m,n) for m in range(-64,65) if m
                          for n in range(1,65) if gcd(m,n)==1 and direct(m,n)}
assert not any(D(u,1)%61==0 for u in range(61))
assert [u for u in range(37) if D(u,1)%37==0] == [28,32]


from replay_tower import gates
assert not any(gates(a,250,0,1) for a in (10,50))
for p in (11,13,17,19,23,29,31,41,43,53,59,61,67,73,89,97):
    sq={i*i%p for i in range(1,p)}
    expected=2*sum((4+5*z-x)*pow(2,-1,p)%p in sq
        for x in range(p) if 15*x*x%p==14%p
        for z in range(p) if 75*z*z%p==74%p)
    actual=sum(D(u,1)%p==0 for u in range(p))+(D(1,0)%p==0)
    assert actual==expected,(p,actual,expected)
for u in (28,32):
    assert all(D(u+37*j,1)%37==0 and D(u+37*j,1)%37**2!=0 for j in range(37))
print('Exact 4096 frontier, 16 finite-projective gates, and all mod-37 lifts PASS.')
