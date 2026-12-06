# All attainable minimum-shift and minimum-exponent profiles

For represented integers N, let σ(N) be the smallest successful shift 3^c+5^d and let μ(N) be the smallest successful max(c,d). A label is successful only for c,d nonnegative and N−3^c−5^d a nonnegative sum of two integer squares. For a true shift L let ρ(L) be the smallest height of any of its labels. All labels are included, even the separate labels for the common shift 28.

**Theorem.** For every true shift L and nonnegative integer h, there are infinitely many represented N with (σ,μ)=(L,h) if and only if h≤ρ(L) and L≤3^h+5^h. This is a constructive theorem about represented integers, not a pointwise representation theorem for prescribed N.

Necessity: a successful shift L realizes an exponent height ρ(L), so μ≤ρ(L). A successful height-h label has shift at most U=3^h+5^h, so σ≤U.

For sufficiency consider the finite union of all labels with shift <L and all labels with height <h. Every shift s in the union satisfies s<U and differs from L and U, by the two feasibility inequalities. For each distinct s choose a separate prime p≡3 mod 4 not dividing (L−s)(U−s), and impose N≡s+p mod p². The primes exist by infinitude in the residue class; the common residue for each repeated label is intentional. These conditions forbid the old shifts once N≥U, by exact odd inert valuations.

Both designated residuals N−L and N−U are units at each chosen p. Every unit mod p² is a sum of two squares: the norm on the quadratic residue field is onto, and one nonzero coordinate lets the equation lift one more digit. Write local roots as (x1,y1) and (x2,y2) and set
```
X = ((x1+x2, y1+y2), (y2−y1, x1−x2)).
```
Its determinant is U−L. At least one entry is a unit, because the linear transformation is invertible at odd p and each residual is a unit. Over Z/p², row and column operations of determinant one move a unit to the top-left, scale it to one with an inverse second-row scale, and clear its column and row. Thus X lies in the double SL₂ orbit of diag(1,U−L), even if p divides U−L.

If U>L then Δ=U−L is even. The odd integer matrix X0=((-1,−Δ−1),(1,1)) has determinant Δ and lies in that same local orbit. Choose CRT residues for the two orbit actions and require identity modulo 2. Both actions lift to integral determinant-one matrices: over the combined modulus, add a multiple of the second row to the first to make the first-column top entry a unit (choose the added coefficient modulo each prime). Elementary shears then reduce to diag(a,a⁻¹), which is itself a product of elementary shears. Lifting each shear's coefficient gives the desired integral lifts. Applying the two lifts to X0 preserves its odd entry parity, so the half sums and differences recover four integer coordinates. They give the exact identities N=L+x1²+y1²=U+x2²+y2², with all chosen residues. Adding any multiple of the combined modulus times row two to row one preserves determinant, parity and residues; the resulting norm tends to infinity because row two is nonzero. Thus there are infinitely many N.

If U=L, CRT lifts just one local norm pair to integers. Translating either coordinate by multiples of the combined modulus generates infinitely many N while keeping the original residues and successful label.

Now N≥U ensures all old residuals are positive, and they all fail. The two exact successes supply the reverse bounds on σ and μ, proving equality. Absolute coordinate values make the four original variables nonnegative.

## Exact finite controls
Run `python3 -I -B verify.py`. It independently enumerates the complete original label domain for two N sharing σ=82 but with μ=3 and μ=4, and checks published witnesses with both labels at shift 28. The proof is independent of finite enumeration. This draft does not include or rely on the separate quantitative height and truncation bounds.
