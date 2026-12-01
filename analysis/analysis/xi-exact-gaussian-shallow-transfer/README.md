# Compose exact Xi Gaussian swaps with shallow p² repair

Exact transfer theorem and all-seven-menu shallow repair table, plus a genuine fixed-Xi row-53 swap with integer coordinates outside ordinary height. Within ordinary height the verified five-row witness fails the other two already modulo p; rational six-row control is not a literal divisor. No sixth genuine row or new residual prime. Root replay passed.

I obtained an exact transfer test for repairing a shallow \(p^2\) miss while preserving the fixed Gaussian product. It gives three distinct results:

- **Genuine fixed-\(\Xi\) repair.** Exchanging the actual Gaussian factors of norms \(353\) and \(2956614893\) moves the row-53 residue from \(1519\) to \(300\bmod53^2\). Both allocations have complete integer coordinates for the two original norms. Both lie outside ordinary height.
- **Ordinary-height obstruction.** The accepted five-row witness at \(U\bmod2^{32}=174009051\) still verifies with both integer coordinate pairs and all six inert reads. Its two missing rows, \(956353\) and \(5301533\), already fail modulo \(p\). A principal \(p^2\) carry that preserves the base phase cannot upgrade that witness.
- **Six-row local control.** On the fixed-\(\Xi\) data, a common rational transfer repairs row \(956353\) while preserving the five rows, both heads, all six inert reads, and both exact ordinary-height inequalities. Both candidate divisors fail \(D\mid R\). No sixth genuine row or new residual factor was obtained.

### Composable transfer test

At a physical row, let \(H_r\) be the forbidden lifts above a legal base root \(r\). For a multiplier \(\tau\) taking \(r\) to \(s\bmod p\), a shallow repair exists exactly when
\[
 \tau \notin \bigcap_{x\in H_r} H_s x^{-1}\pmod{p^2}.
\]
The intersection consists of transfers that send **every** shallow miss above \(r\) to a miss above \(s\). When the source residue is known, use just that source lift. When the source root is free, intersect over all root pairs with the same base multiplier. The literal calculation gives six possible base multipliers per row, and the only \(p^2\) multipliers that can never repair a shallow miss are **\(1\) and \(-1\)**. For pass-to-pass transfers with a free source lift, every lift of a legal base multiplier is possible: the source and target holes remove at most eight of the \(p>8\) choices. This identifies exactly what the square layer adds once the source is pinned.

For a genuine source \(\Xi=\bar g f\), put \(D=N(g)\). A reduced transfer \(a/b\), prime to \(3\), is realizable through the original Gaussian factors exactly when \(b\mid D\) and \(a\mid N(f)\). The native primitive factor has only one Gaussian orientation above each odd prime in this transfer. Gaussian gcds therefore recover the outgoing and incoming factors \(w_o,w_i\) with norms \(b,a\). The update
\[
 g'=(g/\bar w_o)\bar w_i,\qquad f'=(f/w_i)w_o
\]
keeps \(\bar g'f'=\Xi\) and gives \(D'=Da/b\). Apply height and all the physical menus to that same \(D'\). In particular, changing only the allocation of the four known primes cannot preserve both rows \(73\) and \(1181\) while keeping the residual split fixed. Of the 80 nonidentity reduced ratios, two survive the first base row and neither survives the second.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
all seven shallow-repair exceptions: exactly +/-1
known-only repair projection [80, 2, 0]
genuine Xi row-53 repair outside ordinary height 1519 300 16
formal-height repair, divisibility fails (73, 1181, 29, 5501, 53, 956353)
true ordinary-height five-row control 174009051 both missing fail at base
```
