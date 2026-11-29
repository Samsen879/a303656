from math import gcd, isqrt

def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = 1
    return out

def norm(f):
    return all(p % 4 != 3 or v % 2 == 0 for p, v in f.items())

def p1(f):
    return norm(f) and sum(v % 2 for p, v in f.items() if p != 5 and p % 4 == 1) <= 1

def rows(n):
    c, x = 0, 1
    while x + 1 < n:
        d, y = 0, 1
        while x + y < n:
            yield c, d, n-x-y
            d, y = d+1, 5*y
        c, x = c+1, 3*x

def menu(n):
    pool = list(rows(n))
    sources = [(c, d, r, factors(r)) for c, d, r in pool]
    sources = [(c, d, r, f) for c, d, r, f in sources if norm(f)]
    edges = []
    for c, d, r, _ in sources:
        for C, D, R in pool:
            if c == C or d == D:
                continue
            h = gcd(r, R)
            if 1 < h < min(r, R) and norm(factors(h)) and p1(factors(r//h)):
                edges.append((h,c,d,C,D,p1(factors(h))))
    return (len(pool), len(sources), sum(p1(f) for _,_,_,f in sources),
            sorted(edges), sum(e[-1] for e in edges))

def main():
    primes = (73,193,577,61,33317)
    assert all(factors(p) == {p:1} and p%4 == 1 for p in primes)
    old, new = 32517412, 32517392
    assert old == 4*73*193*577 and new == 16*61*33317
    for p,q in ((73,193),(73,577),(193,577)):
        m = p*q
        assert pow(3,48,m) == pow(5,576,m) == 1
        y = [pow(5,d,m) for d in range(576)]
        matches = [(c,d) for c in range(48) for d in range(576)
                   if (pow(3,c,m)+y[d]-32)%m == 0]
        assert matches == [(3,1)]
    assert pow(3,10,61) == pow(5,30,61) == 1
    assert pow(3,48*5,16*61) == 1
    assert gcd(33317,3*(3**10-1)) == 1
    assert 2*3**50 + 25 > 5**29
    for t,(k,d,h) in enumerate(((2,29,244),(1,9,122),(9,11,122),(7,4,122),(3,4,122))):
        c = 3+48*(t or 5)
        n = 3**c+32517417
        residues = [n-3**(c-k-j)-5**d for j in (0,10)]
        assert all(r>new and gcd(r,16*61)==h for r in residues)
        assert any(gcd(r,new)==h for r in residues)
        assert p1(factors(h)) and p1(factors(new//h))
    assert all(pow(52-pow(3,c,61),30,61) == 60 for c in range(0,10,2))
    assert pow(5,30,61) == 1
    n=32517444
    a,b,c,edges,F = menu(n)
    assert (a,b,c)==(176,43,24) and edges[0][0]==2
    assert not any((e[1],e[2]) in ((3,1),(3,2)) for e in edges)
    a,b,c,edges,F=menu(3191685785)
    assert (a,b,c,len(edges),F)==(280,28,0,224,221)
    assert edges[0]==(13,1,10,0,0,True)
    assert [e for e in edges if e[1:3]==(1,2)]==[(221,1,2,6,4,False)]
    a,b,c,edges,F=menu(3379129346)
    assert (a,b,c,F)==(280,15,0,1)
    assert edges==[(7858,6,2,11,9,True)]
    assert not norm(factors(3376999074))
    print("PASS: all three joint periods, five source-switch phases, and three complete menus")

if __name__ == "__main__":
    main()
