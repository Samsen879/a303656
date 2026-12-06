from itertools import product

p = 5
G = {(x, y) for x in range(2*p+1) for y in range(2*p+1-x)}

def distance(S):
    blocks = [[y for x, y in S if x % p == i] for i in range(p)]
    best = min(map(len, blocks))
    for b, c in product(range(p), repeat=2):
        if b or c:
            weight = sum(
                min(sum((a + (b+c*i)*y) % p != 0 for y in Y)
                    for a in range(p))
                for i, Y in enumerate(blocks)
            )
            best = min(best, weight)
    return best

assert len(G) == 66 and distance(G) == 9
for delta in range(2, 10):
    S = set(product(range(p), range(min(delta, p+2))))
    S |= {(i+p, y) for i in range(p) for y in range(max(0, delta-p-2))}
    assert S <= G and len(S) == p*delta and distance(S) == delta
    print(delta, len(S))
