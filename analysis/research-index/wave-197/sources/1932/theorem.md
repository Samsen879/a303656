On the divided \(v_7=2\) cell, I found an exact **negative mixed projection** at \(271\) and a **positive lower bound for the even centered term** that survives conditioning on any fixed power of \(19\). These follow from actual Boolean first moments and the native shared periods. They do not use the divided-quotient pair lower sieve that is under review.

In particular, after conditioning on \(n\bmod19^a\), the two projected means have normalized covariance exactly \(-1/73441\) in the limit, for every fixed \(271\)-adic depth. The full covariance could have either sign. The calculation isolates the residual coefficient needed to decide it.

## Exact projection on the physical cell

Keep the two selected rectangles with \(c\equiv0\bmod1176\) and \(d\equiv8,3536\bmod10584\). Let \(U,V\) be their true Boolean counts on
\[
 C=(x,x+Y]\cap\{n\equiv r\bmod216,\ n\equiv341\bmod343\},
 \qquad r=71,179.
\]
Use the same height ranges as before and \(Y\ge X/(\log X)^A\). Every selected remainder on \(C\) has \(v_7=2\); the two-square test is applied to the literal quotient \((n-s)/49\). [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

For any fixed inert prime \(p\nmid1512\), let \(\rho_S,\rho_T\) denote the limiting distributions of the two label families modulo \(p\). Relative to the unrefined mean, the true one-label first-moment multiplier in a nonroot cell \(n\not\equiv s\bmod p\) is \(1+1/p\). In the root cell it is \(1/p\). The latter follows from the exact identity
\[
 p\mid m,\quad b_2(m)=1
 \quad\Longleftrightarrow\quad
 p^2\mid m,\quad b_2(m/p^2)=1 ,
 \qquad m=(n-s)/49 .
\]
On the root cell the count is evaluated at the two quotient endpoints divided by \(p^2\). Its density relative to the physical \(p\)-cell is \(p^{-1}\). The nonroot multiplier follows by removing the inert Euler factor and dividing by the unit-class density. Fixed-modulus Selberg–Delange to order greater than \(A+2\) allows subtraction at both literal endpoints. Thus the limiting normalized conditional mean of family \(F\) is
\[
 f_F(n\bmod p)=1+\frac1p-\rho_F(n\bmod p).
 \tag{1}
\]
In particular, the mixed projection coefficient is the exact collision statistic
\[
 \frac1p\sum_{u\bmod p}\rho_S(u)\rho_T(u)-\frac1{p^2}.
 \tag{2}
\]
This calculation uses the Boolean norm count in each progression. [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

The native phase distributions give two different signs.

| Prime | Limiting support in \(\mathcal S\) | Limiting support in \(\mathcal T\) | Mixed coefficient |
|---|---|---|---:|
| \(19\) | \(5,11,15\) | \(5,11,15\) | \(16/1083\) |
| \(271\) | \(30,87,115,124,214\) | \(46,133,190,218,227\) | \(-1/73441\) |

Each row is uniform on its displayed sets. The \(19\)-row coincides on the two rectangles. The \(271\)-row has disjoint supports, so (2) attains its smallest possible value at this conductor.

### Why the coefficients survive deeper conditioning

The \(c/1176\) periods at \(19\) and \(271\) are \(3\) and \(5\). Moreover,
\[
 (3^{1176})^3\equiv248\bmod19^2,\qquad
 (3^{1176})^5\equiv814\bmod271^2.
\]
Both differ from \(1\) by a multiple of exactly one power of their prime. By LTE, each occupied \(3^c\bmod p\) class lifts uniformly to all its higher digits, with period \(o_p p^{k-1}\) modulo \(p^k\), where \(o_{19}=3\) and \(o_{271}=5\). The \(5^d\) contribution is constant modulo each prime in each rectangle. Conditional on any \(d\), the lifted \(3^c\) phases at the two primes are independent in the limit because their actual periods are coprime. Translating by \(5^d\) preserves uniformity inside the occupied classes.

Consequently the joint label law on \(19^a271^b\) is the product of these uniform lifts. Convolution with the true one-point local multipliers has no further digit dependence: averaging the refined multiplier over all lifts of a root gives \(1/p\), and over each nonroot gives \(1+1/p\). Thus (1) remains the entire limiting mean profile at each fixed depth. The joint \(19^a271^b\) profile multiplies the two factors. The proof keeps the common exponent coordinates; the factorization follows from their periods.

## The coefficient gap and the even-term floor

Fix any physical subcell \(C_h=C\cap\{n\equiv h\bmod19^a\}\), with \(a\) fixed. Write \(\mu_U,\mu_V\) for its actual means and normalize the counts to \(U/\mu_U,V/\mu_V\). For projection onto \(n\bmod271^b\), \(b\ge1\) fixed, the limiting covariance matrix of the two projected means is
\[
 G=\frac1{5p}I-\frac1{p^2}
       \begin{pmatrix}1&1\\1&1\end{pmatrix},
 \qquad p=271.
 \tag{3}
\]
Indeed, each label distribution is uniform on five residues, giving diagonal \(1/(5p)-1/p^2\), and their supports are disjoint. The matrix is the same in every fixed \(19^a\)-cell after normalization by that cell’s actual means.

Two consequences are exact at leading order.

- **Residual threshold for a negative mixed sign.** The full normalized covariance on \(C_h\) is \(-1/p^2\) plus the covariance of the two orthogonal residuals, up to \(o(1)\). A residual variance product with square root strictly below \(1/p^2\) would therefore certify a negative sign. The pair bound at order \(L^3\) does not give this coefficient.
- **Unavoidable even term.** Put \(W=U+V\), \(\lambda=\mu_U+\mu_V\). Orthogonal projection and (3), with \(w=\mu_U/\lambda\), give
  \[
  \liminf_{X\to\infty}
   \frac{\mathbb E_{C_h}(W)_2-\lambda^2}{\lambda^2}
  \ \ge\
  \min_{0\le w\le1}\left(\frac{w^2+(1-w)^2}{5p}-\frac1{p^2}\right)
  =\frac{261}{734410}.
  \]
  Here \(\mathbb E(W)_2-\lambda^2=\operatorname{Var}(W)-\lambda\), and \(\lambda\asymp(\log X)^{3/2}\). This is an adverse contribution to the even term of the lower-tail certificate. The constant is optimal for this projection when only the sum of the two weights is fixed.

There is a precise limitation to inferring the total mixed sign from these profiles. In every \(271\)-cell, add \(\varepsilon Z\) to \(f_S\) and either \(+\varepsilon Z\) or \(-\varepsilon Z\) to \(f_T\), with \(Z\) a symmetric sign and \(\varepsilon=2/p\). All values stay positive. The two constructions have identical conditional one-axis laws and identical projected means. Their full covariances are \(3/p^2\) and \(-5/p^2\), respectively. Unbiased independent integer rounding after scaling by the native means preserves the limiting comparison. These are information countercontrols, separate from the arithmetic counts. They show why even exact conditional marginals and an order-of-magnitude mixed count leave the residual sign open.

## Exact native replay

The code checks the periods and coefficients. It also constructs, in **both directions and both physical slices**, a true norm hit for one selected label while the other has \(v_{271}=1\). The finite witnesses use the literal shared \(343\)-phase and verify arithmetic support; the asymptotic coefficients above come from actual progression counts.

Run `python3 -I -B check.py`. Exact arithmetic fixtures passed. Independent audit of the asymptotic progression coefficients is pending; no pair sieve needed. Uses the native divided setting in #1927.
