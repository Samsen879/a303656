For the original genus-16 \(T\), the degree-seven binomial chart now has an **exact finite local test at every odd prime \(p\nmid 7\cdot75\cdot J_6\)**, regardless of size. It decides whether that prime can occur to odd order in the sextic norm factor while the actual ordinate exists in the local degree-seven algebra. It also gives the exact local Haar measure. The test uses the discriminant to bound the depth of root collisions and sums the deeper valuation tails without enumeration.

On the original \(p=173\) disk \(k\equiv142\pmod{173}\), the exact survivor measure is **\(14965/30102\)** relative to that disk, or **\(14965/5207646\)** in \(\mathbb Z_{173}\). The literal \(k=20902\) is a local positive control. The phase \(k\equiv4121\pmod{173^2}\) has odd sextic norm valuation and fails the ordinate test. Both \(T\) and the original integer \(C\) remain **UNKNOWN**.

### Exact support and mass theorem

Use the original polynomials
\[
H(X)=(t-X)G(X)J(X-t),\qquad
P(k)=(t^7-k)M(k)R(k),
\]
where \(M(k)=A^7+k^{20}(k-1)^7\) and \(R(k)=\operatorname{Res}_X(X^7-k,J(X-t))\). Thus \(P(k)\) is the norm of \(H(X)\) in \(\mathbb Q[X]/(X^7-k)\). The replay gives a nonzero resultant of \(P,P'\) modulo \(173^3\), which also certifies that \(P\) is squarefree over \(\mathbb Q\).

Fix an eligible \(p\). If a rational \(k\) has \(v_p(k)<0\), the leading coefficients of all three norm factors are units, so \(v_p(P(k))=34v_p(k)\) and \(v_p(R(k))=6v_p(k)\). The latter is even. In the integral case, an ordinate makes \(P(k)\) a square. Consequently an odd finite \(v_p(R(k))\) requires a common residue root of \(R\) and \((t^7-k)M(k)\). Such a root cannot be zero, since \(R(0)=J(-t)^7\) and the replay checks \(\gcd(J(-t),tA)=75\). The starting disks are therefore precisely the nonzero linear roots of
\[
\gcd\bigl(R,(t^7-k)M,k^p-k\bigr)\pmod p
\]
as **candidates**. Each is then decided by the following procedure.

1. **Bound the depth.** Put \(D=v_p(\operatorname{disc}P)\) and \(N=1+\lfloor D/2\rfloor\). The leading coefficient is a unit, so the projected roots \(\rho\) of \(P\) are integral and \(D=2\sum_{\rho<\rho'}v_p(\rho-\rho')\), with the sum over unordered pairs. No disk of depth \(N\) contains two projected roots, even over \(\overline{\mathbb Q}_p\). The roots are exactly the seventh powers of the roots of \(H\), with a bijection because \(P\) is squarefree.

2. **Classify disks with no projected root.** In a disk \(b+p^n\mathbb Z_p\), substitute \(k=b+p^n z\) into \(P\) and divide by its coefficient content at \(p\). The reduction is a nonzero constant exactly when the closed disk contains no projected root over \(\overline{\mathbb Q}_p\). To see this, factor in a splitting field and normalize each linear factor. Roots of \(z\) with negative valuation contribute constants, and integral roots contribute monic linear factors. The next active children are the linear residue roots of the normalized polynomial.

   On a unit disk, the components of \(X^7-k\) live in fixed unramified fields. Indeed, for a fixed unit \(k_0\) in the disk, the change of parameter multiplies each seventh root by the unique seventh root of \(k/k_0\) in \(1+p\mathbb Z_p\). Over a disk with no projected root, every linear factor of \(H\) changes by a ratio in \(1+\mathfrak m\) in the splitting field. This follows because the change in each seventh root has valuation at least \(n\), and the distance to every source root has valuation less than \(n\). For unit arguments with equal residue, taking seventh powers preserves that distance, since \(p\nmid7\). The ratios for the evaluated \(H\) in each component therefore preserve valuation and normalized residue. The parity of \(R\) is constant by the same argument. One representative decides the entire disk. Precision \(34N+1\) suffices for the nonvarying evaluations, since their valuations are sums of at most 34 distances of valuation less than \(N\).

3. **Sum the one-root tails.** At depth \(N\), a root in a rational disk must itself be rational over \(\mathbb Q_p\), because every conjugate would lie in the same disk. Its source root \(\gamma\) in \(H\) is also rational by the bijection. Only its linear component varies. Write its ordinate value as \((k-\rho)U(k)\). The valuation and normalized residue of \(U\) are constant, by factoring out the other roots and using the unit difference quotient for the seventh power. For \(e=v_p(k-\rho)\), the sextic norm valuation is \(e+b_1\) if \(\gamma\) belongs to \(J(X-t)\), and is constant otherwise. Thus the stable components must pass, the two valuation tests must agree on the parity of \(e\), and exactly half the nonzero leading digits of \(k-\rho\) have the required square character. The conditional mass in this disk is \(p/[2(p+1)]\) if the required parity is \(N\bmod2\), and \(1/[2(p+1)]\) if it is the opposite. An incompatible disk contributes zero. The exact root has measure zero and does not carry a finite odd valuation.

There are at most 34 active disks at each depth. Checking all their children gives at most \(34pN\) disk checks, with finite extension arithmetic at each leaf. This is a depth bound and an exact support test **for a supplied prime**. It gives no polynomial-in-\(\log p\) bound for counting children and supplies no factorization of \(\operatorname{Res}(R,(t^7-k)M)\). Positive local measure does not certify a rational Mumford divisor or its global Kummer class.

### Two-root formula and native control

Suppose the only vanishing factors are a simple root of \(J\) and a simple root of another source in the same linear component. Let their separation have valuation \(d\ge1\), let the normalized unit of the product have sign \(\sigma\in\{1,-1\}\), and suppose the other components are square units. Both root distances must have odd valuation. The exact mass relative to the common depth-one disk is
\[
{\bf1}_{\sigma=1}\!\!\sum_{\substack{1\le s<d\\s\ \mathrm{odd}}}(p-1)p^{-s}
+
{\bf1}_{d\ \mathrm{odd}}p^{-d}
\left(\frac{p-2-\sigma}{2}+\frac1{p+1}\right).
\]
For \(s<d\), the normalized root differences agree modulo \(p\). At distance \(d\) from both roots, the square test is \(\chi(u(u+\eta))=\sigma\), where \(\eta\ne0\). The sum of this character over \(u\) is \(-1\), by counting the \(p-1\) factorizations of \((2u+\eta)^2-(2v)^2=\eta^2\). This gives the first term inside the parentheses. In each of the two closer disks, the deeper valuation must have the parity of \(d\), giving conditional mass \(1/[2(p+1)]\) there.

At \(173\), the resultant has valuation exactly 2, the two roots in the linear \(X\)-component are \(12765\) and \(29719\bmod173^2\), and the unit is \(143\bmod173\), a nonsquare. The remaining degree-six component is a square unit. This gives \(d=1\), \(\sigma=-1\), 86 accepted depth-two children away from the roots, and two exact tails.

### Standalone replay

Run `python3 -B all_depth_local.py`. Root exact 173 controls passed; independent proof review pending. General supplied-prime algorithm is a mathematical procedure, not all implemented by this literal 173 replay.
