# Three-marker D=13 address masks

Run ./replay.sh /absolute/path/to/lean-4.28.0-linux/bin/lean /path/to/axes.json.

The input is the literal axes.json in draft #2339 at commit
541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24. Its SHA-256 is
9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88.
Pinned URL:
https://raw.githubusercontent.com/Samsen879/a303656/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/axes.json

For fixed sum n=k+ell, write the two raw columns as c*9^k,d/9^k.
The masked square of the trace is
(c^2*81^k+d^2*81^(-k)+2*c*d)/676. Base periods for 73,956353,5301533
are 3,17,19. The affine digit at each prime is retained as a list of up to
four deleted congruences. A flat digit either keeps or drops its base class.
Their CRT product has coarse period 969. Inclusion-exclusion after CRT uses
at most 125 floor-count terms per base address. The resulting count is exact
on the supplied integer interval for k. It imposes the three marker rows.
The literal positive controls separately verify all seven rows and the two
original signed Gaussian identities.

The material height interval is derived from the unimodal square of the
signed determinant. For each remaining sum, the actual trace has first
difference with the sign of 9*P-Q. This gives its native height interval
by binary search. No stock search or factor-pair enumeration is used.
An independent direct check replays at most 21 already-listed base
addresses in a declared material diagonal.

D13Address.lean verifies the affine lift, exact forbidden digit test,
native trace step sign, interval existence criterion, and scalar 73
positive/adverse controls. The pinned literal axes, cyclotomic
reconstruction, orders, all actual CRT masks and numerical heights are
certified externally by address.py. The mutation confuses a coarse success
with exact valuation one and is rejected. Lean 4.28.0 x86_64 Linux,
commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b, Std only.
