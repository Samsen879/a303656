# Finite quotient-lattice certificates for native Pell readouts

This bundle certifies fixed-denominator polynomial readouts on an
affine lattice containing an authenticated Pell orbit. It never
materializes the large Pell coordinates. Its transfer is to the
published H91 `+25` relative-norm readout in #1286. The result
establishes integrality of the stated readout **conditional on the
original relative-norm witness**. It supplies no such witness.

## Exact certificate

A lattice record has an integral offset \(a\), a square integer column
basis \(B\), an integer cofactor matrix \(C\), and a modulus \(m>0\).
The checker verifies \(BC=CB=mI\). Then
\[
x\in a+B\mathbb Z^n\quad\Longleftrightarrow\quad
C(x-a)\equiv0\pmod m.
\]
Indeed membership implies divisibility by \(m\). Conversely,
\(C(x-a)=m z\) implies \(m(x-a)=mBz\) after multiplication by
\(B\). Cancel \(m\) over the integers. This gives exact
membership and also shows that adding multiples of \(m\) to the
input cannot change membership.

For an affine step \(F(x)=Ax+v\), check the seed, the image of the
offset, and every basis direction:
\[
C(x_0-a)\equiv0,\qquad C(Aa+v-a)\equiv0,\qquad
CAB\equiv0\pmod m.
\]
The last two conditions are equivalent to preservation of the entire
coset. Every test depends only on the seed and step modulo \(m\).
For Pell multiplication the seed and matrix are obtained by modular
binary powering. Induction covers all forward orbit indices. The
adverse affine control fixes the offset but sends one basis
direction out of the lattice, so checking the offset alone is unsound.

For an integer polynomial vector \(P\) of total degree at most \(D\)
and fixed denominator \(d>0\), the output may itself be required to
belong to a coset with records \(a',B',C',m'\). The exact criterion
for \(P(x)/d\) to be in that output coset is
\[
C'(P(x)-da')\equiv0\pmod{dm'}.
\]
The checker substitutes \(x=a+Bz\) by evaluating at the
\(\binom{n+D}{D}\) addresses \(z\ge0\), \(\sum_j z_j\le D\).
It verifies the degree bound from the polynomial representation.

The finite check is both necessary and sufficient **for the chosen
coset**, even for signed values of the quotient coordinates. Every
integer polynomial of total degree at most \(D\) expands in the
basis \(\prod_i\binom{z_i}{\alpha_i}\) with \(|\alpha|\le D\).
At a nonnegative address \(z=\alpha\), only indices \(\beta\le\alpha\)
contribute, with diagonal value 1. Thus the integral coefficients are
obtained by triangular subtraction, and the sampled vector is zero
modulo \(dm'\) exactly when every coefficient is. For negative
integers use
\(\binom{-h}{r}=(-1)^r\binom{h+r-1}{r}\) for \(h>0\).
The proof divides by no factorial modulo the composite modulus.
It is strictly more flexible than testing monomial divisibility,
as \(z(z-1)/2\) demonstrates. Failure on a containing coset alone
gives no failure at an actual orbit point.

## Native transfer and adverse control

The [#1286 source](https://github.com/Samsen879/a303656/blob/c40f61c0e11719b41c7d1104df3468d00014deb5/analysis/r12_pell_nine_plus25_class_one/README.md)
uses \(\omega=(1+\sqrt{-11})/2\), with \(\omega^2=\omega-3\), and
\[
\alpha=(-2-4Z^2)+(1+6Z^2)\omega,\qquad
N(\alpha)=100Z^4+36Z^2+5.
\]
The raw pair of twice the coefficients of \(1\) and \(\sqrt{-11}\)
has the form \((r,s)=(2a+b,b)\). The basis and cofactor encode the
joint parity \(r\equiv s\bmod2\). They accept two odd numerators,
as required by the original half-integral basis.

The replay reconstructs \(R,M\) from the vendored #213 CRT metadata
and checks exact equality against the
[frozen #1434 values](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/base_plane_verify.py).
For \(\beta=39480499+2496966\sqrt{250}\), the seed \(\beta^R\)
is \((1,4)\bmod10\) and the step \(\beta^M\) is
\((1,0)\bmod10\). The checked coset is
\((y,w)=(1,4)+\operatorname{diag}(5,10)\mathbb Z^2\). It implies
\(Z=2yw\equiv8\bmod20\) throughout the frozen progression.
The original first-seed residue \(Z\equiv33\bmod125\) is independently
recomputed by modular powering. Using \(\beta\) as the step instead
of \(\beta^M\) fails coset preservation.

For \(U=(a+b\sqrt{-11})/2\) and
\(V=(c+d\sqrt{-11})/2\) in \(\mathbb Z[\omega]\), the conditional
Gaussian readout in #1286 uses
\[
(U+iV)(\bar U+i\bar V)
 =\frac{a^2+11b^2-c^2-11d^2}{4}
  +i\frac{ac+11bd}{2}.
\]
Then multiply by \(2+i\). The checker proves both final coordinates
integral on the product of the two parity lattices using 15 points
of the degree-two simplex. If the independently required equation
\(U^2+V^2=\alpha\) holds, the resulting norm is
\(5N(\alpha)=t+25\) by norm multiplicativity. The published comparison
\(U=\omega,V=1\) gives \((3,4)\) at \(Z=0\). This is an algebraic
comparison, outside the frozen positive-index orbit.

For a genuine adverse control on the frozen orbit,
\[
\frac{\alpha}{\omega-2}=
\frac{(5+22Z^2)-8Z^2\omega}{5}.
\]
The two basis numerators are \((5,0)\bmod16\), so the ratio is
\(1\bmod16\) in the order with 5 inverted. They are
\((3,3)\bmod5\) on the **same entire original progression**.
The ratio is therefore never globally integral in the order there.
The replay checks each assertion on the certified lattice and
verifies the multiplication identity for the ratio. This does not
exclude an actual \(U,V\) on that progression.

## Sources and replay

The checker authenticates these exact fetched files by SHA-256
before decoding selected AST metadata. The upstream programs are
never executed.

- [#1286 README](https://github.com/Samsen879/a303656/blob/c40f61c0e11719b41c7d1104df3468d00014deb5/analysis/r12_pell_nine_plus25_class_one/README.md),
  blob `5091079e7f1b2231bdbb6955fdc9de8bd31ac72e`.
- [#1286 verifier](https://github.com/Samsen879/a303656/blob/c40f61c0e11719b41c7d1104df3468d00014deb5/analysis/r12_pell_nine_plus25_class_one/verify.py),
  blob `63bfe929259af9a3a30076bec5987c1d3a218fd0`.
- [#1286 vendored #213 verifier](https://github.com/Samsen879/a303656/blob/c40f61c0e11719b41c7d1104df3468d00014deb5/analysis/r12_pell_nine_plus25_class_one/verify_nine.py),
  blob `ebc920debce3986c5b5f9635d5840f115e99684c`.
- [#1434 frozen orbit constants](https://github.com/Samsen879/a303656/blob/66300dd3286810e938bd60a940e7662cab56aa15/analysis/h91-frozen65000-exact-sparse-density/base_plane_verify.py),
  blob `1cad41edae4b2979db315e3f6d4788664dba2cc7`.

The source-only dependency `inductive_menu.py` is the unchanged
previous polynomial kernel, with SHA-256
`b37dac214c1febf70e7d9fbe3228f8660efcecd285870b68444d0d3b0c7d98c1`.
From a freshly extracted directory:

```sh
sha256sum -c SHA256SUMS
python3 -B -O native_lattice.py --expect receipt.json
```

Cold replay used Python 3.12.16. The reusable checker uses only
the standard library. The mathematical proof above gives the
soundness argument. No Lean compilation was run.
