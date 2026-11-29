# Two-digit Smith transport on arbitrary fixed p^r parents

For every odd prime \(p\) and \(r\ge2\), a fixed \(p^r\) parent has an exact two-digit Smith reduction. **Only pivots of valuation \(r-1\) contribute the nonlinear low-coordinate correction to the second digit.** That correction can create a cubic in the reduced gate. The original cubic Hasse term first becomes visible at precision \(p^{3r+1}\), so for \(r=2\) it enters at \(p^7\), one layer after the two layers considered here. This extends the fixed-parent machinery in [#236](https://github.com/Samsen879/a303656/pull/236) and [#237](https://github.com/Samsen879/a303656/pull/237).

### Exact gates and weights

Let \(F\in\mathbb Z_{(p)}[X]^m\), fix \(x\bmod p^r\), and suppose \(F(x)\equiv0\bmod p^r\). Let \(J,Q\) be the linear and quadratic Hasse terms at \(x\). The sufficient source precisions are

| Target | \(F(x)\) | \(J\) | \(Q\) |
|---|---:|---:|---:|
| \(p^{2r+1}\) | \(p^{2r+1}\) | \(p^{r+1}\) | \(p\) |
| \(p^{2r+2}\) | \(p^{2r+2}\) | \(p^{r+2}\) | \(p^2\) |

Each entry is sharp in general. At the zero center, compare the zero equation with \(p^{2r+k-1-rj}X^j\) for \(k=1,2\) and \(j=0,1,2\). On \(X=p^ru\), that term is invisible at the preceding layer and can remove roots at the target layer.

Choose integral lifts of an old Smith frame \(UJV=D_0\bmod p^r\). The nonzero pivots are \(d_i=p^{a_i}\) with \(a_i<r\). Set
\[
c'=UF(x)/p^r,\qquad T=(UJV-D_0)/p^r,\qquad S(z)=Tz+UQ(Vz).
\]
Keep \(T,S\bmod p^2\). If \(d_i\nmid c'_i\) in a low row, or \(p^r\nmid c'_i\) in a high row, the parent has no roots at either target layer. Otherwise, for the \(d=n-\ell\) free coordinates \(s\), set
\[
\ell(s)=((-c'_i/d_i)_{\rm low},s),\qquad
\sigma_i(s)=
\begin{cases}
-S_i(\ell(s))\bmod p,&a_i=r-1,\\
0,&a_i<r-1.
\end{cases}
\]
The low equations fix the low coordinates modulo \(p^2\) to \(\ell_{\rm low}+p\sigma\). Substitution gives the exact high gate
\[
G(s)=c'_{\rm high}/p^r+S_{\rm high}(\ell(s))
       +p\,D_{\rm low}S_{\rm high}(\ell(s))\,\sigma(s)\pmod{p^2}.
\]
The first gate is \(\Gamma=\bar G\), of degree at most two. The last term of \(G\) can have degree three. It comes from solving the low rows using \(Q\): a correction at pivot \(p^{a_i}\) starts at \(p^{r-a_i}\), which survives modulo \(p^2\) exactly when \(a_i=r-1\). A pivot of valuation \(r\) or higher stays in the high equations through \(T\).

Let \(E=\sum_i a_i+rd\). Each passing \(s\bmod p^2\) has **exactly \(p^E\) original-coordinate lifts**. Each low coordinate is fixed modulo \(p^{r+2-a_i}\) by its low equation, and each free coordinate has \(r\) remaining digits after \(s\) is fixed. Likewise each passing \(u\bmod p\) at the first layer has weight \(p^E\). Over an old gate root \(u\), the second digit satisfies
\[
D\Gamma(u)\eta=-G(\widetilde u)/p\pmod p.
\]
Its original-coordinate contribution is zero if incompatible and \(p^{E+d-\operatorname{rank}D\Gamma(u)}\) otherwise. Changing the representative \(\widetilde u\) adds a vector in the Jacobian image to the carry, so its cokernel class is the invariant.

### When a new digit changes variables

Freeze the complete first-layer coefficient contract. Write the newly supplied source digits as
\[
\Delta F(x)=p^{2r+1}a,\qquad \Delta J=p^{r+1}B,\qquad \Delta Q=pC.
\]
In the fixed frame they change only the second-digit right-hand side at each old root, by
\[
\pi_{\rm high}\bar U\,[a+Bv_*(u)+C(v_*(u))],
\qquad
v_*(u)=\bar V(\ell_{\rm low}\bmod p,u).
\]
The first-layer Jacobian and the weight of each compatible fibre remain fixed. The set of compatible fibres can change.

On an affine old-root family \(v_*=b+D\zeta\) with a constant left projection, let \(\Pi\) be that projection composed with \(\pi_{\rm high}\bar U\). The change is constant on this family exactly when
\[
\Pi(B+DC(b))D=0,\qquad \Pi C(D\zeta)\equiv0.
\]
For a nonlinear old-root family, even a new *linear* source term can become a quadratic compatibility condition after restriction.

### Independent original-equation control

On \(X,Y,Z\equiv0\bmod p^r\), use the following new fixture, with \(a\in\{r-1,r-2\}\):
\[
\begin{aligned}
F_1&=p^aX+Y^2+p^rZ+p^{r+a},\\
F_2&=(X+p^r)Y+\delta p^{2r+1}+\beta p^{r+1}Z,\\
F_3&=p^rZ-Y^2.
\end{aligned}
\]
Writing \(Y=p^ru,\ Z=p^rw\), the old roots satisfy \(w=u^2\bmod p\). For \(a=r-1\), the actual projected carry is \(-2u^3+\delta+\beta u^2\). The constant edit changes acceptance from \(u=0\) to the cube roots of 1 (only \(u=1\) at the two primes tabulated below). The **linear source edit** \(\beta p^{r+1}Z\) adds the genuine quadratic \(u^2\), admitting \(u=0,1/2\). For \(a=r-2\) the cubic feedback disappears.

I checked the original equations against the coefficient compiler for both \(r=2,4\) and \(p=3,5\), after a nonzero center shift, unimodular coordinate mixing, and an extra redundant output row. For \(a=r-1\) every variant has \(N_{2r+1}=p^{3r}\).

| \(p\) | \(r\) | \(N_{2r+2}\), baseline | Constant edit | Linear edit |
|---:|---:|---:|---:|---:|
| 3 | 2 | 729 | 729 | 1,458 |
| 5 | 2 | 15,625 | 15,625 | 31,250 |
| 3 | 4 | 531,441 | 531,441 | 1,062,882 |
| 5 | 4 | 244,140,625 | 244,140,625 | 488,281,250 |

A separate scalar check isolates the weight issue. \(X^2\) and \(p^rX\) on \(X\equiv0\bmod p^r\) have identical original roots at \(p^{2r+1}\). Their old gates \(u^2,u\) have different ranks at \(0\), and their \(p^{2r+2}\) counts are \(p^{r+1},p^r\).

### Minimal replay

The script below checks the new fixture directly with the original equations. For each free residue pair it solves the first scalar equation exactly. The free-coordinate top digits and low-coordinate multiplicity supply weight \(p^{2r+a}\) at each of the two target levels. It also checks the raw cubic threshold and the equal-old-root weight control.

Run `python3 -B general_parent.py` in this directory. The root replay additionally checked r=3 and p=7. At p=7 the constant edit admits three cube roots of 1, as the exact carry formula predicts. The contract here is two high digits on any fixed parent at odd p; it claims no uniform count without checking the resulting gates, no arbitrary-depth lifting, and no integer realizability.
