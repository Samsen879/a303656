# Complete changed-core reversal shell at the literal D13 receiver

Fix the original receiver \(U\) with tag 337744603, reconstructed as
a full integer from the second #2339 anchor. Use
\(B=3^{92378},\,g=3^{22610},\, A=(B-g)/2,\,S=(B+g)/2\),
\(K=26U\), \(C=13A\), and \(M=22610\).
The original F/G stock labels are \(F=\Phi_{15504}(3)\) and
\(G=\Phi_{139536}(3)/5302369\). The quotient is the exact
\(N=S/(gFG)\). A source F donor has literal axes
\[
d_F=3^{M-\tau_F}F e_F,\qquad
t_F=3^{\tau_F}G k_F,\qquad e_Fk_F=N.
\]

## Named complete family with both cores changed

Use zero-based compact stock indices 1 through 26, all verified
pairwise coprime. For each donor, every one of these factors is
verified to be wholly owned by exactly one of \(e_F,k_F\). Other
stock factors are frozen except for the initial label reversal. Let
\(u\mid k_F\) and \(v\mid e_F\) be products of **whole named factors**
with positive cardinalities \((1,1),(1,2),(2,1)\). The G mate is
\[
e_G=(k_F/u)v,\qquad k_G=(e_F/v)u.
\]
Both cores change from the pure reversal, since \(u,v>1\) and
\(\gcd(u,v)=1\). The proof uses literal division and checks
\(e_Gk_G=N\). Each donor supplies 2,080 distinct ordered ratios
\(u/v\) in the declared family. This is a bounded whole-factor
family; it places no bound on arbitrary internal splittings of the
large composite atoms.

Both signs of the original \(T_G=t_G-13d_G\) are retained, with
strict negative \(L=b-13a\) as in the original receiver's signed
chart. If \(j=\tau_G+\tau_F-M\), then
\[
\tau_G=M-\tau_F+j,\quad
t_G=3^j(u/v)d_F,\quad
d_G=3^{-j}(v/u)t_F.
\]
The exact middle-phase restriction is
\(\tau_F-M+1\le j\le\tau_F-1\).
This family includes rational shifts well outside \(+2,+3\).

The first donor is the actual seven-row F anchor at phase 1431.
The second is the actual F point at phase 1307 with own receiver
4254315355. The verifier reconstructs the second from the first
with the named movements of compact indices (21,25) out of \(e_F\)
and (11,16) into \(e_F\). Both donors pay the same fixed target's
separate directed endpoint cuts. The second donor keeps its
distinct own energy throughout the replay.

## Exact phase interval joined to actual stock owners

At fixed \(U\), both strict signed roots have absolute value
at most \(W_0=\lfloor\sqrt{26(U-B)-1}\rfloor\). For a prescribed
sign of \(T_G\), invert \(t_G-13d_G\) with \(d_Gt_G=S\) to get the
exact inclusive integer interval \(d_{\rm lo}\le d_G\le d_{\rm hi}\).
All four neighboring endpoint integers are checked. Its width
satisfies \(d_{\rm hi}<2d_{\rm lo}\). Indeed
\(x=d_G/\sqrt{S/13}\) has \(T_G/\sqrt{13S}=x^{-1}-x\),
and \(T_G^2/(13S)<12/7<9/4\) follows from \(U<10B/7\).
Thus \(1/2<x<2\), and fixing the sign selects exactly one of the
two half-intervals. This is the same physical window that leaves
\(L^2=26(U-B)-T_G^2>0\).

For a fixed \(u,j\) the complete eligible set of \(v\)'s lies in
\[
\left\lceil\frac{3^j u\,d_{\rm lo}}{t_F}\right\rceil
 \le v\le
\left\lfloor\frac{3^j u\,d_{\rm hi}}{t_F}\right\rfloor .
\]
Negative \(j\) is treated by exact movement of the power of 3
to the denominator. Binary search in the sorted, **actual**
owner products gives this range. Before these searches, the
smallest and largest stock \(v\) give exact logarithmic lower
and upper bounds on the allowed integer \(j\)'s, intersected
with the middle phase. No unrestricted phase interval is scanned.
A second implementation iterates actual owner pairs and independently
recovers the largest eligible \(j\) of each sign by exact integer
logarithm. The width smaller than a factor of three proves this is
complete. It verifies the entire resulting phase and owner ledger,
not a sample.

## Saturated local pruning on the owner ranges

At each of the two prior stock primes \(p=37,109\) the replay
authenticates \(p\parallel C\), and \(d_F,t_F,u,v,3\) are units.
For a residue \(z\) of \(\lambda=3^j u/v\), compute the outgoing trace
\[
w_p(z)=K-(z d_F)^2-169(t_F/z)^2\pmod p.
\]
A local pass is exactly that \(w_p(z)\) is a nonzero square.
The zero case is excluded by the full stock valuation \(p\parallel C\).
The unit case is the joint square test for \(W_G-2C,W_G+2C\) at every
\(p\)-adic depth. These are the original signed-square radicands.
The actual real signs and Gaussian direction remain separate conditions.

For each \(p\) and value \(c=3^j u\bmod p\), a bit mask indexes only
actual \(v\) products with \(w_p(c/v)\) a nonzero square. Its
intersection with the physical range and the other stock mask
retains precisely the local passes. A separate owner mask checks
\(z^2=169\) at both primes. This is a certified joint saturated
transfer, not a rule assuming that \(e,k\) were simply swapped.
In fact for \(\lambda=r/s\) in ordinary reduced form, \(r,s\) units
modulo \(C/g\), one has
\[
r^2(W_G-W_F)=(r^2-169s^2)(t_F^2-t_G^2).
\]
The greatest unitary stock part dividing \(r^2-169s^2\) is found
without factoring \(C/g\). Take the quotient by the initial gcd,
saturate its support by replacing \(H\) with \(\gcd(C/g,H^2)\)
until stable, and take the complementary quotient. On that
complete stock part both traces agree at every required depth.

For a sorted owner list of length \(n\), the two masks can be built
with \(O((37+109)n)\) small-ring operations and the same order of
bits. For each admissible \(u,j\) and sign the join uses two binary
searches and intersections of masks of \(n\) bits. It can emit
only surviving actual rows for costly reconstruction. This replay
also retains the physical owner ledger to compare it to the
independent scalar route. No wall-time improvement is assumed.

## Full integer terminal test and native controls

Every surviving owner pair is rebuilt by exact division. At the
fixed \(U\) let \(W=K-169d_G^2-t_G^2\). First test
\(\gcd(W,C)\) for being a square, then test \(W-2C=L^2\) and
\(W+2C=M_0^2\) as positive exact squares. If they pass, use the
declared negative \(L\) to recover
\(a=(M_0-L)/26\), \(b=(M_0+L)/2\), then test both endpoint
windows, literal products, the full Gaussian numerators, and
the fixed original energy. The fixed receiver itself pays the
49 marked cells, 42 inert gates, the two heads and both norm identities.

Two literal G controls preserve \(ek=N\), the directed fixed-target
cuts, and the original Gaussian orientation, heads, ordinary
height, both norms and all inert gates at their respective own \(U\)'s.

- From donor 1307 use \(u\) at index 3 and \(v\) at indices (8,11).
  Negative \(T_G\) gives \(j=20\), phase 21323, own tag 4014114203.
  The raw gcd is 32264, whereas the complete stock transfer is
  \(4033=37\cdot109\). Both traces have full square-content gcd
  436, and the exact joint transfer sends the factor 109 to the
  G side. The other local prime still passes.
- From the genuine phase-1431 donor use \(u\) at index 1 and \(v\) at
  index 5. Positive \(T_G\) gives \(j=7\), phase 21186, own tag
  555970075. Both signed local square gates and the full content
  gcd 4 pass. The actual integer discriminant is nonsquare.
  The raw gcd 41648 includes a truncated 19, whereas the complete
  transfer is 2192. This is a real local-pass adverse, not a new
  representation at the fixed receiver.

Each owner ratio is counted before assigning a sign or physical phase,
so the two phase addresses of some ratios can both be counted below.

| Donor phase | Owner ratios | In signed windows | Local veto | Full content veto | Exact \(L^2\) veto |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1431 | 2080 | 2250 | 1733 | 40 | 477 |
| 1307 | 2080 | 2260 | 1760 | 32 | 468 |

The actual shift ranges are \([-149,174]\) and \([-238,113]\),
respectively. Three in-window addresses of the phase-1307 donor
satisfy joint saturation at 37 and 109 and are all vetoed at 109.
The phase-1431 donor has one such address, where transferring a
valid source local trace cannot supply a veto.

The result is a complete exclusion in the two declared 2,080-ratio
families, including either strict plus sign. The receipt gives
ordered projection and terminal digests plus all per-shape and
per-sign counts. General moved cores outside these owner menus
remain unrestricted by the finite certificate.

The immutable source pins are in sources.json. Replay uses the
standard library and the named two inputs only.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json COMPACT_STOCK.txt | cmp - receipt.json
~~~
