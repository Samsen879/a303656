# Sharp interval compression and exact least native CRT gate

A standard-library replay accompanies the theorem for shifts 3^c+5^d (c,d≥0). For integer 1≤L≤U with U−L≥7L/8 the actual union of nonnegative residuals is every integer through U−2. The coverage constant is sharp in general. Applying this to [10^12, 1875000000000] yields the exact least common modulus 2^22 A(1369306), where A(T) multiplies p^(2j) when j odd powers of the inert p are ≤T. It certifies individual physical rows, not that every target has a good row.

Reproduce the concrete interval, prime-power packing and boundary false-positive controls with `python3 -I check.py` (not -O).

### Compression and the common-certificate test

A shift \(s\) contributes the residual interval \([\max(0,L-s),U-s]\). For a selected target class \(n\equiv a\bmod Q\), group shifts by \(h=(a-s)\bmod Q\), write \(r=h+Qj\), and merge the resulting integer \(j\)-intervals within each group. This takes \(O(K\log K)\) comparisons for \(K\) shifts, independent of the number of targets in the interval.

For a union with gaps, an exact common-certificate test is still possible without visiting the physical grid. Count the distinct residuals that pass modulo the proposed \(M\), and compare with the count modulo a reference modulus that is exact through \(U-2\). The counts agree exactly when \(M\) settles the selected rows, since every actual norm passes both. To compute either count, expand the odd-prime acceptance factors
\[
1-\sum_{\substack{v< v_p(M)\\v\ {\rm odd}}}
  \bigl([p^v\mid r]-[p^{v+1}\mid r]\bigr)
\]
over inert \(p\mid M\), together with the dyadic factor
\[
1-\sum_{j=0}^{v_2(M)-2}[r\equiv3\cdot2^j\bmod2^{j+2}].
\]
Each term is a signed CRT progression. In a merged group, solve \(h+Qj\equiv b\bmod D\) and count it with two floor evaluations. This avoids enumerating targets or the \(p-1\) individual unit residues in an odd-prime veto. The expansion itself can grow exponentially in the prime panel.

### Why \(7/8\) is sharp

Write \(W=U-L\) and \(K=W+1\). A chain of shifts starting at \(2\), with gaps at most \(K\), covers all residuals through \(U-2\) as soon as it reaches a shift at least \(L\).

Let \(A_3\) be the first power of \(3\) above \(K/2\), and \(A_5\) the first power of \(5\) above \(K/4\). Increasing the two powers from \(1\) to these values takes steps of size at most \(K\). If the chain has yet to reach \(L\), then \(A_3+A_5<L\). The two possible next shifts \(3A_3+1\) and \(5A_5+1\) both exceed \(L\). At least one is within a step of size \(K\). Otherwise \(2A_3-A_5>W\) and \(4A_5-A_3>W\), which give \(A_3+A_5>8W/7\ge L\). The first shift that crosses \(L\) is at most \(U\).

For sharpness, take powers \(A=3^k\), \(B=5^\ell\) with \(A/B\to1\), possible by irrationality of \(\log3/\log5\). Put \(U=\min(A,B)\). Every native shift through \(U\) is at most \(A/3+B/5=(8/15+o(1))U\). For any constant \(t<7/8\), choose \(8/15<\alpha<1/(1+t)\) and \(L=\lfloor\alpha U\rfloor\). Then \(W/L>t\) eventually, but the residual union misses an initial interval of length proportional to \(U\).

### Exact minimum without sieving through \(U\)

Put \(Y=U-2\), \(R=\lfloor\sqrt Y\rfloor\), and let \(q_1<q_2\) be the first two inert primes above \(R\). For a modulus \(M\), the first invisible odd power at inert \(p\) is \(p^{2\lfloor v_p(M)/2\rfloor+1}\). If the two smallest invisible powers are \(b<b'\), the first false positive is
\[
\min\bigl(bb',\,2^{\max(0,v_2(M)-1)}b\bigr).
\]
The first term hides two odd inert valuations. The second hides one, together with the dyadic veto.

For \(R\ge4\) and \(q_1\le Y\), the optimum only needs candidate first invisible powers in the window
\[
\boxed{Y/q_1<b<q_2.}
\]
To see this, compare with the feasible baseline \(2^{e_0}A(R)\), where \(2^{e_0-1}>Y/(R+1)\) and \(2^{e_0}\le4R\).

- If \(b\le R\) and \(bq_1\le Y\), the modulus must add \(q_1^2\). It can save at most \(R^2\) at the prime underlying \(b\), and its dyadic cost cannot decrease.
- If \(b\ge q_2\), at least one of \(q_1,q_2\) is a distinct prime whose square must be added. No odd-prime cost through \(R\) decreases, and the entire dyadic saving is at most \(4R\). The option with every invisible power above \(Y\) also pays \(q_1^2\).

In the literal block, \(q_1=1369339\), \(q_2=1369391\), and **\(q_1\) is the only candidate**. The first false positive of the optimum is \(1{,}875{,}160{,}502{,}549>Y\). Removing the depth-two gates at \(1369223\) and \(1369243\) produces an actual false pass at \(n=1{,}874{,}799{,}008{,}191\), with \(c=d=0\).

This also yields an output-size lower bound for the whole interval. At most one prime can be tested below its depth in \(A(R)\), so the optimum lies between \(A(R)/Y\) and \(4R A(R)\). The prime number theorem modulo \(4\) gives \(\log M_{\min}\sim\sqrt U\). Thus an explicitly written integer modulus requires \(\Theta(\sqrt U)\) bits, even though the rule specifying its factors can be short.
