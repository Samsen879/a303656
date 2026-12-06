from pathlib import Path
import sys
import replay as r
import sixth121 as s
import eighth_one_parent as eight
import q1_eighth_family as fam
import ninth_matched_fibers as nine

p = 11
mod = eight.mod
F, parent, rows, cols = fam.setup(Path(sys.argv[1]))
free_rows = tuple(j for j in range(33) if j not in rows)
assert free_rows == (14, 15, 26, 27, 28, 29, 30, 31)
charts, packets = {}, {}

def entry(alpha, U, V, Z):
    if alpha not in charts:
        X = parent(alpha)
        _, H, plane, B, L, Q = eight.packet(F, X, rows, cols)
        K, inv, *_ = fam.extract(B, L, Q)
        basis = [r.divide(h, p) for h in H[:6]] + [r.divide(H[6], p*p)]
        assert r.Frame(basis, 7).rank == 7
        charts[alpha] = nine.graph9(F, X, rows, cols), H, plane, K, inv
    g, H, plane, K, inv = charts[alpha]
    w, eta, y = inv(U, V, 0, 0, Z)
    assert not any(K(w, eta))

    def value(y):
        raw, x = g(r.shift(plane(w), H, y))
        assert tuple(F(x, p**9)[j] for j in free_rows) == tuple(p**4*v for v in raw)
        return r.divide(raw, p**3), x

    key = (alpha, w)
    if key not in packets:
        packets[key] = s.poly2(lambda y: value(y)[0], 7, p*p)
    C = packets[key]
    b, x = value(y)
    assert mod(s.peval(C, y), p*p) == b
    c = r.divide(b, p)
    M = [mod(v, p) for v in zip(*s.derivative(C, y))]
    d = r.Frame(M, 7).solve(r.negative(c))
    if d is not None:
        _, x9 = value(r.add(y, d, p))
        assert not any(F(x9, p**9))
    x8 = mod(x, p**8)
    assert not any(F(x8, p**8))
    assert F(x8, p**9)[27] == c[3]*p**8
    for j in range(32):
        assert F(r.add(x8, r.unit(32, j), p**8), p**9)[27] == c[3]*p**8
    return M, c, x8, d

lines = []
for alpha in (0, 1):
    line = [entry(alpha, 1, 2, (0, 0, 0, 0, z)) for z in range(p)]
    for z, (M, c, _, d) in enumerate(line):
        h = (z+2*alpha) % p
        first = 2 if h == 5 else 3
        assert r.Frame(list(zip(*M)), 8).right == [r.unit(8, j) for j in range(first, 8)]
        assert c[3] == 6*(h-1)*(h-9) % p
        assert not any(c[4:]) and (h != 5 or c[2] == 9)
        assert (d is not None) == (h in (1, 9))
    lines.append(line)
    print("line", alpha, "live", [z for z, row in enumerate(line) if row[-1] is not None])

A, a, xa, _ = lines[0][5]
B, b, xb, _ = entry(1, 0, 0, (1, 0, 0, 0, 0))
assert mod(xa, p*p) == parent(0) != parent(1) == mod(xb, p*p)
assert a == (2,6,9,3,0,0,0,0) and b == (8,6,3,3,0,0,0,0)
assert A[:2] == [(0,6,5,9,4,1,6), (10,10,0,0,0,0,0)]
assert B[0] == (0,2,0,0,0,0,0) and B[2] == (3,9,0,0,0,0,0)
assert all(not any(A[j]) for j in range(2,8))
assert all(not any(B[j]) for j in (1,3,4,5,6,7))
for d in [(0,)*7] + [r.unit(7, j) for j in range(7)]:
    d1 = 6*(r.dot(A[0], d)+5) % p
    d0 = 4*(r.dot(A[1], d)+3-9*d1) % p
    v = r.add(a, r.matvec(A, d))
    assert mod(r.add(b, r.matvec(B, (d0,d1,*d[2:]))), p) == mod(
        (v[0],8*v[2],v[1],*v[3:]), p)
for label, x in (("A", xa), ("B", xb)):
    print(label, x, r.digest(x))

assert len({row[2] for line in lines for row in line}) == 22
assert r.digest(xa)=="37524a018b60f07af03edfb0be231c9454cf34b3e2d137eb38360ba23b4753d7"
assert r.digest(xb)=="e32deed65fc4ef78b936b94bcfe2bf7af9566c070f5c43bc4aafa829e326f167"
print("22 distinct line fibres; 4 live; total",4*p**31)
