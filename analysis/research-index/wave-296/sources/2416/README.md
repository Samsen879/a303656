# D=13 fixed-minus rigidity on exactly two original 37-piece proposals

**With either literal minus axis from #2339 fixed, the original plus divisor is the unique seven-row point in the refined 37-piece inventory.** I also found an exact carry invariant for degree-compensated cyclotomic exchanges. It distinguishes preserving the two large rows from preserving their full square-level residues.

Both #2339 controls replayed with the original \(3-2i\) orientation, signed Gaussian norms, heads, ordinary height, all 49 exact valuations, and all 42 inert checks. Their \(U\bmod 2^{32}\) tags are `1694572635` and `337744603`. [Pinned literal verifier](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-278/sources/2339/verify_axes.py)

### Fixed-minus rigidity

The inventory exhausts \(3\cdot2^{36}\) non-3 cores for each of the two **literal** minus axes, with every \(1\le v_3(d')\le22609\). The exact refinement uses the frozen plus factors and the four proper factors \(6529,40801,1155169,5641553\). Two implementations agreed on the cuts and all three terminal records.

| Exact cut | First axis | Second axis |
|---|---:|---:|
| Projected \(73,5301533,13\) | 984,532 | 984,240 |
| Also projected \(956353\) | 153 | 110 |
| Common exponent address | 12 | 5 |
| Exact upper-height trials | 1 | 2 |
| Actual orientation and all three base rows | 1 | 1 |

The only extra height trial is \(d'=3d\) on the second axis. It has \(d'\equiv1\pmod{13}\) where the required orientation is \(9\). Reading the trace numerator divided by 26 modulo the three row primes gives \((43,712155,2323942)\), so all three base tests fail as well.

### Cyclotomic exchange invariant

Set \(W=3^{1292}\). For \(s\in\{1,3,9\}\), the minus and plus blocks obtained by taking the product over \(j\mid323\) of \(\Phi_{8(3s)j}(3)\) and \(\Phi_{16(3s)j}(3)\) are respectively
\[
W^{2s}-W^s+1,\qquad W^{4s}-W^{2s}+1.
\]
For either \(X=W\) or \(W^2\), the degree-compensated factor satisfies
\[
X^{-2s}(X^{2s}-X^s+1)
\equiv X^{-s}\bigl(1+s^2(X-1)^2\bigr)\pmod{p^3}
\]
at \(p=956353,5301533\). This follows from \(X\equiv1\pmod p\) and the exact centered expression \(X^{-s}(X^s+X^{-s}-1)\).

For signed moves with total weights \(l_-,l_+\), the original trace therefore obeys
\[
\frac{U'-U}{p}\equiv
-\frac{\lambda_p}{13}
\left[(169a^2-b^2)l_-+2(169d^2-t^2)l_+\right]\pmod p,
\qquad
\lambda_p=\frac{W-1}{p}\bmod p,
\]
where \(b=A/a\), \(t=S/d\), and \((\lambda_{956353},\lambda_{5301533})=(193127,425607)\).

On **both** actual #2339 controls, all 729 formal weight pairs in \([-13,13]^2\) preserve the two original large-row tests at square precision. At either large prime, only \((0,0)\) preserves the full \(U\bmod p^2\) residue. The literal supply test is decisive for whole-block moves: on each control, every complete minus block is split between \(a,b\), and every complete plus block is split between \(d,t\). The blocks on each axis are pairwise coprime. Thus a nonempty whole-block exchange cannot be applied to either control. This identifies exactly where the local carry invariant stops yielding an integer construction.



Root independently rebuilt the exact inventory from pinned original Cunningham input and verified all CRT/hard-row/height/orientation cuts in full. Producer's inline variable shadowing of the mod-13 inverse affected the projected tally; the corrected code keeps `inv13` separate from the literal t=S/d. Both corrected projected tallies and all terminal records match, and both genuine original 49+42 certificates replay. Compact native stock SHA-256 15edcf142df14ecae89ec6c454b94c42979592785a1e66dc52c1c8e64185823f (repr without final newline). Run `python3 -B verify.py`. This proof is scoped to the specified inventory with one of the two fixed minus axes, not a global D13 classification.