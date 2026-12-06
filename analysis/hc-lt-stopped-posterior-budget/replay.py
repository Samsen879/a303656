from fractions import Fraction as F
from itertools import product
from math import lcm

for r, q in product((10, 14), (11, 19)):
    T = lcm(42, q - 1)
    H = [[0]*49 for _ in range(q)]
    for c, d in product(range(1, T, 2), range(int(r == 10), T, 2)):
        x = (pow(3, c, q) + pow(5, d, q)) % q
        z = (pow(3, c, 49) + pow(5, d, 49)) % 49
        H[x][z] += 1
    S = [sum(row[z] for row in H) for z in range(49)]
    labels = sum(S)
    scale = q*labels
    native = independent = F(0)
    alarms = 0
    for x in range(q):
        w = [(q+1)*S[z] - q*H[x][z] for z in range(49)]
        total = sum(w)
        for t in range(7):
            A = sum(w[t::7])
            U = F(8, 7)*(total-A)
            old = U + F(A, 7)
            lifted = [U+w[z] for z in range(t, 49, 7)]
            assert sum(lifted)/7 == old
            assert sum((v-old)**2 for v in lifted)/7 <= F(A*A, 7)
            alarms += 2*U < old
            native += F(A, scale)**2
            independent += (F(total, scale)*F(sum(S[t::7]), labels))**2
    assert (native == independent) if q == 11 else (native > independent)
    print(r, q, native/(7*q), independent/(7*q), alarms)
