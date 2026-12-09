# CORE-X98 — Common Gaussian divisors of long offsets

A303656 remains unresolved. This extends the signed selector in [X95](https://github.com/Samsen879/a303656/pull/3922).

Write N(w)=w*conj(w). Let r=n-3^c-5^d>0 and let A=3^c-3^e, B=5^d-5^f be nonzero signed gaps, with r+A,r+B>0. A norm triple consists of z,z+U,z+V in Z[i] of squared lengths r,r+A,r+B. Require U,V to be linearly independent. Write U=gu,V=gv for any nonzero common Gaussian divisor g, and put

    δ = Im(conj(u)v),  K = Av-Bu,  Q = N(u)v-N(v)u.

The exact candidate is

    z = (K/conj(g)-gQ)/(2iδ).

Indeed A=N(g)N(u)+z conj(g)conj(u)+conj(z)gu, and the corresponding formula with v gives B. Multiplication by v and u and subtraction cancels conj(z), giving K=conj(g)(2iδ z+gQ). Conversely, the two real projection equations have a unique real solution because δ≠0. Their combination gives the displayed candidate, so the candidate solves both equations. Test conj(g)|K, then 2iδ|(K/conj(g)-gQ), in Z[i]. Finally test N(z)=r. The two other norms follow by expansion. This uses signed gaps and signed δ. Also K≠0 because u,v are real-linearly independent and the gaps are nonzero.

For example, at n=169 take (c,d)=(3,3), e=1 and f=2, so (r,A,B)=(17,24,100). Take g=1+i, u=2+3i, v=1+6i. Then δ=9, K=-176-156i, Q=-61-33i, and K/conj(g)-gQ=18-72i. The points are -4-i, -5+4i and -9+6i, of norms 17, 41 and 117. The offsets -1+5i and -5+7i are both primitive over Z, and their dot product is 40.

## Counting the stratum

For targets n≤X, assume some common Gaussian divisor satisfies |g|≥G≥1 and optionally |det(U,V)|≤D. Put H=2sqrt(X)/G and J=D/G². If H<1 or J<1 in the restricted count, there are no triples. Otherwise the number of targets is

    O_ε(X^ε min(H^4, J H²)),

using H^4 alone without a determinant cap.

Each exponent is O(log X) since all three shifts are legal at n. Both offsets have length at most 2sqrt(X), so |u|,|v|≤H. Fix the four exponents and the ordered reduced pair. Then |K|≤2XH≤4X^(3/2), and g ranges over conjugates of Gaussian divisors of the nonzero K. This costs O_ε(X^ε) including all four exponent choices. To see the divisor bound, put m=N(K). For each rational prime power p^a exactly dividing m, the Gaussian prime exponents above p have at most (a+1)^2 joint divisor choices by Gaussian unique factorization. Including units gives at most 4τ(m)^2. Each g determines at most one z and hence at most one n.

There are O(H^4) reduced pairs. For the capped count, write u=mh with m one positive integer and h a signed primitive vector. Since det(U,V)=N(g) det(u,v), there are at most 2 floor(J/m) nonzero choices for det(h,v). For each choice all solutions lie on one integral line with step h, giving at most 1+2H/|h| choices in the disk. The sum of 1/|h| over 0<|h|≤H/m is O(H/m) by dyadic shells, and the number of such vectors is O((H/m)^2). Thus the total for m is O(J H²/m²), summable over m. This argument includes every orientation and does not require choosing a canonical associate of g.

For any fixed 0<δ₀<1/4, a selector confined to |g|≥n^(1/2−δ₀) succeeds for O_ε(X^(4δ₀+ε)) targets, by summing the bound on dyadic target ranges. It cannot cover a fixed progression. More generally, thresholds |g|≥n^α and 0<|det(U,V)|≤n^β with α>0 and β<4α give density zero in every progression by the capped estimate. These conditions permit adaptive exponent choices and changing reduced vectors. They do not impose a short primitive integer direction on either edge. Small Gaussian common divisors with unrestricted determinant remain outside this density-zero result.

The signed identity was checked by direct projection elimination and by finite replay over z in [-3,3]², u,v in [-2,2]² with nonzero determinant, and g in {1,2+i,-1+3i,2-2i}. All 97,216 comparisons agreed. The count uses the proof above.
