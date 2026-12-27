# CORE-X141 — Gaussian ideal extraction after gap-controlled mixing

Let R be a positive physical residual at prescribed n. Work in G = Z[i]. Fix an anchor z and allow an arbitrary finite Gaussian-integer combination of increments g_j s_j, where g_j is a true signed 3-power or 5-power gap and s_j is an available Gaussian seed. The seeds need not have residual norm. Put I = (g_j s_j : j) and w in z + I. The rule seeks N(gcd_G(R,w)) = R. Euclidean division computes the generator once w is supplied. All choices of signs, conjugates, and further seeds are covered when their increments lie in the specified ideal.

## Exact classification

For every Gaussian prime pi dividing R let e = v_pi(R), h = min(e,v_pi(I)) and a = min(e,v_pi(z)), with infinity for zero. The exact attainable values of v_pi(gcd_G(R,w)) are

- {a} if a < h;
- every integer from h to e if a >= h.

These choices are simultaneous across all Gaussian primes dividing R. If a < h, adding an element of I preserves the smaller valuation. Otherwise, the coset modulo pi^e is exactly pi^h times the local quotient, since a generator of I has valuation h when h < e. Choose an output congruent to pi^k modulo pi^e for each requested k < e and to zero for k = e. Writing w = z + b times a generator of I reduces each output prescription to a linear congruence on b modulo pi^(e-h). CRT combines the congruences. When I = (0) there is simply the fixed output z.

Thus the criterion for N(gcd_G(R,w)) = R is exact. For an inert rational p with E = v_p(R), the allowed exponent must include E/2. For a split p, the two permitted Gaussian exponents must sum to E. For 2, the permitted exponent at 1+i must include v_2(R), since N(1+i) = 2. In particular, if (I,(R)) = G, every divisor of (R) is reachable. Any successful extraction in this case is equivalent to choosing a Gaussian divisor of R of norm R. This equivalence is a statement about the set of outputs. It does not rule out an independent procedure to choose the right residue class.

## A fixed-anchor obstruction on growing physical submenus

For each integer t >= 0, prescribe n = 657^2 + (9t)^2 + 10. Retain the physical cells c >= 2 and d divisible by 6 with 3^c + 5^d < n. Both exponent ranges grow without bound as t grows. Set R = R(2,0), and allow any Gaussian representation of the anchor residual A = R(2,6). We have

    R = 657^2 + (9t)^2,
    A = 645^2 + (9t)^2,

since 657^2 - 645^2 = 15624 = 5^6 - 1. Hence v_3(R) >= 4 and v_3(A) = 2, the latter because A/9 = 215^2 + 9t^2 is 1 modulo 3. Inertness forces every anchor representation to have Gaussian 3-valuation exactly 1. Every true 3-power gap between cells of the submenu is divisible by 9. The same holds for every true 5-power gap, since 5^6 is 1 modulo 9. Consequently any number of adaptive steps adding a true gap times any Gaussian integer preserves w modulo 9. Inserting unit multiplications between steps preserves v_3(w) = 1 as well. This remains true when the next seed, gap, and coefficient depend on all intermediate outputs.

For every run, v_3(N(gcd_G(R,w))) = 2, whereas v_3(R) >= 4. The rule cannot extract the designated residual even though it has a two-square representation. The first control is n = 431659, with R = 431649 and A = 416025. Direct integer enumeration of all nonnegative ordered anchor representations at t = 0,1,2,17 confirms that every representation has both coordinates divisible by 3 and at least one coordinate not divisible by 9. The two exact identities and inertness prove the obstruction for every t and all Gaussian orientations.

This theorem concerns affine mixing from the specified anchor cell with increments weighted by gaps inside the specified physical submenu. Allowing cross-submenu gaps or dividing gaps before applying them changes the increment ideal. The family consists of represented targets, and the obstruction neither refutes A303656 nor establishes coverage of a progression. The predecessor is X137, PR #3954, which uses primitive rational-integer coefficients on two fixed seeds and a norm-multiple certificate.
