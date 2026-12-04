# Exact positive interval lists for the fixed-U height join

## Algebra and scope

For each independent stock group, fix the input covers before choosing a join tree. A cover at state s is a finite union of closed intervals with positive rational endpoints. The state carries the actual compatibility data, such as additive degree and multiplicative residue. For two keyed covers C and D define

    (C * D)[s] = union over u v = s of {x y : x in C[u], y in D[v]}.

For two component intervals the set product is exactly [a c,b d] for [a,b] and [c,d]. Monotonicity gives the two extremes. Continuity and connectedness of the rectangle give every intermediate real value. Replace any interval list by the unique sorted list of maximal connected components of its union. This merges overlapping intervals and intervals touching at equality, without changing their set. The same algebra works over rational points, since a rational value in [ac,bd] has a rational factor in [a,b] and [z/d,z/c].

Set product distributes over union and is associative. Thus keyed composition, with the declared associative state law, has the same canonical lists for every parenthesization. Groups can be permuted when the state law and the compatibility rule permit that permutation. A projection by a state homomorphism preserves the operation if all acceptance used after projection genuinely depends only on the projected state. A rule coupling allocations must retain enough state to decide compatibility. Replacing an intermediate list by its convex hull, changing which leaf supports are initially hulled, or forgetting required states changes the model.

An inclusive target [L,H] misses the abstract join exactly when it misses every component of the final list. This gives an order-independent necessary height test for integer stock. Its intersection is exact reachability in the interval model, and exact numerical stock reachability only if the input lists themselves equal the numerical stock supports and the keyed choices can combine independently. Starting with singletons for every actual multiplier meets this condition. It still leaves the other original arithmetic tests in force. A nondegenerate hull can contain multipliers not supported by its stock. There is no uniform compact exact list for arbitrary finite stocks. Independent choices 1 or p_i for distinct primes p_i produce 2^n distinct products at a trivial state, so the numerical support requires 2^n singleton components.

For a prefix variable x, the exact abstract allowed set from a suffix cover is the union of [L/h,H/l] over compatible suffix components [l,h]. Indeed [xl,xh] intersects [L,H] exactly for those x. Intersecting each prefix state with this union keeps precisely its extendable values in the interval model. This also describes safe intermediate pruning with an independently computed outside context. Applying [L,H] directly to an intermediate multiplier ignores future scaling and is generally invalid. The canonical list at any state is minimal among interval covers with the *same* acceptance for every future singleton multiplier and singleton query. A value added in a gap is detected by taking suffix 1 and requesting that singleton.

## Output-sensitive product and linear height query

Let A_i=[a_i,b_i] and B_j=[c_j,d_j] be canonical lists, of sizes m and n. For one A_i the j-th product interval is [a_i c_j,b_i d_j]. Both endpoints increase in j. There is a strict gap after j exactly when

    c_(j+1) / d_j > b_i / a_i.

Thus the row has precisely 1 plus the number of such strict threshold crossings as its count of maximal runs. A range-max tree on the n−1 rational gap ratios finds the first crossing at or after a given index in O(log(n+1)) comparisons. It is built in O(n). Stream the runs of the m rows and merge by lower endpoint. For R total streamed row runs and K final components the work is

    O(n + m + R(log(n+1) + log(m+1)))

exact arithmetic operations/comparisons with O(n+m+K) stored numbers. This counts work in terms of row output, which may exceed the final K. One can compare the two row orientations. It makes no subquadratic worst-case claim. Endpoint sizes govern the bit cost separately, and keyed joins pay for identifying and combining the declared compatible state pairs.

If max_j(c_(j+1)/d_j) <= min_i(b_i/a_i), all rows compress to one run each and R=m. If in addition max_i(a_(i+1)/b_i) <= d_n/c_1, their merged output is a single interval. The deterministic dense control merges 8,000 pair intervals into 80 streamed runs and one final component. A separate packing bound needs no gap tree. If every leaf component of group i has endpoint ratio >= rho_i, every final component contains a full product interval of ratio at least rho=product rho_i. In a span [X,Y] with rho>1, K components require rho^K <= Y/X. Clipping to a target can truncate at most two such components, so the same bound within the target holds for the untruncated components, with at most two boundary additions.

For height-only rejection or pair counting there is a cheaper exact query. For each i, take j_min as the first j with b_i d_j >= L, and j_max as the last j with a_i c_j <= H. The qualifying pair count is max(0,j_max−j_min+1), with the usual empty endpoint conventions. Both cut indices are nonincreasing with i. Two monotone pointers therefore compute the exact count in O(m+n) endpoint comparisons without generating product intervals. Equality is retained at both endpoints. A keyed terminal query sums these counts over the compatible state pairs. Pair counts are not counts of distinct stock products.

## Native controls

The predecessor replay and its exact receipt are pinned by SHA-256 in replay.py and sources.json. The base is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The original receiver and signed cuts trace to #3570 head 10735c66c4be74b6ab104a4b3ae01f8bc9554864 and the source pins in the predecessor. The checker reconstructs complete U, both heads and ordinary height, both L endpoints, both t endpoints, and literal e k=N. It uses the authentic whole and partial donors, the original label formula, and the same existing 13 × 577 address. No extra residue gate is used for the new exclusion. The G positive is also compared to its existing receipt.

1. In the original F mode (19441,37,363889), degree 24, six actual products fall into two distinct half-key cells. The verifier reconstructs every choice from actual stock and tests it at both original cuts. Three choices lie below the L cut, three above. The two accepted CRT addresses are 4124 and 4514 modulo 7501, and their coalesced hull covers the whole target. Keep the two interval pieces and the cut is missed. Treating the two halves and the three literal prime divisors as five separate factors, the checker compares all 14 binary trees for each of three orders. All 42 give the same interval endpoints and rejection as direct arithmetic.

2. A different and strictly stronger adverse uses the original G mode (19441,37,363889), degree 24, and a *single* terminal CRT address 4343 modulo 7501. There are six real multipliers in exactly two disjoint half-cell hulls. Three of the six real multipliers are in the physical cut. Between the two hulls is a gap that meets the original cut and contains integers of that same address with P=1 modulo 6. The precise false-acceptance heuristic is to replace the two hulls **within this same CRT key** by one interval and then accept all its in-cut congruent integers as reachable. The checker computes the closed gap progression and its exact count by division, without visiting its points. It explicitly reconstructs the first beta=C P. The relaxed rational axes meet both original directional cuts and the real ordinary height inequality. They retain the literal signed plus axis and e k=N, and the required mod-13 orientation and mod-577 beta address. That integer beta fails beta | A0, where A0=A/3^22610. It is an arithmetic adverse, separate from the actual G stock choice in the same address which retains the literal stock, both signed Gaussian norms at its own receiver, and ordinary height. The actual choice has a different receiver U′ from the fixed U. This shows why the negative use of interval lists remains valid while a generic intersection cannot certify an original point or even a particular stock multiplier.

The native examples concern only the two declared modes and the specified F and G stock charts. The proof does not enumerate arbitrary D=13 choices or settle any broader fixed-U region.

## Cold replay

Materialize the previous source package and the five public source files listed in its sources.json. The previous replay must sit alongside its unchanged sources.json. No archive or raw stock output is duplicated in this package.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py PREVIOUS_REPLAY PREVIOUS_RECEIPT AXES BRIDGE PHASE UPSTREAM STOCK | cmp - receipt.json
~~~

The previous package is [#3621 at its fixed head](https://github.com/Samsen879/a303656/tree/1383fd2bff5973549ae1286be9a5e4a471d2f109/analysis/d13-native-triple-partial-convolution). Keep its replay and input manifest side by side. The gap count is for relaxed ambient congruence integers, not stock assignments.
