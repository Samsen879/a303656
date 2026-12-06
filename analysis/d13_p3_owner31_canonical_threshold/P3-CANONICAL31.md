# Canonical owner-31 lift in a distinct fixed-U signed row

Scope is (30,31,35), tag 17, s=3168481 in the inherited
327-row original high-s j=9 p3-only ledger. The prior
owner-30 product receipt is authenticated as an input.
This check closes no whole row and uses no new prime mask
or stock address scan.

## Exact rule

Fix projected factors a and c from owners 30 and 35.
For y=ac and the owner-31 factor b, let E=p3*s. The
literal allocation has e=Eyb and
$$
k=f_{28}q p_2(P/s)\prod_i (R_i/u_i),\qquad
(u_{30},u_{31},u_{35})=(a,b,c),\qquad N=ek.
$$
Every allocated $u_i$ must divide its authentic reduced
stock. The exact height filter for e intersects
$E_L\le Eyb\le E_U$ and $K_L Eyb\le N\le K_U Eyb$.
The latter follows from the original integer quotient
for a candidate and is a necessary projected cut.

Let [L,U] be their inclusive intersection in the
product yb. For the exact tagged phase theta modulo
$M=32\cdot3^{19}$, invert Ey and join the resulting b
class with b=1 modulo its owner order 5168. The
joint period is $D=\operatorname{lcm}(M,5168)$.
The proof handles the shared modulus gcd. Independently,
the replay checks the source CRT class by testing one
complete order cycle of 323 residues. This is an
arithmetic check on a single class.

For positive y,D, the following threshold is exact
for the canonical-residue regime:
$$
\lfloor U/y\rfloor<D
\quad\Longleftrightarrow\quad
y\ge\lfloor U/D\rfloor+1 .
$$
In that regime there is at most one possible b, namely
the canonical CRT residue r in [0,D). It is admitted
if and only if r meets the inherited owner floor and
both original physical cuts. If r already meets the
lower conditions, lowering the product cap to V
admits the lift exactly at V=yr. This is a fixed-prefix
breakpoint, so it places no bound on when other
prefixes might enter.

## Native boundary and controls

For this row D=12,013,134,522,912. The exact prefix
threshold for the canonical regime is
2,930,154,825,145,091,716,230. The two owner floors give
a prefix product at least 115,587,405,389,943,142,307,137,
so the owner-31 physical cap is at most 304,534,425,430
throughout the row. The simple width bound on the
third-factor interval is 6,411,537,417. All prefixes
in this scope are in the canonical regime.

The exact prime prefix (296728576273,389539441873)
has the third-factor interval [298122685291,304534218347].
The owner-order lift 298122689873 fits. The full signed
canonical lift 3200503273073 exceeds the physical cap.

The prime projection
(296729843041,298441545137,391900344481), ordered by the
three labels, yields a fixed-prefix entry at
$$
V_* = 34705327890154446470815804227065777 .
$$
The lift is absent at $V_*-1$ and present at $V_*$.
The replay also checks the corresponding $e$ cap at
the exact $e$ and its predecessor. At the original
cap the projection passes both physical cuts, the
full tag-17 phase, the distinct original owner orders
and the existing mod-17 and mod-19 tests. Its three
stock gcds are 1 and $e\nmid N$. It is a projected
countercontrol that establishes a limit of the
height-and-phase criterion, with no original witness
claim. The projected owner-30 factors are outside the
prior owner-30 certificate's progression.

## Replay

Lean 4.28.0 Std proves the combined CRT class, exact
canonical threshold, both-cut test, and native entry
breakpoint. Python authenticates the inherited records
and the three reduced stocks, reconstructs the cuts
and phase, and checks the two literal prime projections.
The original witness classification and previous stock
products stay external. The ledger remains 327.

[Archived stock](https://github.com/Samsen879/a303656/pull/2691) ·
[Pinned signed heights](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)

Use Python 3.9 or newer. Prepare the following source
inputs in an empty directory.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply --include=check_p3_29triple.py --include=P3-29TRIPLE.receipt.json \
  /path/to/D13-multiprime-p3-29triple.patch
git apply --include=check_p3_floor_transfer.py /path/to/D13-multiprime-p3-floor-transfer.patch
git apply --include=P3-29TAG1-TAIL.receipt.json /path/to/D13-multiprime-p3-29tag1-tail.patch
git apply --include=check_p3_owner35_floor.py --include=P3-OWNER35-FLOOR.receipt.json \
  /path/to/D13-multiprime-p3-owner35.patch
git apply --include=check_p3_order17.py --include=P3-ORDER17.receipt.json \
  /path/to/D13-multiprime-p3-order17.patch
git apply --include=check_p3_singleton33.py --include=P3-SINGLETON33.receipt.json \
  /path/to/D13-multiprime-p3-singleton33.patch
git apply --include=check_p3_pair33.py --include=P3-PAIR33.receipt.json \
  /path/to/D13-multiprime-p3-pair33.patch
git apply --include=check_p3_triple33.py --include=P3-TRIPLE33.receipt.json \
  /path/to/D13-multiprime-p3-triple33.patch
git apply --include=check_p3_mixed_floor.py --include=P3-MIXED-FLOOR.receipt.json \
  /path/to/D13-multiprime-p3-mixed-floor.patch
git apply --include=check_p3_joint23.py /path/to/D13-multiprime-p3-joint23.patch
git apply --include=check_p3_capacity30.py --include=P3-CAPACITY30.receipt.json \
  /path/to/D13-multiprime-p3-capacity30.patch
git apply /path/to/D13-multiprime-p3-canonical31.patch
bash replay-p3-canonical31.sh /path/to/order-caps.zip /path/to/handoff.json
~~~

An optional third argument supplies the Lean executable.
