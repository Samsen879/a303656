# CORE-X124 — Shared parity by contraction of prime-pair edges

A303656 remains open. This note works at a prescribed integer target with the complete actual candidate set of distinct positive shifts. It gives a geometric construction and upper bound for the P46 shared kernel, a lower bound from certified cycles, and a restriction on what those cycles can establish.

## Exact shared and private parities from differences

Write the distinct shifts as S_i=3^c+5^d and R_i=n-S_i>0. Use P46's even-full-support candidate set. Define

    G_i = gcd(R_i, product_{j != i} (S_j-S_i)).

The product may be reduced modulo R_i at every step. A prime divides G_i exactly when it divides R_i and at least one other R_j. Factor G_i to obtain prime names and compute the valuations on R_i itself by exact division. In particular, v_p(G_i) is never used as a proxy for v_p(R_i). For an inert prime, record the row only if at least two exact odd entries occur. If exactly one odd entry occurs among its divisibility incidences, that entry is private in the full parity matrix. It can ban a column from every relation even when the prime divides other residuals. Primes outside these G_i are undetected by this calculation.

Let E be P46's columns of positive even shared degree, and let E' be E after banning such detected private columns. The kernel on nonzero full columns embeds in the kernel on E'. This follows because a private odd entry cannot cancel and hence any nonzero column of a relation has only shared odd entries. Its shared degree is therefore positive even. Use E itself below to compute P46's lambda, or E' for the reduced upper bound.

## Prime-pair graph and the contracted formula

Make the shared primes vertices, including isolates. Each eligible column of degree two is one edge between the two primes. Keep distinct parallel edges. Let m be the edge count, v the vertex count and t the number of connected components. Write h for the number of remaining eligible columns. Project a higher-degree column to the parity of the number of primes it meets in each connected component. Let B be the matrix of those projected columns.

    nullity = m-v+t + h-rank(B) <= m-v+t+h.

For E this is exactly lambda. For E' it is an upper bound on the dimension of relations among nonzero full columns. The endpoint vectors of tree edges form a basis of the space of even vectors on each component. An arbitrary graph edge lies in this span by summing the tree path. Thus quotienting by the degree-two columns is exactly taking the parity on each component. The formula follows by rank-nullity. The m-v+t contribution includes cycles whose endpoint pairs change at every edge as well as pairs of parallel edges.

To use the 3/5 arithmetic before graph elimination, every edge between p and q must have its shift in the actual interval [S_min,S_max] and in the single residue class n modulo pq. Hence its multiplicity is at most 1+floor((S_max-S_min)/(pq)). The same bound with the shorter shift interval holds in any subwindow. If neither prime is 5, for each fixed c the legal d values are either absent or in a single class modulo ord_{pq}(5) before the odd-valuation tests. This follows by division of powers of 5 in the unit group, and one can count in the actual legal exponent interval. Since both primes are inert, 5 cannot occur here. A repeated pair requires pq to divide an actual nonzero shift difference. These restrictions bound parallel edges, but a cycle with changing pairs has a different modulus on each edge and need not have any repeated pair.

## Constructive products and the obstruction

For an edge i between p and q, suppose the integer R_i/(pq) has certified Gaussian coordinates. This condition is a test on the cofactor. The residual itself has odd valuations at p and q and is a nonnorm. In the subgraph of such certified edges, take a spanning forest. Each off-forest edge together with its forest path gives a binary product vector. These vectors are independent because each has its own off-forest edge. To construct its Gaussian integer, multiply the cofactor Gaussian integers and multiply by the rational integer product of the prime vertices with multiplicity half their cycle incidence. The resulting squared norm equals the residual product. This gives a constructive lower bound on product identity dimension without using any individual residual norm.

The dimension supplied this way can never exceed m-v+t, so degree-two cycle products alone cannot meet P46's strict k>lambda test. This holds even with exact Gaussian identities on all cycles and applies to changing-pair cycles. More generally, any construction restricted to positive shared degree contributes at most lambda. A proof by excess needs a relation touching a shared-isolated column, which in any genuine relation is already a norm, or an independent argument forcing such a relation through a dimension bound.

## Actual complete odd-c menus from P46

At these odd targets congruent to 1 modulo 4, all odd-c residuals are 1 modulo 4. The results use every distinct positive shift with odd c.

| n | Eligible | Degree-two edges | Forest rank | Contracted rank | lambda | Cofactor-certified edges | Independent certified cycles |
|---|---:|---:|---:|---:|---:|---:|---:|
| 43784331949 | 37 | 36 | 19 | 0 | 18 | 28 | 10 |
| 372529029846191409 | 50 | 44 | 25 | 4 | 21 | 32 | 12 |

One implementation computed the G_i using modular difference products and built the prime graph. An independent replay reconstructed the shifts using a Cartesian product, factored the residuals directly, and used set-based binary elimination separately on the degree-two columns and on all eligible columns. No eligible column was removed by the detected-private rule on either control. Cofactor-certified edges in the table were counted using the two-square prime criterion on the independently factored cofactors. The counts recover P46's lambda and independently construct the indicated cycle-space dimensions.

At the second target the following is an actual triangle.

| (c,d) | R | Exact odd inert primes | Gaussian coordinates of R/(pq) |
|---|---:|---|---|
| (1,20) | 372433662414550781 | 11, 71 | (14758201,16095440) |
| (13,9) | 372529029842643961 | 7, 71 | (26146933,8117468) |
| (5,2) | 372529029846191141 | 7, 11 | (34651443,60310172) |

The listed primes have exact valuation one by division. The cofactor coordinates certify the absence of any further odd inert valuations. Multiplying the three Gaussian integers and the integer 7*11*71 gives coordinates (-129909203808387949848515459,186572109813181576976054640) for the product, checked by direct squaring. All three residuals are individually blocked. Both targets are represented controls. This note yields neither a universal norm selector nor a full-menu counterexample.
