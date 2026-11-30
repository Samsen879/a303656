# A fixed-curve integrality limitation for uniform Pell +10 norm formulas

Uses #938 and [Corvaja–Zannier's proof of Siegel's theorem](https://www.numdam.org/item/10.1016/S1631-073X%2802%2902240-9.pdf). Scope is one fixed geometrically integral curve with a rational-function norm identity, not every individual integer Pell parameter. The replay checks the explicit nonmonomial example, not the general Diophantine theorem or all 47 negative gates.

**No single fixed algebraic curve carrying a rational two-square identity for \(t+10\) can reach infinitely many integral points of the Pell-250 conic.** This extends the obstruction from translated power maps to non-monomial covers of any degree. It leaves isolated integer points open. No tenth protected positive was found.

### Why a fixed cover cannot produce an infinite protected family

Let \(X/\mathbb Q\) be a smooth projective geometrically integral curve with a nonconstant map to the projective Pell conic. Let \(X^\circ\) be the inverse image of the affine conic \(Y^2-250Z^2=1\).

The map on affine curves is finite. Choose generators of \(\mathbb Q[X^\circ]\) that are integral over \(\mathbb Q[Y,Z]\), and clear the rational denominators in their monic equations using one fixed finite set of primes. At every rational point whose image has integer \(Y,Z\), those generators take \(S\)-integer values for that same set. Thus the integrality condition is imposed on the **image**, even if no integrality was assumed of the parameter.

If there were infinitely many such points, Siegel’s theorem would force genus zero and at most two geometric points at infinity. Over \(K=\mathbb Q(\sqrt{10})\), the two boundary points of the Pell conic are the zero and pole of \(Y+\sqrt{250}Z\). Each has a preimage. With at most two boundary points upstairs, there is exactly one zero and one pole, each \(K\)-rational because it is unique. In a coordinate \(U\) on \(X_K\simeq\mathbb P^1_K\), the pulled-back torus coordinate, and hence its square, is a translated power. The #938 obstruction then rules out the uniform Gaussian norm identity for \(t+10\) in \(K(U)\). This argument gives finiteness, without an effective bound for arbitrary covers. [Lang, *Integral points on curves*](https://www.numdam.org/articles/10.1007/BF02698777/) · [Corvaja–Zannier, *A subspace theorem approach to integral points on curves*](https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/S1631-073X%2802%2902240-9/)

### An effective non-monomial control

Take a norm-one torus input \(u\in K\) and an integral Pell unit \(\tau\). The map
\[
u\longmapsto \tau f(u),\qquad f(u)=\frac{u(u-2)}{1-2u},
\]
descends to the rational Pell conic since \(f(u^{-1})=f(u)^{-1}\). Its boundary preimages are \(0,2,\tfrac12,\infty\), so it is genuinely non-monomial.

Its **only integral Pell image is \(\tau\)**. To see this, a positive finite-place valuation of \(u\) gives a positive valuation of \(f(u)\), and inversion gives the corresponding result for negative valuations. Thus if \(f(u)\) is a unit, \(u\) is an integral unit. Then \(1-2u\) divides \(u-2\) and hence divides \(3\). Writing \(u=y+b\sqrt{10}\) in \(\mathbb Z[\sqrt{10}]\) gives
\[
|N(1-2u)|=|5-4y|\le9,\qquad y^2-10b^2=1.
\]
The only possibilities are \(u=\pm1\), both mapping to \(f(u)=1\).

With \(\tau=\beta^{2R}\), this cover has a literal protected integral hit, but its sole image has \(v_{302851}(t+10)=1\). With \(\tau=\beta^{2(R+6721M)}\), its sole image escapes that prime. This proves no norm at the second image. The standalone replay checks the original boundary \(e=73\) at both protected controls.

### Inline replay

