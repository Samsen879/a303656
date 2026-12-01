**A finite CRT test determines whether a smaller panel can be preserved while reserving a larger valuation-one witness.** Two actual frozen pairs show different obstructions: \(3547\) and \(13003\) have disjoint hit phases on a shared order factor, while \(161263\) reads the lifting digit needed to repair \(10079\).

### Exact panel criterion

Fix \(t\equiv b\bmod B\) for the ladder and any complete reads already retained. For each prime \(r\) in the panel, let \(A_r\) be its allowed valuations, \(d_r\) the order of \(\gamma^S\bmod r\), and \(h_r\) the coefficient depth of \(\gamma^{Sd_r}-1\). Include the target \(q\) with \(A_q=\{1\}\). Set
\[
H=\operatorname{lcm}(B,\{d_r\}),\qquad
J_r=h_r+v_r(H),\qquad M_r=d_r r^{v_r(H)}.
\]

On a shallow phase \(t\equiv a\bmod H\), test \(W(a)\bmod r^{J_r}\):

- A nonzero residue fixes the exact valuation below \(J_r\), which must belong to \(A_r\).
- A zero residue allows every exact valuation at least \(J_r\), so \(A_r\) must contain one of those values.

This is necessary and sufficient simultaneously. On a zero row, the derivative \(W'(Z)X\) is a unit at every actual frozen inert hit. Binomial lifting then lets the free \(r\)-adic digits prescribe the desired valuation. Once the shallow phase is fixed, CRT lets different primes use those digits independently.

Each shallow test depends only on \(a\bmod M_r\). Make one vertex for each allowed residue of each row, including the retained base, and join two choices when they agree modulo the gcd of their periods. A clique with one choice per row is exactly a compatible phase, and the lift gives an infinite progression. For a zero row, the relative weight of exact valuation \(J_r+k\) is \((1-1/r)r^{-k}\). Multiplying row weights by CRT and averaging over shallow phases gives the exact relative density.

### Shared order factor \(197\)

The exact first lifts on \(t=a+197u\) are:

| Prime | Hit phase \(a\) | \(W/r\bmod r\) |
|---:|---:|---:|
| 3547 | 88 | \(2405+1333u\) |
| 3547 | 166 | \(285+2214u\) |
| 13003 | 90 | \(5234+4875u\) |
| 13003 | 164 | \(8016+8128u\) |

Both valuation-one witnesses are individually reachable on every exact ladder class. Their simultaneous mask is empty because the hit phases are disjoint modulo \(197\).

The matched replay fixes the **same full \(3547^2\) read** at phase \(90\) and obtains either valuation one or valuation two at \(13003\). A smaller parity pass at phase \(88\) has a different outcome: a two-digit lift makes \(v_{3547}(W)=2\), while \(13003\) stays a unit on that entire phase. Thus preserving a particular smaller read can block a witness that remains reachable if the smaller panel only requires even valuation.

### A larger witness that reads the smaller lift digit

The two hit phases at \(10079\) are \(3043,3975\bmod5039\). Their unique lifts to divisibility by \(10079^2\) require, respectively,
\[
t\equiv7390,\ 1279\pmod{10079}.
\]
The larger prime \(161263\) has period \(10079\), with hit phases \(3013,5656\). Neither phase permits either smaller zero lift. **Reserving valuation one at \(161263\) therefore rules out every positive even valuation at \(10079\).** Unit phases at \(10079\) remain available.

There is also an explicit compatible pair of valuation-one witnesses: impose \(t\equiv3043\bmod5039\), \(t\equiv3013\bmod10079\cdot161263\), and the depth-one ladder class. The replay checks both exact valuations. At the same smaller base phase \(3043\), repairing \(10079\) to valuation two forces \(t\equiv7390\bmod10079\), where the larger row is a unit.

The replay independently checks the actual frozen phases, exact lifts, and all exceptional primes in the derivative reduction. The nine original positives, the 47 negative restrictions, and exact e=73 are unchanged. This does not produce a tenth positive witness.

For completeness: for an odd p≡3 mod 4 the possible degeneracies of W'(Z)X at a hit reduce to p∈{3,11,23}. Indeed Z=0 gives W=5; 50Z²=-9 gives W=44/25; X=0 and X²-250Z²=1 give W=3036/625. The small primes are checked on the literal orbit. For p outside this set, p is unramified in the quadratic algebra and the first nonzero coefficient of the norm-one step is its Z-coordinate: its real-coordinate increment is divisible by twice the p-adic depth (in valuation). Writing a higher-step direction as a binomial expansion gives the unit slope and one root digit per level. All density statements average over an individual finite panel and do not assert asymptotic independence over infinitely many primes.

Replay with `python3 -I -B check.py`.
