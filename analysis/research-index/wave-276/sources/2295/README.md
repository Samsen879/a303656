**The positive-moment route gives a strictly stronger critical-window bound with the same input constants.** It replaces the coefficient \(2\sqrt K\) in the published stretched-exponential loss by \(2\log 2\,\sqrt K\). The leading \((\log X)^{-2\log 2}\) exponent remains. I also isolated the arithmetic quantity that would remove the stretched factor by an entropy argument: the representation-weighted mean number of distinct split primes above the sieve cutoff. All higher split powers together contribute only \(O(1)\) to that normalized entropy.

### Sharp optimization at the critical window

Take the first-moment and uniform positive-moment estimates of #2276 as inputs. Write \(\ell=\log v\), \(R=(\log X)/\ell\), \(\lambda=\log R\), and \(U_m=h_v(m)h_v(m+24)\) on the literal window \(Z<m\le Z+H,\ m\equiv\alpha\bmod216\). In either phase, those inputs are
\[
S:=\sum_m U_m\ge a_0H/\ell,\qquad
\sum_m U_m^q\le C(H/\ell)R^{2^q-2}\quad(1\le q\le2),
\]
with \(a_0=1/432\) and a common \(C>a_0\). Set \(K=\log(C/a_0)\) and \(c=\log2\). The weights are positive exactly on the Boolean support. [O4 draft and positive-moment lemma](https://github.com/Samsen879/a303656/pull/2276)

Hölder at \(q=1+s\) gives
\[
B_\alpha(Z,H)\ge \frac{a_0H}{\ell}\exp[-F(s)],\qquad
F(s)=\frac{K+2\lambda(e^{cs}-1)}{s}.
\]
For \(\lambda\ge K/c^2\), taking \(s=\sqrt{K/\lambda}/c\) gives the explicit bound
\[
\boxed{\displaystyle
B_\alpha(Z,H)\ge\frac{a_0H}{\ell}\,R^{-2c}
\exp\!\left[-2c\sqrt{K\lambda}
            -\frac{cK}{3}
            -\frac{cK^{3/2}}{6\sqrt{\lambda}}\right].}
\]
The last term follows from the fourth-order exponential remainder on \(0\le cs\le c\). This is strictly stronger than the draft’s bound using \(2\sqrt{K\lambda}\), with a ratio tending to infinity at the same fixed sufficiently large \(H/X^{2/3}\).

The exact optimizer satisfies \((x-1)e^x+1=K/(2\lambda)\), where \(x=cs\), and the minimum is \(2c\lambda e^x\). In particular,
\[
\min F=2c\lambda+2c\sqrt{K\lambda}+\frac{cK}{3}
       +O_K(\lambda^{-1/2}).
\]
This also gives a precise limit to further optimization of these moment inputs alone. Set \(S_*=\lceil a_0H/\ell\rceil\), replace \(K\) by \(K_*=\log(C H/(\ell S_*))\), and take the largest power of two \(w\le e^{\min F_{K_*}}\). Fill the mass \(S_*\) with weights \(w\) and use the binary expansion of the remainder. All the moment bounds hold simultaneously, since every weight is at most \(w\). The support size is at most \((2+o(1))S_*e^{-\min F_K}\), and fits in either phase’s candidate positions for large \(X\). This is an information bound for the moment inequalities, with no assertion that the constructed weights occur together on an actual determinant-24 window.

### Actual entropy and all split powers

On the true support let \(\omega_{>v}(n)\) count distinct split primes above \(v\). Define multiplicative \(G,J_v\) by
\[
G(p^j)=\frac{j+1}{2}\quad(p\equiv1\bmod4,\ j\ge1),\qquad
J_v(p^j)=(2c_p)^{-1}\quad(p\le v,\ p\equiv1\bmod4,\ j\ge1),
\]
and give each function value \(1\) at its other prime powers. Here \(c_p=(p-2)/(2p-1)\). The exact identity on a Boolean hit is
\[
U_m=
2^{\omega_{>v}(m(m+24))}
\frac{G(m)G(m+24)}{J_v(m)J_v(m+24)}.
\]
A split prime cannot divide both remainders. No valuation is deleted in this identity.

Apply Nair–Tenenbaum to the two forms \(t,t+24\) with weights \(h_vGJ_v\) on each side. This weight is bounded by \(\tau^2\), uniformly in \(v\). Its first-prime values are \(1\) at small split primes, \(2\) at larger split primes and \(0\) at inert primes. The higher-power Euler terms are uniformly \(O(p^{-2})\). Thus the same positive Euler bound at \(q=1\) gives
\[
\sum_m U_m G(m)G(m+24)J_v(m)J_v(m+24)\ll H/\ell.
\]
This upper bound may include all integers in the exact window; the first moment and entropy below use the original phase. [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

Under probability \(U_m/S\), Jensen now gives
\[
\mathbb E_U[\log U_m]
=(\log2)\,\mathbb E_U[\omega_{>v}(m(m+24))]+O(1).
\]
The constant is uniform on the O4 windows. In particular, the combined higher-power factor and small-prime correction exceed any \(D\ge1\) on at most \(O(1/D)\) of the weighted mass. This localizes the entropy loss to the distinct-prime count, while keeping all split powers and the original Boolean support.

The entropy inequality \(\log B_\alpha\ge\log S-\mathbb E_U\log U_m\) would remove the stretched factor if one proved, on **every** critical window in both phases,
\[
\mathbb E_U[\omega_{>v}(m(m+24))]\le 2\log R+O(1).
\]
I did not establish that ordinary-prime estimate. The leading critical logarithmic exponent and the \(H/\log X\) bound remain unresolved.


### Independent replay

Run `python3 -B verify.py`. It factors both original translates exactly, checks every weighted identity at the finite controls, and rounds the Hölder lower bounds using rational upper bounds on the square roots. The separate replay fixes a test cutoff v=97; at X=10^8 and H=215444 it gives actual Boolean counts 182 and 179, Cauchy lower bounds 136 and 121, and q=3/2 lower bounds 146 and 133. These examples do not serve as an asymptotic threshold. The improved coefficient only applies in the inherited F≥F0 regime. It is not a new bound at H exactly X^(2/3), nor H/log X at any fixed F.
