**Literal \(C\) remains UNKNOWN.** For the frozen width-two quartic, exact reduction cuts the largest coefficient from 2,120 to 1,697 bits. The optimal change is an integer translation, so it preserves every rational abscissa’s reduced denominator. A strict discriminant decrease requires a nontrivial square divisor of \(C\) or of a specific 401-bit auxiliary integer. That gives a stopping rule for this route.

Set \(T=39929C\), \(r=\lfloor\sqrt T\rfloor\), \(M=T-r^2\), and
\[
f(X,Z)=(X^2-TZ^2)(X^2-4TZ^2).
\]
I used the frozen quartic \(Y^2=Mf(X,Z)\). Its connection to the literal target is exact. A rational point gives an element of norm \(-1\) in \(\mathbb Q(\sqrt T)\) via
\[
\frac{(r+\sqrt T)(X+\sqrt T Z)(X+2\sqrt T Z)}{Y}.
\]
Here \(Y\ne0\) because \(T\) is nonsquare. Writing the element as \(u+v\sqrt T\) gives \(T=(u/v)^2+(1/v)^2\). Gaussian division by \(100+173i\), of norm \(39929\), gives a rational two-square representation of \(C\), from which Gaussian Euclidean cancellation recovers integer coordinates.

### Exact unimodular reduction

Measure height by the largest absolute coefficient. Modulo sign changes and swaps, the unique minimum over \(\mathrm{GL}_2(\mathbb Z)\) for this input is
\[
(X,Z)\longmapsto (X+(r+1)Z,Z).
\]

To bound the computation, let \(U\) be the height of \(f(X+sZ,Z)\), where \(s\) is the nearest integer to \(\sqrt T\). The replay verifies \(U<7T^{3/2}\) and \(T>19600\). For any competing matrix with columns \(u=(a,c)\), \(v=(b,d)\), swap columns so that \(|c|\ge |d|\). The \(X^4\) and \(X^3Z\) coefficients are \(f(u)\) and \(D_vf(u)\). The determinant identity and homogeneity give
\[
|\partial_X f(u)|\le (|c|+4|d|)U.
\]
With \(w=a/(c\sqrt T)\), the bound on \(f(u)\) gives
\[
|(w^2-1)(w^2-4)|<1/20.
\]
The closer of \(1,4\) is within \(1/30\) of \(w^2\), so \(|2w(2w^2-5)|>11/2\). Hence \(|\partial_X f(u)|>(11/2)|c|^3T^{3/2}\), forcing \(|c|\le2\). If \(|c|=2\), coprimality gives \(|d|\le1\), and the lower and upper bounds become \(44T^{3/2}<|\partial_X f(u)|<42T^{3/2}\). Thus \(|c|=1\).

The normalized matrices are then \((1,b;0,1)\) and \((b+1,b;1,1)\), with \(b\ge0\). In either case \(|f(b,1)|\le U\) forces \(|b-k\sqrt T|<5\) for some \(k=1,2\). This leaves at most **40 exact evaluations**, independent of the bit length whenever the two input inequalities hold. For the literal input, the unique normalized winner is the shear above. Its fraction map adds \(r+1\), so the entire denominator search is unchanged.

### Exact threshold for discriminant minimization

For any integral quartic \(g=q^{-2}(Mf)\circ A\) with \(A\in\mathrm{GL}_2(\mathbb Q)\) and \(q\in\mathbb Q^\times\),
\[
\operatorname{disc}(g)=5184(MT)^6(\det A/q)^{12}.
\]
Indeed the two quadratic discriminants are \(4T,16T\) and their resultant is \(9T^2\). Write \(\det A/q=k/J\) in lowest terms. Integrality, \(v_2(MT)=0\), and \(v_3(MT)=1\) force \(\gcd(J,6)=1\) and \(J^2\mid MT\). For this input,
\[
MT=3\cdot1327\cdot2287\cdot39929\cdot WC,\qquad
W=M/(3\cdot1327\cdot2287),
\]
with the four displayed primes occurring once and \(\gcd(W,C)=1\). Thus a strict decrease supplies \(J>1\) with \(J^2\mid WC\). Conversely, any nontrivial square divisor of \(W\) or \(C\) gives a diagonal rescaling with a strict decrease.

More precisely, write \(M=ma^2,\ T=tb^2\) with \(m,t\) squarefree. The rescaling \(A=\operatorname{diag}(b,1)\), \(q=ab^2\) gives \(m(X^2-tZ^2)(X^2-4tZ^2)\). Its discriminant is \(5184(mt)^6\), with every prime valuation below 12. Since valuations in this rational orbit are fixed modulo 12, this is the exact minimum over all integral models in the orbit. Computing that minimum and computing the two squarefree kernels of \(C,W\) are equivalent here by integer roots and gcds. A square divisor of \(W\) alone gives no factor of \(C\). The coefficient minimum applies to unimodular changes, and the discriminant minimum applies to the specified rational orbit. [Cremona, Fisher and Stoll on minimisation and reduction of coverings](https://arxiv.org/abs/0908.1741)


### Independent replay and scope

`python3 -B verify.py` checks the native C digest, complete normalized 40-case reduction, unique minimum and exact 2,120-to-1,697-bit change. Discriminant minimization concerns the specified rational orbit and yields only a preprocessing equivalence to squarefree kernels. Neither a rational point nor a two-square or odd inert certificate for C is asserted.
