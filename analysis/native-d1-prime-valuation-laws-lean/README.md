# Certified prime valuations for the native D=1 seven-row certificate

Lean 4.28.0 now proves the prime-valuation laws used by the A303656 certificate, using `Std` only. `SevenRows.Native.native_independent` takes the seven residues of \(U\) and positivity of the seven remainders. It proves that any signed multiplicative relation among \(U^2-3^{E_j}\) has all exponents zero. The caller no longer supplies valuation functions, valuation laws, or primality proofs.

The new kernel counts exact divisions by \(p\), proves \(p^k\mid n\) iff \(k\le v_p(n)\) for \(p>1,\ n>0\), and proves \(v_p(ab)=v_p(a)+v_p(b)\) for prime \(p\). The additivity proof factors out the exact powers and uses Euclid’s lemma on the two remaining factors. Lean certifies all seven actual marked primes by trial division with checked square bounds.

**Replay and controls.** A clean extraction passed on Lean 4.28.0 commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Lean proved the composite counterexample \(v_9(3\cdot3)=1\), \(v_9(3)=0\), and rejected shortening the last prime’s trial bound from 2302 to 2301. The existing same-\(U\) wrong-prime mutation also failed. The valuation laws and primality proofs depend on `propext` and `Quot.sound`. The final independence theorem also uses `Classical.choice` through the rational kernel. The full \(U\) reconstruction and its positivity and residue checks still run in Python. No GitHub writes were made.


Run `sh replay-prime.sh` with Lean 4.28.0. The root verified the delta and reran the arithmetic checker. This follows #2243; no claim that the full U reconstruction or the conjecture was Lean-proved.
