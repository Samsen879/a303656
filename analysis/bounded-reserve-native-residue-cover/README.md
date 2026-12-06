The bounded-reserve solver finds the **exact least product of distinct prime bases** for a residue-class cover. On the native endpoint \(H=128=3+5^3\), the fixed head \(1\bmod4\) leaves five earlier shifts. Two reserved primes cannot cover them. Three suffice, and the least geometric price is attained by actual rows at \(7^2,11^2,19^2\). The resulting certificate has modulus **\(8{,}561{,}476\)** and an explicit integer witness.

### Solver and bounds

Let \(F\) be a set of distinct earlier numerical shifts. The reserved set \(P\) consists of allowed odd primes \(3\bmod4\). A geometric row \((p,a)\) covers \(h\in F\) when \(h\equiv a\bmod p\). Each prime may occur once. The solver minimizes \(b=\prod p\) using at most \(K\) rows, or exactly \(K\) when requested. In exact mode, redundant rows are allowed.

A state records the uncovered set \(D\), the used primes, and the remaining allowance \(r\). Write \(d=|D|\). Build the collision buckets once: factor each positive pair difference in \(F\), and for each allowed prime divisor \(p\), put the pair into its common bucket \((p,a)\).

- If \(d>r\), some class in any completion must cover at least \(\lceil d/r\rceil\) points of \(D\). Branch only on unused collision buckets meeting that threshold, remove the whole class, and recurse.
- If \(d\le r\), the singleton-only completion in at-most mode costs the product of the \(d\) cheapest unused primes. Assign one point to each. Keep this candidate **and** branch on unused buckets meeting at least two points. A collision can be cheaper than the singleton completion.
- In exact mode with \(d\le r\), the \(r\) cheapest unused primes give the optimum immediately. Every completion pays for \(r\) primes, and those cheapest primes can cover the \(d\) points individually, with spare rows assigned arbitrary classes.

These cases exhaust every cover. In the collision branches, choosing one of its qualifying classes removes covered points and forbids that prime from being used again. Conversely, appending the recursive result to the chosen class gives a cover with the recorded product. The first \(K\) allowed primes suffice to compute every singleton suffix: after \(j\) choices, at most \(j\) of those primes are unavailable, and at most \(K-j\) more are needed.

Let \(B\) be the number of indexed collision buckets and
\[
L(D)=\sum_{\{x,y\}\subseteq D}\omega_P(|x-y|),
\]
where \(\omega_P\) counts distinct prime divisors in \(P\). A branch threshold \(t\) admits at most \(\lfloor L(D)/\binom t2\rfloor\) buckets, since each such bucket accounts for at least \(\binom t2\) distinct pair–prime incidences. For one starting set of size \(n\), the memoized recursion visits at most
\[
\sum_{j=0}^{\min(K,\lfloor n/2\rfloor)}\binom Bj
\]
states. Each collision removes at least two points, and an unordered set of chosen buckets determines the uncovered set, used primes, and remaining allowance. The implementation scans \(B\) buckets per state. After factoring the differences, it uses only their allowed prime factors and the first \(K\) allowed primes; it does not scan up to the square root of a modulus cap.

For an actual certificate, a useful row at an odd inert \(p\) costs at least \(p^2\) and can reject only shifts in its single class modulo \(p\). Thus a head of cost \(m\) and geometric optimum \(b\) requires physical cost at least \(mb^2\). Failure of this inequality excludes the corresponding branch. Passing it still requires legal prime-power lifts.

### Native controls

For \(H=128\), reserve the inert primes \(p\ge7\). The legal head \(1\bmod4\) leaves
\[
D=\{4,8,28,32,52\}.
\]
The only collision buckets on \(D\) are \(\{4,32\}\bmod7\) and \(\{8,52\}\bmod11\). No class covers three points, so two rows are impossible. The two collision buckets and the singleton \(28\bmod19\) attain the least three-prime product \(7\cdot11\cdot19=1463\). The memoized three-reserve query uses four states.

The literal certificate is
\[
n\equiv1\bmod4,\qquad
n\equiv46\bmod49,\qquad
n\equiv118\bmod121,\qquad
n\equiv351\bmod361.
\]
All rows hold at \(n=12{,}688{,}057=128+1205^2+3352^2\). They preserve the endpoint and reject every earlier shift. The cost \(4\cdot1463^2\) attains the lower bound for this **fixed head and reserve**.

Two additional checks pin down the distinction between the solver and physical rows.

- **Singleton stopping would give the wrong answer.** On the native subset \(\{8,52\}\) with allowance two, the singleton assignment costs \(7\cdot11\). One row modulo 11 covers both, so the at-most-two optimum is 11.
- **The geometric minimum can be strictly cheaper than any legal lift.** For \(H=106\) and the forcing shift \(h=8\), the one-reserve geometric choice is \(p=7\), giving the lower bound 49. But \(106\equiv8\bmod49\), so every row modulo 49 gives both remainders identical local status. The least physical cost for this forcing query is 121, attained by \(19\bmod121\) at \(n=140=106+3^2+5^2\). This query concerns the single forcing shift.

### Standalone replay

The literal oracle checks all 32 subsets of the native five-point set, both cardinality modes, and allowances zero through four. It tries every residue assignment on each prime tuple in a finite palette containing all collision primes and the first four allowed primes.

Run `python bounded_reserve.py` for the geometric recurrence and literal oracle controls.
