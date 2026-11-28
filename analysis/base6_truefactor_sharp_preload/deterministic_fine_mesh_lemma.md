# Deterministic fine angular meshes from the same allowed proper primes

This is an optional strengthening of the polynomial-bin construction. It preserves the seed-count leading constant up to any prescribed fixed positive error and gives a normalized maximum-gap bound `exp(-c K^(1/3))`. It does not claim to improve an already established `exp(-c sqrt K)` resolution if that older fine-mesh property is available; the main improvement remains the much larger seed population `exp(c K/log K)`.

All angles in this note are in **radians**. The digit mesh starts at **j=0**, which is essential to cover a full circle.

The proof below first uses the simpler `L<=C loglog K` prime supply. The final note `uniform_log_layers_extension.md` replaces that analytic input and proves the same digit lemma, cubic budget, and gap bound uniformly for `L<=c_epsilon log K` at seed exponent `kappa-epsilon`.

## 1. Arithmetic and uniform range

Use the actual #93 source and two endpoint polynomials. For each `L>=1`, use the explicit allowed Gaussian ray class

\[
M_L=40DE\Delta N(\alpha)=4096m_L,
\quad \beta_L=1\pmod {m_L},\quad
\beta_L=7+2i\pmod {4096},
\]

where `alpha=Delta-100+20(h+10)i`. Every prime `pi=beta_L modM_L` satisfies:

- both endpoint quadratic-root tests in the intended orientation;
- nonzero discriminants modulo its rational prime norm `p`;
- `pi=1 mod2DE`, hence gap-residue and parity preservation by every switch;
- `p=13 mod24`, hence origin as a proper factor of an actual base-6 axis or its conjugate.

Fix `C>0`. Work uniformly over `1<=L<=C loglog K`, with `K` sufficiently large depending on the desired error and on `C`. The fixed-`L` case is included. The modulus satisfies `N((M_L))<=log^d K` for a fixed `d=d(C)`.

## 2. A deterministic full-circle digit lemma

Let real steps satisfy

\[
4^{-j}\le\theta_j\le1.01\,4^{-j},\qquad0\le j\le J.
\]

The digit set

\[
\mathcal A_J=
\left\{\sum_{j=0}^J k_j\theta_j\pmod {2\pi}:
0\le k_j\le8,\ k_j\in\mathbb Z\right\}
\]

has circular maximum gap at most `theta_J<=1.01*4^-J`.

Proof: for any target angle `t in[0,2pi)`, subtract `floor(t/theta_0)` copies of `theta_0`; this digit is at most six, since `theta_0>=1`. The remainder is below `theta_0`. At every later step, the incoming remainder is below the preceding step and

\[
\theta_{j-1}/\theta_j\le4.04<8.
\]

Thus the next greedy digit is at most four, within the allowed cap. The final remainder lies in `[0,theta_J)`. Every target has a digit point immediately before it at distance below `theta_J`, which proves the circular maximum-gap claim. No randomness or uniqueness of digit expansions is needed for this gap statement.

## 3. Supply each step by an allowed Gaussian prime

For each edge and each `j=0,...,J`, choose an allowed prime `pi_j` in the fourth quadrant with

\[
-\tfrac{1.01}{2}4^{-j}\le\arg\pi_j
\le-\tfrac12 4^{-j}.
\]

Then the multiplier `bar(pi_j)/pi_j` has the positive phase `theta_j=-2 arg(pi_j)` in the required range. The Gaussian coordinates have positive real and negative imaginary parts, so this branch of the phase is unambiguous.

Let

\[
R_j=\exp\!\left(A_C(j+\log K)^2\right)
\]

for a sufficiently large constant `A_C`. Use a thin convex triangle in the specified angular sector, with radii between `R_j` and `2R_j`. Its area is comparable to `R_j^2 4^-j`. Kai's uniform Mitsui theorem gives a weighted prime main term at least a positive multiple of `R_j^2 4^-j/log^d K` and an error at most

\[
O_C\!\left(R_j^2
e^{-c_C\sqrt{A_C}(j+\log K)}\right).
\]

Choose `c_C sqrt(A_C)>log4+3`. The error is then negligible uniformly in `j,L`. Its ray-modulus condition also holds: the smallest `log R_j` is already a constant times `log^2 K`, and the theorem's fixed logarithmic exponent can be chosen larger than `d/2`.

The radial intervals at successive indices are disjoint for large `K`, since `R_(j+1)/R_j` tends to infinity. For the second edge multiply all radii by four; those intervals remain disjoint from the first edge and from subsequent indices. All these prime norms also exceed the bulk-prime bound `K(log K)^{A'_C}`. This makes all rational norm prime supports disjoint, including conjugates.

The resulting logarithmic cost satisfies

\[
\log N(\pi_j)=O_C((j+\log K)^2).
\]

## 4. Why the eighth powers genuinely divide the endpoints

Preload

\[
G_i^{mesh}=\prod_{j=0}^J\pi_{i,j}^{8}.
\]

For each rational norm prime `p`, the endpoint quadratic has a simple root modulo `p`: its leading coefficient 5 is a unit and its discriminant is a nonzero square. First choose the `i`-root belonging to the specified Gaussian orientation and lift it to modulo `p^8`. Then lift the quadratic root by Newton/Hensel steps modulo `p^2,p^4,p^8`. This forces the actual oriented divisor `pi^8`, not only its norm modulo `p`.

The required scalar congruence precision is exactly `p^8`, so the logarithmic CRT cost is

\[
\log N(G_i^{mesh})=8\sum_{j=0}^J\log p_{i,j}.
\]

Distinct rational norm primes give coprime conditions across all indices and both edges. Every `Z=product pi_j^k_j` with digits `0..8` divides the preloaded endpoint, so all digit rotations are integral. Every prime is `1 mod2DE`, so every digit rotation preserves raw chord residues modulo its half gap and parity; the actual raw chords are primitive. Hence all selected critical chords are primitive, with no averaging loss.

Even the loaded prime powers have an actual base-6 origin if desired. For `p=13 mod24` and any `e>=1`, the cyclic unit group or the unique lift of the root `-1` gives

\[
6^{\varphi(p^e)/2}\equiv-1\pmod {p^e}.
\]

Since `v_2(phi(p^e))=2`, the integer

\[
j_e=\frac{\varphi(p^e)-4}{8}
\]

satisfies `p^e|6^(4j_e+2)+1`. The axis is primitive, so all its valuation lies in one of the two orientations; `pi^e` divides that axis or its conjugate. This can be checked by modular exponentiation, without constructing or factoring the huge axis norm.

## 5. Cost of the fine mesh

For both edges combined,

\[
\log N(G_1^{mesh}G_2^{mesh})
\ll_C\sum_{j=0}^J(j+\log K)^2
\ll_C J^3+J^2\log K+J(\log K)^2.
\]

Given any fixed positive budget reserve `eta K`, choose

\[
J=\lfloor c_{C,\eta}K^{1/3}\rfloor
\]

with a sufficiently small positive constant. The mesh cost is at most `eta K` for all large `K`; the terms containing `log K` are lower order. Its phase maximum gap is

\[
\delta_J\le1.01\,4^{-J}=\exp(-\Omega_{C,\eta}(K^{1/3})).
\]

This is the deterministic source of the cubic budget. It is not a square-root resolution claim.

## 6. Combine the fine mesh with exponentially many bulk subsets

On each edge, also preload `m` distinct bulk primes of norm at most `K(log K)^{A'_C}`, disjoint from the mesh prime supports. The bulk box has exactly `2^m` distinct rotation multipliers, by Gaussian unique factorization.

Fix any generated target and any one bulk subset. Multiplying its endpoint by the full digit mesh translates the mesh on the circle, so it is still `delta_J`-dense. Thus it has a point in every actual positive critical-angle subinterval of length greater than `delta_J`. The digit choice may depend on this already generated target; all possible digits were preloaded and all preserve primitivity, so no new arithmetic constraint is introduced by this choice.

For every critical sub-bin, choose one such digit point for every bulk subset. Distinct bulk subsets cannot produce the same final multiplier, even when their selected mesh digits differ: the bulk and mesh rational prime supports are disjoint. On a positive relative-angle arc inside `(0,pi)`, the physical chord seed is strictly increasing in that angle, hence the sub-bin contains at least `2^m` distinct physical seeds.

This argument avoids mistaking a count for a maximum-gap estimate. The count is supplied by distinct bulk prime subsets; the maximum-gap estimate is supplied by the separate deterministic digit mesh.

## 7. Pass to the exact normalized critical coordinate

At a fixed target let `S=N(P)` and let `D_i` be its positive half gap. In terms of the actual angle `phi` between `P` and `R`,

\[
\frac{q}{S}=1+\frac{D_i}{S}
-\sqrt{1+\frac{2D_i}{S}}\cos\phi.
\]

Define

\[
a_K=\frac1{64K(K+1)},\qquad
\Delta_K=\frac1{64K^2(K+1)},\qquad
\xi=\frac{q/S-a_K}{\Delta_K}.
\]

Uniformly over the permitted layers, `D_i/S` is exponentially small. On the positive critical arc, `phi` is comparable to `1/K`, and

\[
\frac{d\xi}{d\phi}
=\frac{\sqrt{1+2D_i/S}\sin\phi}{\Delta_K}
\asymp K^2.
\]

For definiteness take the two separate normalized intervals `I1=[1/4,3/8]` and `I2=[5/8,3/4]`. Divide each into

\[
b=\left\lfloor\frac{4^J}{4096K^2}\right\rfloor
\]

equal bins. For large `K`, every bin's central half has actual angular width greater than `delta_J` (one may use the uniform bound `d xi/d phi<=32K^2`). Every bin therefore contains at least `2^m` seeds. Including the endpoints of its assigned interval, the normalized maximum gap is at most `1/(4b)`, hence

\[
\operatorname{gap}_\xi
\ll K^2 4^{-J}
\le\exp(-c_{C,\eta}K^{1/3}).
\]

The intervals assigned to the two edges are disjoint, so the two seed sets are numerically disjoint as well. This is a fine mesh within each displayed critical subinterval, not a claim about the fixed gap between these two separate subintervals.

If digit choices are required to be selected before the target parameter, use the ideal `1-cos(phi)` coordinate instead. The original raw phase error `O_C(polylog(K)2^(-K/4))` is far below `delta_J`, so taking a smaller central core preserves the same conclusion uniformly throughout the target progression. Selecting digits after the target, as above, needs no such approximation.

## 8. Preserve the sharp seed-count leading constant

Write `kappa=(log2)^2/8`. Given any fixed `epsilon>0`, choose a small fixed `delta>0` and a mesh reserve `eta>0` with `eta<delta` and `delta log2<epsilon/2`. Take

\[
m=\left\lfloor\left(\frac{\log2}{8}-\delta\right)\frac K{\log K}\right\rfloor.
\]

The two bulk lists cost `(log2/4-2delta+o(1))K`; the two fine meshes cost at most `eta K`. After including the fixed parameter residue modulus, the full CRT period still fits strictly below the height window `2^(K/4)/16`.

Each edge has at least `b2^m` critical primitive seeds and therefore, for sufficiently large `K`,

\[
\log R_i\ge\left(\kappa-\epsilon\right)\frac K{\log K},
\qquad \operatorname{gap}_\xi\le e^{-c_{C,\epsilon}K^{1/3}}.
\]

All actual power labels, target residue classes, source-height calculations, and the chosen-target quantifiers remain those of `uniform_slow_layers_audit.md`. No ordinary-height or prescribed-target conclusion is added.

## 9. Actual eighth-power positive and negative control

The independent standard-library script `prime_power_hensel_replay.py` uses the actual layer `L=1` and the trial-division-proved prime

\[
\pi=1+23333310i,\qquad p=N(\pi)=544443355556101.
\]

It lifts the oriented `i`-root and the actual first-endpoint quadratic through precisions `p,p^2,p^4,p^8`, then constructs an actual integral parameter. The resulting parameter has 395 bits, the actual source has `K=1579`, and `pi^8` divides the endpoint exactly. All nine powers `0,...,8` give integral primitive switched chords. The reverse prime does not divide the endpoint.

The full `pi^8` has an actual base-6 axis address of 389 bits, verified directly by modular powers. This control does not claim that its nine angles lie in the critical arc; it tests the new prime-power arithmetic used in the fine-mesh theorem.

The script also rejects a tempting incorrect implementation: merely evaluating `-a/b modp^2` from the original prime coordinates does not lift the root of `i`. Its square plus one is nonzero modulo `p^2`. A true Hensel lift, or the corresponding root obtained from the coordinates of `pi^e`, is required at higher precision.
