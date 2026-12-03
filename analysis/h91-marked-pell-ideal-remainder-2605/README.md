# Exact ideal-remainder lift on the marked #2605 Pell progression

This is a reusable coefficientwise checker for a denominator-depth
claim based on exact polynomial equations. The native example is
the published H91 moving-offset quartic \(V\) at \(j=100\) on
the original true D fiber. It concerns that quartic only.

## Certificate and soundness

The inputs are integer polynomials \(P,B,R,I_1,\ldots,I_s\),
integer polynomial multipliers \(Q_1,\ldots,Q_s\), a prime \(p\),
and an integer clearing factor \(u\) coprime to \(p\). The
checker verifies coefficientwise
\[
uP=B+R+\sum_i Q_i I_i.
\]
It also checks that \(u\) is a unit at the chosen precision base.
The exact equations \(I_i(x)=0\) on the orbit are external
mathematical premises of this general checker. The native adapter
below proves its exact equation from the authenticated Pell norm.

For a residue chart \(x_i=r_i+p^{e_i}z_i\), substitute into \(R\)
over the integers. If every coefficient of the resulting polynomial
is divisible by \(p^h\), then \(uP\equiv B\bmod p^h\) on the exact
equations throughout the chart, for arbitrary signed integral
\(z_i\). The checker uses the minimum coefficient valuation and
returns the resulting polynomial \(R(r+p^e z)/p^h\) reduced
modulo \(p\). At a point where this polynomial is nonzero modulo
\(p\), the bound is exact. When it vanishes, there is at least one
more digit of divisibility and a finer chart or a further argument
is needed to determine the new depth. The coefficient bound is
sufficient for uniform divisibility. Some polynomials can vanish
modulo \(p\) at all integers even when their coefficients do not.
The checker makes no universal completeness claim for this
coefficient test.

The readout should preserve the specified reference polynomial \(B\).
The unit condition lets one interpret the resulting congruence as
\(P\equiv u^{-1}B\bmod p^h\). An exact algebraic identity with a
nonunit clearing factor does not justify that cancellation.

## Authentic quartic and exact reduction

Use the pinned #2605 definitions
\[
I=a^2-250b^2-d,qquad
V=100b^4+36db^2+5d^2,qquad d=31^{200}.
\]
The following identity is checked coefficientwise over the original
three variables:
\[
625V-3036d^2
 =a^2(a^2+88d)-(250b^2+a^2+89d)I.
\]
The intended multiplier and remainder are small and explicit. No
ideal search or symbolic factorization is required at verification
time.

The original code constructs the marked pair by taking the tenth
power of \(\gamma^{10}\epsilon^{n+LDk}\), where
\(\gamma=7969+2520\sqrt{10}\), \(\epsilon=3+\sqrt{10}\), and
\(n=35100037+Lt_0\) at the actual D-fiber seed. Write
\(\beta=\epsilon^{10}\). After the original division of the
imaginary coefficient by five the pair is
\[
a_k+5b_k\sqrt{10}=\gamma^{100}\beta^{n+LDk}\qquad(k\ge0).
\]
The script reconstructs \(t_0,L,D\) from the native source and
checks the norms \(N(\gamma)=31^2\), \(N(\beta)=1\)
and the seed and step imaginary coefficients divisible by five.
The latter divisibility is preserved by multiplication. Norm
multiplicativity proves \(I=0\) exactly for every index.

The modulo-121 seed in \((a,b)\) coordinates is \((88,13)\),
and the multiplier in the \(\sqrt{250}\) basis is \((1,55)\).
As long as \(11\mid a\), the second coordinate stays 13 modulo
121 and the first advances by 33. By induction
\[
a_k/11\equiv 8+3k\pmod{11}.
\]
Thus the marked chart holds throughout, and the chart
\(121\mid a_k\) holds exactly when \(k\equiv1\bmod11\).
The checker derives this one child using a unit slope.

For \(a=11z\), the remainder is divisible by \(11^3\) and
its normalized initial polynomial is \(8dz^2\) modulo 11.
For \(a=121z\), the coefficient bound is \(11^5\), with the
same initial polynomial using the finer quotient coordinate.
In particular the unshifted quartic satisfies
\[
V\equiv660\pmod{1331}
\]
on the whole native progression. This extends the source's
valuation-one check for \(V\) to a uniform third-digit residue.
Since \(d\) is an 11-adic unit and \(11\mid a_k\), the factor
\(a_k^2+88d\) has exact valuation 1. Therefore
\[
v_{11}(625V-3036d^2)=2v_{11}(a_k)+1.
\]
It equals 3 off the one lifted index class. It is at least 5 in
that class, so valuation 4 never occurs. The two fixed native
controls \(k=0,1\) verify exact valuations 3 and 5 and normalized
units 6 and 8 modulo 11. There is no attempt to enumerate the
higher classes or to infer a witness.

The ambient near-miss adds 11 to the second coordinate of the
native seed modulo 1331. It preserves all coordinates modulo 11
and breaks the Pell equation. The centered numerator is then
484 modulo 1331, of valuation 2. Thus the exact equation is a
genuine hypothesis of the depth lift.

## Source pins and replay

The included files come from #2605 at head
`9424aa427fd11efaf9a12e03e1082d667c40597c`. The replay
authenticates the bytes by SHA-256 and decodes selected AST data.
The upstream programs are never executed. All large exponent
arithmetic uses modular binary powering. Only the two specified
endpoint controls are evaluated at the higher precision.

| Included source | Immutable project source | Git blob |
| --- | --- | --- |
| `source/2605-PROOF.md` | [Marked source theorem](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md) | `2fddc0e9e3861aadcd5a44afad4a279b9d94e054` |
| `source/2605-offset_check.py` | [Quartic and Pell bases](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/offset_check.py) | `63c76b562c71e7c47855a4c5adf3d6082a0d39ae` |
| `source/2605-prior_check.py` | [True selected D fiber](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/prior_check.py) | `6a731e69e9b939c280eff2d0256e9e969a905b66` |
| `source/2605-check.py` | [Original step and readout](https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/check.py) | `c86839f80deed762baaba452a69456824cb49916` |

The unchanged polynomial kernel `inductive_menu.py` is checked by
SHA-256 before import. Cold replay uses standard-library Python
3.12.16 with optimization enabled. It checks the raw source pins,
the exact identity, the two chart depths, the fixed native controls
and the four negative controls. No Lean compilation was run.

```sh
sha256sum -c SHA256SUMS
python3 -B -O native_2605.py --expect receipt.json
```
