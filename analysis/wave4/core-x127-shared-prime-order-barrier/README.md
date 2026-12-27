# CORE-X127 | A height bound for adaptive cross-row prime reuse

A303656 remains unresolved. [X125](https://github.com/Samsen879/a303656/pull/3946) limits chain-restricted reuse. The scheme below permits incomparable cells and changing pairs, and limits reuse by multiplicative order instead.

Write R(i,j) = n - 9^i - 25^j, using original exponents (2i,2j). For example at n = 89 + 49k, k >= 0, the incomparable cells (0,1) and (2,0) have residuals 63 + 49k and 7 + 49k. Both have valuation exactly 1 at 7.

## An exact even-valuation grid for a short-order palette

Let S be a finite set of primes p = 3 mod 4 other than 3. Put r_p = ord_p(9), s_p = ord_p(25), and L = lcm of all r_p and s_p. Assume p does not divide L for every p in S, and at least one of 9^L and 25^L differs from 1 modulo p^2 at each p. Put M = L times the product of p^2 for p in S. Empty products and the empty lcm are 1. These assumptions hold, for example, for S = {7,11,19}, where L = 45. The set and the grid origin may depend on n.

Use i = Lx, j = Ly. The residual is n-2 modulo every palette prime. If n is 2 modulo p, choose A from {9,25} with A^L = 1 + pt modulo p^3 with t a unit at p. Hold the other coordinate at 0 modulo p^2. The map x -> (A^(Lx)-1)/p modulo p^2 is a bijection for x modulo p^2. Indeed for h not divisible by p^2, binomial expansion gives v_p(A^(Lh)-1) = 1 + v_p(h), first for a positive unit h, then for h = p times a unit. Distinct shifts therefore give distinct outputs modulo p^2. Solve R = p^2 modulo p^3 by choosing the coordinate for A. When n is different from 2 modulo p, both coordinate constraints can be 0. CRT combines the two lists of coordinate constraints independently. This gives origins 0 <= i0,j0 < M. On i = i0 + Mu, j = j0 + Mv, every palette valuation is exactly 0 or 2. Invariance follows from A^M = 1 modulo p^3 for both bases and all p in S, by the binomial theorem.

Let K = floor(log(n/4)/(M log 25)). If K >= 1, use 0 <= u,v < K. The exponents i,j are less than MK, so both powers are at most n/4. All K^2 cells have R >= n/2 > 0 and are in the physical menu. This test is necessary for any full cover of the prescribed target.

## Cross-row capacity and height

At a candidate tail prime p other than 3, write r = ord_p(9^M) and s = ord_p(25^M). Suppose the scheme uses only tail primes with max(r,s) >= T, with 1 <= T <= K. If s >= T, for each fixed u every root is in a single v class modulo s, since 25 is a unit and 25^(Mv) must equal a prescribed field element. There are at most ceil(K/T) such v. If r >= T, use columns. Hence each tail prime covers at most K ceil(K/T) cells, even allowing arbitrary overlap and disregarding valuation restrictions for this upper bound. The theorem requires that 3 is excluded from the tail, or that it certifies none of the grid cells. This restriction matters because 9 is not a unit at 3.

When both orders are at least K there is a sharper geometric restriction. No ordered displacement can occur between two different pairs in the root set. For displacement (h,k), put a = 9^(Mh) and b = 25^(Mk) in the field, including inverses for negative steps. Starting values X = 9^i and Y = 25^j must solve X+Y=n and aX+bY=n. If a differs from b these determine X,Y and hence the cell. If a=b and a differs from 1, a solution implies p divides n, but two nonzero squares cannot sum to zero at an inert prime. If a=b=1, the order conditions force h=k=0. Thus changing-pair collisions do not increase capacity even for reuse along diagonals.

For the stated tail scheme a full cover needs at least m = ceil(K/ceil(K/T)) distinct tail primes. Their product P is at least (m+1)!, by ordering the primes. Every first-power CRT modulus containing those commitments is divisible by P. Every progression modulus H preserving prescribed exact positive odd valuations is divisible by P^2. To see the latter, if the step has p-valuation less than the prescribed e, the first shift changes e. If it has valuation e, some shift cancels the leading digit and raises e.

In particular, for a fixed palette and T >= epsilon K with epsilon > 0 fixed, log P = Omega(log n log log n). The same conclusion with a denominator M holds for a varying palette with M = o(log log n), since K is then asymptotic to log n/(M log 25). Both cases rule out a positive first-power lift n >= P for large n and require log n/log H to tend to zero. For X125-style anchor sourcing, if each chosen tail prime divides one of w positive anchor gaps at most n^B, then P divides the product of the gaps and w >= log((m+1)!)/(B log n). For fixed palette and T >= epsilon K this forces w = Omega_B(log log n), including at the least CRT representative.

Unrestricted short-order primes outside the specified palette, unrestricted least representatives and actual norm existence remain open here.

## Checks

An independent local check enumerated A^(Lu)+1 modulo p^3 for 0 <= u < p^2 and each p in {7,11,19}. For every active target class n = 2 modulo p, the count of shifts with exact valuation 2 was p-1. It used A = 9,25,9 respectively and tested 49,121,361 active target classes. A separate check enumerated each root set on the square of side min(r_p,s_p) and detected no duplicate ordered displacement, including at n = 0 modulo p. These checks used only the specified palette and did not search for counterexamples. The capacity bound can also be obtained by partitioning each fiber into intervals of T consecutive coordinates, in each of which the relevant power is injective.
