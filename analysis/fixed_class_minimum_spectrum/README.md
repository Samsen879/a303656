**A congruence class has an exact spectrum of possible first shifts.** Every shift \(H=3^c+5^d\) for which the residue \(a-H\) is a sum of two squares modulo \(M\) occurs as the **true minimum** for infinitely many integers \(n\equiv a\pmod M\). The smallest such shift is the sharp uniform lower bound on the class. The true minimum is unbounded among represented integers in any class that admits a shift.

There is also a bound in the other direction. **Deepening the prime powers in a certificate cannot drive its first locally allowed shift arbitrarily high.** I give an explicit bound independent of depth, and a coarser bound depending only on the **number** of effective odd primes, even when their identities vary.

### 1. Exact spectrum and certificate size

Write \(\mathcal H(a,M)\) for the distinct shifts \(H=3^c+5^d\), \(c,d\ge0\), with \(a-H\) a sum of two squares modulo \(M\). A prime-power test on \(r=a-H\) is exact:

- For an odd inert \(p\), the residue modulo \(p^e\) is allowed if it is zero or its valuation is even. Every unit is a norm modulo \(p\), by intersecting the two sets of squares whose sum is the unit. A nonzero coordinate lifts, and an even valuation is restored by scaling both coordinates.
- For \(2^e\), zero is allowed. For a nonzero residue of valuation \(v\), its odd part must be \(1\bmod4\) whenever \(e-v\ge2\). A unit \(1\bmod8\) is an odd square at every finite depth, by binary lifting. A unit \(5\bmod8\) is \(4\) plus such a square. Multiplication by \(1+i\) restores each factor of 2.
- For split odd \(p\), every residue is allowed. Lift \(i^2=-1\) and solve \(x+iy=r,\ x-iy=1\).

Any true minimum must belong to \(\mathcal H(a,M)\). Conversely, fix \(H\in\mathcal H(a,M)\). For each **distinct** lower member \(h\) of that set, choose a different inert prime \(q_h\nmid M(H-h)\) and impose \(n\equiv h+q_h\pmod{q_h^2}\). This kills \(h\) by valuation one and keeps \(n-H\) a unit at \(q_h\). The lower shifts outside the set are already excluded modulo \(M\). CRT now supplies integer norm coordinates \(u,v\) for the endpoint on the refined class modulo \(M'=M\prod_hq_h^2\). The subsequence
\[
n_t=H+(u+M't)^2+v^2
\]
has exact minimum \(H\) for all sufficiently large \(t\). Centered coordinates give a represented target \(n_0\le H+(M')^2/2\). The uniform claim on the refined class is exclusion below \(H\). The endpoint witness holds on the displayed subsequence.

If \(K\) lower shifts need new primes, take \(X\ge800\) with \(X/(2\log X)\ge K+\omega(M)+\lfloor\log_3 H\rfloor+1\). There are enough inert primes below \(X\) for greedy assignment. At each step the primes already used, the factors of \(M\), and the distinct prime factors of \(H-h\) together use fewer than that supply. Thus \(M'\le M X^{2K}\). For fixed \(M\), \(K=O((\log H)^2)\), giving \(\log M'=O((\log H)^2\log\log H)\). The prime supply uses the explicit unconditional bound for modulus 4. [Bennett–Martin–O’Bryant–Rechnitzer, Corollary 1.6](https://arxiv.org/pdf/1802.00085#page=6)

### 2. A depth-independent bound

Keep the effective factors \(p^e\Vert M\), meaning \(e\ge2\) and \(p=2\) or \(p\equiv3\bmod4\). Define
\[
L=\operatorname{lcm}\bigl(2,\operatorname{ord}_p(5):p\text{ effective and odd}\bigr),
\qquad s_p=v_p(5^L-1),
\qquad T=\prod_p p^{\min(e,s_p)}.
\]
Put \(b=v_3(T)\), \(C=b+\operatorname{ord}_{T/3^b}(3)\), using order 1 modulo 1, and
\[
k_p=\max(0,\min(e-s_p,h_p)),\qquad
h_p=\begin{cases}1,&p\text{ odd and }s_p\text{ even},\\2,&\text{otherwise},\end{cases}
\qquad D=L\prod_p p^{k_p}.
\]

If the class admits any shift modulo \(T\), it admits one modulo \(M\) with \(c<C,\ d<D\). In particular,
\[
\min\mathcal H(a,M)\le 3^{C-1}+5^{D-1}
\]
whenever the set is nonempty. Both bounds on the exponents have ceilings depending only on the effective prime support.

To see this, reduce \(c\) on its eventual period modulo \(T\), keeping \(c<b\) unchanged, and reduce \(d\) modulo \(L\). Then replace \(d\) by \(d+Lu\). For any effective \(p\), writing \(w=5^L\), the identity \(v_p(w^m-1)=s_p+v_p(m)\) follows by binomial lifting, including at 2 since \(s_2\ge2\). Thus \(u\bmod p^{k_p}\) can prescribe all \(k_p\) digits above the preserved \(s_p\) low digits of the remainder. An odd prime’s nonzero low residue already decides parity. For a zero low residue, choose the first even valuation at or above \(s_p\), or choose zero if the modulus ends before that valuation is readable. At 2, one extra digit settles an odd part with only one visible bit, and two digits permit the choice \(2^{s_2}\) when the low residue is zero. CRT chooses \(u<\prod p^{k_p}\). The repaired decisions persist when \(d\) increases by \(D\).

**Even the number of effective odd primes must grow for the first locally allowed shift to grow without bound.** For a bound of \(k\) odd primes, start at \(B_0=2\). For a cutoff \(X\), compute \(C_X,D_X\) using 2 and all inert primes up to \(X\), with \(T_X=\prod p^{s_p}\) and \(D_X=L_X\prod p^2\). These dominate the bounds for every subset and depth. Set
\[
B_{i+1}=\max\{B_i+1,\ 3^{C_{B_i}-1}+5^{(k+1)D_{B_i}-1}\}.
\]
Among the first \(k+1\) gaps, one contains no effective odd prime. Solve using the primes up to its left endpoint and take \(k+1\) shifts by advancing \(d\) on the repaired period. All shifts lie below or at the right endpoint. Each larger prime can reject at most one, since the shifts are distinct modulo that prime. This gives the coarse bound \(B_{k+1}\) with no dependence on prime identities or depths. With only the 2-adic reader, the sharp bound is 8. For odd \(a\), shift 2 or 4 gives a unit \(1\bmod4\). For even \(a\), one of \(2,4,6,8\) gives remainder \(2\bmod8\). The class \(50\bmod64\) attains 8.

### 3. R89 control

For the R89 modulus, the first two locally allowed shifts are **531446** and **609566**. Adding just \(n\equiv531446+19\pmod{19^2}\) gives an actual represented target in the **same original class** with exact minimum **609566**. The script prints its integer coordinates. The shallow modulus \(T\) instead has first shift **2**, so the truncation preserves existence while allowing the minimum to change.

The depth distinction persists arbitrarily far out. For even \(e\), the two classes \(2\) and \(2+7^{e-1}\bmod7^e\) agree modulo \(7^{e-1}\), yet their first shifts are 2 and 4 respectively.


### Replay

Run `python3 lock90.py` with Python 3.10+. The prime-support recursion bounds the smallest local shift, not every true minimum. The exact spectrum ranges over represented integers in a class, not over a prescribed target. The argument for the empty support uses the conventions of an empty product and multiplicative order 1 modulo 1.
