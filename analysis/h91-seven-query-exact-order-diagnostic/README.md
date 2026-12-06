The inline replay reproduces **four true queries and five true order–sign pairs**. With exact ninth-order eligibility, plain powers add **two** false pairs and separate marginals add **six**. Without that filter, they add **three** and **seven**. Both shortcuts falsely accept the same query, \(c=9665807472\).

### When plain powers suffice

Let \(H\) have order \(N\), let the signed word be \(H^{L_s}\), and fix a declared order \(R\mid N\). Put \(D=N/R\). Choose any divisor \(B\mid D\). A sufficient condition for agreement on every sign is
\[
B\mid L_s\quad\Longrightarrow\quad
\gcd\!\bigl(D\,\operatorname{rad}(R),L_s\bigr)\mid D
\qquad\text{for every sign }s.
\]

A plain-power hit means \(D\mid L_s\), so it survives the preliminary \(B\)-test. Exact order additionally requires \(\gcd(N,L_s)=D\). Any excess valuation must occur at a prime dividing \(R\), and \(D\operatorname{rad}(R)\) reads one digit beyond \(D\) at every such prime. The condition rules out each excess. Exact order always implies the plain-power test. At the original cap, the same proof applies because reduction is injective on prime-to-\(p\) torsion.

For the audited \(c=58,\ R=3\) row, \(B=1\) suffices. The four signed exponents modulo \(9\) are \(6,8,3,5\). At \(c=169\), the \(++\) exponent is zero modulo \(9\), and its actual order is one. The replay also checks the guard with \(B=D\) for both declared orders at each of the two coupled intercepts.

### Standalone replay

The inputs are the previously certified assigned residues modulo \(p^2\). The code computes brute-force truth from modular powers, independently of the prefix reads.


Run `python3 -IB verify.py`. This verifies only the stated finite controls and does not enlarge the native project's proven coverage.
