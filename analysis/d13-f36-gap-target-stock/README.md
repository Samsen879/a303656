# A finite f36 stock exclusion from the signed 17/19 gap

## Scope and result

Fix D13 receiver 1694572635 at original main
21ca85cc4eb2058ea165ceedabeb60425532a54d and the original
f36 phase tau=19486. Keep both directed physical cuts, the
literal stock equation e*k=N, and both original square
conditions. As in #3508, suppose a common point is a division
on both specified known lines with m_i=ell_i^j_i, ell_i>=37,
and m_i=sigma_i mod11305. Define

    Z=sigma2*m2-sigma4*m4,       v=v19(Delta),
    h=Z/(70*17^(v17(Delta)-3)*19^(v+2)).

The following entire family is excluded:

    v17(Delta)=4,      v>=3,     v3(Delta)>=7825,
    h=1366 mod 6137.

The target 1366 is the residue of the literal earlier
deeper control's h=-84552, with 6137=17*361. The actual
v19 depth is allowed to vary. No exclusion is claimed
for the other gap classes, smaller ternary depth, another
phase or the full fixed-U bridge. Relative to the published
f36 cutoff v3(Delta)>=7829 in #3472, the certificate includes
the four layers 7825–7828 with the additional hypotheses above.
It does not require the four retained primes used in #3472.

## Inverting the two gap digits

The depth formulas and the exact first digits of #3508 imply

    Delta/17^4 = (70*19^(v+2)*h)/10 mod 17.

At 19 put C=212*(alpha/361) and w=Delta/19^v. With the
integer abbreviation V0=V_*/19, the second digit formula is

    (70*17*h)/C = w - c_v*w² mod 361,
    c_v=19^(v-2)/(2*V0²) mod 361.

Here C and V0 are units at 19. If r=(70*17*h)/C mod361,
the inverse is w=r+c_v*r² mod361. Substitution proves it
because c_v is divisible by 19, so its square vanishes
modulo 361. This gives precisely the needed projection of
Delta modulo 19^5. The cases v=3 and v=4 use their actual
formula, and every v>=5 has Delta=0 mod19^5.

For v>=5 the 17 digit depends only on v modulo 8, since
19 modulo17 has exact order eight. These eight residue sectors
are represented by v=5,...,12. Thus the written certificate
needs ten genuine disjoint projections, two literal v levels
and eight sectors of the varying tail. The signed cap
|Z|<2^73219 additionally gives v<=17229: the least possible
|h| in this residue is 1366 and 70*17*1366*19^(v+2)<=|Z|.
The checker retains the whole larger tail in the finite
projection so the proof does not depend on trimming the eight
sector endpoints to this height cap.

## Original height and exact projection

Set F=Phi_15504(3), G=Phi_139536(3)/5302369,
H=3^3124 G, J=3^19486 F, S=H J N and K=13 J N.
The original f36 variables are

    t'=J*k, d'=H*e, k=N/e, z=13e,
    V'=H*z+K/z, T'=K/z-H*z.

These formulas preserve the original directed T' sign.
The known 17-split gives v17(e)=v17(k)=1. One can also
recover it here: T',V' both have valuation one from the
original square differences, so t'=(V'+T')/2 and
13d'=(V'-T')/2 have valuation at least one, and
v17(S)=2 forces both valuations to one.

Write x=e/17, a positive 17-unit. The exact integer box is

    ceil(J*N/(17*t1)) <= x <= floor(J*N/(17*t0)),

where t0 and t1 are the original inclusive cuts derived from
the two signed L endpoints. The original anchor coefficient
is ks=t_*/H. Its exact difference identity is

    Delta*z²*ks²=(z²-ks²)*(H²*z²*ks²-K²).

Its second factor has valuation 6248 at 3, and z and ks
are units there. Hence s=v3(Delta)-6248>=1577 forces
221*x=z=+ks or -ks mod3^1577. Both signs are kept.

For each of the ten projections above, write d17 and d19
for the projected residues of Delta modulo 17^5 and 19^5.
The local inverse for a coordinate y with
V'=H*y+K/y and T'^2=V'^2-4HK is
y=(V'+/-sqrt(T'^2))/(2H). At 17 it is applied to the
normalized chart y=z/17, V'/17 and K/17². Both T'/17 and
V'/17 are units. Hensel lifting their two roots gives four
x classes modulo 17^3. At 19 both T' and V'/19 are units,
while V' itself has valuation one. Lift both signs for
V'/19 modulo 19^3 and both T' signs modulo 19^4, to obtain
four x classes modulo 19^4. Squaring a multiple of 19
specified modulo 19^4 determines its square modulo 19^5.
The replay checks all four inverse classes in each chart
by direct substitution into the two original Laurent
expressions. Thus no parity or chart direction is dropped.

Each sector has sixteen joint classes at 17 and 19 and
two ternary classes. The total is 320 disjoint classes
in the exact original integer interval for x. Two different
CRT and endpoint enumerators agree on all 16,231 addresses.
For each, authentic e=17x is tested against N independently
by Euclidean remainder and gcd. No e divides N. In 278
cases gcd(N,e)>17, so a nonunit test alone would not have
given the conclusion. The omitted-address control reduces
the exact ledger by one and recovers the omitted address
and its nonzero stock remainder digest.

The exact counts for the neighboring ternary thresholds
s=1576,1577,1578 are 48709,16231,5409. Only the chosen
s>=1577 domain has a full stock check. If the gap digits
are discarded and only the relaxed valuation floors
v17(Delta)>=4 and v19(Delta)>=3 are imposed at s>=1577,
the count is 9,964,222. This is a projected control rather
than a stock count.

## The earlier deeper control is not an original point

Reconstruct its actual offset in the genuine real cut
intersection using the same CRT and inclusive lower endpoint
as #3508. The replay matches the exact offset SHA and finds
v3(Delta)=0. It also checks directly by integer square root
that all four literal radicands T_*²+Delta, V_*²+Delta,
L_*²-Delta and M_*²-Delta are nonsquares. The earlier two
distinct primes were an exact finite 17/19 residue control,
even inside the actual real height box. Integer axes and
an original quotient cannot follow from that control.

## Offline replay

Fetch the immutable files in sources.json and verify their
hashes. Put the five input data aliases in INPUTS. Run

    python3 -I -B replay.py INPUTS PHASE.py RECTANGLE.py OUTSIDE17.py ODD_BOUND.json JOINT.py JOINT_RECEIPT.json

and compare the exact stdout bytes to receipt.json. The
script uses only Python's standard library. The outside17
predecessor also restores both original receiver anchors,
both norms, heads, 49 exact valuations, 42 inert conditions
and both genuine f36 depth-three quotient controls.
