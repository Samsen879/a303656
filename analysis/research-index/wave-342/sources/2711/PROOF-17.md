# Exact projection union at j=17 on the original fixed-U D=13 qp3 bridge

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and receiver
tag 1694572635. Use the original positive R, negative L, high t
branch with blocks 34 and 36 out of k. The pinned precursor
supplies the literal integer equations and inclusive heights:

    EL <= e <= EU, lo <= k <= hi, e*k=N, d=H*e, t=g*k
    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

Write F=q*p3, e=F*s*u, where s|P and u divides the literal
remaining stock R1=R_stock/(q*p2*p3). Here
F=44207255603145529268429377537 and B=296728550909 is the proved
residual prime floor. At s<=1588372, F*B^3>EU and F*s<EL
imply 1<=Omega(u)<=2. Repeated primes are permitted.

## An exact union of at most 323 tails per native signed interval

For each fixed (s,j,phase) the native signed height progression is
u=a+b*x with 0<=x<n and b=32*3^(2j+1). Both ends are inclusive
and both are checked by comparing to the original integer height
box, including one stride immediately outside each end.

The true order moduli are 2448,2736,5168,7344,8208,46512.
Each divides 32*3^3*323 and 323=17*19. Put
L_i=1+M_i*ceil((B-1)/M_i). A singleton has floor L_i and
modulus M_i, while a pair has floor L_i*L_h and modulus
gcd(M_i,M_h). The order residue is always 1 in u. The
predecessor's 17/19 selector excludes any omitted pair rows.
The full predecessor projection is regenerated and its SHA is
checked. All nonempty singleton rows are kept.

In native index x every projected progression has step d|323,
since d=M/gcd(M,b), and is clipped from a lower endpoint up
to the same inclusive upper height. Hence for each r mod 323
its intersection with x=r mod 323 is either empty or a tail of
that exact residue class up to n-1. The union is the tail with
the smallest first index across all contributing projections,
or empty if all are empty. This construction is valid for
every native j>=1 whose inputs have these same order moduli.
It scans at most 323 times the number of projected rows to build
the onset table and stores at most 323 union starts. Provenance
of the original rows is retained separately.

The independent construction takes each r, substitutes the
literal u=a+b*r in each original congruence, and calculates
the first height-valid point by an exact ceiling division in
b*323. This uses the original order congruence and lower floor
directly. It does not use the projected row's first hit or
its progression length. Both constructions agree on every
row onset and its provenance.

The original 17 and 19 square reads are constant on each
323-class. The 7,11,13 masks are merged next into a common
period using either forward finite offset enumeration or reverse
CRT. The two methods agree on the clipped first term of every
active class. The remaining joint square tests are evaluated
once in u and once in x, with equality of every returned integer.
The panel is unchanged from j=18:
7,11,13,17,19,23,31,37,41,47,61,79,89.
The treatment of the forced 17^2 valuation and the exact unit
table modulo 41^2 remains as in the earlier terminal certificate.
All these read the two original signed radicands for the same u.

The per-window checked union preserves every potentially real u.
The terminal selector restores every block allocation using its
exact onset, and compares it again with the literal modular and
floor inequalities. Each true u must divide R1. An independent
batch check uses h=gcd(R1,product(S)) on finite windows S.
Then gcd(h,u)=gcd(R1,u) for each u in S, as seen at every prime
valuation. The other check computes gcd directly per u. In
case of a genuine divisor, the verifier checks allocation into the
actual blocks, exact e|N and both original whole-integer squares.
The observed unit gcds exclude every shortlisted address.

## Exact j=17 ledger

There are 74 original small-stock signed intervals. Five are
already excluded in the predecessor at (s,phase)=(193,17),
(577,1),(577,17),(6529,17),(55777,17). All remaining 69 are
closed here, independently of the earlier j=18 and j=19
closures. These three increments leave 1,104 of the 1,307
originally unresolved signed intervals.

    projected pair/singleton lanes     372 / 116
    labelled addresses                 505120043
    union addresses                    236143076
    labelled after 17/19               240028782
    union after 17/19                   114737129
    union after 17/19/7/11/13            33011306
    nonempty 323-tails                       5647
    terminal unique signed addresses        1503
    signed intervals containing them          13
    nonunit gcds with R1                       0
    exact residual divisors                   0

The unscreened union is over all nonempty singleton rows and
the pair rows retained by the preceding 17/19 proof. All
counters distinguish addresses from integers passing exact
inventory division. The 1,503 terminal projected integers
are listed with provenance, 765 at phase 1 and 738 at phase 17.

As a native endpoint control, s=1326817 has both phase
progressions of length 1386 and step 1601009443167990624.
The respective first points are 103185932807262269116417
and 103186886120527068301361. The order union has 73
addresses in 17 tails on each sign. The 17/19 reads leave
35 and 34, and the next three masks leave 9 and 11,
respectively. Both final intersections are empty.

The real in-height qp3 divisor control at
e=6065816916062199861209125813070686788456503315399162885777
is detected at both an inclusive upper and an inclusive lower
end in its native j=2 lane with step 7776 for u=e/q. The
adjacent indices do not divide. Its two actual signed integer
radicands are nonsquares. The pinned setup also independently
rechecks the two actual seven-row anchors 1694572635 and
337744603 with both oriented Gaussian norms and their
difference, both heads, ordinary heights, 49 exact valuations,
and 42 inert conditions.
