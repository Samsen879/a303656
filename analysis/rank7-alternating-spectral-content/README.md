**A single modular exponentiation excludes all paired endpoint-difference collisions on legal alternating windows of the literal rank‑7 \(C\).** The result covers up to **525 individual reflections** in this word family, at every starting vertex and for every primitive three-square witness of \(C\). It uses the alternating recurrence, with no wider window enumeration.

The spectral test itself cannot distinguish Gaussian split from inert primes. I verified two legal 14-step controls with the same exact spectral order: one has a true two-square representation, and the other has an odd valuation at \(43\). **\(C\) remains UNKNOWN.**

## Alternating recurrence and the exact collision test

Up to signed coordinate permutation and changing the sign of a normal, any two distinct normals can be put in the form
\[
h=(1,1,1),\qquad k=(1,1,-1).
\]
Set \(X=x+y,\ Z=z,\ W=x-y\), and \(\alpha=X+Zs\), where \(s^2=-2\). The reflections fix \(W\). With \(\pi=1+s\) and \(\gamma=\pi/\bar\pi=(-1+2s)/3\), the two reflections act by \(\alpha\mapsto\gamma^{-1}\bar\alpha\) and \(\alpha\mapsto\gamma\bar\alpha\), respectively. Thus \(m\) pairs starting with \(h\) multiply \(\alpha\) by \(\gamma^{2m}\).

Write
\[
A_m+B_ms=(-1+2s)^m,\qquad A_m^2+2B_m^2=3^{2m}.
\]
The identity \(1-\gamma^{2m}=-\gamma^m(\gamma^m-\gamma^{-m})\) gives the actual endpoint differences
\[
y-y'=\frac{2B_m}{3^{2m}}(B_mX+A_mZ),\qquad
z-z'=-\frac{2B_m}{3^{2m}}(A_mX-2B_mZ).
\]
The two linear factors have determinant \(-3^{2m}\) in \((X,Z)\). For a primitive integer witness of \(D\) with \(\gcd(D,6)=1\), at any \(p\mid D\), \(X,Z\) cannot both vanish modulo \(p\). Otherwise \(2D=X^2+2Z^2+W^2\) forces \(W=0\bmod p\), contradicting primitivity. Hence
\[
\boxed{\gcd(D,y-y',z-z')=\gcd(D,B_m).}
\]

This explains the precise scope of the spectral hit. It is a **shared scalar content** in the two raw differences. After making the two line covectors primitive, they have no shared target prime, for any \(m\). The third coordinate difference is proportional to the \(y\)-difference in this chart. The theorem covers inequivalent **same-coordinate differences across an even alternating span**. It does not cover sums, mixed-coordinate comparisons, or arbitrary words.

## One exponent covers every legal alternating span on \(C\)

Starting with \(h\), an alternating word of length \(\ell\) is legal over the integers exactly when \(\bar\pi^\ell\mid\alpha\) in \(\mathbb Z[s]\). For even and odd lengths, the endpoint formulas have denominator \(\bar\pi^\ell\) on \(\alpha\), or denominator \(\pi^\ell\) on \(\bar\alpha\), respectively. The two factors are coprime. Divisibility at length \(\ell\) also gives each shorter prefix, and the original \(x,y\) are recovered integrally because \(X\) and \(W\) retain the same parity.

Since \(D\) is odd, \(\alpha\ne0\), and
\[
3^\ell\le N(\alpha)=2D-W^2\le2D.
\]
For the literal \(C\), \(3^{525}\le2C<3^{526}\), so there are at most \(262\) pairs. Set \(E=\operatorname{lcm}(1,\ldots,262)\). For any \(p\mid C\),
\[
p\mid B_m\iff(\gamma^2)^m=1
\quad\text{in }(\mathbb F_p[s]/(s^2+2))^\times.
\]
Thus a hit at any legal \(m\) would force \(p\mid B_E\). The **371-bit** exponent gives \(\gcd(C,B_E)=1\) by modular powering. This rules out the raw shared content too. On the reconstructed literal witness itself, the longest start among the six pairs of normals is only four steps.

## Exact spectral limitation

For \(p>3\), the norm-one group has order \(p-(-2/p)\). The element \(\gamma^2\) is a square in that group, so its order divides \((p-(-2/p))/2\). The character here is \((-2/p)\). In the split case the norm-one group is the inverse-pair copy of F_p^×; in the field case it is the kernel of the map u↦u^(p+1) in the cyclic group F_(p²)^×.

More decisively, \(A_7=1511\) and \(B_7=1118=2\cdot13\cdot43\). The exact order of \(\gamma^2\) is **seven at both \(13\) and \(43\)**. Both hits occur on legal integer paths:

| Starting witness | Target \(D\) | Legal steps | Common target gcd | Ordinary two-square verdict |
|---|---:|---:|---:|---|
| \((-38737,0,-28316)\) | \(2302351025\) | 14 | \(13\) | \(38737^2+28316^2\) |
| \((-21595,-21614,-31338)\) | \(1915579265\) | 14 | \(43\) | \(D\bmod43^2=43\cdot11\), so no representation |

For \(C\), the verdict would change with actual integer two-square coordinates or an odd inert valuation certificate. A saturated target block congruent to \(3\bmod4\) would also suffice. This alternating family supplies none of those for \(C\).

### Standalone replay

Run `python3 -I -S -B verify.py`.

The literal certificate printed `525 262 371 1`. Both controls reached exactly 14 legal steps and returned the stated gcds.