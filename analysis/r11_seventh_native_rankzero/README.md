# Seventh-order coefficient transport and the exact native rank-zero branch

The seventh layer on a fixed mod-p² parent has a coefficient normal form of degrees at most (2,3,4) in its successive projected terms. The genuine index76 rank-zero subfamily lifts at all 1,331 previously identified sixth-order quotient roots; it contributes exactly 11^30 points modulo 11^7. This is an exact count for a specified subfamily, not the seventh-order count on the entire chart, a p-adic infinite lift, a Gram representation, or an integer solution.

## Coefficient tool

Let p be odd, F a vector polynomial over Z_(p), and X a chosen parent with F(X)=0 mod p². Write A=DF(X), H_j for the degree-j Hasse jet, and f=F(X)/p². Taylor gives
```
F(X+p²Y)/p² = f + AY + p² H2(Y) + p⁴ H3(Y) mod p⁵.
```
Thus sufficient input is F(X) mod p⁷, A mod p⁵, H2 mod p³ and H3 mod p. Ordinary coefficient derivatives of the quadratic terms work without interpreting degree-p polynomial evaluation as a faithful coefficient map.

Select any unit row/column minor of maximal rank mod p. Solve its affine graph Y0(t) and compute the complementary row Schur projection W1 at precision p⁵. The regular coordinates of the exact graph are Y0+p²h mod p⁴, where h is supported in those coordinates and solves the unit block against -H2(Y0). For remaining rows, the exact graph's linear correction is killed by W1. Define Q=W1 H2(Y0), T=W1(H3(Y0)+DH2(Y0)h). The degrees are at most two and three, respectively. After the first affine compatibility check and division by p, the remaining congruence has form b+Bt+pQ(t)+p³T(t) mod p⁴. If the affine compatibility check fails, that branch is empty.

Now take a maximal unit minor of B mod p, with complementary projection W2 at precision p⁴ and affine graph t0(s). The regular coordinates of its exact graph are t0+p u1+p² u2 mod p³. Solve the second unit block against -Q(t0) for u1 and -DQ(t0)u1 for u2, and extend the corrections by zero in free coordinates. Expand Q on that graph:
```
Q(t0+p u1+p² u2) = Q(t0)+p DQ(t0)u1
 +p² (DQ(t0)u2+Q_[2](u1)) mod p³.
```
The exact linear graph corrections are again killed by W2. After the second affine compatibility check, project and divide by p. The result is G7=Gamma+p Lambda+p² Xi mod p³, with degree bounds (2,3,4). Gamma consists of the divided affine Schur residual and W2 Q(t0); Lambda=W2 DQ(t0)u1; Xi=W2(T(t0)+DQ(t0)u2+Q_[2](u1)) mod p. These are coefficient identities, not just equality as finite-field functions. The verifier includes a genuine quartic term and a p=3 case where evaluating the fixed fibre cannot distinguish a high linear term from a cubic.

## Original-coordinate multiplicity

Let k be the nullity of A mod p; after the second unit block let ell be the remaining dimension. Dividing by p at each level leaves k+ell unrestricted highest digits across the two unit graphs. On a mod-p affine root component of dimension d, write s=b+Lz+pEa with integral [L,E] invertible mod p and L tangent to its d-dimensional affine graph. The chart adds d free highest digits and defines H=G7(b+Lz+pEa)/p mod p². Division uses integer representatives and the actual carry. Each mod-p² chart root has p^(k+ell+d) original lifts from the three sets of free digits. At an old chart root v, its new digit eta solves D Hbar(v) eta=-H(vtilde)/p mod p. In rank zero this has all p^ell solutions if the carried right side vanishes, none otherwise.

## Native replay

The frozen index76 evaluator and catalogue are the identical upstream inputs of [#205](https://github.com/Samsen879/a303656/pull/205); the checker verifies their SHA-256 before use. The bundled first replay implementation and input license are copied unchanged from that draft, so the two new drivers run independently of its branch being merged. This chart is distinct from the two earlier exact branches of [#202](https://github.com/Samsen879/a303656/pull/202).

The sixth-order driver rechecks all 121 parents and isolates 1,331 rank-zero chart roots, 121 for each of the 11 parents on q=1. Here k=ell=7 and d=6. At seventh order direct original equation evaluation and the independent Hasse expression agree at each of those 1,331 old roots, and the complete eight-component carry is zero everywhere. Thus each contributes 11^(20+7) distinct original-coordinate roots; together they give 11^30. A non-gauge top-digit perturbation of an explicit full witness is rejected by eight initial nonzero/zero residual entries as printed by the checker. At a fixed parent all 84 homogeneous cubic coefficient vectors are nonzero in the checked seven free coordinates, so dropping the cubic term is not valid.

Run from this directory with assertions enabled:
```sh
python3 -B sixth121.py frozen
python3 -B seventh_rankzero.py frozen
```
Sixth-order parent certificate SHA-256: 54031b256a67e6ab75a58b9dccf3c6c9bfa20d8ff352ca6be4768b18de2e5b68.
Seventh-order rank-zero certificate SHA-256: a7ee1285d0261b417f3ae5fa864fad00550bfbdd02ae0f78d45a733b77ee677a.
