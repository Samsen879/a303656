# CORE-X144 | Pairwise witness reuse and multiscale height

Recommended execution environment is web GPT-5.6 Pro for proof audit and an independent arithmetic check, with ordinary Codex for repository archiving. The fixed control needs only trial division.

Fix one prescribed target n and the physical square of [X132](https://github.com/Samsen879/a303656/pull/3950), with side K = 1 + floor(log_5(n/4)). Its residuals R_i = n - S_i, with S_i = 3^c + 5^d, are at least n/2. At each integer cutoff T >= 3 take any subset V_T of the exact holes. Each such cell has even v_3(R_i) and has no odd inert valuation e with p^e <= T. Different cutoffs may use different subsets. Exact hole certification still requires ruling out all low witnesses.

## A bound from actual pairwise gcds

For each pair of distinct cells in V_T compute

    g_ij = gcd(R_i, abs(S_i-S_j)) with all factors 2, 3 and 5 removed.

This equals gcd(R_i,R_j) with the same factors removed, including when S_i = S_j. Join i and j if g_ij > T. A refinement deletes an edge whenever an exact divisibility check certifies that no common p = 3 mod 4, p != 3, has odd valuation at both endpoints with both certifying powers above T. Complete factorization of the pair gcd and repeated division of the two residuals give the strongest version of this refinement. The unrefined graph needs no factoring for the pair test.

Suppose one witness is assigned to every cell of a cover, with each assigned valuation exact, positive and odd. For each p let E_p be its largest assigned valuation. Let N(T) count primes with p^E_p > T. For a hole i, its assigned prime differs from 3 and its assigned power exceeds T. Two holes assigned the same prime p share the power p^min(v_p(R_i),v_p(R_j)), which exceeds T, and both valuations are odd. Thus every group of holes assigned the same prime is a clique in either graph. In particular, writing d_i for vertex degrees, M for the number of vertices and C for the number of edges, when M>0,

    N(T) >= ceil(sum_i 1/(1+d_i)) >= ceil(M^2/(M+2*C)).

Indeed, within a group of size s each degree is at least s-1, so the reciprocal sum charges at most one to the group. The second inequality is Cauchy-Schwarz. An independent check of the first bound is to order the vertices uniformly at random and select all vertices preceding every one of their neighbors. The selected vertices are independent and their expected count is the reciprocal sum. Any explicit independent set size may also be used as a lower bound. The empty graph on zero vertices gives demand zero.

One can combine this with the block cap even within the same sum. For a partition into blocks with capacities C_b as in [X140](https://github.com/Samsen879/a303656/tree/442fdcf48e622adcfb72ac774f6c71c41a23a0de/analysis/wave4/core-x140-multiscale-height), put

    u_i = sum_b min(C_b, |block b intersected with {i and its neighbors}|).

The group of i lies within its closed neighborhood and meets each block in at most C_b cells. Hence its size is at most u_i, and the same group charging proof gives N(T) >= ceil(sum_i 1/u_i). This bound dominates the plain degree sum and the global demand from the very same partition on V_T, because u_i <= sum_b C_b. Take the maximum with any further block, independent-set or subset tests. The proof uses the smaller of the two actual odd valuations, so arbitrarily different exponents at the same prime are allowed. Equality of the sums never justifies deleting an edge.

## Exact accumulation over cutoffs

Let A(T) be any of these integer demands, including the maximum with X140's original demands. For a finite list T_1 < ... < T_r define a_j = max_{k>=j} A(T_k) and a_(r+1) = 0. X140's order-statistic argument gives

    product_p p^E_p >= product_j (T_j+1)^(a_j-a_(j+1)).

For all integer cutoffs simultaneously the same statement can be written

    log(product_p p^E_p) >= sum_{T=3}^{n-1} a(T) log((T+1)/T),
    a(T) = max_{T <= U < n} A(U).

This follows from the exact identity log q = log 3 + sum_{T=3}^{q-1} log((T+1)/T) for every assigned power q >= 3. All assigned powers are at most n-2. The finite-list formula also retains the base term a_1 log(T_1+1), and permits a sparse set of evaluations. An entirely integer comparison is possible using the finite-list product. The least step H preserving all assigned valuations is product_p p^(E_p+1), so any product lower bound larger than n excludes H <= n.

## Critical-scale conditional bridge

At h = ceil(K^(1/3) log K), put T = 2*15^h. On a prescribed target it suffices that a certified subset of holes have

    ceil(M^2/(M+2*C)) > log(n)/log(T+1).

The right side is asymptotic to (log 5/log 15) K/h. For example, if the average degree is bounded by a fixed D, a subset of size at least (1+D)(log 5/log 15 + epsilon) K/h suffices eventually, for any fixed epsilon > 0. The subset may be dispersed across blocks. More generally M/(1+2C/M) may exceed the threshold while M=o(K^2). The combined test retains X140's positive-proportion implication through the original block demand and adds this sparse, low-overlap regime. No assertion is made that the graph has low average degree uniformly in n or that the required holes always exist. If the product test exceeds n, any hypothetical cover of the prescribed target would require H>n, with H/n at least the calculated product divided by n. The argument leaves such compressed covers open.

## Fixed-target control

Use X140's already represented control n = 30884900382, K = 15. Direct integer evaluation gives n = 91433^2 + 150083^2 + 3^1 + 5^0. Across cutoffs 30, 450, 6750 and 101250 the exact hole counts are 148, 109, 87 and 81, and the unrefined graph edge counts are 124, 0, 0 and 0. The reciprocal demands are 108, 109, 87 and 81. The resulting finite-list product for a hypothetical cover is 451^22 * 6751^6 * 101251^81. At cutoff 450, the uniform 3 by 3 block test has 25 blocks of capacity 3 and a local bound of at most 3; the graph demand is 109. This control measures the pairwise gain at actual height. It is not evidence of a counterexample, and the bound for H <= n does not rule out counterexamples with H>n. A303656 remains unresolved.

The following standalone check factors the 225 positive residuals by trial division, reconstructs the cutoffs, and compares the gcd graph with exact common-valuation edges.

```python
from fractions import Fraction
from math import ceil, gcd, isqrt


def inert_odd_powers(value):
    powers = {}
    remaining = value
    divisor = 2
    while divisor <= isqrt(remaining):
        exponent = 0
        while remaining % divisor == 0:
            remaining //= divisor
            exponent += 1
        if divisor % 4 == 3 and exponent % 2:
            powers[divisor] = divisor ** exponent
        divisor += 1 if divisor == 2 else 2
    if remaining % 4 == 3:
        powers[remaining] = remaining
    return powers


n = 30884900382
assert n == 91433**2 + 150083**2 + 3 + 1
K = 15
assert 4 * 5**(K - 1) <= n < 4 * 5**K
residuals = [n - 3**c - 5**d for c in range(K) for d in range(K)]
assert all(2 * residual >= n for residual in residuals)
witnesses = {r: inert_odd_powers(r) for r in residuals}

observed = []
for cutoff in (30, 450, 6750, 101250):
    holes = [
        r for r in residuals
        if 3 not in witnesses[r] and all(q > cutoff for q in witnesses[r].values())
    ]
    degrees = [0] * len(holes)
    exact_edges = 0
    for i, r in enumerate(holes):
        for j, s in enumerate(holes[:i]):
            shared = gcd(r, s)
            for prime in (2, 3, 5):
                while shared % prime == 0:
                    shared //= prime
            if shared > cutoff:
                degrees[i] += 1
                degrees[j] += 1
            if witnesses[r].keys() & witnesses[s].keys():
                assert shared > cutoff
                exact_edges += 1
    demand = ceil(sum(Fraction(1, 1 + degree) for degree in degrees))
    observed.append((len(holes), sum(degrees) // 2, demand, exact_edges))

assert observed == [
    (148, 124, 108, 71),
    (109, 0, 109, 0),
    (87, 0, 87, 0),
    (81, 0, 81, 0),
]
assert 451**22 * 6751**6 * 101251**81 > n
print(observed)
```
