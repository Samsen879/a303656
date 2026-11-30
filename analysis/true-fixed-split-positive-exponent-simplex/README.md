# Fixed squarefree split routes throughout the positive exponent simplex

**The inverse-energy argument covers the full positive exponent simplex for fixed squarefree split routes with at least two primes on each side**, provided either label can supply the varying factors. Group every prime except one on the side with the larger product. The two inverse-energy inequalities then have strict slack, even when the two side products have the same exponent. This extends the balanced-band result to irregular boxes while retaining the original hard Selberg cutoff and the actual target window.

### Exponent criterion

Write a route as
\[
xYU\mid n-s,\qquad Q\mid n-t,
\]
where \(x\) is one prime, \(Y\) groups the varying companion primes, \(U\) groups the fixed companions, and \(Q\) is the opposed product. In a dyadic box write \(x\asymp X^u,\ Y\asymp X^v,\ Q\asymp X^q\). Assume the individual prime exponents are at least \(\epsilon>0\), the primes are distinct, and \(xYUQ\asymp X\).

For this orientation, the inverse-energy estimates below give a power saving if
\[
 v>f_q(u)\quad\text{or}\quad u>f_q(v),
 \qquad
 f_q(u)=\max\!\left(0,\min\!\left\{
 \max\!\left(q-2u,\frac{q-u}{2}\right),\frac{3q}{2}-2u
 \right\}\right).
\]
The second test exchanges the two analytic axes after grouping \(Y\). Both tests are monotone in the exponent of the grouped product. For a prescribed single-prime axis, use every available companion, or the largest available exponents if the group size is capped. Taking the union over the eligible single-prime axes gives the region certified by these tests. Equality in a test supplies no power saving from that test.

For unrestricted grouping, choose the side of larger product and put all its companions into \(Y\), so \(U=1\). Then \(u+v\ge q\) at exponent scale, and already the first inverse-energy estimate gives
\[
 v+2u-q\ge u,\qquad v+\frac{u-q}{2}\ge\frac v2.
\]
Thus for every fixed \(\epsilon>0\) the full simplex with individual exponents at least \(\epsilon\) is covered. The orientation can be selected once per dyadic box using its two side-product scales. Constant-factor dyadic slack does not affect the saving.

For example, \((0.12,0.37)\mid(0.23,0.28)\) works even with the **smaller-product** side varying. Its two strict inequalities are \(0.61>0.51\) and \(0.86>0.51\). This box lies outside the symmetric \(2+2\) strip, and no single prime on either side exceeds the opposed product. Even the product of the chosen varying side has exponent \(0.49<0.51\), so direct two-axis Parseval gives no saving in that orientation.

### Inverse energy and proper-divisor frequencies

Let \(P\) be the effective modulus of a nonzero Fourier frequency, so \(P=Q/\gcd(j,Q)>1\). The other multiplier is a unit because the selected primes are coprime to \(Jh\), where \(h=(t-s)/4\). Let \(L,H\) be the sizes of the \(x,Y\) axes. Consider
\[
S=\sum_{x,Y}\alpha_x\beta_Y e_P(k\bar x\bar Y),\qquad (k,P)=1,
\]
with coefficients bounded by one. An ordered tuple of distinct primes has a unique product address before reduction. On reduction modulo \(P\), the squared norms of the aggregated coefficient vectors are bounded by \(O(L(1+L/P))\) and \(O(H(1+H/P))\). Consequently, if either axis reaches a constant multiple of \(P\), Parseval gives
\[
\frac{|S|}{LH}\ll
 \left(\frac{P}{LH}+\frac1L+\frac1H+\frac1P\right)^{1/2}.
\]
This treatment includes collisions after reduction.

In the remaining range both axes fit inside \(P\). Write \(J_P(z,T)\) for the number of unit pairs \(x,x'\le T\) with \(\bar x-\bar x'=z\bmod P\), where \(T\asymp L\) and \(T\le P\). Cauchy on the grouped axis, followed by Parseval on the inverse differences, gives
\[
 |S|^4\ll PH^3\sum_z J_P(z,T)^2.
\]
The useful improvement over charging every nonunit difference at its worst prime is the aggregate bound
\[
 \sum_{z\ne0}J_P(z,T)\gcd(z,P)^t
 \ll 2^{\omega(P)}T^2,\qquad t\in\{1/2,1\}.
\]
Indeed, \(d\mid\bar x-\bar x'\) means \(d\mid x-x'\) for \(d\mid P\). For distinct \(x,x'\), the count is \(O(T^2/d)\) if \(d<T\), and zero otherwise. Sum this count with weight \(d^t\) over \(d\mid P\). The zero difference contributes \(O(T^2)\) to the energy.

Lemmas 5.1 and 5.2 of Kerr–Shparlinski–Wu–Xi apply to arbitrary \(P\), arbitrary difference, and \(T\le P\). Multiplying each pointwise bound by \(J_P(z,T)\) and using the preceding aggregate estimate gives, respectively,
\[
\begin{aligned}
\sum_zJ_P(z,T)^2
 &\ll X^{o(1)}(L^2+L^{7/2}/\sqrt P+L^4/P),\\
\sum_zJ_P(z,T)^2
 &\ll X^{o(1)}(L^2\sqrt P+L^4/P).
\end{aligned}
\]
The relative fourth-power bounds are therefore
\[
X^{o(1)}\left(\frac{P}{HL^2}+\frac{\sqrt P}{H\sqrt L}+\frac1H\right),
\qquad
X^{o(1)}\left(\frac{P^{3/2}}{HL^2}+\frac1H\right).
\]
These give \(f_q\). In the short-axis range the bounds only improve when \(P<Q\). In the other range the multiplicity-aware Parseval bound applies. Every \(P>1\) contains a prime of size \(\gg X^\epsilon\), so all nonzero frequencies are covered uniformly. [Kerr–Shparlinski–Wu–Xi, Lemmas 5.1–5.2](https://arxiv.org/pdf/2204.05038#page=19)

### Actual weighted count

Fix \(a,b\ge2\), \(432\mid J\), \(Z=X^\theta\) with fixed \(1/2<\theta<1\), and a fixed band \(c_1X<m\le c_2X\). Take distinct native labels \(s,t\le2X\), with \(s\equiv t\pmod{16}\), and a fibre \(B\bmod J\) satisfying \(B\equiv4\bmod216\), \(B-s\equiv4\bmod16\). All selected primes are \(7\bmod12\), above the fixed sieve floor, coprime to \(Jh\), and at least \(X^\epsilon\). For any \(I=(l,r]\subseteq(X,2X]\), let \(C_B\) be the routed hit count and \(N_B=\#\{n\in I:n\equiv B\bmod J\}\). For the original weight
\[
 W_h(m)=\sum_{[d,e]=m}\lambda_d\lambda_e,
\]
the result is
\[
 \sum_{\text{selected tuples}} W_h(m)\left(C_B-\frac{N_B}{m}\right)
 =O(X^{1-\delta})\qquad(0<\delta<\epsilon/16).
\]
The constant is uniform in the label pair and both real endpoints. The statement also holds with weight \(1\). Prime orders on each side are fixed to count each tuple once.

Here are the cutoff and endpoint details.

- Put \(D=J/4\). Fix \(x,Y\bmod D\), so \(v_0\equiv ((B-s)/4)\overline{xYU}\pmod D\) is fixed. The true hit count is the difference of the two floors
  \[
  \left\lfloor
  \frac{(e-s)/(4xYU)-v_0}{DQ}
   -\frac{[(h\overline{xYU}-v_0)\bar D]_Q}{Q}
  \right\rfloor,\qquad e=r,l.
  \]
  Its interval length in this coordinate is \(|I|/(Jm)\). The nonzero Fourier phases are exactly the inverse phases estimated above, up to a constant phase.
- For each of the finitely many placements of primes in \([d,e]=m\), use the original coefficient \(\lambda_d=\mu(d)\prod_{\ell\mid d}(1+g(\ell))V_{h,d}(Z/d)/V_h(Z)\), with \(g(\ell)=2/(\ell-2)\) on the selected good primes. An exclusion of a varying prime is removed by the exact finite alternating expansion \(V_{h,E\ell}(y)=\sum_{j\ge0}(-g(\ell))^jV_{h,E}(y/\ell^j)\), taking \(V(\xi)=0\) for \(\xi<1\). Since each varying prime is at least \(X^\epsilon\), the number of powers is bounded. Expand each remaining \(V\) over its positive divisors. Their normalized mass is at most one. For a fixed ordered companion tuple, the resulting monomial inequalities, prime ordering and product band restrict \(x\) to an exact interval. Its indicator separates by finite Fourier expansion with \(O(\log X)\) coefficient mass, using the difference of two initial intervals. This separation takes place before assigning the unique product address \(Y\). It retains every cutoff equality.
- In the larger-product orientation the fixed-arc saving is \(X^{-\epsilon/8+o(1)}\). Partition \(xY\) in each dyadic box into \(O(X^{\tau/2})\) relative bins with \(2\delta<\tau<\epsilon/8\). Both floor endpoints move by \(O(X^{-\tau/2})\) in a bin because \(m\asymp X\). Freeze the endpoints and bound the two boundary strips using the unweighted arc estimate and \(|W_h(m)|\le3^{a+b}\). The uniform-grid arc error is \(O(1/Q)\). This gives \(O(LH X^{-\tau/2})\) per inner box, absorbing logarithms by the strict inequalities. Replacing \(|I|/J\) by \(N_B\) costs \(O(1/m)\) per tuple. Finally \(LH\ll X/(UQ)\) in every nonempty box, and summing over the fixed factors loses only logarithmic powers.

This covers fixed squarefree split routes with two or more growing primes on both sides under the stated residue, size and fibre restrictions. Singleton routes, repeated primes, common-root primes and the sum over unrestricted high-lcm configurations require separate estimates. The result gives no full Selberg remainder or two-square correlation constant.

### Exact native replay

This fixture has an included hit, an excluded lower endpoint, an empty reversed route, a hard-cutoff transition, and a proper-divisor address collision.

Run `python3 verify.py` for literal shifted windows, original hard cutoff and collision controls. The theorem concerns fixed prime counts on both sides, every prime above a fixed power, the selected m comparable to X band, and good primes in the specified congruence class. It is not a bound on the full sieve remainder or true correlation.
