from math import isqrt

X = 2**16
norms = {a*a+b*b for a in range(isqrt(2*X)+1)
         for b in range(isqrt(2*X-a*a)+1)}
for r, d0, h0 in ((10,1,6), (14,0,2)):
    H = [[], []]
    for c in range(2,X.bit_length(),2):
        for d in range(d0,X.bit_length(),2):
            h = 3**c+5**d
            if 2*h <= X:
                z = (h-h0) % 16
                assert z in (0,8)
                H[z//8].append(h)
    hits, positive, common = [0,0], [0,0], 0
    for n in range(X+(r-X)%24,2*X+1,24):
        g = [sum(n-h in norms for h in hs) for hs in H]
        for j in range(2):
            assert not g[j] or (n-h0-8*j) % 16 == 4
            hits[j] += g[j]
            positive[j] += g[j] > 0
        common += g[0]*g[1]
    assert all(positive) and common == 0
    print(r, list(map(len,H)), hits, positive, common)
