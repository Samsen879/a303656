# Certify the positive principal term of the native orientation packet sieve

The short lower sieve for the **zero-exception orientation profile** has a provably positive principal term of order \(Y/\log X\) with the actual two-band packet imposed. This remains true when a small sieve prime divides the direction coordinate \(a\). The remaining gap is a one-sided bound on the **combined nonprincipal remainder**. I did not obtain that bound, so the positive principal term gives no new Boolean lower bound by itself.

### Exact shared-modulus count with the packet imposed

Use the native determinant \(au+bv=J\), \(J=(t-s)/196=o(\sqrt X)\), and the fixed compatible low classes modulo \(M=65016\). Keep \((a,MJ)=1\), and take \(a,b\) in the comparable direction box. For the lower bound select packets
\[
D=pq,\qquad
p\in(X^{.27},X^{.28}],\quad q\in(X^{.28},X^{.29}],\quad
p,q\equiv1\bmod4,\quad (D,aMJ)=1 .
\]
Fix one assignment of Gaussian roots per packet, with CRT lift \(\omega^2\equiv-1\bmod D\). Impose \(u+a\equiv\omega(v+b)\bmod D\).

Let \(d\) be a squarefree divisor of the small split-prime sieve product, with \((d,MD)=1\), and set \(g=(a,d)\), \(Q=agD\). For a compatible address \((b_0,u_0,v_0)\bmod Md\), define \(J'\bmod Q\) by
\[
\begin{aligned}
J'&\equiv J\pmod{aD},\\
J'&\equiv J-au_0+a\omega(b_0+v_0)+a^2\omega^2\pmod{ag}.
\end{aligned}
\]
These congruences agree modulo \(a\). On the prescribed \(b,v\) progressions the complete address and packet gates are equivalent to
\[
(b+a\omega)(v+a\omega)\equiv J'\pmod Q,\qquad (b+a\omega,Q)=1.
\]
The second congruence for \(J'\) is what retains the \(u\)-read at primes dividing \(a\). At those primes \(J'\equiv J\), so the right side is a unit.

For trimmed inner rectangles with \(N_b,N_v\) progression entries, the Fourier modes that are multiples of \(aD\) on both axes contribute exactly
\[
N_bN_v\frac{g^2}{Q^2}\frac{\varphi(Q)}{\varphi(g)}
=
N_bN_v\frac{\varphi(a)}{a^2}
\frac{\varphi(D)}{D^2}\frac{g}{\varphi(g)}.
\]
Here \(\varphi(Q)/\varphi(g)\) counts the unit roots lifting the compatible class modulo \(g\). This separates the packet factor \(\varphi(D)/D^2\) from the shared sieve correction \(g/\varphi(g)\). [Shared-modulus orientation sieve, #1819](https://github.com/Samsen879/a303656/pull/1819/files).

### Positive lower-sieve principal term

Forbid the chosen disfavored direction on both axes at each split \(\ell\le z=X^\delta\), with \(\delta>0\) sufficiently small. The joint bad densities for fixed \(a\) are
\[
g_a(\ell)=
\begin{cases}
2(\ell-1)/\ell^2,&\ell\nmid aJ,\\
(3\ell-2)/\ell^2,&\ell\mid J,\\
2/\ell,&\ell\mid a.
\end{cases}
\]
For \(\ell\nmid a\), the two bad equations are \((b+a\omega_\ell)(v\pm a\omega_\ell)=J\). They are disjoint if \(J\ne0\bmod\ell\) and form a three-line union otherwise. For \(\ell\mid a\), \(b\) is a unit and the two forbidden values of \(u\) are distinct. The factor \(g/\varphi(g)\) above converts the joint address denominator at \(\ell\mid a\) from \(\ell^2\) to \(\ell(\ell-1)\). Thus these are the densities in the **packet-conditioned principal term**, with the actual directions and roots.

Assume the native gap budget \(\sum_{\ell\mid J}1/\ell\le C_0\). It holds on a fixed positive fraction of the specified native exponent rectangle. For primes \(\ell\le\log X\) away from \(3\cdot196\), fixing three exponents specifies at most one residue class of the fourth in its true period, which is \(\gg\log\ell\). The larger prime divisors contribute \(O(1/\log\log X)\). The lower-sieve product is then \(\asymp_{C_0}1/\log z\), uniformly in eligible \(a\). Use a lower fundamental-lemma sieve at level \(X^{1/100}\), with \(\delta\) small relative to that level. [Sieve fundamental lemma, Lemma 2.5](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-gaussian-primes-in-sparse-sets/A0778B21557539003BAFE5D2908444E6).

On the increasing branch, pull back the literal two endpoints and take disjoint inner rectangles of total area \(\gg Y\) for each \(a\). Replacing the progression lengths by their interval lengths divided by \(Md\) costs \(o(Y/\log X)\) in the summed principal term: the rectangles can have side lengths \(\asymp Y/\sqrt X\), and the relative per-address error is \(O(Md\sqrt X/Y)\). The weighted density sum \(\sum_{d\le X^{1/100}}d\prod_{\ell\mid d}g_a(\ell)\) is \(O_\epsilon(X^{1/100+\epsilon})\).

Finally, \(\sum_a\varphi(a)/a\gg_{C_0}\sqrt X\) in the fixed eligible class. Also \(\sum_D\varphi(D)/D^2\gg1\) over the two stated bands, uniformly in \(a,J\). Each band has a positive split-prime reciprocal mass, and deleting the prime divisors of \(aJ\) removes only \(O(1)\) band primes. Hence the lower-sieve weighted principal sum is at least \(c_0Y/\log X\).

The precise missing inequality is that the sum of the other Fourier modes, **with the same lower-sieve coefficients and both packet bands**, is at least \(-c_0Y/(2\log X)\). The available restricted-conductor estimates do not supply it. The calculation rules out a zero **local principal factor** for this profile. It does not rule out cancellation by the full nonprincipal sum.

If the missing inequality holds, every surviving row has soft weight one and gives two positive two-square norms. The forced packet leaves \(m/(pq)\ll X^{.45}\), so the **left** remainder is unmarked at the square-root scale, including after multiplying by \(49\). The right norm has no corresponding mark restriction. The bounded orientation multiplicity then transfers the row lower bound to distinct physical targets.


### Replay

Run `python3 -I -B replay.py`. Compare #1819 and #2017. Exact shared agD congruence retains the u-read for primes dividing a; packet-weighted principal lower term proposed at c0 Y/log X. Literal controls replay. The required one-sided full nonprincipal estimate is not proved, so there is no unconditional Boolean lower bound.
