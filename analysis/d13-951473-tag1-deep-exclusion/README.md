# Fixed-U D13 (951473,1), deep phases j=2 through j=8

The seven deep keys of this original signature are excluded for
receiver 1694572635 in the fixed-U low-s qp3 positive-R, negative-L,
high-t branch. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d. This extends the
prior exclusion at j=1 for the same signature.

## Native equality before stock evaluation

The original denominator E is 42062010110491686169620305133262001.
The inclusive u=e/E endpoints are
[143890910056347081335826,146985479413395755500363].
At each phase the checker reconstructs e=1 mod 32, the original
phase modulus D_j=10336*3^(2*j+1), the original allocation cut
and inclusive band endpoints. It authenticates the original N,
two receiver anchors, stock owner fingerprints, all inherited
intervals and the sealed shallow result. The six live states
58, 77, 96, 210, 229 and 248 have both native ordered
orientations (31,33) and (33,31). No singleton survives.

At each of j=2 through 8 the sole uncovered interval is
[130491,310523) on lane 0. Its typed numeric image is identical
in all seven phases:

| Owner | Step | Residue | First | Last | Terms |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 31 | 279072 | 211889 | 333145202609 | 383386813841 | 180,032 |

The checker derives this equality separately from each phase's
closed native intervals and exact inherited owner intersections.
Their product congruence mod 27 is stable at 20 in the deep
phases. The individual signed product bands still have their
own D_j and exact endpoints. One evaluation of the common
typed numeric interval suffices for all seven phases, since
each admissible smaller factor in the lane must divide the
same authentic block-31 stock. The shallow class of this key
is 118865 mod 279072 and comes from the already certified
separate shallow receipt.

The original j=2 adverse pair uses p=333145202609 and
q=431916549697 in state 77 with ordered owners (31,33).
Its original signed endpoints and nonzero N mod e are
reconstructed. The pinned native tag-17 adverse is also
retained and verified by the arithmetic source replay.

## Exact common stock result

The original stock prime floor is B=296728550909. Every new
term is between B and 2*B, with upper inequality strict.
A composite term is coprime to the authentic stock because
a prime divisor at least B would force it to be at least
2*B. Exact Eratosthenes masking to 619182 and parity retiling
reproduce the survivor lists in three tiles. There are 22,641
primes. None satisfies the original owned necessary order
test 3^5168=1 modulo the prime. The prime-only product,
the order-modulus gcd and the independent full-term
stock product certify unit gcd on each completed tile.

On a nonunit the checker keeps the affected phases open.
It recovers the actual physical band and tests original N mod e.
On a literal divisor it preserves k=N/e and evaluates the
two original signed radicands, sigma-(g*k-13*H*e)^2 and
sigma+52*A-(g*k-13*H*e)^2. No such divisor survived here.

All three tile omissions are separately lifted to all seven
native phase records. The shallow closure remains certified.

| Omitted local indices | Reopened target lane indices in each j=2 through j=8 |
| --- | --- |
| [0,65536) | [130491,196027) |
| [65536,131072) | [196027,261563) |
| [131072,180032) | [261563,310523) |

The single shared stock pass took 1.575 seconds under a
40-second wall guard and a 384 MiB virtual address cap.
A separate arithmetic readback compared the stored stock gcds
and all 21 phase-specific omission rows without repeating
the stock sieve. The only new retirements are the seven
(j,951473,1) keys for j=2 through j=8. The original 592-key
ledger now has 155 nonempty exclusions, 40 empty keys and
397 open keys.

## Replay

Use Python 3.11+ and the standard library. Keep this directory
alongside [#3188](https://github.com/Samsen879/a303656/commit/4bbab12e9acb9f25e3cb87a78efec902e7e89033), named D13_qp3_951473_sign1_shallow, and the pinned earlier
transfer directories listed in its README. The native input
manifest is in D13_qp3_lower_phase_transfer.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --verify-stock --compare receipt.json >/dev/null
```

The first Python command derives all seven exact typed intervals
with no new stock evaluation. The complete command evaluates their
common union once and compares the canonical receipt bytes.
