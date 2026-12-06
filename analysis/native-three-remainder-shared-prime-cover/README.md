# Shared-prime coarse class vetoes for three literal native remainders

Depends on #946. The covered fraction is for formal residue classes, not a density statement about two-square targets. The exact next shell 32045 passes the H-read and lies outside this two-prime cover.

**Two inert primes give a shared-remainder cover of exact native progressions.** At \(11\), all three remainder roots coincide modulo \(11\) and split at the next digit. At \(751\), the two early remainder roots coincide and split. Each prime therefore rejects an entire coarse progression on its own. The first unresolved height shell remains \(\mu=32045\).

### Transferable rule

Let \(L_i(\mu)=D\mu+a_i\) and let \(p\nmid D\) be prime with \(p\equiv3\bmod4\). Suppose several offsets \(a_i\) coincide modulo \(p\). On the common root class \(\mu=\mu_0\bmod p\), each \(L_i\) has exactly one lift modulo \(p^2\) where its valuation can exceed one. The lift depends on \((a_i-a_0)/p\bmod p\).

If two offsets differ modulo \(p^2\), their exceptional lifts differ. Thus **every** \(\mu\) in the coarse class gives valuation one in at least one of the two remainders. More generally, if \(t\) remainders share the root and the largest group sharing an exceptional lift has size \(d\), at least \(t-d\) remainders have valuation one on every lift.

### Native progressions with all six marks

Keep \(Q=103\cdot131\cdot151\), \(D=16Q^2\), and \(G=72(127Q)^2\). The six marks and a true first remainder require
\[
(n-H)/G=D\mu,\qquad \mu\equiv4613\pmod{13716},
\]
with \(\mu\) a sum of two squares. The three normalized remainders are \(D\mu,\ D\mu+\delta,\ D\mu+\delta+T\).

- **At \(11\):** The actual modular differences are \((\delta,T)\equiv(110,55)\bmod121\). The three offsets agree modulo \(11\), and their next digits are \(0,10,4\). Thus \(\mu\equiv0\bmod11\) forces at least two remainders to have valuation one. When the first remainder is a true norm, both early remainders have valuation one. A genuine first-norm control is \(\mu=2624369=1012^2+1265^2\), with all six marks and \(H<n<2H\).
- **At \(751\):** The actual differences are \((\delta,T)\equiv(336368,337950)\bmod751^2\), with \(337950=450\cdot751\). The two early remainders share the root \(\mu\equiv460\bmod751\). Their exceptional lifts are distinct, so at least one early remainder has valuation one on every lift. The replay gives actual first-norm controls for both exceptional lifts, with early valuation pairs \((2,1)\) and \((1,2)\). Thus either early remainder can supply the obstruction when the other has even valuation at \(751\).

The union covers exactly \(761/8261\) of the residue classes **along the formal marked height progression**, by CRT. This fraction is not a density claim about actual norm targets. The controls give first-norm families by adding multiples of the relevant coordinate period, restricted to ordinary height when needed.

The later boundary \(\mu=32045=2^2+179^2\) satisfies all six marks and lies in neither class, with residues \(2\bmod11\) and \(503\bmod751\). Its early norms remain unresolved here. The cover therefore does not advance #946’s contiguous bottom gap.

### Standalone replay

