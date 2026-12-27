# CORE-X161 — Full-menu capacity two at a single boundary target

A303656 remains unresolved. This note rules out a cover using 3, 7 and any adaptive palette of inert primes with at most two actual odd incidences per prime across the full positive menu. Capacity counts exact odd valuations at physical exponent pairs. A prime with three odd incidences cannot qualify by designating only two of them. The proof uses no repeated target step.

## Period at the valuation depth

Fix an odd target n and a positive residual R at (c,d). If p is inert, p != 3, and e = v_p(R) is odd, put T = ord_(p^e)(3). If c >= 3T, the four cells (c-jT,d), j=0,1,2,3, all have positive residuals. Write 3^T = 1 + A p^e modulo p^(e+1). Their residuals divided by p^e are congruent to R/p^e + j A 3^c modulo p. A constant progression has no zero. A nonconstant progression has at most one zero among these four indices because p >= 7. Thus at least three cells have exact valuation e, with distinct offsets even after deduplication. The same argument uses ord_(p^e)(5) and d in the other direction.

Consequently every incidence of a capacity-two prime outside {3,7} at (c,d) has

    p^e > max(c,d)/3,

since both unit orders are at most p^(e-1)(p-1). The exact order tests can be stronger. Using the full period modulo p^(e+1) would lose a factor p in the height threshold.

## Graph and height

Give every distinct legal offset u a vertex with residual R_u=n-u and multiplicity m_u equal to the number of its physical cells. For each eligible prime put its complete odd support in the graph. A singleton on an offset of multiplicity one contributes a single incidence. A singleton on an offset of multiplicity two uses both incidences there and cannot have an external edge. A prime with two distinct offsets gives an edge, necessarily joining multiplicity-one vertices. A vertex of multiplicity at least three permits no eligible prime. In particular equal offsets are never included as zero gaps in a divisibility product.

At a vertex the product of exact powers p^v_p(R_u) over all its eligible labels divides R_u. If E_uv is the set of parallel labels on a distinct-offset pair, then

    product_(p in E_uv) p^min(v_p(R_u),v_p(R_v)) | gcd(R_u, |u-v|).

The first restriction uses the full endpoint heights and the second uses a true nonzero gap. For example, on a band of vertices with residuals at most H and with all physical exponents satisfying max(c,d) >= 3B for some B>1, each label costs more than log B at either endpoint. Each vertex has at most floor(log H/log B) distinct labels, including private labels and labels going out of the band. The number of internal edges between distinct offsets is bounded above by

    sum_(unordered distinct u,v in band) floor(log(gcd(R_u,|u-v|))/log B).

If a gcd is at most B the corresponding term can be replaced by zero. In particular any subband of diameter at most B has no edges between distinct offsets. Multiplicity-two offsets can still use both physical incidences internally. These bounds concern eligible labels and make no assertion that an uncovered residual is a norm.

## Linear boundary window

Let C=12k, D=6k and n=3^C+5^D+r. Suppose r>0, r=1 mod 4, gcd(r,21)=1, and r<=11C/3. The full menu has no zero residual since n is odd and every offset is even. At (C,D), 3 and 7 are absent. If an inert prime p has odd valuation e in r, the parity of the odd inert support of r forces another distinct odd inert prime q. Since q>=11, p^e<=r/11<=C/3. The period argument now gives at least three exact odd incidences in the full menu. Thus the allowed cover fails at (C,D) for every r in this window.

There are provably nonnorm anchors throughout a growing subfamily. Take

    r = 209 mod (84 * 121 * 361),   0 < r <= 11C/3.

Then 11 and 19 both have exact valuation one at the anchor. The number of admissible r grows linearly with C. These targets lie within a linear-in-C window above 3^C+5^D and all satisfy n=15 mod 84. The latter follows from 3^C=0 mod 3 and 3^C=1 mod 28, 5^D=1 mod 84, and r=209 mod 84. The targets occupy selected boundary windows of the fixed progression. Every unrestricted complete cover would need a prime of odd-incidence capacity at least three outside {3,7} at the anchor.

For an exact check take k=5 and r=209. Descending by ord_11(3)=5 gives c=60,55,50,45, and descending by ord_19(3)=18 gives c=60,42,24,6. Direct reduction modulo 121 and 361 respectively gives valuation one at all eight listed incidences. A separate full-menu enumeration by repeated powering and division gives 2491 positive cells at 2490 distinct offsets, with 273 odd incidences at 11 and 125 at 19. No other residual is assigned a norm status here.

The norm criterion would apply at an uncovered anchor if every actual odd inert prime there were known to belong to the allowed palette. The explicit nonnorm anchors show why such an exhaustiveness assumption cannot be inferred from height or from the gap graph.

Context: the multiplicity distinction follows the physical-offset treatment in CORE-X60, and the endpoint demand uses the odd-support parity already used in CORE-X147. The new obstruction uses true order descent at exact valuation depth and applies at one prescribed target at a time.
