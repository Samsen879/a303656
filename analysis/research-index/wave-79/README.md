# A303656 theorem index · Wave 79

The two pinned draft results pass within their stated scopes. The #787 anchor is `5dc2ce78146ab98e07f3976db832d6c2b0e6f188`. The historical scopes of #367, #356, #693 and #765–774 are retained. The best verified global upper bounds, from #1185, stay at `224883775765992/10^18` overall and `227576280560369/10^18` in every fixed mod-216 slice.

## #1342 · Common-T pointwise sign

Let the real linear form be (T=ty+bz+cw), with (t≠0) as in the original denominator chart. Suppose all three homogeneous Gaussian cubics (F_i) have the common factor (T), have no (y^3) term, and their (y^2) coefficients depend only on (z,w). With (F_i=TG_i), division in the polynomial ring shows `deg_y G_i <= 1` and `[y]G_i = [y²]F_i/t`. The coefficient of (y^2) in the quotiented norm identities gives (D=|[y]G_i|^2-|[y]G_0|^2). Hence (D) only depends on the two low variables.

Fix a real low point with (D>0). Independently rotate each of the three coefficient pairs by a constant complex phase. The first row now has (y) coefficient ℓ≥0, and the other two have the same (L>0) with (L²-ℓ²=D). The (y) term of their difference gives (A_1=A_2=A) for their real parts after subtracting (Ly). The constant term gives

```text
(B_2-B_1)(B_2+B_1)=D(u^2-v^2+z^2-w^2).
```

This is a nonzero polynomial of (x)-degree zero in ℝ[u,v][x], even when (z²=w²). Additivity of degree forces both factors to have (x)-degree zero. The first norm identity gives (LA=ℓ A_0). At (y=0) and fixed (u,v), it equates (B_1²-D(x²-u²-z²)) to a sum of nonnegative squares, with the ℓ=0 case giving (A=0) and (A_0²+B_0²). Taking |x| large gives the contradiction. This applies to all factor allocations, including reducible and different conjugate assignments, with no native size or integer-transfer step.

The six-variable control evaluates all 15,625 points of a five-node Cartesian grid. Each cancelled norm identity has degree at most four in each variable, so grid equality implies polynomial equality. The original negative control `D=-z²` has exactly one (T) in each row difference. The original support-breaking example with (T=y+z) gives target 780 above 706 and at most 1412. As an independent boundary control, put (T=z) in that same example. Then (F_i=zG_i) has no (y^3), ([y²]F_i=z(1+i)), and (D=64z²>0) at (z≠0). This makes the nonzero (t) hypothesis explicit and keeps the pure-low divisor case outside the statement. The non-common-(T) branch from #1339 and unrestricted integer problems remain open.

## #1345 · Strict negative cross in each fixed target cell

Use the actual uniform average on (X<n≤2X) in one cell, and the original two label families. Write (L=log X), (D=√ X), and (Z_X=(2L)^{-1/2}Σ_s w_D(m_s)) at the signed depth (D). (V_X=L^{-1/2}Σ_s b(m_s)). A norm has only even inert valuations. Its full inert divisor sum is available under the cutoff except on an upper-tail event with (L^2) error (o(1)), as detailed below. The super-root sector is pointwise nonnegative. For (m=Aqp) in either selected box, (b(A)=1) and the cap (I(A)≤ X^{.0005}) implies (p,q∤ A). Therefore (q<p) are the two odd inert primes and the decomposition is unique. The exponent windows are those in the pinned README.

For the selected top box (P_X), all divisors of (qI(A)) lie below (D), while all divisors containing (p) lie above it. The even inert part has alternating divisor sum 1, so the ramp gives (2u) with (u=log q/L). In the low box (Q_X), all divisors from (I(A)), (pI(A)), and (qI(A)) lie below (D), since both (p,q≤ X^{.499}). All multiples of (pq) are excluded since σ≥.510. The alternating divisor sum and its derivative for the fully included ideal both vanish, due to the two odd factors. Subtracting the excluded contribution gives (2σ-1+log I(A)/L). These identities hold with an even inert part present. In the full window, (p>D) is unique and has valuation one because (m_s<2X/9). Differentiating the product over the remaining alternating factors proves its contribution is nonnegative, including when that product has several vanishing factors.

### Fibre means and actual second-moment bound

Fix the CRT refinement before taking (X→∞). Division by (pq) permutes units in each fixed inert prime-power fibre without changing its valuation class. It also preserves the compulsory (1 mod 4) class of the odd units. The unit-class norm asymptotic and the geometric even-valuation tail on the fixed modulus then give exactly the same local factors as the Boolean first moment. With (M=X/(pq)), shifted endpoints for (A) are proportional to (M) with width (M/9), and (M≥ X^{1/100000}) in both boxes. The norm count therefore has slow factor `(L(1-u-v))^(-1/2)`. In a fixed progression, the loss from (I(A)>B) is bounded by (O(M/B+√ M)), by counting multiples of the square (b^2=I(A)). Apply with (B=X^{.0005}) or (e^{√ L}). Below the latter threshold the low-side logarithmic correction is (O(L^{-1/2})). The bound holds uniformly over both fixed exponent regions. After the harmonic prime sums each prime supplies (du/(2u)) or (dv/(2v)), and (Z_X)'s normalization supplies (1/√2). This gives the pinned (4√2α,4√2β) integrals, and no extra factor of two arises because (q<p). For the low box the (u)-integral of (1/(u(σ-u))) is `log(.499/(sigma-.499))/sigma`. [Fixed unit-class theorem and precise main term, Gorodetsky §1A](https://arxiv.org/pdf/2111.12662#page=1)

For the actual (L^2) bound, fix different labels and smaller prime marks (q,r≤ X^{.499}), exclude incompatible addresses and work on the one progression of modulus (1512lcm(q,r)). Sieve the two actual valuation-one roots mod ℓ² at each small inert prime ℓ outside the labels' difference and the base. Both unmarked large factors exceed (X^{.001}), so those valuations are prohibited on successful rows. Take the Selberg support (R=X^{1/10000}). On the progression a squarefree Selberg term (d) uses physical modulus (d²), so expansion of the quadratic square has absolute endpoint error at most (O(R^6)), counting at most (R²) ordered pairs each with a squared lcm at most (R^4). The Markov Euler product argument of #1305 gives denominator ≫(L/W(h)), (W(h)=Π_{ℓ∣ h}(1+4/ℓ)), restricted to inert ℓ≥11. The elementary shared-order bound from #1305 has mean (O(1)) for these same physical labels. Distinct marked primes cost a product of harmonic budgets (O(1)), and equal compatible marks cost one harmonic budget (O(1)). The endpoint error divided by (X), summed over marks and normalized label pairs, is (O(LX^{.998+.0006-1})=o(1)). Same-label terms are bounded by uniqueness and the normalization. This supplies the required (L^2) bound without using sector independence. It gives a conservative explicit replacement for reading the (O(R^2)) shorthand in #1341 literally for a square-modulus sieve. [Nowak's valuation sieve](https://arxiv.org/abs/math/0410010)

For Boolean terms (I(m)) is an exact square. If (I(m)≤ D), the full divisor ramp is (1-log I(m)/L) by differentiation. On (I(m)≤ e^{√ L}), the resulting sum of errors is (O(L^{-1/2})V_X) in (L^2). Above that threshold the modified full or partial ramp is bounded in absolute value by (1+τ(I)). For a single label the square of the latter can be summed by (I=b^2) with `tau(b²)^2 << b^(1/4)`. Using `floor(C X/b²) << X/b²` gives (O(e^{-3√ L/8})) in the mean over the target cell. Cauchy with (O(L)) labels pays the discarded normalized (L^2) tail. Thus (W_X=Z_X-V_X/√2+o_{L^2}(1)).

### Cross and rational margin

By #1329, (Z_X)'s raw energy and mixed (V_X) moment both tend to (E=‖F_∞‖_2²). The fixed-CRT projections tend to (F_j≥0) and capture its energy. Consequently negative-part clipping on the *whole* label sum gives (Y_X=(Z_X)_+=Z_X+o_{L^2}(1)). With the proved sector norm bounds, pairing on a fixed fibre then passing to the full limit gives the (Y_X P_X) and (Y_X Q_X) limits αE and βE. Pointwise (P_{>,X}≥ P_X). This gives limsup (𝔼[Y_X(R_≤,X-Q_X)]≤ (1-1/√2-α-β)E). The independent direct-coordinate rational Riemann bound is

```text
4√2(α+β)>34517589788557/20000000000000.
```

Using (√2<141422/100000), it exceeds (4(√2-1)+√2/30) by more than (1311529365671/60000000000000). Thus the reported (-E/120) bound follows. This proves negativity of the remaining full low side against the nonnegative energy test after subtracting (Q_X), while bounding the full high side using only (P_X). It leaves the genuine (P_XR_≤,X) cross and true Boolean excess (L^2) energy open.

## Reproduce

Run `python3 -I -S -B check.py`. The pinned verifiers and the independent exact factor, ramp and quadrature controls passed. The analytic arguments above verify the limits, while the CLI checks certify the finite inputs and strict margin. The receipts retain the first independent harness failure at a wrong manually entered CRT representative (659, corrected to 443) and the successful rerun. The original PR sources and verifiers stayed byte-identical. The source map records proof inputs, contextual predecessors, and the shared Git base separately.
