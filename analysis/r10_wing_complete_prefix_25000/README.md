# Join every row through 25,000 to the widened infinite wing

Use the true periods, eventual p=5 label, 36 phases and odd-largest-prime W2 definition of [#200](https://github.com/Samsen879/a303656/pull/200). For every finite subset of
```
{prime p: 5≤p≤25000} ∪ W2
```
and arbitrary forbidden residues at those rows, there exists the same pair of nonnegative exponents avoiding all of them. This joins the entire stated finite prefix and the infinite wing via compatible coordinates, not two separate existence results. It does not cover all primes, give a height bound on a specified target, or prove the conjecture.

## Close the locked frontier

Start with the 367-row base of #200 and every non-W2 row through 25,000. With E_q the current maximum q-depth, add every W2 row whose largest order prime q has depth e≤E_q. Generate them directly as p=1+2tq^e for 1≤t≤q−1, or the physical split p=q at depth one, and test the actual periods. Repeat until closed. Termination does not require guessing a prime cutoff: the largest possible q cannot increase, and working down these finitely many primes, q-depth is bounded by the seed and finitely many additions of larger prime index. Adding own-q rows cannot increase its current depth because they are eligible only when e≤E_q; rows indexed by smaller primes cannot read q. The frozen replay obtains a closed 531-row set and checks idempotence. It peels to a 113-row core in 42 exact reverse groups.

Once a base is closed, each omitted wing cohort is fresh at its index and depth. Order its groups by increasing q, then increasing e, and resolve y-only rows before x-reading rows as in #200. For q=3 mod 4 there are at most q−1 nonphysical rows and no physical split row; for q=1 mod 4 one of the first two candidate nonphysical residues is composite by divisibility by 3, leaving room for the physical row. Fewer than q rows therefore permit reverse extension in each fresh CRT digit. This applies to every finite set of remaining rows.

## Transfer of the common-center grid tool

At a depth-one mixed row reading an odd fresh q on both axes, the two moving terms are nonzero cosets of the order-q subgroup. For a nonzero target the largest bucket of (z^q,(1−z)^q) bounds the forbidden points. For a zero target, raising to (p−1)/q shows any nonempty line has the common center c+2x=d+18y=0 mod q; the current rows are inert with q² not dividing p−1 and q=17 or 19. With b_i the nonzero cap of a mixed row, a selected line replaces its own b_i, not any other row. Lines of the same direction coincide. For each direction, selecting just one line of minimum cap is enough to compute an upper bound. Thus a phase-independent upper bound is one center point, plus all b_i, plus q for each single-axis row, plus sum over directions of max(0,q−1−minimum cap in that direction). This overestimates rather than assumes whether each zero line is feasible.

Set aside the 26 rows reading 19 and then the 23 rows reading 17. The resulting 64-row anchor base is the original 58 plus six rows. The exact lower bound from the original anchors, minus the six unconditional marginal caps on the full reduced grid, is 955622214571/8877102609375 > 1/10. Read back the 17-grid and then the 19-grid, on each previously surviving fiber. The exact calculations give forbidden bounds 241 of 289 and 290 of 361, respectively, so at least 48/289 and 71/361 survive. The 42 digit-peeling groups are then restored in reverse with their own (q−k)/q expansion factors. The resulting 531-row base mass has uniform lower bound 2160687547970696107290506821632 / 10013155713555806750820637614169832061703525 > 2.15×10^−13. This is a lower bound, not an exact minimum.

Run `python3 verify.py` with assertions enabled. It rebuilds the order data from primes, locks the full frontier, checks reverse group counts and exact anchor arithmetic, and reproduces both shared-digit caps. The 19-grid is genuinely necessary in this certificate: it is not in the 77-row root of #200. This certificate does not join the rest of the five-million complementary range of #193.
