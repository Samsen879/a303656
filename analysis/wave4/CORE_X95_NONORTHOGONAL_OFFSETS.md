# CORE-X95 — Nonorthogonal Gaussian offsets

A303656 remains unresolved. This extends the selector from [X92 #3918](https://github.com/Samsen879/a303656/pull/3918).

Let r = n - 3^c - 5^d be the positive center residual, with positive neighbor residuals r+A and r+B, where A = 3^c - 3^e and B = 5^d - 5^f are signed and nonzero. For integral offset vectors U and V, put L = A - |U|², M = B - |V|², and Δ = U_x V_y - U_y V_x. For Δ ≠ 0 the unique real candidate is

    z_x = (L V_y - M U_y)/(2Δ)
    z_y = (M U_x - L V_x)/(2Δ).

These follow by inverting 2 z·U = L and 2 z·V = M. The exact integrality tests are divisibility of the two displayed numerators by 2Δ. After the norm test |z|² = r, expansion gives both neighboring norms. At the fourth corner the predicted norm differs from its residual by 2 U·V.

At n=169 take center (3,3), neighbors (1,3) and (3,2), U=(3,1), V=(5,5). Then r=17, A=24, B=100, L=14, M=50, Δ=10 and U·V=20. The numerators are 20 and 80. The resulting points (1,4), (4,5), (6,9) have squared norms 17, 41, 117, respectively. The fourth point (9,10) has squared norm 181, compared with its residual 141.

## Short primitive offset obstruction

For any ε>0 and 1≤H≤X, the number of targets n≤X admitting even one norm edge of the above type with primitive offset squared length at most H is O_ε(X^(1/2+ε) H^(1/2)). Thus a selector that always has at least one primitive offset of length at most n^(1/2-δ), for any fixed 0<δ<1/2, cannot cover a progression.

For one edge write its offset as u h, with u>0 and h a signed primitive integer vector. Let G denote its nonzero signed gap and D=|h|². The edge requires G=u(2 z·h+uD), so u divides |G|. After fixing the three exponents (the two changing ones and the fixed one), u, and h, all integral solutions to the projection equation lie on one lattice line z=z_0+t(-h_y,h_x) with t integral, or there are none. This follows from gcd(h_x,h_y)=1, including when one coordinate is zero. The disk |z|≤sqrt(X) cuts the line in a segment of length at most 2sqrt(X), so it contains at most 1+2sqrt(X/D) points. Each determines at most one target.

For D≤H≤X the bound per direction is O(sqrt(X/D)). In the dyadic shell 2^j≤D<2^(j+1), there are O(2^j) integer vectors by the bounding square. Summing gives O(sqrt(XH)). There are O((log X)^3) choices of exponents per edge type, all powers being less than X. There are τ(|G|) possible u, with |G|<X, so the elementary divisor bound and the exponent choices jointly cost O_ε(X^ε). Count either edge type by a union bound. Taking H=X^(1-2δ) and ε<δ gives o(X). In particular any progression-wide triple selector would need both primitive offsets longer than n^(1/2-δ) on a relative density-one subset for every fixed δ in this range.

The estimate leaves the case of two large primitive offsets open. No full-menu counterexample or progression-wide norm identity is asserted.
