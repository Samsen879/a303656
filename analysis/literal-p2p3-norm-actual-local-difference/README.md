# Actual local rank-seven differences at both 2 and 3

**The literal \(T\) is an actual local difference at both 2 and 3.** At 3, an all-valuation norm argument gives a rational-function witness on \(H_-\), including at the wild cluster depth \(8/3\). At 2, I independently verified the earlier polynomial seed by an exact inverse-matrix contraction. Both arguments establish Picard preimages. Neither decides global \(T\) or literal \(C\).

### At 3, the norm holds on the function field

Put \(z=X-t\), \(g(z)=G(t+z)\), and \(F=gJ\). On \(H_-:y^2=-zF\), the goal is to show that \(-z\) is a sum of two squares in \(\mathbb Q_3(H_-)\).

For a vertical discrete valuation, put \(d=v(z)/v(3)\). The literal coefficients give \(g(0)/9\equiv g'(0)\equiv1\bmod3\). The controlling coefficients of \(J\) are \(J(0)/3^{16}\), \(J'(0)/3^8\), and \(J_4\), all \(1\bmod3\). These give the following open-interval tests. The displayed leading forms are up to a principal unit, which is square in the completion.

| Range of \(d\) | Leading form of \(y^2\) | Consequence |
|---|---|---|
| \(d<0\) | \(-K^2z^{34}\), where \(K^2=\operatorname{lc}(J)\) | \(-1\) is square |
| \(0<d<2\) | \(-z^6\) | \(-1\) is square |
| \(2<d<8/3\) | \(-3^2z^5\) | \(-z\) is square |
| \(8/3<d<8\) | \(-3^{10}z^2\) | \(-1\) is square |
| \(d>8\) | \(-F(0)z\) | \(-z\) is square, since \(F(0)\) is square in \(\mathbb Q_3\) |

At the boundaries one needs residue **norms**, not just even valuations.

- At \(d=2\) and \(d=8\), put \(w=z/3^d\). The normalized equation reduces to \(Y^2=-w(1+w)\), so \(-w=Y^2+w^2\) in the residue field.
- At \(d=8/3\), put \(s=z^3/3^8\) and \(Y=y/(3^5z)\). Reduction gives \(Y^2=-(1+s)\), so \(-s=Y^2+1\). The ratio \(z/s=(3^4/z)^2\) is square. This works at the wild depth without an assumption about the splitting of the cubic.
- At \(d=0\), a residue \(z=-1\) gives \(-z=1\). Otherwise divide \(y\) by \(z^3(z+1)^{11}\) before reduction. The equation becomes \(Y^2=-A(z)\), where
  \[
  A=z^6+z^5+2z^3+2z^2+1
   =(1+z+z^3)^2+z(1+2z+z^2)^2
   \quad\text{over }\mathbb F_3.
  \]
  Since \(1+2z+z^2=(1+z)^2\) is a unit here, this expresses \(-z\) as a residue sum of squares.

All the nonzero residue norms lift by Hensel. For a horizontal closed point with finite nonzero \(z\), the same calculation applies in its finite residue extension of \(\mathbb Q_3\), and the resulting norm lifts to the horizontal completion. At \(B\), use \(-z/y^2=1/F(z)\) and the square \(F(0)\). At infinity the residue field contains \(i\).

This covers the horizontal and vertical valuations on every regular proper model. The rank-three local-global theorem gives an isotropic vector for \(\langle1,1,z\rangle\) over \(\mathbb Q_3(H_-)\), hence a norm witness for \(-z\). [Colliot-Thélène–Parimala–Suresh, Theorem 3.1 and Remark 3.2](https://doi.org/10.4171/CMH/276)

### At 2, an exact polynomial preimage

Using the earlier dyadic seed, vary the lower 16 coefficients of \(P\), all 17 coefficients of \(Q\), and the leading coefficient of \(D\). For the 34 coefficient equations of
\[
P^2+Q^2+(X-t)D^2=G(X)J(X-t),
\]
the seed residual is divisible by \(2^{11}\). The exact inverse Jacobian has entries of valuation at least \(-4\). If \(M\) is this Jacobian, the correction equation is
\[
h=-M^{-1}\bigl(\text{residual}+\text{quadratic terms in }h\bigr).
\]
It maps \(2^7\mathbb Z_2^{34}\) into itself and gains at least three bits on differences. Thus it converges to an exact polynomial identity. This is an independent contraction verification of the earlier seed, and it also applies when the right-hand coefficient vector is perturbed within its mod-\(2^{11}\) class.

On the literal \(H_-\), the resulting \((y+i zD)/(P+iQ)\) has Gaussian norm \(-z\). At either prime, a witness of this norm gives the Picard conclusion directly: its divisor minus \(B-I_+\) is anti-invariant, hence a conjugate difference of divisors. The degree can be corrected using the rational point \(B\). Therefore
\[
T\in(1-\sigma)\operatorname{Jac}(H_-)(\mathbb Q_p(i)),\qquad p=2,3.
\]


### Independent replay

Run `python3 -I -B verify.py` with SymPy for the explicit mod-3 factor identities and the exact independent inverse of the 34×34 dyadic coefficient matrix. The all-valuations formula at 3 applies to divisorial valuations from every regular model, not merely the components of the displayed chart. The actual local result does not settle an all-place Selmer problem, the literal C or global T.
