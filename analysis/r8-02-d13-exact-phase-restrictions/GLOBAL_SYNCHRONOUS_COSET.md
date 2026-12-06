# R8-02 selected genuine rational Jacobian coset

## Exact object and representative

Let `D` be the actual smooth projective genus-two curve from the pinned
first receiver.  Its point at infinity is rational.  Write

```
iota: D -> Jac(D), Q -> [Q-infinity].
```

The two explicit elliptic maps `phi2,phi4` send infinity to the elliptic
origins: in the local parameter at infinity, X has pole order 2, Y has
pole order 5, and their x,y quotient coordinates have poles of orders
2,3.  They consequently induce group homomorphisms

```
Phi2: Jac(D)(Q) -> E2(Q), Phi4: Jac(D)(Q) -> E4(Q).
```

Compose these with the oriented ternary component maps of the original
two elliptic models.  The resulting group homomorphism is

```
kappa=(kappa2 o Phi2, kappa4 o Phi4):
       Jac(D)(Q) -> (Z/45220)^2.
```

The node orientation and the exact original formula
`kappa_i=-2 ell_i tau mod45220` were independently derived in
`TERNARY_SYNC_INDEPENDENT_AUDIT.md`.

Let `Q_minus` be the original axis's exact genus-two point.  Its
projections are the original points `(P2,P4)`, and its component pair is
`(6248,38972)`.  The explicitly verified point

```
Q_plus=eta(Q_minus),
X_plus=-2 L_star (M_star-L_star),
Y_plus=4(M_star-L_star)^3 T_star V_star
```

is a rational, in fact ordinary-integer, genus-two point with projections
`(-P2,P4)`.  It fails the original physical L sign and the inverse
13-integrality condition; it is used only to name an exact rational
divisor class.  Set

```
D_plus=[Q_plus-infinity],
R=-35 D_plus,
C=R+ker(kappa).
```

This is a genuinely nonempty coset in the actual group `Jac(D)(Q)`:
its displayed representative is the rational divisor class
`[-35 Q_plus+35 infinity]`.  There is no numerical point-search or
Mordell-Weil black box in this assertion.  The pushforward images and
components are exactly

```
(Phi2(R),Phi4(R))=(35 P2,-35 P4),
kappa(D_plus)=(38972,38972),
kappa(R)=-35(38972,38972)=(37800,37800) mod45220.
```

**R is a Jacobian class, and is provably not the Abel-Jacobi image of
a rational curve point.**  An independent small-field calculation at
the good prime59 starts from `P2=(27,52),P4=(27,21)` and gives

```
(35P2,-35P4)=((27,7),(56,0)) mod59.
```

The two finite x-coordinates are different.  If R were iota(Q), the
two explicit quotient maps would have the same rational x at Q, and
their finite reductions would have the same x modulo59, a contradiction.
This is an actual negative control on confusing the Jacobian with the
curve.  It does not determine whether the larger coset C contains
some other rational curve point.  A hypothetical original point
must still lie on the actual D and must pass its exact original inverse
gates; these requirements enforce the common x and original two roots.

## The entire original-integer intersection of C is empty

Retain the original physical signs, both original real cuts, `Eu|N`,
`ek=N`, `J in {F,G}`, true ternary phase and both ordinary integer square
conditions.  For every such original axis whose genus-two image Q
satisfies `iota(Q) in C`, the nonzero component target first excludes
`r=0`.  The two original A-branches proved earlier then apply.  The
antidiagonal branch would require `37800=-37800 mod45220`, which is
false, so `v3(b)=0` and `L=M mod3` are forced.

Write `ell=+1` or `-1` for their common residue.  The component equation
is `-2 ell tau=37800 mod45220`, equivalently
`ell tau=3710 mod22610`.  With `0<=tau<=22610` it has just two solutions.
The independently reconstructed original stock/real caps
`tau<=4732` for F and `tau>=17881` for G force precisely

| J | tau | r=v3(T) | Physical L,M modulo 3 |
|---|---:|---:|---|
| F | 3710 | 3710 | 1,1 |
| G | 18900 | 3710 | 2,2 |

The independent certificates
`power_F3710_d4_s2_t0_one_row.json` and
`power_G3708_d4_s2_t0_one_row.json` exclude respectively the full
F band `3710<=tau<=3804` and G band `18808<=tau<=18902`.
Both possibilities in the table are therefore impossible.

Thus **the entire intersection of the selected genuine Jacobian coset C
with the original integer-axis problem is empty**.  The theorem requires
no preliminary restriction to the F branch or to a chosen phase: both
follow as the only possible original preimages of C, and both are
excluded.  It quantifies over all original axes in this coset, including
unknown Mordell-Weil directions.

The quotient-pair synchronization, rational class representative and
the new square/height proof are all checked directly.  No Gamma or
saturation theorem, and no old `7P+20ZP` exclusion, is used.  Comparison
with an old elliptic multiplier congruence alone would not classify
equivalence of the two cosets, and is not offered as such a proof.

The exact self-birational equivalence scope is supplied by
`GENUS2_AUTOMORPHISM_AUDIT.md`: the full geometric automorphism group
of this same D is V4, and only its identity preserves the original
physical region.  Even before that physical restriction, the induced
component action independently changes the two signs: h changes both,
and eta changes the first.  The apparent Abel-Jacobi basepoint shift
under eta is `[(-alpha,0)-infinity]`; both elliptic pushforwards are zero,
so its kappa is zero.  The anchor component orbit has each coordinate
in `{6248,38972}={+-6248}`, whereas C's orbit has each coordinate in
`{7420,37800}={+-7420}`.  The two orbits are disjoint modulo45220.
Thus no self-birational automorphism of this D identifies C with the
anchor component coset.  This says nothing about arbitrary
correspondences and is not a classification based on an old elliptic
multiplier table.

## Actual S-stock and compatible local control in the selected fibre

Take

```
E=f29,
u=f0 f6 f7 f14 f15 f16 f17 f19 f20 f22 f23,
k=E u, e=N/k,
t=3^3710 G k, d=3^18900 F e.
```

The replay checks `Eu|N`, `ek=N`, `dt=S`, true `v3(t)=3710`,
`v3(T)=3710`, and both strict original windows on the same ordinary
integers d,t.  For these constants the radicands admit separate full
local roots at 2,3,13,31,47.  At 3 choose the physical symbols
`L=M=1 mod3`; the resulting local inverse a,b satisfy
`v3(a)=22610,v3(b)=0` and the exact component pair `(37800,37800)`.
At 13 choose `(L,M,T)=(4,4,7)`, which preserves `T=5L` and the inverse
and Gaussian 26-denominators.  At 2 both radicands have valuation 2
and odd part 1 modulo 8, and both denominator conditions are integral.

For the other forced phase take the equally exact source

```
J=G, tau=18900,
E=f29, u=f3 f12 f13 f15 f16 f17 f19 f20 f23 f24,
e=E u, k=N/e,
d=3^3710 G e, t=3^18900 F k.
```

Both strict original cuts, `Eu|N`, `ek=N`, `dt=S` and true `r=3710`
are checked again.  At 3 now choose `L=M=2 mod3`, giving the same
component pair `(37800,37800)` and `v3(b)=0`.  At 13 the compatible
residues are `(L,M,T)=(6,6,4)`.  The 2-adic square-unit and denominator
checks also pass, as do both root conditions at31 and47.  This second
source fails the ordinary L square at `R0=7 mod11` and the ordinary M
square at `R1=19 mod29`.

These local roots are labelled `LOCAL_ONLY`.  The real roots retain
`L=-sqrt(R0)<0<M=sqrt(R1)` and the original cuts.  The actual source
is an original-integer negative control: `R0=2 mod11` and
`R1=7 mod11` are nonsquares.  It is not a global original axis.
Thus the stock and local selected synchronization have not been made
vacuous, while the full ordinary-integer lift is rigorously excluded.

## Short replay

```
python3 -I -B independent/global_sync_coset_replay.py
python3 -I -B independent/sigma_control_replay.py 3710
python3 -I -B independent/sigma_control_replay.py 18900
python3 -I -B replay_one_row.py --source-dir path/to/fixed_inputs path/to/power_F3710_d4_s2_t0_one_row.json path/to/power_G3708_d4_s2_t0_one_row.json
```

The receipts are `global_sync_coset_receipt.json`,
`selected_global_coset_local_control_receipt.json`, and
`selected_global_coset_G_local_control_receipt.json`.  The first script
reconstructs Q_plus from the original axis and verifies both actual
elliptic images by exact integer division, then checks the group
component arithmetic.  It never imports an R7 group verifier.

The earlier F4019 construction remains a useful **local** component
control, but it is not the selected global coset representative.  Its
nonempty global Jacobian fibre at `(37182,37182)` has not been proved.
