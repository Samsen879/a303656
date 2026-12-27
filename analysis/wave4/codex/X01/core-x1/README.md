# CORE-X1 · Least positive CRT lift and physical closure

Public integration snapshot `12677b3a34dfd9f4fa4bbc6ec0918974da37806d`. The
[finite-target CRT control](../../../../minimal-native-crt-cover-for-finite-targets/README.md)
optimizes a modulus after fixing the integer and the physical menu. Here the
CRT classes are imposed first and the integer is recovered from them. The
[R05 pointwise scout](../../../rounds/R05/S4-E-PTW-SCOUT/original/W4-R05-S4-PTW-SCOUT.md)
distinguishes the original Gaussian norm criterion from the repository's
$p>3$ fibre convention. We include 3 in the ordinary norm criterion. Its
quarantined computations were not run.

## Physical closure criterion

Write $s=3^c+5^d$ for nonnegative exponents and order the distinct shifts.
A counterexample $n>1$ requires no shift equal to $n$, and for **every**
shift $s<n$ some prime $p\equiv3\pmod4$ with $v_p(n-s)$ odd. Equality
gives $(a,b)=(0,0)$. Repeated shifts have identical residuals, but the
experiment counts all exponent pairs in the physical table. Fermat's
two-square criterion makes these conditions sufficient as well as necessary.

For a nonempty initial segment of distinct shifts ending at $L$, let $B$
be the next shift. Suppose a CRT class $a\bmod M$ certifies odd inert
valuation on that segment whenever its residuals are positive. Its exact
physical menu is that segment with positive residuals precisely at the
class members in $[L+1,B-1]$. Thus the certificate closes its own triangle
if and only if
$$
L+1+((a-L-1)\bmod M) < B.
$$
This tests the first lift above $L$. When the least positive lift is already
above $L$, it is that lift. For a fixed finite menu one can always choose
different inert primes and prescribe valuation one by CRT, then take
arbitrarily large lifts. That construction does not bound the lift by $B-1$.

## Exact four-prime experiment

Use $\{3,7,11,19\}$, requiring valuation exactly one, with modulus
$M=3^2 7^2 11^2 19^2=19{,}263{,}321$. The first six distinct shifts are
$2,4,6,8,10,14$. Over all classes modulo $M$, the histogram of
consecutive blocked prefix lengths $0,1,2,3,4,5,6$ is
$$
(11459973, 5387348, 1912864, 383640, 106536, 12960, 0).
$$
The primary replay groups residues modulo each prime square by their
six-bit blocked mask and uses CRT to recover the least positive class
representative at depth five. The independent checker uses
inclusion–exclusion on unblocked shifts for the histogram, and a direct
integer scan for minimality. Both use the literal depth-two condition
$p\mid n-s, p^2\nmid n-s$.

There is also a short proof of the zero count in the last bin. Each of
$7,11,19$ hits at most one of the six shifts because their positive
differences are even and at most 12. Modulo 3 only one class contains
three shifts, namely $2,8,14$. They occupy all three lifts of that class
modulo 9, so one falls into the forbidden valuation-at-least-two class.
Thus 3 hits at most two, and the panel hits at most five of six.
In particular this panel cannot certify failure for any $n>14$,
irrespective of the size of $n\bmod M$.

The least positive depth-five lift is $3445$, with residues
$(7,15,57,196)$ modulo $(9,49,121,361)$. In shift order the five
witness primes are $11,3,19,7,3$. The interval for exactly these five
shifts is $[11,13]$, so none of the 12,960 classes closes its triangle
at that depth. At 3445 itself the full triangle has 46 exponent pairs
and no equality pair. The panel blocks 23 pairs. Of the 23 escaping pairs,
14 still fail the actual norm test and nine succeed. The first two
escaping shifts, 14 and 26, have residuals $47\cdot73$ and $13\cdot263$,
respectively. The first norm occurs at shift 32.
$$
3445=7^2+58^2+3^3+5^1.
$$

## Constructive inverse and its missing inequality

Choose a nonempty set $T$ of distinct shifts with positive residuals
and an integer $H\ge\max T-\min T$. Require each residual to have
even valuation at every inert prime up to $H$. For $s\in T$, take
$u_s$ to be the odd part of $n-s$ after removing those small inert
prime powers. Let $k_s=1$ if $u_s\equiv3\pmod4$, and $k_s=2$
if $u_s\equiv1\pmod4$. If a residual fails, its number of distinct
large inert primes of odd valuation is at least $k_s$, by the sign
of its odd part modulo 4. No prime above $H$ can divide two of the
residuals, as it would divide their nonzero difference of size at most
$H$. Write $q_j$ for the $j$-th inert prime above $H$. If every
residual fails, at least $\sum_s k_s$ distinct inert primes above $H$
divide the product of the $u_s$, giving the necessary size bound
$$
\prod_{s\in T}u_s\ \ge\ \prod_{j=1}^{\sum_{s\in T} k_s} q_j.
$$
A strict reverse inequality therefore forces an actual norm. At
$n=180$, take $T=\{2,4\}$ and $H=3$. The odd parts $89,11$
both meet their respective singleton lower bounds $7\cdot11$ and $7$.
Together $89\cdot11=979<7\cdot11\cdot19=1463$, so one residual
is a norm. Indeed $178=3^2+13^2$.

The missing input is a choice of $T=T(n)$ and $H=H(n)$ in every
positive physical triangle (outside equality cases) that simultaneously
clears its small inert primes and gives the strict reverse product bound.
Small-prime escape by itself provides no such size bound. A fixed finite
menu also cannot suffice uniformly, by the distinct-prime CRT construction
above.

## Replay

From the repository root, run
`sh analysis/wave4/codex/X01/core-x1/replay.sh`. The arithmetic is exact
and uses only Python and the repository's existing fibrekit. The panel
build uses 540 prime-square residues and 12,960 least-lift candidates,
with only one full exponent triangle enumerated.

=== TASK CARD ===
Task: X01 · CORE-X1 least-lift pointwise control
Result (one sentence): The smallest four-prime lift blocking five shifts is 3445, whose complete physical triangle has nine actual norm pairs.
Exact scope computed or checked: One panel at depth two, all of its residue classes, one 46-pair physical triangle, and one pooled positive control.
Certificates and independent checks: Mask and CRT search, inclusion–exclusion and direct square enumeration, and a six-shift pigeonhole proof.
Mismatches / failures / UNKNOWN items: The all-n conjecture and the uniform packed-shift product inequality remain open.
How to verify (one command): sh analysis/wave4/codex/X01/core-x1/replay.sh
Cost (wall clock, peak memory): 0.197 seconds and 20,480 KiB, recorded in replay.txt.
Out-of-scope leads (at most 3 lines): Growing prime panels and uniform choice of admissible tight shift sets.
=== END CARD ===
