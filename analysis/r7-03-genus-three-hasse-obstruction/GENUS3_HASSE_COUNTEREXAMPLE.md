# A genus-three Hasse-principle counterexample from the second norm class

## Precise theorem and dependency

Let \(C/\mathbf Q\) be the smooth projective model of
\[
W^2=f(q)=44450076q^8-745360q^4+3125.
\]
Then
\[
\boxed{C(\mathbf Q)=\varnothing,
\qquad C(\mathbf Q_v)\ne\varnothing
\text{ for every place }v\text{ of }\mathbf Q.}
\]
The global emptiness is the already proved genus-three conclusion T3,
whose dependencies are the forced \(H\)-square descent, the new Prym
rank certificate, and the saturation-safe seven-adic ratio theorem.
The present note independently proves **everywhere local solubility**.
It does not infer global emptiness from local computations, nor infer
local solubility from a finite prime panel alone.

## Independent discriminant derivation

For \(g(X)=AX^8+BX^4+C\), with \(A\ne0\), put
\(\Delta=B^2-4AC\). Since
\[
g'(X)=4X^3(2AX^4+B),
\]
the resultant identities give
\[
\operatorname{Res}(g,X^3)=C^3,
\qquad
\operatorname{Res}(g,2AX^4+B)=A^4\Delta^4.
\]
The second identity follows by evaluating \(g\) at the four roots of
\(2AX^4+B\): its value there is \(-\Delta/(4A)\), while the leading
coefficient of that quartic is \(2A\). Consequently
\[
\operatorname{disc}(g)
=A^{-1}\operatorname{Res}(g,g')
=2^{16}A^3C^3\Delta^4.
\]
For the curve in the theorem,
\[
\begin{aligned}
A&=44450076=2^2\cdot3\cdot11^5\cdot23,\\
B&=-745360=-2^4\cdot5\cdot7\cdot11^3,\\
C&=3125=5^5,\\
\Delta&=-4400\cdot11^4=-2^4\cdot5^2\cdot11^5.
\end{aligned}
\]
Thus, without a computer-algebra discriminant routine,
\[
\boxed{\operatorname{disc}(f)
=2^{38}3^3 5^{23}11^{35}23^3\ne0.}
\]
In particular the smooth projective model has genus three and has good
reduction at every rational prime outside \(\{2,3,5,11,23\}\). The
leading coefficient is a unit at every such prime, so reduction retains
degree eight; the discriminant makes the reduced branch polynomial
separable.

## Every small odd completion: strict simple-root certificates

Each row has \(W^2\equiv f(q)\pmod p\) and \(W\not\equiv0\pmod p\).
Fixing the displayed integer \(q\), the derivative in \(W\) is
\(2W\), a unit. Ordinary Hensel therefore supplies a genuine
\(\mathbf Q_p\)-point, not just a modular survivor.

| \(p\) | \(q\bmod p\) | \(W\bmod p\) |
|---:|---:|---:|
| 3 | 1 | 1 |
| 5 | 1 | 1 |
| 7 | 1 | 3 |
| 11 | 0 | 1 |
| 13 | 2 | 6 |
| 17 | 1 | 5 |
| 19 | 0 | 3 |
| 23 | 2 | 6 |
| 29 | 0 | 14 |
| 31 | 0 | 5 |

This table includes every odd bad prime and every odd prime below 37.

## The dyadic and real completions

At \(q=1\),
\[
f(1)=43707841,
\qquad v_2(f(1)-1)=6.
\]
For \(F(W)=W^2-f(1)\), the approximation \(W_0=1\) satisfies
\[
v_2(F(W_0))=6>2v_2(F'(W_0))=2.
\]
The strict Hensel lemma gives a root in \(\mathbf Q_2\).
At the real place the actual point \((q,W)=(0,25\sqrt5)\) suffices.

## Every remaining completion, with no untested tail

Every remaining rational prime is \(p\ge37\) and is a good-reduction
prime by the discriminant calculation. For the smooth projective
genus-three reduction, Hasse–Weil gives
\[
\#C(\mathbf F_p)\ge p+1-6\sqrt p>0.
\]
The last inequality holds for all \(p\ge37\): writing \(p=37+k\),
\[
(p+1)^2-36p=112+40k+k^2>0.
\]
A residue-field point therefore exists and lifts by smooth Hensel to
\(C(\mathbf Q_p)\). This includes residue points in the infinity chart;
no affine-only assumption is made.

The finite table, dyadic point, real point, and this uniform tail cover
every place of \(\mathbf Q\). Combined with T3, they prove the stated
Hasse-principle failure.

## Scope and exact replay

This is a counterexample to the Hasse principle for this specific
smooth projective genus-three curve. It is not an original H91 witness,
does not assert that the original B+ problem is everywhere locally
soluble, and does not alter the frozen integer quantifiers.

Run:

    python3 -I -B genus3_hasse_verify.py

The independent standard-library replay checks the exact coefficient
and discriminant arithmetic, every local simple root, strict dyadic
inequality, and the complete list of small primes. It additionally
constructs lifts modulo \(p^4\) for the odd rows as positive controls;
existence over the completions follows from Hensel as stated above.
The replay deliberately imports no project implementation or CAS.

