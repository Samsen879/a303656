A = 3**540 - 3**113 + 7986363
D = 441 * 39929
T0 = 5**5

def F(t):
    return t**54 - t**40 + A

def H(t):
    q, r = divmod(F(t), D)
    assert r == 0
    return q

C = H(T0)
assert C.bit_length() == 832
assert D == 21**2 * (100**2 + 173**2)
for p, root, fp, cp in [(3,2,1,1), (7,3,2,2)]:
    assert T0 % p == root and F(T0) % p**2 == 0
    assert (54*pow(T0,53,p) - 40*pow(T0,39,p)) % p == fp
    assert F(T0)//p**2 % p == cp
    row = []
    for h in (1, 2):  # T0 - b = 441*h
        kappa = fp*(441//p**2)*h % p
        delta = (1-cp*pow(kappa,-1,p)) % p
        veto = delta in {j*j % p for j in range(1,p)}
        row.append((delta, veto))
    print(p, row)
assert H(T0+D) % 9 == 6
assert H(T0+3*D) % 49 == 35
