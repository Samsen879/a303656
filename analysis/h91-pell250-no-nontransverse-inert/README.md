# Exact exhaustion of nontransverse inert determinant cases on the frozen orbit

**There is no genuinely nontransverse inert divisor on the frozen Pell family**, when the index derivative is normalized by the exact depth of its Pell step. The only possible nontransverse primes for this polynomial and Pell equation are \(11\) and \(23\). Neither divides the determinant at any frozen index. A genuine \(23\)-adic Pell control outside the frozen progression exhibits an exact second-order law, but its determinant valuation stays one. [Frozen #1400 plane and evaluator](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane)

## Exhausting the two mechanisms

Write \(U^2-250Z^2=1\) and \(W(Z)=100Z^4+36Z^2+5\). For an index step \(g=1+p^h(\alpha+\beta\theta)\), where \(\theta^2=250\) and \(h\) is exact, the norm-one equation for \(g\) gives \(\alpha\equiv0\pmod p\). Exactness then gives \(\beta\not\equiv0\pmod p\). Thus the normalized \(Z\)-derivative is \(D_Z=\beta U\bmod p\).

- **Critical determinant.** Since \(W'=8Z(50Z^2+9)\), a common root of \(W,W'\) at an odd inert prime must satisfy \(Z^2=-9/50\). The identity \(W=100(Z^2+9/50)^2+44/25\) forces \(p=11\). Every lift of this critical residue has \(v_{11}(W)=1\).
- **Critical Pell coordinate.** Using the Pell equation gives
  \[
  625W=U^4+88U^2+3036,\qquad 3036=4\cdot3\cdot11\cdot23.
  \]
  Thus \(U\equiv W\equiv0\pmod p\) is possible only at \(3,11,23\). At \(3\), \(U=0\) would force \(Z^2=2\), which is impossible. At \(11\) and \(23\), \(p\mid U\) forces \(v_p(W)=1\).

The frozen evaluator gives \((U,Z)=(1,0)\) modulo \(p^2\) at both exponents \(2R\) and \(2M\), for each \(p=3,11,23\). Hence \(W\equiv5\pmod{p^2}\) throughout the frozen progression at all three primes. Every actual inert divisor of \(W\) on that progression therefore has both normalized derivative factors nonzero.

A step of depth \(h\ge2\) can still have a zero **undivided** first carry. If the starting determinant has valuation one, the determinant then stays fixed modulo \(p^2\) on that progression. This does not require a second-order test or a claim about whether minimal periods can have depth greater than one.

## Exact second-order control at \(23\)

Use the same fundamental Pell unit \(\varepsilon=39480499+2496966\theta\), but take the unfrozen progression \(m=3+12j\), with \(U_j+Z_j\theta=\varepsilon^{2m}\). Here
\[
\varepsilon^{24}\equiv1+23\cdot14\theta\pmod{23^2}.
\]
Put \(g=\varepsilon^{24}\) and \(\zeta=\varepsilon^6 g^{-1/4}\) in the \(23\)-adic Pell ring. Then \(\zeta^4=1\) and \(\zeta^2\equiv-1\pmod{23}\), so \(\zeta^2=-1\). Its norm is one, hence its scalar part is zero and its \(\theta\)-coefficient is a unit. Since
\[
U_j+Z_j\theta=\zeta g^{j+1/4},
\]
the first unit coefficient in the binomial expansion of \(g^{j+1/4}\) gives \(v_{23}(U_j)=1+v_{23}(4j+1)\). The determinant identity now gives the exact centered law
\[
\boxed{v_{23}\bigl(625W(Z_j)-3036\bigr)=2+2v_{23}(4j+1)}
\]
for \(j\ne-1/4\). The centered expression is zero at the \(23\)-adic center. But \(v_{23}(W)=1\) everywhere on this progression, including the center. The quadratic variation therefore leaves the conic obstruction intact. For example, at \(m=3\) and \(m=207\) the centered valuations are exactly two and four, respectively, while \(W\equiv230\pmod{529}\) at both.

I checked those controls and the frozen residues with the [pinned verifier](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py). Run from its directory:




Thus the transverse law covers every frozen inert determinant divisor whenever the progression has the required starting precision. The second-order control concerns a different Pell progression and gives no new integer witness for the frozen \(+25\) target.
`verify.py` uses the separately pinned base verifier. The quadratic 23-adic control is off the frozen orbit.
