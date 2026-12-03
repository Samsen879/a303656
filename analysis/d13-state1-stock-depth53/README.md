# Exact stock exclusions for the D13 state-1 signed (443713,17) row

This follows the seven open allocations in the pinned state-1 receipt, not just the relaxed address count of #3430. Keep e=E u, Q=N/E, T=gQ/u−13HEu, receiver tag 1694572635, step 279072, and the original inclusive signed height endpoints. The inherited prefix results and stock are those of the exact public inputs in INPUTS.txt.

For each of the five mixed two-owner arms, the compatible ordered classes follow from the owner orders in the pinned receipt. Round their inherited strict factor floors to their corresponding residue classes. In each arm the minimum product exceeds the original upper u bound by 13,584,238,317,130,176, so all five are empty.

For (31,31), the smaller factor cannot exceed floor(sqrt U)=561415468629. The residue join and inherited floors put it in one of 25841,31009,56849,62017 mod 93024. Compute the product of each entire clipped progression modulo the exact M31. All four products are units. No possible smaller factor on a literal (31,31) arm can divide M31, so this arm is empty without a primality scan.

For the remaining owner-31 singleton, define C=σ+52A and P(u)=C u²−(gQ−13HEu²)². A genuine singleton divides M31 and is a unit at 53. Thus P(u) and C−T² have the same 53-adic valuation. The four simple roots mod 53 uniquely lift to 15011514945,18719934231,3444426898,7152846184 mod 53⁶. Intersect each lift with the actual signed progression and original endpoints, and fold the exact products modulo M31. Each fold has unit gcd and contains 1,072,811 addresses. This excludes all original singleton shells of depth at least six; the stock interface for depths zero through five remains open.

The exact address u=308551685218576397240849 meets the projected sign and physical cuts, and P(u)=6·53⁷ mod 53⁸. It has gcd(u,M31)=1 and E u does not divide N. It demonstrates why projected surviving hits are not literal allocations. No remaining key or original conjecture is closed by the shell bound.

## Replay

Stage the five immutable inputs from INPUTS.txt by basename, check the packet with `sha256sum -c SHA256SUMS`, and run `python3 -I -B replay.py STAGED_INPUTS`. The script checks the input hashes, the exact stock identity and isolation within Q, all eight product folds, and the original height/sign controls. It is entirely offline after staging.

