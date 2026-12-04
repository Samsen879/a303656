M = 216 * 13**2
n = (30*M)**2
X, H = 27*n**15, 9*n**10
norms = []

for t, w0, wseed, seeds, amp in [
    (5, 6*n**6//5, 6, [(73,-905),(181,-203)], 2*(30*M)**3),
    (7, 8*n**6//5+n**3//6, 8, [(73,-1031),(181,-595)], 3*(30*M)**3//2),
]:
    w = w0 + (wseed-w0) % (t*M)
    c, q = 2*w+t, 3*w+t
    Q = c*c+q*q
    norms.append(Q)
    for phase, seed in seeds:
        for sign in (-1, 1):
            s = sign*amp + (seed-sign*amp) % M
            ell, b = 24+t*s, w*s+24*(w-1)//t
            a, e = ell+2*b, ell+3*b
            N4 = (a-q)**2+(e+c)**2
            m = N4//4
            D = a*c+e*q
            assert a*q-e*c == 24 and N4 % 4 == 0
            assert m % 216 == phase and N4 % 13 == 0 and N4 % 169 != 0
            assert X <= 3*(m-H) and m <= X and sign*D > 0
            assert t*D == ell*Q-24*(2*c+3*q)
            assert D*D == Q*(4*m+48-Q)-576

Q, R = norms
A, N = 9*R-16*Q, 9*(R*R+576)-16*(Q*Q+576)
assert A > 0 and 2*(N-48*A) > 4*X*A and 4*(N-48*A) < 12*X*A
assert all(4 <= (s*72*7+t*96*5) % 35 <= 31
           for s in (-1,1) for t in (-1,1))

from fractions import Fraction as F
B=F(2,5); f=B-F(1,6); lam=f+B-F(1,2)
assert F(1,2)*Q*Q <= X*(R-F(16,9)*Q) <= F(3,5)*Q*Q
assert f-lam/2==F(1,6)
pairs=4*B-1
assert pairs-2*f==F(2,15) and pairs-f-lam/2==F(3,10)
print("Eight original phase/branch atoms; exact 3:4 crossing selector; four inverse-dot separations.")
print("Signed upper exponent 2/15; same-family absolute lower exponent 3/10; relative saving 1/6.")
