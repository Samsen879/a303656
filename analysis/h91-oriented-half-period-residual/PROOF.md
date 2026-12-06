The half-period test and the residual norm can be joined by an **exact, orientation-sensitive valuation test**. It uses the anchor modulo \(r\), the fixed source \(A^{2j}\), and only the \(r\)-adic digits of the anchor exponent retained by the clock. At the actual \(1523\) anchor, dropping those digits changes the answer from even to odd. Taking the reciprocal trace alone also loses the assigned valuation.

### Exact test on the even clock

Use the literal \(j,n,H=DM\) in the replay below. Put
\[
A=\frac{7969+2520\sqrt{10}}{31},\quad
B=39480499+12484830\sqrt{10},\quad
w_u=(A^j B^{n+Hu})^2.
\]
For \(P(X)=X^4+356X^3+49286X^2+356X+1\), the norm polynomial satisfies \(10000w_u^2Q(u)=P(w_u)\). The integer residual is \(31^{4j}Q(u)/(199\cdot6367\cdot1523)^2\).

Let \(r\notin\{2,3,5,11,23,31\}\) be prime, and assume \(\operatorname{ord}_r(B^2)\mid H\), equivalently \(d_r\mid M\). Set
\[
\chi=(10/r),\qquad N=(r-\chi)/2,\qquad
s_0=\tfrac12 v_r\bigl(D_N(38)-2\chi\bigr),\qquad s=s_0+v_r(H),
\]
where \(D_N(x+x^{-1})=x^N+x^{-N}\). If \(P(w_0)\not\equiv0\bmod r\), every term is a unit at \(r\). Otherwise let \(\rho\) be the unique root of \(P\) lifting the **actual** \(w_0\bmod r\). Work in the split embedding or the unramified quadratic extension, as appropriate. Define
\[
c=n\bmod r^{v_r(H)},\qquad
U=(A^{2j}B^{2c})^N,\qquad g=v_r(U-\rho^N).
\]
Then
\[
\boxed{\min\{v_r(Q(0)),s\}=\min\{g,s\}.}
\]
For an unpeeled \(r\equiv3\bmod4\) in this branch, \(r\) vetoes the two-square residual at **every** \(u\ge0\) exactly when \(0<g<s\) and \(g\) is odd.

To prove the formula, write \(\lambda=(3+\sqrt{10})^2\), so \(B=\lambda^5\) and \(\lambda^N\equiv\chi\bmod r\). The identity
\[
D_N(38)-2\chi=(\lambda^N-\chi)^2/\lambda^N
\]
gives \(v_r(B^{2N}-1)=s_0\), since \(r\nmid10\). The order of \(B^2\bmod r\) divides both \(N\) and \(H\). Raising from that order to \(N\) or \(H\) gives \(v_r(B^{2H}-1)=s\). The roots of \(P\) are simple at the stated primes. Thus \(v_r(Q(0))=v_r(w_0-\rho)=v_r(w_0^N-\rho^N)\), where the last equality uses \(r\nmid N\) and \(w_0/\rho\equiv1\bmod r\). The quotient \(w_0^N/U=(B^{2N})^{n-c}\) is \(1\bmod r^s\). This proves the clipped equality. If the anchor depth is below \(s\), it stays constant. At depth at least \(s\), the simple-root derivative and the nonzero first clock digit give an affine bijection for \(Q(u)/r^s\bmod r\). Lifting its unique zero one more digit produces both exact depths \(s\) and \(s+1\), so one of those depths is even.

In particular, when \(r\nmid H\) and \(s_0\ge2\), the exact **depth-one** veto test after matching the root is just
\[
j\,\frac{A^{2N}-1}{r}\ne\frac{\rho^N-1}{r}\pmod r.
\]
The two quotients are defined because both powered residues are \(1\bmod r\). This is the remaining simultaneous arithmetic read for that depth.

### What the reciprocal trace loses

With \(g_-=v_r(U-\rho^{-N})\), the reciprocal trace gives the **sum** \(g+g_-\), by
\[
U\bigl(U+U^{-1}-\rho^N-\rho^{-N}\bigr)
=(U-\rho^N)(U-\rho^{-N}).
\]
At the literal \(1523\) anchor, \(s_0=1\), \(s=3\), and the matched depths are \((g,g_-)=(2,1)\). Using \(c=0\) instead of \(c=1799228\) gives \((1,1)\) and would falsely report an odd valuation below the clock depth. This control uses the peeled prime \(1523\), whose actual valuation is two throughout the even clock.

There is also an algebraic obstruction to replacing the source comparison by a multiplicative identity in the Pell unit. For any root \(\rho\) of \(P\), the three numbers \(A,B,\rho\) are multiplicatively independent modulo roots of unity. The two valuations of \(A\) above \(31\) are \(1,-1\), from \(A=(63+20\sqrt{10})^2/31\) and \(63^2-10\cdot20^2=-31\). Both \(B\) and \(\rho\) are algebraic units. After removing the \(A\)-exponent, use the involution fixing \(B\) and sending \(\rho\) to \(\rho^{-1}\). It exists over \(\mathbb Q(\sqrt{-11},\sqrt{10})\) because for \(t=\rho+\rho^{-1}=-178\pm40\sqrt{-11}\),
\[
N_{\mathbb Q(\sqrt{-11})/\mathbb Q}(t^2-4)=50000\cdot48576.
\]
This is nonsquare, and dividing \(t^2-4\) by \(10\) changes its norm by a square. Hence \(t^2-4\) stays nonsquare after adjoining \(\sqrt{10}\). Since \(t\) is nonreal, \(\rho\) is not a root of unity, and the involution forces its exponent to vanish.

The remaining proof obligation is to control the **same-root congruence** at primes satisfying the half-period depth test. Multiplicative independence leaves that congruence open. The certificate evaluates a specified prime and leaves the global two-square criterion unresolved, including primes that veto only some clock positions.

### Standalone replay

```python
S = 157081129293072600000
D = 199**2 * 6367**2 * S
H = D * 761 * 1523**2
j = 136817663614266234600099 + 13*199*S*3976
n = 10995679050515117110960 + 150*199*S*3976 + D*336788
B = (39480499, 12484830)

def pell_power(a, k, m):
    def mul(u, v):
        x, y = u
        z, w = v
        return (x*z+10*y*w) % m, (x*w+y*z) % m
    b = (1, 0)
    while k:
        if k & 1:
            b = mul(b, a)
        a, k = mul(a, a), k//2
    return b

def P(x):
    return (((x+356)*x+49286)*x+356)*x+1

r = 1523
m, N = r**4, (r-1)//2

def depth(x):
    return max(k for k in range(5) if x % r**k == 0)

def lift(x, F, derivative):
    step = r
    while step < m:
        assert F(x) % step == 0
        x += step * (-(F(x)//step)*pow(derivative(x), -1, r) % r)
        step *= r
    return x

root10 = lift(1034, lambda x: x*x-10, lambda x: 2*x)
rho = lift(1245, P, lambda x: ((4*x+1068)*x+98572)*x+356)

def ev(pair):
    return (pair[0]+root10*pair[1]) % m

a = ev(pell_power((7969,2520), 2*j, m))*pow(31,-2*j,m) % m
b = ev(pell_power(B, 2, m))
c = n % r**2
w = a*pow(b,n,m) % m
assert c == 1799228 and w % r == 1245 and depth(H) == 2
assert P(w)*pow(10000*w*w,-1,r**3) % r**3 == 1487*r*r
assert depth(2*pell_power((19,6),N,m)[0]-2) == 2
assert depth(pow(b,H,m)-1) == 3

plus, minus = pow(rho,N,m), pow(rho,-N,m)
assert depth(plus-minus) == 1

def reads(k):
    u = pow(a*pow(b,k,m) % m,N,m)
    return depth(u-plus), depth(u-minus), depth(u+pow(u,-1,m)-plus-minus)

assert reads(n) == reads(c) == (2,1,3)
assert reads(0) == (1,1,2)
```
