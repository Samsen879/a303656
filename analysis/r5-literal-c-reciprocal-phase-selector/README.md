**The literal \(C\) has no prime divisor supporting an independent reciprocal twist of order dividing \(28\) in the two native bases.** This follows from ten exact gcds, all equal to \(1\). The criterion can extract a certified split block or a unitary \(3\bmod4\) divisor when it hits. On literal \(C\) it yielded neither, so **\(C\) remains UNKNOWN**.

### Reciprocal selector

Write
\[
a=3^{113},\quad b=5^{200},\quad w=7986363-a-b,\quad
U=3^{61},\quad V=5^{10},\quad X=U^7,\quad Y=V^7.
\]
Then \(aX+bY+w=441\cdot39929\,C\). At a prime \(p\mid C\), consider the reciprocal change
\[
(U,V)\longmapsto(\xi/U,\zeta/V),\qquad \xi^{28}=\zeta^{28}=1.
\]
The two seventh powers acquire independent phases \(\varepsilon=\xi^7,\delta=\zeta^7\) in \(\mu_4\). Every \(\mu_4\) phase arises this way. Eliminating \(Y\) between the original and reflected equations gives the exact twisted-palindromic equation
\[
awX^2+(a^2\varepsilon+w^2-b^2\delta)X+aw\varepsilon=0.
\]
Its two roots are exchanged by \(X\mapsto\varepsilon/X\).

For factor selection, put \(x=a/X,\ y=b/Y\) modulo \(C\). The reflected condition is \(w+x\varepsilon+y\delta=0\). All of \(x,y,w\) are units. The sixteen phases are covered by these ten integer expressions:

- Four real rows \(w\pm x\pm y\).
- Six Gaussian norm rows
  \[
  (w\pm x)^2+y^2,\qquad (w\pm y)^2+x^2,\qquad
  w^2+(x\pm y)^2.
  \]

This is exact at every prime divisor. At a split prime the norm rows account for all phase pairs involving \(i\). At an inert prime a mixed real and imaginary pair has nonzero imaginary part. A pair with both phases imaginary has real part \(w\ne0\). Thus elimination introduces no false inert hits.

A gcd from a Gaussian row gives a root of \(-1\) by dividing its coordinates, then lifting to the saturated prime-power block. A real row may contain inert support. If its saturated divisor is \(3\bmod4\), that gives a unitary negative certificate.

The literal test uses integer coefficients \(x=1,\ y=3^{314}5^{130},\ w_{\rm test}=3^{314}w\), obtained by multiplying the reflected equation by the unit \(3^{314}\). All ten gcds are \(1\). In particular, no \(p\mid C\) has **both** \(\operatorname{ord}_p(3^{427})\mid8\) and \(\operatorname{ord}_p(5^{70})\mid8\). Such a pair would return the original point under the permitted reciprocal twist. The exclusion is confined to this phase family.


### Independent replay

`python3 -B verify.py` recomputes from the literal numerator, verifies all ten GCDs, and checks off-target split and inert extraction at repeated-prime precision. The statement excludes exactly the stated reciprocal phase family, not all possible reciprocal or nonlinear compositions; C stays UNKNOWN.
