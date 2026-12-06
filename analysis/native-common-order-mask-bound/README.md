A common large order factor cannot, by itself, give a stronger grouping rate on \(H_m=9^m+25^m\). I proved an upper bound for a batch whose two orders reduce to \(1\) or a common prime \(q\) after freezing exponent prefixes. In the symmetric case with prefix step \(K\), the batch rejects only \(o(1)\) of each complete prefix grid if \(K=o(q^{1/3}\log q)\), even with arbitrary legal residues and prime-power depths.

The exact calculation also identifies where the overlap occurs. With an unramified repeat, the higher \(p\)-adic digits change a row’s weight but cannot move its hits between shared exponent cells. For the actual primes \(23,67\), two choices attaining the same individual maxima give joint rejection fractions \(1356/16951\) and \(1092/16951\). At \(19,271\), every pair of nonempty choices has a shared cell. These give both favorable and forced-overlap controls.

## The batch and its exact overlap

For the depth-two rows in #444, there are \(p^2-p+1\) endpoint-legal residues. For an earlier shift \(h\), exactly \(p-1\) of those residues reject it if \(h\not\equiv H_m\pmod p\). If it shares the endpoint’s low digit, the sole legal residue with that digit is \(H_m\bmod p^2\), and it rejects \(h\) precisely when their upper digits differ. That is a per-shift probability over row choices. The deterministic question here is how much the chosen rows can cover on the **same** exponent grid. [#444 grouped construction](https://github.com/Samsen879/a303656/pull/444)

Fix an odd prime \(q\), positive steps \(K_x,K_y\), and exponent prefixes \(u_0,v_0\). Admit any distinct inert primes \(p\ne3\) satisfying
\[
\bigl(\operatorname{ord}_p(9^{K_x}),\operatorname{ord}_p(25^{K_y})\bigr)
\in\{(q,q),(q,1),(1,q)\}.
\]
Write the two exponents as
\[
u=u_0+K_x(i+qx),\qquad v=v_0+K_y(j+qy),\qquad 0\le i,j<q.
\]
For a row \(a_p\bmod p^{e_p}\), let \(h_{ij}=9^{u_0+K_xi}+25^{v_0+K_yj}\) and
\[
s_p=\min\{v_p(9^{K_xq}-1),v_p(25^{K_yq}-1)\}.
\]
Conditional on \((i,j)\), the row reads a uniform value in the coset \(h_{ij}\bmod p^{\min(s_p,e_p)}\), with the value taken modulo \(p^{e_p}\). Indeed, an axis attaining the minimum generates all of \(1+p^{s_p}\mathbb Z\) at that precision. Raising \(1+p^{s_p}b\), \(p\nmid b\), to the \(p\)-th power increases the valuation of its difference from \(1\) by exactly one, by the binomial expansion. The other axis changes only the translate within that same coset. Distinct rows read separate \(p\)-parts of \(x,y\), so CRT gives independence **conditional on** \((i,j)\) on complete repeat periods.

Let \(F_p(i,j)\) denote the fraction rejected in that coset. If \(a_p-h_{ij}\) is nonzero at the capped precision, \(F_p\) is \(1\) for odd valuation and \(0\) for even valuation. If it is zero there, \(F_p=0\) for \(e_p\le s_p\), and otherwise
\[
F_p(i,j)=
\sum_{\substack{0\le b<e_p-s_p\\s_p+b\ {\rm odd}}}
(1-1/p)p^{-b}.
\]
The exact joint rejection fraction on a complete period is
\[
\boxed{\frac{1}{q^2}\sum_{i,j}\left(1-\prod_p(1-F_p(i,j))\right).}
\]
In particular, for \(s_p=1,e_p=2\), \(F_p=(1-1/p)\mathbf1_{B_p}\), where \(B_p\) is the set of cells with \(h_{ij}\equiv a_p\pmod p\). Every low digit can be chosen legally, including the endpoint digit by taking \(a_p=H_m\bmod p^{e_p}\). The shared-cell intersection remains in the formula. The expression also accounts for ramified repeats, where changing an upper digit can change the outcome even in a complete period.

There is a uniform depth comparison when all \(s_p=1\). Replacing depth two by arbitrarily deep legal rows with the same low choices improves each weight by at most \(1/[p(p+1)]\), since the limiting weight is \(p/(p+1)\). Each \(B_p\) has at most \(q\) cells because at least one axis has order \(q\). Also \(p\equiv1\pmod{2q}\). The possible improvement in the optimized union fraction is therefore at most
\[
\frac{1}{q}\sum_{k\ge1}\frac{1}{(2qk+1)(2qk+2)}
<\frac{1}{2q^3}.
\]
For this comparison, take the optimal deep low choices and realize the same choices at depth two. Thus higher precision in the unramified batch gives little extra coverage even after optimizing the common residue tuple.

## Why the batch cannot scale with a short prefix

Put
\[
G=\gcd\bigl(\Phi_q(9^{K_x}),\Phi_q(25^{K_y})\bigr),\qquad
A=(9^{K_x}-1)(25^{K_y}-1).
\]
For every row choice, including ramified rows and arbitrary depths, the fraction of a complete \(q\times q\) prefix grid on which the batch **can** reject is at most
\[
\boxed{
O\left(
\frac{\log q}{q}
+\frac{\log G}{q^{4/3}\log(2q+1)}
+\frac{\log A}{q\log(2q+1)}
\right).
}
\]
The bounding grid uses only the necessary congruence modulo \(p\). Thus the bound applies to actual shifts even when the higher-digit periods are incomplete.

- A one-active-axis row can hit at most one stripe, costing \(1/q\). Each such prime divides \(A\), and is at least \(2q+1\). This gives the last term.
- For a two-active-axis row the two values range over cosets of the order-\(q\) subgroup of \(\mathbb F_p^\times\). A zero target digit has no solutions because both values are squares and \(-1\) is a nonsquare. For a nonzero target digit, the number of cells is at most \(q^2/p+\sqrt p\). To see this, expand both coset indicators in characters trivial on the subgroup, extending even the principal character by zero at zero. The principal pair contributes \(q^2(p-2)/(p-1)^2\). Every other Jacobi sum has modulus at most \(\sqrt p\). Sum the normalized bound over \(p=2qk+1\le q^{4/3}\). The main terms are \(O((\log q)/q)\), and the square-root terms total \(O(1/q)\).
- For \(p>q^{4/3}\), the two-active count is \(O(q^{2/3})\) by the singleton case of Mit’kin’s coset bound. Its hypothesis is \(q^4<p^3\). Dividing by the nonzero target digit reduces to the equation \(\alpha X+\beta Y=1\) in two order-\(q\) subgroups, so the bound applies to arbitrary prefix coefficients. Each of these primes divides \(G\), hence there are at most \(\log G/\log(2q+1)\) of them. [Mit’kin bound, Lemma 2.1 of Macourt, Shkredov and Shparlinski](https://arxiv.org/pdf/1701.06192#page=5)

In particular, \(\log G\le(q-1)\min(K_x\log9,K_y\log25)+\log q\). For equal steps \(K_x=K_y=K\), removing any fixed positive fraction for arbitrarily large \(q\) therefore requires \(K\gg q^{1/3}\log q\). The exact \(G\) bound may be much stronger. It accounts for the supply of real primes with the two orders, as well as the largest possible hit set at each prime.

For the native interpretation, place the prefix grid inside
\[
m\le u<m+\lfloor m/4\rfloor,\qquad 0\le v<\lfloor m/2\rfloor .
\]
Every shift is below \(H_m\), since \(9^5<25^4\) and \(5<9\). They are distinct as integers because successive \(9^u\) terms differ by more than the entire range of the \(25^v\) term. Tiling the two prefix coordinates by complete length-\(q\) intervals gives the bound above, plus the fraction in the two incomplete end strips. If the grid is already filtered by other rows and its actual survivor density is \(\sigma\), divide this absolute bound by \(\sigma\) to bound the fraction of those survivors that the new batch can remove. This uses no independence from the earlier rows.

This rules out one scaling proposal for #444. It leaves open batches with larger ancillary periods and joins across different large order factors. I obtained no improved asymptotic sharing rate for the full construction, and the result concerns rejection of earlier shifts by congruence certificates.

## Native controls

- **Two active axes.** For \(q=11,K_x=K_y=1\), the exact gcd is \(G=23\cdot67\). Both orders are \(11\) at both primes. Take \(m=67804\), with \(u_0=m,v_0=0\). The endpoint is \(2\) modulo both prime squares. The legal rows \(22,54\) have respectively six and four cells and are disjoint. The equally large legal choices \(21,39\) intersect in \((8,3),(10,8)\). The joint optimum is \(1356/16951\), while the latter choices give \(1092/16951\).
- **Forced overlap with both endpoint digits pinned.** For \(q=3,(K_x,K_y)=(15,9)\), the orders before freezing are \((9,9)\) at \(19\) and \((15,27)\) at \(271\). After freezing they are \((3,1)\) and \((1,3)\). Every two nonempty masks are perpendicular stripes, hence intersect in exactly one cell. At \(m=8341380\) both legal residues can be taken as the full endpoint residue \(2\). The exact optimum is \(2796/5149\). Incrementing either residue by its physical prime keeps the stripe and fails endpoint legality.
- **Ramified exception.** At \(p=7,q=3,K_x=K_y=7,m=4116\), both repeat powers are \(295\bmod343\), giving \(s_7=2\). The two legal choices \(19,26\bmod49\) have the same low digit and reject zero and two cells respectively. At depth four, the corresponding rejection counts per matching cell are \(6\) and \(49\) among \(49\) literal higher repeats.

Adding the stated fixture’s repeat period multiplied by \(4K_xK_y\) to \(m\) keeps each of these profiles and the earlier-shift rectangle valid. Thus the finite controls also describe infinite sequences of actual endpoints.

```python
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def order(b, p):
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
    a, n = b % p, 1
    while a != 1:
        a = a*b % p
        n += 1
    return n

def phi_prime(b, q):
    return (b**q-1)//(b-1)

def h(u, v, mod):
    return (pow(9,u,mod)+pow(25,v,mod)) % mod

def reject(a, hval, p, e=2):
    r = (a-hval) % p**e
    if not r:
        return False
    i = 0
    while not r % p:
        i += 1
        r //= p
    return i % 2 == 1

def panel(q, kx, ky, p, r, low, expected):
    R = (p,r)
    L = q*p*r
    m = 4*kx*ky*L
    assert kx*L <= m//4 and ky*L <= m//2
    assert 9**5 < 25**4 and 5 < 9
    cells = list(product(range(q), repeat=2))
    masks, residues, endpoints = [], [], []
    for ell, b in zip(R,low):
        cap = ell**2
        gx, gy = pow(9,kx*q,cap), pow(25,ky*q,cap)
        assert gx % ell == gy % ell == 1
        axis = 0 if gx != 1 else 1
        assert (gx,gy)[axis] != 1
        H = h(m,m,cap)
        a = H if b == H % ell else b
        assert not reject(a,H,ell)
        S = {}
        for i,j in cells:
            u,v = m+kx*i, ky*j
            value = h(u,v,ell)
            S.setdefault(value,set()).add((i,j))
            if value != b:
                assert not reject(a,h(u,v,cap),ell)
                continue
            # A literal full orbit on an active higher-digit axis.
            hits = sum(reject(a,h(u+(kx*q*t if axis == 0 else 0),
                                  v+(ky*q*t if axis == 1 else 0),cap),ell)
                       for t in range(ell))
            assert hits == ell-1
        masks.append(S)
        residues.append(a)
        endpoints.append(H)

    w,z = (F(ell-1,ell) for ell in R)

    def union(x,y):
        return (w*len(x)+z*len(y)-w*z*len(x&y))/q**2

    x,y = (S[b] for S,b in zip(masks,low))
    info = len(x), len(y), len(x&y), union(x,y)
    assert info == expected
    assert union(x,y) == max(union(s,t) for s,t in
                             product(*(d.values() for d in masks)))
    assert endpoints == [2,2]
    for a,H,ell in zip(residues,endpoints,R):
        if a == H:
            assert reject(a+ell,H,ell)
    print(q, (kx,ky), R, m, [(order(9,i),order(25,i)) for i in R], info)
    if q == 11:
        left,right = masks[0][21], masks[1][39]
        assert (len(left),len(right)) == (6,4)
        assert left & right == {(8,3),(10,8)}
        assert not reject(21,endpoints[0],p)
        assert not reject(39,endpoints[1],r)
        assert union(left,right) == F(1092,16951)
        print("Other legal maxima", sorted(left&right), union(left,right))

assert gcd(phi_prime(9,11),phi_prime(25,11)) == 23*67
panel(11,1,1,23,67,(22,54),(6,4,0,F(1356,16951)))
panel(3,15,9,19,271,(2,2),(3,3,1,F(2796,5149)))

p,q,kx,ky,m = 7,3,7,7,4116
assert q*kx*p*p == m//4
assert order(pow(9,kx,p),p) == order(pow(25,ky,p),p) == 3
assert pow(9,21,343) == pow(25,21,343) == 295
assert 295 % 49 == 1 and h(m,m,49) == 2
C = [(i,j) for i,j in product(range(q),repeat=2)
     if h(m+kx*i,ky*j,p) == 5]
assert C == [(0,1),(2,0)]
for a,size in ((19,0),(26,2)):
    assert not reject(a,h(m,m,49),p)
    assert sum(reject(a,h(m+kx*i,ky*j,49),p) for i,j in C) == size
    for i,j in C:
        n = sum(reject(a,h(m+kx*(i+q*t),ky*j,p**4),p,4)
                for t in range(p*p))
        assert n == (6 if a == 19 else 49)
print("Ramified p=7", C, "depth-two counts 0,2; depth-four lifts 6,49")
```

```text
11 (1, 1) (23, 67) 67804 [(11, 11), (11, 11)] (6, 4, 0, Fraction(1356, 16951))
Other legal maxima [(8, 3), (10, 8)] 1092/16951
3 (15, 9) (19, 271) 8341380 [(9, 9), (15, 27)] (3, 3, 1, Fraction(2796, 5149))
Ramified p=7 [(0, 1), (2, 0)] depth-two counts 0,2; depth-four lifts 6,49
```

## Replay

Run `python common_order.py`. The finite controls are independent of the asymptotic mask bound, which is proved above.
