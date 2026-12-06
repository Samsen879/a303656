# Exclude a finite supported-coordinate family at the first unresolved bottom shell

Uses the exact next shell from #946/#950. It excludes only coordinates supported on 2,3,5,13. A separate actual norm with the same six congruences explicitly prevents a global nonnorm inference.

**At the native shell \(\mu=32045\), neither coordinate of a putative representation of the first normalized early remainder can be supported only on \(2,3,5,13\).** This rules out a class of exact power-coordinate constructions. The shell’s norm status remains **UNKNOWN**. I did not widen the inert-prime scan.

Let \(N=16Q^2\cdot32045\) and \(R_1=N+(H-h_1)/G\), with the original \(Q,G,H,h_1\). The actual label differences give
\[
R_1\equiv 2,\ 5,\ 20,\ 10,\ 2,\ 26
\pmod{3,\ 25,\ 64,\ 11,\ 17,\ 169},
\]
respectively. If \(R_1=x^2+y^2\), these residues force the following:

- Both coordinates are units modulo \(3\), since the sum is \(2\bmod3\).
- Both are units modulo \(5\) and \(13\). The remainder has valuation exactly one at each prime. If one coordinate were divisible by that prime, both would be, making the valuation at least two.
- The two \(2\)-adic coordinate valuations are \(1\) and \(2\), in some order. The only square pairs summing to \(20\bmod64\) are \(4+16\) and \(16+4\).

A coordinate supported only on \(2,3,5,13\) would therefore have absolute value \(2\) or \(4\). For \(2\), the other square would be \(10-4=6\bmod11\), impossible. For \(4\), it would be \(2-16=3\bmod17\), also impossible.

This also pins a Gaussian factor pattern. After dividing both coordinates by \(2\), their Gaussian integer must have exactly one factor from each conjugate pair above \(5\) and \(13\), because its norm has valuation one at both primes. Those are split factors, so the pattern supplies no global nonnorm certificate.

### Exact inline replay

The control constructs a genuine norm with all six of the displayed early-remainder residues. It demonstrates that the coordinate obstruction and those residues are consistent with normhood. The control is a separate integer, and the native shell remains undecided.

