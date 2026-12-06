# First joint odd valuations on the original H91 Pell progression

Keep the literal Pell exponent n=E+St and its original quartic W, not the other finite-window anchor panel. The script rechecks the frozen identities and gates, including nine positive formulas, 47 negative gates and the exact e=73 control. The valuation problem here is v_10079(W)=1, with v_161263(W) and v_1523(W) both odd and at least 3.

For a prime p, a parent period at depth e advances the Pell pair by 1 modulo p^e. Expanding the Pell power and the quartic modulo p^(e+1) therefore gives an affine function of its quotient shift after division by p^e. The actual slopes are units in the three rows used, so each parent has exactly one p-adic child. Intersect the necessary depth-one or depth-three parents, and any retained input constraints, by exact noncoprime CRT. On a combined progression t=a+Mu, each child condition either vanishes, covers the entire progression, or forbids one residue modulo p. In the last case solve the projected congruence by first dividing through its gcd. If there are h free forbidden classes at distinct primes greater than h, each excludes at most one of h+1 consecutive quotient values, so the first passing point lies in that prefix whenever the interval contains the prefix.

For the claimed minimum with higher odd degrees allowed, use the full necessary parent intersection without discarding any child. It has eight classes for t≥0, and its first nonnegative representative is 244732807847005285990161410. Direct valuation there is (1,3,3). No higher odd valuation can occur any earlier because it would still satisfy all parent thresholds. The retained condition t≡43494 mod (811·1621) has eight parents and first actual point 303215627873511341087450521959539. A further fixed-read control has four parents, again with its smallest parent representative satisfying (1,3,3).

Within the unrestricted winning parent, 55235812112955370906056533283339749 instead has valuations (1,4,4). Advancing by its exact common period 2331394333472770193870781041 restores (1,3,3). This is a counter-control to treating the parent as uniformly odd. It is still a one-prime veto, not an actual two-square witness. No claim about an unbounded full panel or the global conjecture is made.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_first_joint_odd_veto.py | cmp ROOT_REPLAY.txt -
python3 -I -B CHECK_PARENT.py | cmp PARENT_REPLAY.txt -
```
