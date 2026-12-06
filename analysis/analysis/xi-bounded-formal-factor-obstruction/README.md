# Exclude bounded-coefficient Xi Gaussian factorizations at ordinary height

Exact coefficient separation at x=3^323 and Eisenstein force two low-height Gaussian expressions to be genuine formal factors, contradicting the required mod-3 head; tiny coefficients also impossible for either single factor. No assertion about arbitrary numeric factors, and no sixth row. Root actual-height controls replayed.

I ruled out a whole class of **genuine Gaussian allocations at the original height**. The proof uses the literal \(\Xi\), its two integer norm identities, and the \(3\)-head. It requires no residual factorization or interval scan.

Put \(x=3^{323}\), so the original amplitudes are \(b=x^{143}\) and \(c=x^{35}\). Suppose \(\Xi=\bar g f\) with \(g,f\in\mathbb Z[i]\), and set \(2U=185^2N(g)+N(f)\). There is no allocation with
\[
b^4<U^2\le 2b^4+25,\qquad U\equiv2\pmod3
\]
if both \(\bar g\) and \(f\) are values at \(x\) of Gaussian-integer polynomials divided by positive integers at most \(2^{24}\), with each real and imaginary numerator coefficient bounded by \(2^{240}\). The degrees need no prior bound.

There is also a **one-factor exclusion**: if either factor alone has such a representation with numerator coefficient components bounded by \(3\), ordinary height is impossible even with the other factor unrestricted and the \(3\)-head omitted.

No new residual prime or sixth row was found. The five verified rows stand.

### Proof

Let \(z=13+4i\), \(H=31824\), and \(W_\pm(X)=zX^{108}\pm\bar z\). The literal identity is
\[
 H\Xi=P(x),\qquad P(X)=-iX^{70}W_+(X)W_-(X).
\]
Both \(W_\pm\) are Eisenstein over \(\mathbb Z[i]\) at \(2-i\). This prime divides \(\bar z=(2-i)(6+i)\) exactly once and is coprime to \(z\). The two polynomials are nonassociate.

At ordinary height, both \(N(g)\) and \(N(f)\) are at most \(4x^{286}\). Their product is \(N(\Xi)\ge x^{572}/(16\cdot104^2)\), so each is at least \(x^{286}/(64\cdot104^2)\). For a degree-\(d\) numerator in the stated box, the evaluation has absolute value between \(x^d/2\) and \(4\cdot2^{240}x^d\). These bounds force degree **143** for any represented factor.

For two represented factors, write \(\bar g=G(x)/a\), \(f=F(x)/b_0\). Every real and imaginary coefficient of \(HGF-ab_0P\) has absolute value less than \(x\). Since its value at \(x\) is zero, reduction modulo \(x\), followed by division by \(x\), forces every coefficient to vanish. Thus \(G,F\) are actual formal factors of \(P\). The only degree-143 choice takes one \(W_\pm\) and \(X^{35}\). Hence both specialized factors are divisible by \(3^{11305-15}\), since \(v_3(a),v_3(b_0)\le15\). In particular \(9\mid U\), contradicting the required head.

For the one-factor case, pseudo-divide \(aP\) by its degree-143 numerator \(G\). At most 144 steps are needed, and each step increases the coefficient norm bound by at most 9. The remainder evaluates to a Gaussian multiple of \(G(x)\). Its absolute value is strictly smaller than \(|G(x)|\), since \(4\cdot2^{24}\cdot185\cdot9^{144}<x\). It therefore evaluates to zero. The same coefficient separation makes the remainder formally zero. But a degree-143 formal factor is \(\lambda X^{35}W_\pm\). Since \(z,\bar z\) are coprime in \(\mathbb Z[i]\), integral coefficients force \(\lambda\in\mathbb Z[i]\). The leading coefficient then has norm at least 185, exceeding the bound \(3^2+3^2=18\).

The two-factor argument applies unchanged to \(x=3^n\) for \(n\ge323\) whenever the specialized \(\Xi\) is integral. The replay gives **genuine ordinary-height allocations at \(n=323\) and \(n=2611\)** in the larger coefficient box, using the already-known Gaussian factor above \(353\). Both have the two complete integer norm identities and \(U\equiv27\bmod64\). Both have \(U\equiv0\bmod3\) and pass none of the seven complete Fano rows. These controls show that the polynomial degree and ordinary-height requirements themselves can be attained.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
genuine height control 323 146402 0 27 ()
genuine height control 2611 1183551 0 27 ()
```
