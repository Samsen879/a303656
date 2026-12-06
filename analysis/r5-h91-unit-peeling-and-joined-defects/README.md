The quartic gives a table-free limit on single-prime coverage: **every chart with a nonconstant phase at a Gaussian-inert prime has a unit phase at that prime**. For multiple primes, I obtained an exact way to combine the primitive-order lift defects on one integer chart. At the known rows \(66587\) and \(20278919\), the first joint even repair is much later than either individual repair.

### Unit escape without a phase table

Write
\[
F(X)=X^4+356X^3+49286X^2+356X+1,\qquad
F(\gamma^{2(E+St)})=10000\gamma^{4(E+St)}W(t).
\]
At a prime \(r\), the values on a chart \(t=b+Bj\) form \(C\langle G\rangle\), with \(G=\gamma^{2SB}\bmod r\) of order \(d\). Every phase hits \(W=0\bmod r\) precisely when \(X^d-C^d\) divides \(F\) in the Pell residue field.

For \(d\ge5\), degree rules out division. For \(d=4\), division would require \(r\mid\gcd(356,49286)=2\). For \(d=3\), the remainder modulo \(X^3-c\) is \(49286X^2+(356+c)X+1+356c\), and \(\gcd(49286,1-356^2)=1\). For \(d=2\), an inert prime forces \(c=-1\), then would have to divide \(49284=222^2\). The prime \(3\) is a frozen unit. Thus a single row can cover an entire chart by hits only when its period collapses to one and its anchor hits.

This also gives an **exact finite peeling rule**. Remove any row whose period does not divide the lcm of the other remaining periods. After finding a common unit phase for the retained rows, freeze it by their lcm and restore the removed row. Its residual period is nonconstant, so it has a unit extension on that very chart. Consequently, a finite family has a common integer unit phase exactly when its unpeeled core does. An empty core certifies a common unit progression. This does not decide a nonempty core.

### Combining the defects at one integer phase

First fix a common chart \(t=t_0+Mj\) with the same selected root \(\alpha_r\) at each row. Put \(N_r=r-\chi_r\), and define the fixed order defects
\[
G_r=\frac{\gamma^{N_r}-1}{r},\qquad
A_r=\frac{\alpha_r^{N_r}-1}{r}\pmod r.
\]
If the reduced root has primitive order \(h_r\), its defect comes from \(\Phi_{h_r}(\alpha_r)\) with the other order factors units. Raising to \(N_r\) preserves the difference valuation at a matched root. Thus the exact first-repair condition is
\[
(2SMG_r)j\equiv A_r-2(E+St_0)G_r\pmod r.
\]
A zero coefficient either locks an obstruction or makes the condition vacuous. Otherwise a soluble equation gives one scalar residue. CRT joins these residues across distinct physical primes while retaining the original oriented phases. The result certifies simultaneous square divisibility; the next digits determine whether the valuations are even.

For the actual test, retain \(b=1239686522353104400602152\) modulo \(B=(811\cdot1621)\cdot5039\cdot10079\cdot161263^2\). The protected reads at \(1621,10079,161263\) stay fixed. The two extra rows have coprime base periods \(2561,921769\), so the peeling rule guarantees a common unit progression. The protected origin itself is a unit at both.

For the complementary **joint hitting chart**, take phases \(1725\bmod2561\) and \(659258\bmod921769\). Their common chart is
\[
t=3162922682649193188014621170405848
+4098895242112113725985807915540431j.
\]

| Row | Root order | \(G_r\) | \(A_r\) | Required \(j\bmod r\) |
|---|---:|---:|---:|---:|
| \(66587\) | \(33293=13^2\cdot197\) | 60425 | 47442 | 57505 |
| \(20278919\) | \(921769=457\cdot2017\) | 7989732 | 8443769 | 11901326 |

The least joint index is **\(j=718250654468\)**. At that index the valuations are exactly two, with respective normalized digits \(9291,15334685\). At each individual first repair, the other row still has valuation one. Hence every earlier nonnegative index on this *joint hitting chart* has an odd obstruction at one of the two primes.


### Independent replay and scope

`python3 -B verify.py` checks the native protected chart, the two switched defects, the shared oriented phase and actual earliest two-prime repair with both valuations exactly two. The finite peeling equivalence only removes rows with private period factors, and a nonempty core stays undecided. This proof gives no tenth witness or infinite all-prime classification.
