The discriminant-bounded test for the original genus-16 \(T\) can decide a large supplied prime **without visiting its \(p\) children**. At each active disk, only the linear roots of one polynomial of degree at most 34 need recursion. The other children are governed by a system of at most seven quadratic characters. For \(p>4{,}210{,}704\), valuation parity and linear algebra over \(\mathbb F_2\) decide whether this system has a solution. The bound is uniform over the eligible primes and does not require factoring the integer support resultant.

The native \(173\)-adic replay counts the 86 accepted nonexceptional children algebraically, without a residue loop. It recovers the exact relative mass \(14965/30102\). **The global class \(T\) and the original integer \(C\) remain UNKNOWN.**

### Bulk decision on one disk

Keep \(H(X)=(t-X)G(X)J(X-t)\) and \(P(k)=(t^7-k)M(k)R(k)\) from the previous replay. Fix an odd prime \(p\nmid 7\cdot75\cdot J_6\). The starting disks are the nonzero linear roots of \(\gcd(R,(t^7-k)M,k^p-k)\bmod p\). Let \(k=b+p^n z\) in one active disk, with \(b\) a unit and \(n\ge1\).

In each unramified component \(E_i\) of \(X^7-b\), choose the seventh root \(\alpha_i\) specified by that component. Form
\[
F_i(z)=H\!\left(\alpha_i(1+p^nz/b)^{1/7}\right),\qquad
V(z)=R(b+p^nz).
\]
For each series, divide by the power of \(p\) given by its coefficient content and reduce modulo \(p\). Denote the resulting polynomials by \(f_i,v\), and the removed exponents by \(a_i,a_R\). Write \(E\subset\mathbb F_p\) for the roots of the content-normalized reduction of \(P(b+p^n z)\). The following computation uses only bounded-degree polynomials.

- **Precision.** For a source root \(\gamma\) of \(H\), the factor \(\alpha_i(1+p^nz/b)^{1/7}-\gamma\) has linear coefficient of valuation \(n\). Its higher coefficients have valuations at least \(2n\). Hence its coefficient content has valuation at most \(n\), including over a splitting field. Multiplicativity gives \(a_i\le34n\). The same bound holds for \(V\), by its projected roots. Modulo \(p^{34n+1}\), terms of degree above 34 vanish. Thus only the first 35 Taylor coefficients are needed at any depth.
- **Exceptional children.** Compute \(E\) by taking a gcd with \(z^p-z\), using modular powering, and factoring the resulting split polynomial. The reduction of the product of the component norms of the \(F_i\), after removing content, is the normalized reduction of \(P\). Its degree is at most 34. All zeros of the \(f_i\) on \(\mathbb F_p\), and all zeros of \(v\), lie in \(E\). Recurse only on \(E\), using the previous discriminant cutoff \(1+\lfloor v_p(\operatorname{disc}P)/2\rfloor\) and its exact one-root tails.
- **Other children.** Off \(E\), the valuations are exactly \(a_i,a_R\). Require every \(a_i\) even and \(a_R\) odd. The ordinate test is then
  \[
  \chi_p\!\left(N_{\kappa_i/\mathbb F_p}f_i(z)\right)=1
  \quad\text{for every component }i .
  \]
  This follows from the equality of the extension-field quadratic character and the base-field character composed with the norm. Factor these polynomial norms. Keep the leading-coefficient sign and the parity of each monic irreducible factor. The total degree of the union of the retained factors is at most 34, by the product identity above.

Row reduction on the factor-parity vectors either produces a contradictory constant sign or yields \(r\le7\) independent rows. Let \(d\) be the total degree of the irreducibles used by the independent rows and \(s=|E|\). A contradictory row excludes every nonexceptional child. Otherwise the number \(B\) of accepted nonexceptional children, for \(r>0\), satisfies
\[
2^r B\ \ge\
p-2^r s-\bigl(2^{r-1}d-(2^r-1)\bigr)\sqrt p.
\]
For \(r=0\), \(B=p-s\).

To prove the bound, expand the product of the \(r\) character indicators. Each nonempty subset gives a nonconstant squarefree polynomial \(q\) formed by XOR of the factor parities. Its complete character sum has absolute value at most \((\deg q-1)\sqrt p\). Removing \(E\) costs at most \(s\) per subset. Each used irreducible occurs in exactly half of the \(2^r\) subset products, giving the displayed coefficient of \(\sqrt p\). This is a joint character count, with the relations among the rows removed before estimating it. [Weil, *On Some Exponential Sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

With \(r\le7\) and \(s,d\le34\), the right side is at least \(p-4352-2049\sqrt p\), positive for \(p>2052^2=4{,}210{,}704\). Thus for large supplied primes the only ways to reject the bulk are a valuation parity failure or a contradictory sign relation. There are at most 34 active disks per depth, and the recursion and factoring use degrees bounded independently of \(p\).

The same indicator expansion gives **exact mass** if supplied with the complete sums. For a squarefree subset product \(q\), the sum is \(\#C_q(\mathbb F_p)-p-\iota_q\) on the smooth projective curve \(y^2=q(z)\), where \(\iota_q\) counts points at infinity. This requires at most 127 curve counts, of genus at most 16. The replay below evaluates degrees one and two exactly and certifies intervals at higher degrees. It does not implement a higher-genus point counter.

### Inline replay

The native input from the preceding full audit is \(x=136+173z\) in the linear component. The other component is a square unit on the whole disk. Modulo \(173\), the two normalized vanishing factors are \(79+134z\) and \(62+31z\), and the nonvanishing factor is \(158\). Their product has leading coefficient \(143\), a nonsquare. The two exceptional children then contribute the previously proved exact one-root tails.

Run `python3 -B bulk_local.py`. Root exact literal controls passed; general compressed local proof independently unaudited. Builds on #1974 and does not determine global T/C.
