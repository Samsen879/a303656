# D13 mandatory sharing of a high factor at a common physical point

This is a multiplicative matching restriction for the original
receiver 1694572635. It composes the exact native rectangles
of #3479 only at one common original signed physical point.
It retains the #3469 phases F=f34 at tau=3124 and G=f36 at
tau=19486. A plus or minus axis alone has no matching claim.

## Exact product after removing the known ternary depth

Use the primitive plus factors A_-,A_+,B_-,B_+ from #3479.
The first two are the low factors, the last two the high
factors. If k_s is the original anchor coefficient, set
z=k on F or z=13e on G and delta=1 or 13 respectively.
The positive stock rectangle removes c=gcd(z/delta,k_s).
Then

    X=A_-*A_+=(z²-k_s²)/c²,
    delta²*Delta=3^6248*X*B_-*B_+.

The original stock has no factor of 3. B_- and B_+ are
3-units, and the inherited phase gives s=v3(X)>=1.
Write X0=|X|/3^s.

For the original normalized signed minus coordinate q, write

    q=C*u,   qs=C*v,   a0=C*u*v*d,   gcd(u,v)=1.

Here qs is the positive anchor coordinate, a0=52A/g,
and C>0. The two low factors are u-v,u+v. The two high
factors are D_-=g*C-d and D_+=g*C+d. The second exact
factor product is

    4*Delta=-(u-v)*(u+v)*D_-*D_+.

The q normalization gives q=qs=2 mod 3, while a0 is a
3-unit. In the exact difference identity

    4*Delta*q²*qs²=(q²-qs²)*(a0²-g²*q²*qs²)

the second factor and q+qs are 3-units. Therefore
v3(u-v)=v3(q-qs)=6248+s. The three other minus factors
are 3-units. Removing that power on both sides gives

    delta² * |(u-v)/3^(6248+s)| * |u+v| * |D_-| * |D_+|
        = 4 * X0 * |B_-| * |B_+|.

This step uses equality of the two literal original signed
differences from one point.

## The physical intervals force three separate sources

Let Q_min,Q_max be the minimum and maximum magnitudes from
the two original signed q intervals in #3469. Their endpoints
come from the original L cut, with the stated integer-root
floor and ceiling rules. The replay verifies

    4*qs < 3*Q_min,    g*Q_max < a0/qs.

The ratio of magnitudes |u+v|/|u-v| equals
|q+qs|/|q-qs|. For either sign of q this is at least
(Q_min-qs)/(Q_min+qs). Thus

    |u+v| >= ceil(3^6249*(Q_min-qs)/(Q_min+qs)).

Also |d|=a0*C/(|q|*qs) and |q|<=Q_max. Hence |d|>g*C and

    |D_-|,|D_+| >= ceil((a0/qs-g*Q_max)/Q_max).

These are respectively 9902-bit and 35835-bit lower bounds
on the actual inputs. Neither relies on a sign choice
between the two original q intervals.

For each stock let Z be the maximum of |z²-ks²| at the
inclusive endpoints of its physical coefficient interval.
The function is monotone in the squared positive variable,
so these are exact maxima. The entire low plus product,
even granting it the factor 4, has budget

    4*X0 <= 4*floor(Z/3) = low.

This is a 5099-bit integer on F and a 5098-bit integer on G.
Each of the three lower bounds is strictly above that entire
budget. The inequalities are integer comparisons in the
receipt. They hold for all remaining ternary depths, with
no search.

## Consequence for exact multiplicative matching

In any multiplicative matching of the displayed integer
identity, regard the four normalized minus factors and
delta² as sources. Their matched pieces multiply into
4*X0 and the two high plus factors. Such a matching
exists at the level of prime multiplicity by the equality
of integer products even when some factors share primes.
The capacity statement applies to every matching.

Each of |u+v|, |D_-| and |D_+| must contribute a factor
greater than one to the high plus pair. A single source
could send portions to both high factors, but three sources
cannot occupy two factors without sharing. Consequently an
exact matching in which each high plus factor receives
from at most one normalized minus factor is impossible.
This also rules out one-to-one whole-factor matchings.

The result has a direct divisibility form. For each of
the three sources f, the integer

    f / gcd(f,4*X0)

must divide |B_-*B_+|. This is only the unavoidable residual
for that source. The three low shares together divide 4*X0,
so their *combined* high load is at least the ceiling of
their product divided by low. A matching must obey the
shared budget rather than granting each source a fresh
copy of the entire low product. Exact lower-bound integers
are fingerprinted in the receipt:

| Stock | High load from u+v | High load from each D | Combined high load from those three |
|---|---:|---:|---:|
| F | 4804 bits | 30737 bits | 76473 bits |
| G | 4805 bits | 30738 bits | 76474 bits |

These are bit lengths of the certified lower bounds.
The largest high piece of each row is at least the
ceiling of the square root of its high lower bound.
Consequently one high plus slot contains two pieces from
distinct sources of at least 2402-bit size on F or
2403-bit size on G, with at least one piece of 15369-bit
size. They are pieces of a matching with multiplicity.
They need not be coprime.

This proves mandatory sharing. It does not select which
high slot shares or specify a unique prime allocation.
The partner stocks W2 and W4 remain separate. No W
factorization or extra cross-owner assumption enters
this proof.

## Native controls and replay

The checker first calls the exact #3479 replay. That
preserves both original seven-row receivers, the signed
cuts and the genuine stock quotient k=N/e controls.
It then reconstructs both positive physical plus controls
and the independent physical minus-axis control with
their entire signed products. The former differences
have v3=6249, while the latter has v3=1. They are
therefore rejected as compositions despite individually
true owner identities and physical cuts. No control
is represented as a common original point.

The source pins for the five original inputs and both
preceding replays are in sources.json.

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase.py /path/to/rectangle.py | cmp receipt.json -

This is a source-only replay of exact endpoint comparisons
and integer identities. It involves no denominator or
depth search, no new genus-two coset claim and no GitHub
write.
