# The literal nonsquare chart is everywhere locally soluble

## Exact theorem and scope

Fix, with no parameter variation,

\[
e=145136801226917022041956472894336429954.
\]

Let `C_e` be the smooth projective completion of

\[
S^2=250T^2+T,\qquad
q^2=11(S+e)^2+(200T+36)(S+e)-16.
\]

**Theorem.** For every place `v` of `Q`, including the real place and every rational prime,

\[
\boxed{\mathcal C_e(\mathbb Q_v)\ne\varnothing.}
\]

This is a proof for all local fields, not merely a finite-prime panel. It does not prove a rational point, an integer point, or a frozen witness. Its quantifier is `for every place v there exists a local point Q_v`; the local point may depend on v. It does not assert that a single frozen index, or every frozen index, passes all local conditions, and it does not identify these local points with the specified original Pell suborbit. Combined with the exact Kummer identity below, it proves that the particular class `Lambda` attached to this quartic really belongs to the 2-Selmer group. The unresolved issue is its membership in the actual global Kummer image.

## 1. The exact integer certificate

Use the quartic model

\[
y^2=f(x)=Ax^4+Bx^3+Cx^2+Dx+H,
\]

where

\[
\begin{aligned}
A&=11e^2+36e-16, & B&=22e+36,\\
C&=8011-17800e-5500e^2, &D&=-5500e-8800,\\
H&=687500e^2+2200000e-1000000.
\end{aligned}
\]

Define

\[
Q_1=B^3-4ABC+8A^2D,
\qquad Q_2=64A^3H-(4AC-B^2)^2.
\]

The following are exact integer equalities, independently reproducible by ordinary Euclidean gcd computations:

\[
\boxed{\gcd(A,B)=4,\qquad
\gcd(Q_1,Q_2)=19200=2^8\cdot3\cdot5^2.} \tag{1}
\]

Also,

\[
A>0,\qquad A\equiv4\pmod {32},\quad
A\equiv1\pmod3,\quad A\equiv4\pmod5. \tag{2}
\]

The quartic discriminant is nonzero, as already certified uniformly on the `lambda=1` line; the checker also verifies it for this literal parameter. No factorization of its large discriminant is required in this proof.

## 2. Every prime p at least 7

Fix any prime `p>=7`.

If `p|A`, equality (1) implies `p` does not divide `B`. In the projective weighted quartic equation

\[
Y^2=AX^4+BX^3Z+CX^2Z^2+DXZ^3+HZ^4,
\]

the point `(X:Z:Y)=(1:0:0)` modulo `p` has nonzero partial derivative with respect to `Z`, namely `-B`. Hensel's lemma lifts this smooth point to a `Q_p` point.

Now assume `p` does not divide `A`. If `f` were a constant times the square of a quadratic polynomial over `F_p`, comparison of its leading coefficients would force

\[
f=A\left(x^2+\frac{B}{2A}x+
\frac{4AC-B^2}{8A^2}\right)^2.
\]

Comparison of the remaining two coefficients would then force `Q1=Q2=0` modulo `p`. Equality (1) excludes this. Thus `f` is not a scalar polynomial square modulo `p`.

There are two cases.

* If `f` is squarefree modulo `p`, its smooth projective double cover has genus one. Hasse's bound gives at least `p+1-2sqrt(p)>0` points over `F_p`. Any such point is smooth and lifts to `Q_p`.
* If `f` is not squarefree, write `f=c g^2 h` with `h` squarefree. Since the degree is four and `f` is not a scalar square, `g` has degree one and `h` degree two. The normalization is the smooth conic `w^2=c h(x)`, which has exactly `p+1` points over `F_p`. The only possible singular point of the original cover lies above the single root of `g`; at most two normalization points lie over it. The points at infinity are nonsingular because `A` is a unit and `p` is odd. Consequently at least `p+1-2=p-1>0` normalization points map to smooth points of the original model. Again Hensel's lemma gives a `Q_p` point.

This proves local solubility simultaneously at every `p>=7`. The finite gcd certificate is what makes the quantifier universal. No unexamined prime divisor of the discriminant remains.

The genus-one assertion does not presuppose an already known rational origin. If desired, existence of a finite-field point can be proved directly before invoking the usual elliptic Hasse bound: choose a geometric origin and identify the curve over the algebraic closure with its Jacobian. Frobenius then acts as `P -> pi(P)+tau`, where `pi` is the Jacobian Frobenius. The endomorphism `1-pi` has differential 1, hence is a nonconstant isogeny and is surjective on algebraically closed points. A solution of `(1-pi)P=tau` is a Frobenius-fixed point. This avoids a circular use of an elliptic-curve theorem that assumes a rational origin. For the conic case, diagonalization and the pigeonhole intersection of two sets of `(p+1)/2` quadratic values supply an `F_p` point; projection from it gives exactly `p+1` points.


## 3. The places 2, 3, 5, and infinity

At a place where `A` is a square, the quartic has a point at infinity with `Y/X^2=sqrt(A)`. By (2), `A` is a nonzero square in `Q_3` and `Q_5` by the simple-root form of Hensel's lemma. At 2 one has `v_2(A)=2` and `A/4=1 (mod8)`, so `A` is a square in `Q_2`. For example, apply the strong Hensel inequality to `z^2-A/4` at `z=1`: its value has valuation at least three and its derivative valuation one. Finally `A>0`, so the quartic has real points at infinity. This completes the proof at every place.

## 4. The exact Selmer class, including locally split cubic algebras

Let

\[
I=12AH-3BD+C^2,\quad
J=72ACH+9BCD-27AD^2-27B^2H-2C^3,
\]

and let

\[
\mathcal E:V^2=U^3-27IU-27J,\quad
F=\mathbb Q(\theta),\quad \theta^3-27I\theta-27J=0.
\]

The cubic is irreducible over `Q` by the exact mod-17 certificate in the controls note. Put

\[
\Lambda=9B^2-24AC-4A\theta.
\]

Its norm is the nonzero square `[27Q1]^2`. More precisely, let `Hess=4ff''-3(f')^2` and

\[
P(x)=-3\operatorname{Hess}(x)-4\theta f(x)
=\Lambda x^4+p_3x^3+p_2x^2+p_1x+p_0.
\]

Define

\[
\mathcal Q(x)=8\Lambda^2x^2+4\Lambda p_3x+4\Lambda p_2-p_3^2.
\]

The exact identity in the cubic algebra is

\[
\boxed{64\Lambda^3P(x)=\mathcal Q(x)^2.} \tag{3}
\]

Therefore, at any finite nonbranch point `(x,y)` of the quartic whose covariant image is not a nonzero 2-torsion point, the covariant point has first coordinate `xi=-3 Hess/(4f)` and satisfies

\[
\boxed{\xi-\theta=\Lambda
\left(\frac{\mathcal Q(x)}{16\Lambda^2y}\right)^2.} \tag{4}
\]

This identity remains valid over each local **etale cubic algebra**, even when the cubic splits locally. It avoids making a false field assumption at those places. Any local point on the smooth curve has an infinite local analytic neighborhood. Choose a point in it avoiding the finite sets consisting of quartic branch points, quartic infinity, and the preimage under `phi` of the elliptic 2-torsion. Then every component of `xi-theta` is nonzero in the locally split etale algebra, so the ordinary Kummer representative is valid. The theorem above and (4) therefore imply

\[
[\Lambda]\in\delta(\mathcal E(\mathbb Q_v))
\quad\text{for every place }v,
\]

where `delta((u,v))=[u-theta]` is the 2-Kummer map. Hence

\[
\boxed{[\Lambda]\in\operatorname{Sel}^{(2)}(\mathcal E/\mathbb Q).}
\]

The parent derived and checked (3) symbolically for a completely general quartic in `q2_root/kummer_function_identity.py`; a separate controls agent supplied an independent exact cubic-algebra check for the literal input. This is a certified particular Selmer element, not a computation of the full Selmer group.

### The Selmer element is provably nonzero

This is not merely a possibly trivial Selmer class. The following three small residues are exact for the literal curve:

\[
(1-27I-27J)\equiv0\pmod {11},\qquad
(3-27I)\equiv3\pmod {11},\qquad
\Lambda(1)\equiv2\pmod {11}.
\]

The first two give a simple cubic root `theta_11==1 (mod11)` by Hensel, hence an embedding `F -> Q_11`. The image of `Lambda` is a unit reducing to 2, and `2^5==-1 (mod11)`. It is therefore not a square in `Q_11`, so `Lambda` cannot be a square in `F`. Thus the displayed Selmer class is nonzero.

Because the literal curve has no rational 2-torsion, there are exactly two unresolved possibilities for this class: if it belongs to the actual global Kummer image, it forces a rational point of infinite order on the Jacobian; if it does not, its image gives a nonzero element of the 2-torsion in the Tate--Shafarevich group. This is a precise dichotomy, not a claim that the second possibility has been established.

The exact global gate, proved separately, is

\[
\mathcal C_e(\mathbb Q)\ne\varnothing
\iff [\Lambda]\in\delta(\mathcal E(\mathbb Q)).
\]

Thus local testing of this original quotient can no longer exclude the literal curve. One must decide actual global image membership, for example by a nonzero certified Cassels--Tate pairing or a complete Mordell--Weil/Kummer image computation with the required saturation. A locally soluble 2-cover can still have no rational point; the theorem does not decide that issue.

## 5. Replay and controls

Run

```
python q2_global/literal_everywhere_local_check.py
```

It verifies the exact coefficients, both gcd equalities, nonzero discriminant, all four exceptional-place checks, and sample smooth-point controls `(x,y)=(3,1)` modulo 7 and `(0,21)` modulo 43. Those two controls are diagnostics; the all-prime proof rests on (1), Hasse's bound, the conic normalization count, and Hensel lifting.

The actual integer index-zero point `e=2,T=S=0,q=10` is a positive arithmetic control for the integral-map mechanism. The actual `e=1322,T=S=0,q=4390` control disproves automatic integrality of its elliptic group trace, whose first-coordinate denominator is `439^2`. The literal `e=w1` theorem above asserts only local solubility and the associated Selmer membership; no actual rational point has been produced for it.
