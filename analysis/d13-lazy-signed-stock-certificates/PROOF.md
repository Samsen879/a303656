# Lazy reconstruction of exact signed stock support

## Exact finite stock model

Use a fixed stock of independent, indexed positive factors. At each index the owner choice is a separate decision, even when numerical products from two decisions coincide. Keys record the additive degree and multiplicative residue. More general compatibility data may be carried by the key. If legality couples two decisions, there must be a state or a check for that coupling before treating their product as Cartesian.

For each prefix and key, keep an acyclic decision graph with branches for the legal predecessor choices. An arc contributes an exact positive scale and a set of selected stock indices disjoint from its child. A leaf contributes scale one and the empty word. The predecessor branches are disjoint as assignments, since they disagree on the next owner choice. At a well-defined node record its count and the exact minimum and maximum. Compute the count by summing disjoint branches and compute the extrema by taking the minimum and maximum of the scaled child extrema. One branch must attain each extreme. Following equality down the graph reconstructs a literal extremal owner word. The implementation collapses unary arcs, retaining the product of their scales and their selected indices on the reference. This is an exact symbolic representation of discrete support with multiplicity, without an interval fill or a materialized list of whole products.

For one compatible pair of graph references A and B, let their extrema be [a,Amax] and [b,Bmax]. Their product has exact attained extrema a b and Amax Bmax, and count n_A n_B. For an inclusive target [L,H], take the following actions.

- When Amax Bmax < L, retire the whole pair block below the cut.
- When a b > H, retire the whole pair block above the cut.
- When L <= a b <= Amax Bmax <= H, the whole block passes the height cut. Its count is exact. Keep its references for expansion on demand.
- Otherwise partition by the next genuine owner branch on either chosen side. Unary branches have already been collapsed. A singleton always lands in one of the preceding three cases.

By induction a complete frontier is a disjoint partition of the root assignment pairs. Every terminal inequality is paid by its exact, attained bounds. A verifier follows the declared graph split rule and confirms every frontier leaf's bound, count and status; it rejects missing subtrees, a duplicated leaf, and changed endpoint evidence. A certificate for zero in-cut assignments consists exclusively of strict failed-height comparisons covering that root. It does not depend on estimating a density of congruence integers. Numerical support collisions, if present, do not alter assignment counts. Distinct observable multipliers would require deduplication when those are the objects to count.

If V pair blocks are visited after building the graph, the terminal decision takes O(V) arithmetic operations and comparisons for this binary rule. Every underlying branch-path word is only reconstructed on demand. With unary chains collapsed, enumerating all pairs of a retained rectangle with K assignments requires O(K) graph visits and scale operations, apart from outputting the stock directions and paying the original arithmetic on each emitted candidate. Prefix-table setup depends on the sum of layer sizes, and can be exponential; the query bound does not hide it. At a unit residue, a take or leave decision has at most one predecessor at a given key. Unknown stock and nonunit addresses require their genuine transitions, not that shortcut.

The exact support is retained throughout. An overlapping extrema test on a partially cut block cannot settle reachability; the fourth step descends it. An inside certificate shows that its actual stock assignments meet the given interval. It still leaves the full original integer equations to the reconstructed witnesses.

## A precise split-order limit

Take n independent odd, pairwise coprime small factors with product S, one additional factor q=2S+1, and a single residue state modulo 2. For n>=1 and S>1, set the singleton target to S+2. Below it are all products without q; above it are all products with q. Both target and products are odd. If an extrema-only depth-first rule must resolve every small factor before it resolves q, every small-prefix block still straddles the target. Its certificate requires 2^(n+1) leaves. Resolve q first and just two terminal rectangles suffice. This is a limit of the specified split policy, not of all exact product algorithms. The synthetic n=7 replay obtains 511 versus 3 visited boxes, with 256 versus 2 certificate leaves and zero hits in both cases.

## Original fixed-U comparison

Use the already authenticated two mixed charts with their two exact directional cuts, true label and complete receiver U at tag 1694572635. The current inputs and their commit/blob/SHA pins are inherited through the two predecessor checkers. Base main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The upstream original receipt is #3570 at 10735c66c4be74b6ab104a4b3ae01f8bc9554864. The source never treats an observed tag as the complete receiver.

Both charts keep the original plus axis fixed, hence literal d t=S and e k=N. Move exactly one prime from beta to alpha in each of the three real donor blocks Phi_54(3), Phi_18(3), Phi_19(3). The separate frozen copy of 19 stays in alpha. Optional bilateral whole transfers use the actual mutually coprime, indexed odd owners from the original charts. All other stock is frozen. A reconstructed signed word says exactly which full blocks move to beta and which move to alpha, along with the three removed donor primes. Before counting compatible pairs, the checker certifies that the exact relative-product bound \((0.9,1.1)\) restricts the degree to the original at-most-one value in each mode. It then joins the original signed mod-13 Gaussian condition and the one unchanged mod-577 trace. No new residue gate is applied.

In each root, the normalized target on P is the exact inclusive integer window \([\lceil\beta_{\min}/C\rceil,\lfloor\beta_{\max}/C\rfloor]\) with the true beta=C P. The two signed L choices are reconstructed exactly and the t cut is preserved. Each compatible pair at the selected degree and residue contributes its literal Cartesian assignment count. Distinct mode donor allocations are disjoint, and the F and G assignments are separately typed.

| Native chart | Compatible pair blocks | Actual assignments in those blocks | Below | Above | Reconstructed in cut |
| --- | ---: | ---: | ---: | ---: | ---: |
| F | 10 | 29 | 9 | 17 | 3 |
| G | 18 | 53 | 15 | 33 | 5 |
| Total | 28 | 82 | 24 | 50 | 8 |

The graph visits 34 pair boxes. Only two original G cells need refinement. The destructive controls remove a real terminal leaf, duplicate it, and change an exact extremum hash; each must fail. The optional independent baseline generates both half supports separately from include/exclude words and reconstructs beta, alpha and the original L on all 82 compatible pairs. It compares surviving multipliers and signed owner words exactly, and checks that each stored extreme has a literal independent attaining owner word. The lazy path only reconstructs the 8 in-cut minus axes. Shared plus axes are reconstructed once per label. These are reconstruction counts, not a claim about wall-time speedup or the precomputation size.

For all eight, the checker reconstructs exact a,b,d,t, the two directed cuts, e k=N, the original oriented Gaussian inverse, both signed Gaussian products at each point's actual energy, and both fixed-U corner sums. Seven of the eight meet ordinary height at their own energy. None pays the fixed-U square equations. The 74 failed assignments are literal stock choices in the stated charts. Ambient integers from the earlier congruence-gap model are not used in the count. This is a scope-qualified replay of the two named charts, not a broader fixed-U exclusion.

## Offline replay

Materialize the interval-list replay, the three-donor replay and its adjacent sources.json and receipt.json, and the five exact original inputs listed by that source manifest. No intermediate stock lists or raw archive are included. The checker authenticates the two predecessor sources and the original inputs before execution.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py --audit INTERVAL_REPLAY THREE_DONOR_REPLAY THREE_DONOR_RECEIPT AXES BRIDGE PHASE UPSTREAM STOCK | cmp - receipt.json
~~~

Without --audit the program reads the exact graph certificates and reconstructs only the eight live stock words. It emits the identical receipt.

Public predecessors: [interval-list checker #3625](https://github.com/Samsen879/a303656/tree/948ad7733287d9b242d8722dc5899754e9c0f90f/analysis/d13-composable-interval-list-height) and [three-donor checker #3621](https://github.com/Samsen879/a303656/tree/1383fd2bff5973549ae1286be9a5e4a471d2f109/analysis/d13-native-triple-partial-convolution), at their immutable heads.
