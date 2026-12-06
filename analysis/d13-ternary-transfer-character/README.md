# Exact ternary character of cross-factor transfers

This is a support restriction at one common original signed
D13 point with receiver 1694572635. It applies to the
F=f34 phase tau=3124 and the G=f36 phase tau=19486 in the
inherited 11305 regime. It uses the two exact primitive
products of #3479 and retains the physical sign of each
factor. The obstruction also applies to matchings with
the high-factor sharing required by the preceding result.

## Normalize the common product and keep the source groups

Let s=v3(Delta)-6248>=1. From the primitive plus rectangle
write its low factors as A_-,A_+ and its high factors as

    B_-=delta*G*c-K*d0,   B_+=delta*G*c+K*d0,
    K=13*3^16362*F.

Here c,d0 are positive literal stock divisors, and a is the
positive rectangle numerator with w=a*c. The scale
delta is 1 on F and 13 on G. On the minus rectangle,
q=C*u, qs=C*v and a0=C*u*v*d with C,v positive and u,d
allowed to be signed. Its low factors are u-v,u+v and
its high factors are D_-=g*C-d, D_+=g*C+d with g=3^22610.

Let X0=|A_-*A_+|/3^s. The minus low group consists of
|u-v|/3^(6248+s), |u+v| and the scalar delta².
The minus high group consists of |D_-| and |D_+|.
On the plus side the low group has product 4*X0 and the
high group consists of |B_-| and |B_+|. These conventions
place both scalar factors explicitly. Removing the
known powers of 3 from the exact common signed Delta
identity makes these two full positive products equal.
All four groups are 3-units.

For any allocation of prime multiplicities in this exact
product equality, let U be the product sent from the
minus low group to the plus high group, and V the
product sent from the minus high group to the plus low
group. These products include repeated prime powers.
Put H_B=|B_-*B_+| and H_D=|D_-*D_+|. Conservation in the
high group gives the exact equality

    H_B*V = H_D*U.

This equality applies no matter how many source factors
share a high plus slot.

## The native signs give a ternary obstruction

The anchor satisfies T_*>0 and its actual t_* is below
the directed physical cut. On F the physical t' increases,
so z=k>ks and B_- is positive. On G instead
z=13*d'/(3^3124*G). Since d'=S/t'<d_*, this coefficient
is strictly below 13*d_* /(3^3124*G). The latter is the
zero threshold of B_- after multiplication by the
positive factor a*ks. Thus B_- is negative on G, while
B_+ is positive on both branches. Let sigma=+1 for F and
sigma=-1 for G.

On the minus side the exact signed q intervals satisfy
g*|q|<a0/qs. Since |d|=a0*C/(|q|*qs), this gives
|d|>g*C. The minus high factors have opposite real signs.
It follows that

    H_B = sigma*((delta*G*c)²-(K*d0)²),
    H_D = d²-(g*C)².

Every c,d0,d,delta,G is a 3-unit. The two correction
terms are divisible by 3^32724 and 3^45220 respectively.
The cross transfer ratio therefore satisfies

    U/V = sigma * (delta*G*c/d)²   mod 3^32724.

This is a necessary condition on the actual transfer
products. It gives the exact square-scaled residue of
the ratio, in addition to the mod-3 character. In
particular the product U*V is 1 mod 3 on F and 2 mod 3
on G. On G, every matching has an odd total multiplicity
of primes 2 mod 3 among the crossing pieces. On F an odd
total is excluded.

This closes the G support pattern in which every
crossing piece is a ternary square, and more generally
every pattern with square product of crossing pieces.
It allows the high-factor sharing of the previous
capacity result, so the obstruction is different from
whole-factor or one-to-one matching.

## The named owner primes at their minimum depths

For any prime p other than 3 the conservation equality
also gives

    v_p(U*V) = v_p(H_B)+v_p(H_D) mod 2.

Consider one of the simple, compulsory retained owner
primes at exact depth v_p(Delta)=2. At a T or V owner,
the plus rectangle places one copy in a low and one in a
high factor. The minus rectangle puts both copies in
one factor, by the opposite-coordinate square-load rule.
Thus v_p(H_B)=1 and v_p(H_D) is 0 or 2. At a W owner
the two roles are reversed. In either case this prime
contributes odd exponent to the product of crossing
pieces. Its position within a high factor is immaterial.

The four fixed native T,V primes 101,131,139,9187 have
aggregate character +1. The only two that are 2 mod 3
are 101 and 131. The fixed W prime 244843 on E2 or
10477 on E4 is 1 mod 3. Both may be counted only on a
common original point with both signed projections.
The replay checks their exact owners, multiplicity
one, good reduction for the relevant curve and all
needed opposite-rectangle units. Each survives the
large-prime loss because it is below that prime and the
finite reduction group has order below four times the
small prime.

Consequently, under the exact depth-2 hypothesis at
these specified primes, no G matching can obtain
its required nonsquare solely from those fixed owner
contributions. At least one prime outside that chosen
set, congruent to 2 mod 3, must occur to odd total
multiplicity among the crossing pieces. If an owner
depth rises above two, the baseline parity argument does
not specify its surplus contribution. The exact signed
ratio condition still applies.

## Native controls and replay

The pinned primitive-rectangle checker reconstructs both
complete receivers and all original endpoint and quotient
controls. On the genuine positive stock controls at
tau=3124 and 19486 the new checker verifies the respective
plus high signs (+,+) and (-,+), with both literal signed
cuts and k=N/e. The independent physical minus rectangle
has high signs opposite, as required. Their absolute
high product ratios give residues 1 and 2 modulo 3.
Using the raw signed product ratios instead would give
residue 2 on both controls. Thus the absolute-value
matching must use the original physical signs.

The checker verifies the full modular quotient at
3^32724 and also that these are independent controls.
The plus stock differences have v3=6249 while the
minus-axis difference has v3=1. No exact common
original Delta, surviving global point or genus-two
coset is claimed.

Use the five original input files and the two immutable
source predecessors listed in sources.json.

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase.py /path/to/rectangle.py | cmp receipt.json -

The checker is a small exact replay with no depth or
denominator search and no GitHub write.
