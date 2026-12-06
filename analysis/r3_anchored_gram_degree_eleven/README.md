# The degree-ten branch also closes: a 14641-path finite-field obstruction

This is an additional result after the complete degree-eight closure. The proof uses a different, stronger leading-layer constraint. It does not reuse the quartic-root lifting obstruction outside its degree range.

## 1. Necessary shape of a true degree-ten Gram path

Let a nonconstant rational polynomial Gram path have target-matrix degree `d=10`. The general degree strip forces maximal determinant-root degree `e=6`. The first three shifted matrices are strictly positive definite for all real parameters. Their determinant roots can therefore be chosen positive everywhere and have positive leading coefficient. Since every difference of determinant squares has degree at most ten, all four roots, after choosing the sign of the fourth, have common sixth- and fifth-degree coefficients:

```
y_i(t)=u*t^6+v*t^5+alpha_i*t^4+beta_i*t^3+gamma_i*t^2+eta_i*t+d_i,
u!=0,
d=(1740,1722,1688,epsilon*1362), epsilon in {+1,-1}.
```

The cofactor identity has constant value `Delta=4782240`. Put `h_i=y_i-y_0`, so `deg h_i<=4`. Since `sum r_i=0`,

`2*y_0*(r·y)+sum r_i*h_i^2=Delta`.

The second term has degree at most eight and `r·y(0)=r·d!=0`. Consequently `deg(r·y)<=2`. Equivalently,

`r·alpha=r·beta=0`.

The remaining cofactor coefficients are, using `<x,z>=sum r_i x_i z_i` and `q(x)=<x,x>`,

```
2u(r·gamma)+q(alpha)=0,
2u(r·eta)+2v(r·gamma)+2<alpha,beta>=0,
2u(r·d)+2v(r·eta)+2<alpha,gamma>+q(beta)=0,
2v(r·d)+2<alpha,eta>+2<beta,gamma>=0,
2<alpha,d>+2<beta,eta>+q(gamma)=0,
<beta,d>+<gamma,eta>=0,
2<gamma,d>+q(eta)=0,
<eta,d>=0.
```

Recovering `A,B,K` from the determinant equations gives `deg A,deg B<=10`, `deg K<=12`. The target off-diagonal entry must be a polynomial `C` of degree at most ten, with `C(0)=609` and `C^2=AB-K`.

## 2. A Q11 theorem covering every normalized boundary

Consider either anchor sign above. Suppose `y_i in Q11[t]` have degree at most six, their coefficients of t^6 are common, their coefficients of t^5 are common, and `deg(r·y)<=2`. Require the full cofactor identity, the four determinant equations, and a polynomial `C` of degree at most ten with `C(0)=609` and `C^2=AB-K`.

**Theorem.** Every such path is constant.

The statement deliberately allows the common t^6 or t^5 coefficient to vanish. These lower-degree cases are needed when a rational path is reduced modulo 11 after weighted normalization.

## 3. The exact finite-field reduction

Use the same F11 coordinates as in the degree-eight proof:

```
(y0,y1,y2)=X*(1,1,1)+Y*(3,1,7)+Z*(10,8,9),
X*Y+Z^2=6,
(X(0),Y(0),Z(0))=(8,9,0).
```

The common sixth and fifth root coefficients imply `deg Z<=4` and `deg Y<=4`. The additional exact relation `deg(r·y)<=2` gives `deg Y<=2`, because modulo 11

`r·y=y0+y1-2y2=<e,(y0,y1,y2)>=Y`.

Thus the entire first-three-root problem is

`deg X<=6, deg Y<=2, deg Z<=4, XY+Z^2=6`.

Since 6 is a nonsquare, `Y` is either constant or a scalar multiple of an irreducible quadratic:

- If `Y=9`, then `deg Z<=3` and `Z(0)=0`, giving `11^3=1331` possibilities. `X=(6-Z^2)/9` is then uniquely determined.
- There are 55 monic irreducible quadratics, rescaled uniquely to `Y(0)=9`. For each there are two square roots `z0` of 6 modulo Y. Write `Z=z0+Y H`, where `deg H<=2`. Its constant coefficient is fixed by `Z(0)=0`, while the other two coefficients are arbitrary. This gives `55*2*11^2=13310` possibilities.

The total is again **14641**, now with **1466** parameter-scaling orbits. Burnside independently verifies the latter count: the identity fixes 14641, the sign change `t -> -t` fixes 11, and the other eight scalings fix only the constant path.

## 4. Complete fourth-root recovery and the empty result

For each first-three path, use the same identities

```
L=3*(y0^2-y1^2), J=y0^2+L-9,
A=9*(y3^2-J+4L-1), B=L-7A, K=J+2A,
H=2A+3(L-2), D=9(L-2)^2+J,
(H+C)(H-C)=D.
```

Here `deg L<=10`, `deg D<=20`. Enumerate every factorization `D=E G` with

`deg E,deg G<=10`, `E(0)=5`, `G(0)=8`.

The scalar choices are forced by the anchor. Recover `H=(E+G)/2`, `C=(E-G)/2`, and require

`y3^2=(H+7J-9L-9)/7`

to be the square of a polynomial of degree at most six. Check **both** constant terms `y3(0)=9` and `y3(0)=-9` modulo 11. In addition require the coefficients of t^6 and t^5 in this fourth root to agree with those in the first three roots. Finally verify all four determinant equations and the degree bounds on A, B, and C.

The complete result is:

| First-three paths | Scaling orbits | Nonconstant completions | Constant completions |
|---:|---:|---:|---:|
| 14641 | 1466 | 0 | 2, one for each last-anchor sign |

The factorization routine is standard-library deterministic Berlekamp. It verifies the product and the irreducibility of every returned factor by the exact Rabin criterion, including repeated factors and characteristic-11 derivative-zero cases. No cached candidate table is read.

## 5. Weighted normalization proves the Q11 theorem

Suppose a nonzero deformation over Q11 existed. Let `pi^60=11`, where 60 is divisible by every degree from 1 through 6. Set

`e=min v_pi(u_ij)/j`

over every nonzero coefficient of `y-d`, and replace `t` by `pi^(-e)t`. All coefficients become integral and at least one remains a unit, regardless of whether the original valuations were positive or negative. The residue field is still F11.

The common t^6/t^5 coefficients and the relations `r·alpha=r·beta=0` are homogeneous linear coefficient relations, so this rescaling preserves them exactly, and reduction preserves them even if some leading coefficients disappear. Recovering A, B, and K uses a matrix whose determinant 6048 is a unit at 11, so F is integral. The polynomial C is integral by Gauss valuation and keeps its unit constant term 609. Its degree remains at most ten.

Reduction therefore produces a nonconstant finite-field completion counted in section 4. There are none, proving the theorem. Unlike the degree-eight case, no assertion about lifting a finite-field point through ramified extensions is needed: the first residue-field gate is empty.

## 6. Combined conclusion and next boundary

Together with the complete degree-eight theorem and the general degree strip, this proves anchored Gram rigidity through **degree eleven**. It does not construct any new ordinary-height target family.

The next possible even degree is twelve. That system is outside this draft.

The fixed anchor and earlier reductions are [#117](https://github.com/Samsen879/a303656/pull/117) and [#122](https://github.com/Samsen879/a303656/pull/122). The notation and quantifiers are those of that anchored even-quartic polynomial Gram model. Rational coordinate functions are permitted through the polynomial Gaussian norm descent; the target Gram entries themselves are polynomial.

## Replay

Run `python3 verify.py` without optimization. The two checked conclusions are 14,641 first-three paths reduced to 1,466 scaling orbits and exactly two constant completions, one for each fourth sign. No nonconstant completion exists. The quadratic square-root step is literal enumeration over its 121 linear candidates.
