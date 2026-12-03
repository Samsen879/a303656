# A303656 index delta — two active refinements at 7 and 11

Fix the old period P=7^2*11^2, the literal label law from #553/#773,
and the #773 amplitude W for v_p=1 at both p=7,11. Refine both
gates by also excluding exact v_p=3, keeping the actual common
target for both labels. The square is multiplied by the two
additional pass indicators. No label-family aggregate is repeated.
Two conditional products are valid; interchanging their underlying
variables is not valid.

## Conditional product on label clocks

For e,f>=2 and Q=7^e*11^f, the local orders of 9 are
3*7^(e-1) and 5*11^(f-2), since the first return valuations are
v_7(9^3-1)=1 and v_11(9^5-1)=2. Those of 25 are
3*7^(e-1) and 5*11^(f-1), with first return valuations both 1.
The factors for the different primes are coprime. In particular,
the joint orders of 9 and 25 are (105,1155) at P and
(622545,6847995) at Q=7^4*11^4=P^2.

Fix the old exponent residues of u,v and their support parities
in 27*9^u+5*25^v. With v fixed, taking u in its actual class
modulo 210 gives precisely Q/P distinct base-3 lifts. Each lies
in the old simultaneous fibre and the fibre has Q/P residues,
so all occur exactly once per conditional cycle. In each label,
the two new prime coordinates are therefore independent uniform
lifts, conditional on the whole old label and its actual support
phase. This argument does not assume independent old label reads
at 7 and 11 or allow additional unseen high-coordinate conditioning.

For the stationary ordered-label law and a fixed target n, the
per-label refinement is the product

    G(z,n) = (1-(6/49)*1_{z=n mod 49})
             (1-(10/121)*1_{z=n mod 121}).

A pair obtains the product of the two such factors because its
two full label addresses are independent under the stationary
law. In each factor one keeps the full low z before averaging.
The standalone checker tests the joint 5,929-lift orbit on both
actual labels of the old common-root pair, including the product
count for the two exact valuation-three events. It builds no
6,847,995-address cycle or 4,620-bin aggregate.

## Literal target, fixed pair

For a fixed old target n mod p^2 and fixed pair s,t, the extra
p gate fails on zero p^4 lifts if neither label matches the low
target, and on p-1 lifts if just one matches it. When both match,
the failure counts are

    v_p(t-s)=2 : 2(p-1), distinct p^3 branches
    v_p(t-s)=3 : p, a whole common branch with different missing points
    v_p(t-s)>=4: p-1, identical tests.

Divide by p^2 to get the failure fraction in the low fibre.
The two different prime factors obtained from this table can be
multiplied by CRT, since 432 is a unit at both primes. This gives
the exact projection to the old target period P. It also proves
that the refinements commute, retaining the same low target
while doing either one first. The two readings at one prime share
one target lift, so two single-label probabilities cannot be
multiplied within that prime for a literal pair.

The #769 control uses the original exponent pairs (3,19),(17,21).
Both numerical labels are 2720 mod P, both are 8 mod 16, and
their actual valuations of t-s are 3 and 2 at primes 7 and 11.
On the common low fibre, the projected pass is
(6/7)*(101/121)=606/847. Even with the *correct* factor at 7,
independently treating the two label hits at 11 gives the
different proxy (6/7)*(111/121)^2=73926/102487. Direct high-target
CRT enumeration on this fibre gives 42*101 passing residues
among the 5,929 actual lifts.

## Signed adverse on both physical atoms

Write X=432Z+xi in the actual active class 220. The k indices are
[floor((X-220)/432)+1, floor((2X-220)/432)+1).
For the true Q-periodic weight, the average of its centered
endpoint remainder over the 5,929 high start classes
X+432 iP equals the remainder computed with its projected weight.
Indeed the lower and upper shifts are iP and 2iP respectively;
both traverse their full fibres because Q/P is odd. Every
compared X is above t. For each proxy take its own CRT mean.

At r=276, xi=441/4 (just above the actual upper atom), the true
averaged remainder is -505978286259/172978879554943, while the
proxy gives +81195481887561/20930444426148103. At r=406, xi=881/4
(just above the actual lower atom), the true remainder is
-160915301798/24711268507849 and the proxy gives
+2239770530042/2990063489449729. The replay also checks the adjacent
lower values of xi, namely 439/4 and 879/4. It evaluates the old
period at both literal cut indices for one fixed pair.

The fixed-pair sign is for the average of the high start classes.
There is no new whole-label aggregate, leading coefficient,
finite onset, exception density, or implication for #367's
distinct limsup result.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

Optionally stage the three pinned public files using their
replay_filename entries in ANCHORS.json and add --source-dir DIR
to check source bytes before the independent replay.
