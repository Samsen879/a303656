**The joint mask found an ordinary-height integer target passing rows 29, 53, 956353, and 5301533, with all 42 inert checks.** Its tag is **`2076473627`**. It passes both heads and both original Gaussian identities. Its exact profile is four rows, so the six-row frontier stands.

| Literal data | Value |
|---|---:|
| Fixed high half masks | `(136898, 11525)` |
| Low half codes | `(1245513, 69698)` |
| Interior minus phase | `5751` |
| Plus29 word at phase zero | `464448353` |
| Common-phase key | `779799738` |
| Height floor on scale 10000 | `17876` |

The address convention is the same as for the previous three-row point. The low halves use the first 20 and next 17 nonspecial blocks below menu index 44. Menu indices 40–43 have exponent zero on the \(a\) side.

### Conditional residue solver

For each plus trace \(T\) and \(p\in\{29,53\}\), compile the exact set of minus residues
\[
\mathcal A_p(T)=
\left\{a\bmod p^2:\ 
\tfrac12\bigl(a^2+A^2a^{-2}+T\bigr)
\text{ passes the original row at }p\right\}.
\]
Both primes are coprime to \(A\). The joint test reads **the same recovered phase** in both masks. For the winning word, the masks contain 200 and 392 residues respectively. The actual \(a\)-residues are 550 modulo \(29^2\) and 1264 modulo \(53^2\).

There is a cheaper necessary test before phase recovery. Write \(a=FD3^k\) with fixed \(F\) and variable low product \(D\). The dyadic head fixes the sign of \(3^k\) under the character modulo 8. Since 3 is also a quadratic nonresidue at 29, 53, and \(Q=5301533\), the three characters
\[
\chi_2(D)(D/29),\qquad \chi_2(D)(D/53),\qquad \chi_2(D)(D/Q)
\]
give a multiplicative label for each half-product. The first two target signs come from the exact small-row masks. The last comes from the \(Q\)-side root of the common-phase key. On the frozen table, 6,168 keys allow two labels and 1,824 allow four, out of eight possible labels. The previous three-row control fails this necessary row-53 label test for its own plus word.

The search stopped at the first validated joint witness. Before that stop, 123 label-compatible address matches reached the phase window, 61 passed the dyadic head, and two passed both exact small-row masks. Both reconstructed at ordinary height and passed the four exact rows. The earlier one, tag `3792066971`, failed \((31,3)\) and \((31,7)\). The winning point passed every inert comparison.



Verify the exact [#2140 N6 archive](https://github.com/Samsen879/a303656/pull/2140), run `sha256sum -c SHA256SUMS.txt`, then `PYTHONPATH=independent python3 -B /absolute/path/to/verify.py` from `n6`. The deterministic search stopped after finding the winner and claims existence only. The established global six-row frontier is unchanged.
