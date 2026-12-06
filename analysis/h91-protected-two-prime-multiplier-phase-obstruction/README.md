# A shared exponent constraint excludes an infinite native H91 multiplier slice

The protected primes 19 and 31 give a complete exclusion of the squareclass \(h=13\) with multipliers \(r=5^m\), for **every** \(m\ge0\) and every frozen Pell index. Each prime separately permits infinitely many exponents, but they require incompatible residues of the **same** exponent. More generally, the same test excludes 54 of the 540 unit residue pairs for variable \(h\bmod(19\cdot31)\).

### Exact coupled criterion

Write \(D=2h5^{2m}\) and \(C=2c\). The integer square test requires
\[
c^2=11x^2+(100Z^2+18)x-4,\qquad x=h25^m.
\]
On the original progression, \(Z\equiv0\bmod19^2\) and \(Z\equiv0\bmod31^2\). The actual orders of 25 are 9 modulo 19 and 3 modulo 31. Define
\[
\begin{aligned}
A(h)&=\{m\bmod9:11(h25^m)^2+18h25^m-4
                \text{ is a square modulo }19\},\\
B(h)&=\{m\bmod3:11(h25^m)^2+18h25^m-4
                \text{ is a square modulo }31\},
\end{aligned}
\]
including zero in both tests.

**There is an exponent \(m\ge0\) passing the scalar square test over all three rings \(\mathbb Z_{19},\mathbb Z_{31},\mathbb Z_{4259}\) if and only if**
\[
(A(h)\bmod3)\cap B(h)\ne\varnothing
\]
for the allowed \(h\), whose prime factors are all \(1\bmod4\).

Here is why this is sufficient at all depths. Choose a compatible phase \(m_0\bmod9\). At 19 or 31, a unit square lifts for every \(m\equiv m_0\bmod9\). If the residue is zero, the polynomial in \(x\) has a simple root since its discriminant is 500. The computed values
\[
25^9\equiv229\bmod19^2,\qquad 25^9\equiv745\bmod31^2
\]
show that varying \(m=m_0+9u\) runs through every lift of \(x\bmod p\) to \(p^3\), for each \(p=19,31\). Choose the lift making the right-hand side \(p^2\bmod p^3\). It is then a \(p\)-adic square with valuation exactly two. This choice works for every frozen \(Z\), since the \(Z^2\) term vanishes modulo \(p^3\).

At 4259, the order of 25 is 2129, coprime to \(9\cdot19\cdot31\). The protected residue gives the polynomial \(11x^2+380x-4\bmod4259\). It has unit square values on both square cosets: \(x=1\) gives \(1773^2\) and the nonsquare \(x=8\) gives \(1927^2\), modulo 4259. Thus one can impose the 4259 phase independently by CRT. The original \(e=73\) valuation stays exact.

### Native obstruction and matched control

For \(h=13\), the exact masks are
\[
A(13)=\{1,3,7\}\pmod9,\qquad B(13)=\{2\}\pmod3.
\]
At 19, \(m=3\) gives the unit square 5. At 31, \(m=2\) gives the unit square 25. Both separate tests lift through every depth, and **no exponent passes both**. This excludes the entire native slice \(D=26\cdot25^m\). The same exclusion applies whenever \(r^2\equiv25^m\) at both primes for a common \(m\).

For variable \(h\), all 540 unit pairs pass each prime separately. At 19, nine residues of \(h\) omit exactly one projected digit modulo 3. At 31, each digit occurs as the sole allowed digit for six residues of \(h\). Hence exactly \(9\cdot6=54\) pairs fail jointly. A sharp passing control is \(h=5,m=1\), or \(D=250\). Its scalar residues are \(5,25,2162\) at 19, 31, and 4259, respectively, all unit squares. That is a simultaneous local pass. Its integer reconstruction remains unverified.

I reran the original verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 verifier and the actual equality \(2t+73\equiv4259\cdot4017\bmod4259^2\) also passed. [Pinned 9+47 verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

With the pinned first-48 file as `verify.py`, this replays the exact masks and controls:


Run `python -I -B phase_pair.py` beside the pinned #1436 evaluator. Root reproduced all literal exponents, phase masks, 540 variable-h unit pairs and e73 checks. Scalar local passing is not an integer reconstruction.
