**A table-free norm bound excludes every whole or partial transfer supported on orders \(152\) and \(306\) in the fixed-\(d\) middle pair.** This includes the genuine factor \(3302353\), which occurs once in the source \(b\) and has exact order \(152\) for base 3. Both directions of transfer are covered. The order-\(306\) support in \(a\) is \(919\), so this is a two-way allocation problem.

The exact height interval for the divisor parameter is \(19\le D\le48\). Every available prime in these two order classes is at least \(153\). A supported \(D\) is therefore \(1\) or at least \(153\), which excludes the entire interval before any local row test. This certificate uses cyclotomic gcds and two integer divisions. It needs neither the factorization of the large cofactors nor a meet-in-the-middle table.

### Multiplicative addresses and additive exclusions

Let \(p\) be odd and \(D=\prod_\ell \ell^{n_\ell}\) a \(p\)-unit. Suppose a row tests \(G(D^h)-\tau_i\) for prescribed divisibility by \(p\), with every tested valuation at most one. Here \(G\) is a rational function regular at the allowed bases, and \(p\nmid h\). Signed exponents are allowed for the local calculation.

The base address is multiplicative, \(s=D^h\bmod p\). For an allowed base \(\xi\), put
\[
F_p(w)=\frac{w^{p-1}-1}{p}\pmod p,\qquad
f=\sum_\ell n_\ell F_p(\ell).
\]
Then the lift of \(D^h\) is \(\xi+pt\), where
\[
t=\xi\bigl(F_p(\xi)-hf\bigr)\pmod p.
\]
Indeed, \(F_p(xy)=F_p(x)+F_p(y)\), and expanding \(F_p(\xi+pt)\) gives \(F_p(\xi)-t/\xi\).

Let \(g=G(\xi)\bmod p^2\) and \(\gamma=G'(\xi)\bmod p\). For each target already matched modulo \(p\), an unwanted match modulo \(p^2\) is precisely
\[
\gamma\,\xi\bigl(F_p(\xi)-hf\bigr)
\equiv (\tau_i-g)/p\pmod p .
\]
If \(\gamma\ne0\), this excludes one additive value per distinct matched target. If \(\gamma=0\), the entire base fails when any matched target equals \(g\bmod p^2\), and otherwise the entire base passes. Thus the verifier stores one base and its short list of excluded sums. Evaluation on a factored candidate uses modular powers and a sum over its factors, independent of any search table.

For the authentic large rows, \(h=2\) and
\[
G(S)=\left(\frac{\alpha S+\beta/S+R}{26}\right)^2.
\]
Exactly one of \(\alpha,\beta\) is a unit at the marker prime. The matched targets have base \(1\), so \(G'(\xi)\ne0\bmod p\) at each allowed base. For a literal integer control, the known physical point with tag \(4134023259\) has exact rows \(29,53,P\), both heads, ordinary height, the original orientation and all 42 inert passes. At \(P=956353\) its base is \(142067\) and its Fermat sum is \(477122\). The four exclusions are \(114754,128768,576343,596079\). The replay also checks a local lift with sum \(114754\) against the original row formula.

### Complete order support without factorization

Set \(m=69768\). For \(n\mid m\), remove from \(\Phi_n(3)\) every power of primes dividing \(n\) or belonging to the fixed markers. Call the result \(c_n\). For any remaining prime \(\ell\), separability of \(X^n-1\) modulo \(\ell\) gives
\[
\ell\mid c_n\quad\Longleftrightarrow\quad \operatorname{ord}_\ell(3)=n.
\]
The exact part of \(A\) on this order class is
\[
C_n=c_n\,\gcd\!\left(m/n,\ c_n^{\,\operatorname{bitlength}(m)}\right).
\]
The second factor supplies precisely the extra valuations from \(v_\ell(3^m-1)=v_\ell(3^n-1)+v_\ell(m/n)\). Distinct order classes have coprime supports.

For a set of orders \(\mathcal J\), compute \(A_{\mathcal J}=\prod_{n\in\mathcal J}\gcd(a,C_n)\) and \(B_{\mathcal J}=\prod_{n\in\mathcal J}\gcd(b,C_n)\). Every allowed transfer is represented exactly once by
\[
a'=\frac{aB_{\mathcal J}}{D},\qquad b'=\frac{bD}{B_{\mathcal J}},
\qquad D\mid A_{\mathcal J}B_{\mathcal J}.
\]
Ordinary height gives the exact interval for \(D\). Any surviving \(D\) also satisfies \(D\equiv1\bmod\gcd_{n\in\mathcal J}\operatorname{lcm}(2,n)\). This supplies a second table-free test for short intervals, and can be combined with the row addresses before checking divisibility.

A separate native negative control comes from the full order set \(\{9,54,456\}\). Its height interval is \([1,2]\) and its support is odd, so \(D=1\) is the unique candidate. The reconstruction has integral Gaussian coordinates, ordinary height, the original orientation and all 42 inert passes. Its head residues are \(43,2\), and its exact row set is empty. Its tag is \(1002727851\).


### Independent replay and scope

Run `python3 -B verify.py /path/to/stock13.py` using the [pinned predecessor source](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). Its exact hash is checked before loading. The proof uses no prime factorization for the two full cyclotomic order classes, but only these authentic transfers are excluded. The separate actual P-positive control does not hit Q.
