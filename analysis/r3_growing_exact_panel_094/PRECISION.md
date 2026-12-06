# Whole-panel precision cost

Use the exact prime classifier in [#143](https://github.com/Samsen879/a303656/pull/143).


Write X=log H and

\[
A=18\log3,\quad B=9\log5,\quad
s_0=\frac1{\sqrt{AB}}.
\]

The symbol s_0 here is the geometric constant, not the exact 3-adic layer s. An elementary raw-grid upper bound for the number of phase labels below H is

\[
\widehat J(H)=
\left\lceil(1+X/A)(1+X/B)\right\rceil
=s_0^2X^2+O(X).
\]

For all observed inert primes p<=rho X:

* At \(p\in\mathcal Z\), set N=0 modulo p and use precision one. Every phase residual is then a unit, including both anchors.
* At other primes, choose the base class of N to avoid both anchors modulo p, and then choose a lift avoiding all labels below H. It suffices to take the least e satisfying
  \[
  (p-2)p^{e-1}>\widehat J(H).
  \]
  The final congruence fixes all exact valuations, and both anchor residuals are units.

The exceptional small prime 3 can be imposed separately with N=0 modulo 3, since every phase shift is a nonzero power of 5 modulo 3. Finite exceptions do not affect the exponent cost.

Ignoring a total o(X) cost from p=O(X^(2/3)), nonzero-avoiding primes need exponent three below \(s_0X+O(1)\), and exponent two above it. The low-prime bound is elementary: each e log p is O(log X), and there are O(X^(2/3)/log X) such primes. The transition interval has bounded width using the displayed \(\widehat J\), so its weighted contribution is also o(X).

Consequently the full exact-panel modulus can be chosen with

\[
\log M\le(\mu_\infty(\rho)+o(1))X,
\]

where, by the weighted densities proved in Section 3,

\[
\begin{aligned}
\mu_\infty(\rho)
&=\left(\frac32-2\delta\right)\min(\rho,s_0)
 +(1-\delta)(\rho-s_0)_+\\
&=\frac{137}{156}\min(\rho,s_0)
 +\frac{215}{312}(\rho-s_0)_+.
\end{aligned}
\]

For rho>=s_0 this is exactly

\[
\mu_\infty(\rho)=\frac{215\rho+59s_0}{312}.
\]

Only density asymptotics at fixed positive multiples of X are used. Since X tends to infinity, natural density is enough; the lack of an effective convergence rate merely prevents an explicit starting height.

