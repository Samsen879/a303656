**Some exact prime-power divisor \(p^{v_p(W_0)}\) of the literal cofactor has Pell-unit order greater than \(10^{112}\).** This follows from a uniform bound on the total prime-power mass at small orders. The proof evaluates no additional eliminant table and searches no primes. It gives a coverage boundary for the exact exponent method, while leaving the all-split possibility open.

### Small-order mass bound

Use the unchanged \(W_0=(t+2)/D\), where \(D=2(73\cdot1319)^2 C\), and put \(\epsilon=19+6\sqrt{10}\), \(E=20(R+MK)\). For each \(p\mid W_0\), let \(d_{p,h}\) be the order of \(\epsilon\bmod p^h\) in the quadratic ring. Given an integer \(B\ge1\), let \(V(B)\) be the product over \(p\) of the largest \(p^h\mid W_0\) with \(d_{p,h}\le B\), or \(1\) if there is no such power. Then, for every integer \(s\ge1\),
\[
\boxed{\log_2 V((s+1)^2-1)\le s(s+1)(18s+4).}
\]

For the proof, take \(p^h\mid W_0\) with \(d=d_{p,h}\le(s+1)^2-1\). The \(s+1\) residues \(0,E,\ldots,sE\bmod d\) give, by a repeat or a shortest circular gap, a relation \(jE\equiv\pm a\bmod d\) with \(1\le j\le s\) and \(0\le a\le s\). The trace identity
\[
T^2+356T+3284=2000(t+2),\qquad T=\epsilon^E+\epsilon^{-E},
\]
and the recurrence \(L_{j+1}(T)=TL_j(T)-L_{j-1}(T)\), \(L_0=2,\ L_1=T\), hold modulo the **full** \(p^h\). Hence \(p^h\) divides
\[
Q_{a,j}=\operatorname{Norm}_{\mathbb Q(\sqrt{71})/\mathbb Q}
\bigl(\epsilon^a+\epsilon^{-a}-L_j(-178+20\sqrt{71})\bigr).
\]
This follows by evaluating one factor at the actual trace modulo \(p^h\). No field argument about a root modulo \(p\) is used to lift the exponent.

Both conjugate trace arguments are negative, with distinct magnitudes between \(2\) and \(350\). Their \(L_j\) values have distinct magnitudes, so neither is rational and \(Q_{a,j}\ne0\). Since \(\epsilon<38\), both factors have absolute value at most \(2^{2+9s}\). Therefore \(|Q_{a,j}|\le2^{4+18s}\). Every prime power in \(V((s+1)^2-1)\) divides at least one of the \(s(s+1)\) eliminants, so their product bounds \(V\). This gives an \(O(B^{3/2})\) bound on the logarithmic mass, including multiplicities.

### Consequence at the literal exponent

Here \(\epsilon>32\) and \(2000D<2^{110}\). The same trace identity gives
\[
\log_2 W_0>10E-110>9E.
\]
With \(s=10^{56}\), the exact integer comparison is \(s(s+1)(18s+4)<19s^3<9E\). Hence the small-order block cannot account for all of \(W_0\). In fact, the remaining block has logarithmic mass greater than \(9E-19\cdot10^{168}\).

For the full prime power that escapes, \(d_{p,h}>10^{112}\) implies \(p^h>\tfrac34\,10^{112}\), since the norm-one group modulo \(p^h\) has size \(p^{h-1}(p-(10/p))\le\tfrac43p^h\). This is a prime-**power** conclusion. It gives a prime bound if \(W_0\) is squarefree, but neither squarefreeness nor odd inert valuation follows. Thus the bound excludes any model consisting entirely of bounded-order full prime powers, whether split or inert. It does not decide the all-split model with unrestricted orders.

The removed \(1319^2\) block is a strict control on the depth distinction. It has exact valuation two in \(t+2\), while the \((a,j)=(6,13)\) eliminant captures only valuation one. The order grows from \(659\) modulo \(1319\) to \(869221\) modulo \(1319^2\). The original verifier again passed all 47 negative gates, including \(e=73\).

### Short replay


Run `python -I -S check.py`. The short replay checks the literal constants and the exact multiplicity contrast; the uniform mass bound is proved in the text. The demonstrated bound is on an actual prime-power factor's order, not on an identified prime or its splitting type.
