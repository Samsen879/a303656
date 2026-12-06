# High-window qp2 product under an exact coefficient cap

Frozen source: Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This proof uses the two byte-pinned input certificates. It leaves aside
the already closed (3281,32). All new computation is on the remaining
actual (s,i)=(13073,32), with its unique residual phase (j,side)=(1,17).

## Literal window and mask

The remaining old raw progression has length 44,761,833,321. The
mask has period 8569=11*41*19, with 1120 selected residues. It is
independently reconstructed from the literal mod-11/41 ledger
and the 14 jointly square-unit ell classes at 19. The verifier
compares the full set of CRT progressions including endpoints, so
its 5,850,537,206 projected addresses cover the whole pair. The
modulus is the actual 3557-bit residual block 32. At the ends and
throughout the term interval, B<=ell<B^2, where B is the established
least-prime-factor lower bound 296728550909.

## Exact coefficient-cap scheduler

For a periodic product with w mask offsets, let D>=2 be the number
of periods grouped in a polynomial block, a power of two. Let c>=1
be the count of full blocks, with c<=wD+1. During the doubling from
h to 2h, a right convolution has input lengths wh+1 and wh+out.
At intermediate stages out=2wh+1 and h<=D/4, so their sum is at
most wD+2. For the final right shift h=D/2 and out=c: the sum is
exactly wD+1+c. The left convolution has a smaller output request
and smaller input-length sum. Thus the maximum sum of input lengths
in one convolution is exactly

    w*D + 1 + c.

A chosen cap C permits at most min(wD+1,C-wD-1) full blocks
per shard. One can maximize the raw capacity P*D*c by checking the
finitely many powers D with wD+2<=C. The actual lane uses
two consecutive cycle-aligned shards at D=64, each with c=40810.
Both have peak coefficient sum 112491. The final tail has 119401
raw indices, visited only at accepted mask offsets. The first
shard has no tail. Taking the product of the two residues modulo
the actual block reconstructs the complete literal product exactly.

At the selected cap 112491, D=64 maximizes capacity. The cap
decreased by one cannot cover the required full-block part in
two shards of an admissible common D. For D<=32 the interpolation
constraint gives inadequate raw capacity, and D>=128 alone
exceeds the coefficient cap. This minimality concerns the stated
cycle-aligned two-shard schedule with common D and a final tail.

The monolithic comparison uses D=128 and c=40810. The inherited
integer interpolation denominators are units: the sufficient
absolute bound is 2611808 for either capped shard, and 9175072
for the monolithic window, both below B. No timing or memory
quantity enters the mathematical exclusion.

## Cold equality and resource result

A fresh compilation from the unchanged archived LP64 C++ sources
replays the controls. A short literal prefix of the new lane is
also checked by direct product, individual-mask columns and
periodic regrouping.

| Mode | Native windows | Largest convolution input sum | Total convolution input sum | Max child RSS (KiB) | Child CPU (s) |
|:---|---:|---:|---:|---:|---:|
| Monolithic | 1 | 184171 | 678109 | 1153744 | 31.703 |
| Capped | 2 | 112491 | 864392 | 755548 | 39.183 |

The RSS figures are Linux child-level measurements, one fresh
measurement wrapper per native process. The 34.5% measured RSS
reduction is a property of this cold run. The coefficient cap is
the deterministic resource statement. The decreased peak is
accompanied by more total convolution input and CPU time.

The two schedules agree on the full modular residue. Its SHA-256
hash, using lowercase hexadecimal without prefix or newline, is

    948057a36f61ef906cceabcbaf490c030befd6dfc17352a7055c00f1b6d898d6

Both shard products and the monolithic product have gcd one with
the actual modulus. Thus the entire pair is excluded and the
previous exact all-depth projection now has 15 open pairs and
1,211,118,341,856 labelled addresses. No conclusion follows about
actual divisibility at any of those remaining addresses.

A reported hit would be checked by the individual literal integer
gcd. Only a gcd equal to ell can give the single residual prime;
the verifier would require e=qp2*s*ell | N, check k=N/e, and test
the two actual signed square equations at the original height.
No hit occurs here.

Both actual seven-row anchors 1694572635 and 337744603 replay
with both heads, ordinary height, the signed Gaussian products and
their difference, all 49 valuations and 42 inert tests. The
in-height literal qp3 negative remains a true divisor with two
signed integer nonsquares even though it passes the local controls.
