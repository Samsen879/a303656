from itertools import product

M = 216 * 13**2
n = (M + 1)**8
q, X, H = n**12, 27*n**30, 9*n**20
assert q**5 < X**2 < (4*q)**5
assert 17**512 <= X < 17**1024  # 17 is in the original box 2

for (alpha, A0), c, sign in product(
    [(73, 223), (181, 61)], [1, q-M], [-1, 1]
):
    b0 = A0 - 24
    b0 += M * ((-24*pow(c, -1, q)-b0)*pow(M, -1, q) % q)
    b = sign * 7*n**15
    b += (b0 - b) % (M*q)
    A = (24 + b*c) // q
    assert A*q - b*c == 24 and (A-A0) % M == 0

    f = (A-q)**2 + (b+c)**2
    assert f % 4 == 0
    m = f // 4
    assert m % 216 == alpha and f % 13 == 0 and f % 169 != 0
    assert (f+96) % 13 != 0 and (c*c+q*q) % 13 != 0
    assert X <= 3*(m-H) and m <= X

    Q = c*c + q*q
    y = b*Q + 24*c
    def boundary_square(t):
        return q*q*(Q*(4*t+48-Q)-24**2)
    assert sign*y > 0 and y*y == boundary_square(m)
    assert boundary_square(m-H) < y*y < boundary_square(m+H)
    # Z=m-H gives the upper atom. Z=m gives the lower atom.
print("Eight native endpoint controls passed.")

