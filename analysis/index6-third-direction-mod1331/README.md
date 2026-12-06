# A third native direction needed by the named heads modulo 1331

On the **same frozen index-6 graph ball**, the row-31 carry \(T\) lies outside \((\mathbb Z/1331\mathbb Z)[H,B]\). The new divided residual has a genuine transverse term \(2ac\). Two original-coordinate points, differing only in the \(c\)-digit of their free coordinates, give the same \((H,B)\) modulo 1331 and different \(T\). This also rules out expressing \(T\) as a function of the pair on physical residues.

### Exact packet at the new precision

Set \(p=11\) and use the previous literal mod-121 parent, twist \(1\), and gauge \(x_1=1\). Write the physical free coordinates as \(h=h_0+p^2(a,b,c)\). With zero-based original row numbers, keep
\[
H=R_{28}/p^3,\qquad T=R_{31}/p^3,\qquad
B=(R_{29}-R_{29}(h_0))/p^3.
\]
I recomputed the residuals modulo **\(11^6\)** before division. In \(A=(\mathbb Z/1331\mathbb Z)[a,b,c]\), the actual packets are
\[
\begin{aligned}
H&=10a+451ab+605c+1089bc,\\
T&=853+1243a^2+561b+748b^2+242ac,\\
B&=10b+1133a^2+891b^2+121ac+242c^2.
\end{aligned}
\]
The center value \(R_{29}(h_0)\) at this precision is \(458590\). [Frozen evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)

Evaluating the previous correction \(P=6+33H^2-77B+22B^2\) with these **actual lifted heads** gives
\[
\frac{T-P}{11^2}\bmod 11
=7+5b^2+5b^3+9a^2b+2ac.
\]
The leading heads \((\bar H,\bar B)=(10a,10b)\) are independent, so joint polynomial substitution is injective modulo 11 and, by successive division, modulo 121. Any correction that works at the new precision must therefore agree with \(P\) modulo 121 as a polynomial in the heads. Its remaining adjustment can only supply a term in \(\mathbb F_{11}[a,b]\). The \(2ac\) term excludes this.

Adding \(c\) gives the exact extended identity
\[
T=P+121\bigl(7+5B^2-5B^3-9H^2B-2Hc\bigr)\pmod{1331}.
\]

### Two-point native certificate

| \((a,b,c)\) | Original free coordinates \(28,29,30\) modulo \(11^6\) | \(H\) | \(B\) | \(T\) |
|---|---|---:|---:|---:|
| \((9,8,0)\) | \((1089,1001,0)\) | 618 | 1136 | 831 |
| \((9,8,1)\) | \((1089,1001,121)\) | 618 | 1136 | 347 |

These are literal points on the regular graph over the same genuine mod-121 parent. Both have original row-29 residual \(6\cdot11^2\bmod11^3\), so the certificate concerns the **graph ball**.

### Pinned incremental replay

Run `python3 -B verify.py index6_head.py FROZEN_DIRECTORY`, using the [pinned predecessor script from #566](https://github.com/Samsen879/a303656/blob/9da8e6d9c2213c50544e9039466b0323789e8336/analysis/index6-two-generator-carry-membership/verify.py) as `index6_head.py`. That predecessor checks both frozen input hashes. This increment reasserts the literal parent, checks the full lifted packets, and prints the two complete original-coordinate controls.

The packet degree is at most two because weight-two displacements make cubic terms vanish modulo \(11^6\). After division, the proposed identities have degree at most three modulo 1331. In particular, the quartic terms in \(33H^2+22B^2\) vanish because the quadratic parts of both heads are divisible by 11. The 20-node cubic lower set therefore gives a coefficient check with unit Newton factorials.
