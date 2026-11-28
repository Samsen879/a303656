# A uniform dyadic inverse-square large-factor tail

This strengthens #119’s middle-range inverse-square estimate and its uniform tail bound. The original proof handles clipped endpoint progressions by extending them to full dyadic blocks. The improvement comes from averaging the exact binary valuations of the Fourier frequencies, then moving both cutoffs. [#119, large-square-factor tail](https://github.com/Samsen879/a303656/blob/f424b13/analysis/primitive_dyadic_menu_139_372.md#L557-L595)

For every \(\epsilon>0\), uniformly over \(q=2^n\ge8\), odd \(b\), real \(G\ge1\), and \(q^{23/16}\le X\le q^2\), I obtain
\[
\boxed{
\#\{(g,\ell)\in\mathbb Z_{>0}^2:\ g>G,\ g\text{ odd},\ g^2\ell\le X,\ g^2\ell\equiv b\pmod q\}
\ll_\epsilon \frac{X}{qG}+X^{1/3}q^{-1/24+\epsilon}.}
\]
On #119’s range \(q^{1.49}\le X\le q^{1.51}\), the exponent in the second term ranges from \(0.455+\epsilon\) to \(0.461667+\epsilon\). On the original middle range alone, the interval discrepancy is \(O_\epsilon(q^{0.4475+\epsilon})\), uniformly in the odd residue, the target interval, and clipped endpoints.

### Proof

Let \(I\) be any interval of length at most \(D\), where \(q^{1/4}\le D\le q\). For \(1\le h\le H=\lfloor q^{1/8}\rfloor\), put \(v=v_2(h)\), \(m=q/2^v\), \(s=\lceil\log_2(m)/4\rceil\), and \(P=2^s\). On each odd class \(g=u+Pt\), the inverse-square phase modulo \(m\) is cubic. Its coefficients before multiplication by \((h/2^v)b\) are
\[
c_j=(-1)^j(j+1)P^j u^{-2-j},\qquad 0\le j\le3.
\]
All higher terms vanish since \(P^4\) is divisible by \(m\). The cubic coefficient has valuation \(3s+2\), so the exact reduced phase denominator is \(K=2^{\max(0,\log_2 m-3s-2)}\asymp m^{1/4}\).

On a class with \(N\ge1\) terms, cubic differencing gives
\[
|S| \ll_\epsilon q^\epsilon
\bigl(NK^{-1/4}+N^{3/4}+K^{1/4}N^{1/4}\bigr).
\]
Indeed, two differences give a geometric sum with linear coefficient \(6\alpha ij\), where \(\alpha\) is the cubic leading coefficient. The zero shifts cost \(O(N^3)\) in the fourth-power bound. For the other shifts, group by \(|ij|\le N^2\) and use the divisor bound. The reduced denominator of \(6\alpha\) is comparable to \(K\). Each period in \(|ij|\) costs \(O(N+K\log(2K))\), giving the displayed estimate after taking fourth roots.

Every power of \(N\) in this estimate is positive. Thus even a one-term progression can be bounded using \(N\ll D/P\). Empty progressions contribute zero. Summing over classes gives
\[
|S_h(I)|\ll_\epsilon q^\epsilon\left(
Dq^{-1/16}2^{v/16}
+D^{3/4}q^{1/16}2^{-v/16}
+D^{1/4}q^{1/4}2^{-v/4}\right),
\]
where \(S_h(I)=\sum_{g\in I,\ g\ {\rm odd}}e^{2\pi i h b g^{-2}/q}\). In Erdős–Turán, the first frequency weight satisfies
\[
\sum_{h\le H}\frac{2^{v_2(h)/16}}h
\ll \log(2H)\sum_{v\ge0}2^{-15v/16}.
\]
The other two weights are smaller. The \(D/H\) term is absorbed by \(Dq^{-1/16}\). The discrepancy for any target arc is therefore
\[
O_\epsilon\!\left(q^\epsilon
[Dq^{-1/16}+D^{3/4}q^{1/16}+D^{1/4}q^{1/4}]\right).
\]
This is the only external analytic input besides the elementary divisor bound. [Erdős–Turán, Theorem III](https://www.renyi.hu/~p_erdos/1948-02.pdf)

For the full tail, write \(X=q^\rho\), \(\beta=(\rho+1/16)/3\), and \(E=\beta-1/16=\rho/3-1/24\).

- For \(g\le q^E\), count the one \(\ell\)-progression directly. This costs \(O(X/(qG)+q^E)\).
- For \(q^E<g\le q^\beta\), use dyadic intervals \(D<g\le2D\), clipped as needed. Here \(\ell\le X/D^2<q\), so each \(g\) gives at most its least positive inverse-square residue. The arc main terms sum to \(O(X/(q\,q^E))=O(q^E)\). Since \(\beta\ge1/2\), all three discrepancy terms at \(D\le q^\beta\) are \(O_\epsilon(q^{E+\epsilon})\), after absorbing the block logarithm.
- For \(g>q^\beta\), count by \(\ell\). Each odd \(\ell\) admits at most four square-root classes modulo \(q\), and \(g\le\sqrt X\le q\). The cost is \(O(Xq^{-2\beta})=O(q^E)\).

### Exact controls

Use the adjacent labels \(634=3^2+5^4\) and \(3152=3^3+5^5\). At \(q=32768\), take \(b=(634-3152)/2\bmod q=31509\) and \(X=\lfloor q^{3/2}\rfloor=5931641\). The old middle range contains 18 odd \(g\). Its sole counted pair is \((167,101)\), giving the genuine circle vector \((1503,1837)=167(9,11)\). At \(g=169\), the required residue is \(22853\) and the height permits only \(\ell\le207\). The control also exposes the high-frequency boundary: at \(h=q/8\), every odd \(g\) has \(g^{-2}\equiv1\bmod8\), so the phase is constant and there is no cancellation.

```python
from math import gcd, isqrt

# Complete count comparison for every odd b at these moduli, with G=1.
for n in range(3, 11):
    q = 1 << n
    X = isqrt(q**3)
    direct, inverse = [0]*q, [0]*q
    for g in range(3, isqrt(X)+1, 2):
        T = X//g**2
        for ell in range(1, T+1, 2):
            direct[g*g*ell % q] += 1
        for b in range(1, q, 2):
            r = b*pow(g, -2, q) % q
            inverse[b] += max(0, 1+(T-r)//q)
    assert direct == inverse
    for v in range(n):
        m = 1 << (n-v)
        s = (n-v+3)//4
        P = 1 << s
        for g in range(1, q, 2):
            t, u = divmod(g, P)
            c = [(-1)**j*(j+1)*P**j*pow(u, -2-j, m) for j in range(4)]
            assert sum(c[j]*t**j for j in range(4)) % m == pow(g, -2, m)
            assert m//gcd(m, c[3]) == 1 << max(0, n-v-3*s-2)

q = 1 << 15
X = isqrt(q**3)
L, U = 3**2+5**4, 3**3+5**5
b = ((L-U)//2) % q
mid = [(g, b*pow(g, -2, q) % q) for g in range(1, isqrt(X)+1, 2)
       if q**49 < g**100 <= q**51]
assert len(mid) == 18
assert [(g, l) for g, l in mid if g*g*l <= X] == [(167, 101)]
assert dict(mid)[169] == 22853 > X//169**2
assert 1503**2+1837**2 == 2*167**2*101
assert (1503**2+1837**2+U-L) % (2*q) == 0
assert {(q//8*r) % q for _, r in mid} == {20480}
```

The finite replay checks the exact local identities. The stronger tail leaves #119’s displacement exponent unchanged. Its limiting estimate is the separate completed-circle error \(m^{43/96+r/16}\), which meets the main term \(m^{2r-1}\) at \(r=139/186\). The new bound concerns the large-gcd count and requires no ordinary-height restriction on the adjacent labels. [#119, completion and endpoint](https://github.com/Samsen879/a303656/blob/f424b13/analysis/primitive_dyadic_menu_139_372.md#L57-L159)
