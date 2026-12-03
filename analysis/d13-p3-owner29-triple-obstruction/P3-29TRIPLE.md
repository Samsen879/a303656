# Original fixed-U j=9 p3 triple in owner 29

This receipt excludes the original fixed-$U$ branch
$F=p_3=55432752090077377$, $s=1893137$, owners $(29,29,29)$
and tag 17. It uses the inherited witness-to-quotient
implication, prime floor $B=296728550909$, and the same
original marked and unmarked stock. The obstruction occurs
at exact divisibility before the two integer-square tests.

## Original quotient and signed cuts

Write $E=Fs$ and $u=abc$ with primes $a\le b\le c$ from the
same reduced owner. Multiplicity is counted and the exact
requirement is $u\mid R_{29}$. With the actual reduced stocks
and unallocated markers, the source quotient is

$$
e=Eu,\qquad
k=f_{28}q p_2(P/s)
  \left(\prod_{i\ne29}R_i\right)(R_{29}/u).
$$

Multiplying by $e$ gives the original $ek=N$. In particular,
any repeated prime allocation consumes that many copies
from $R_{29}$.

For an exact quotient the two original physical cuts give

$$
\left[\lceil E_L/E\rceil,\lfloor E_U/E\rfloor\right]
 =
\left[\lceil N/(E K_U)\rceil,\lfloor N/(E K_L)\rfloor\right].
$$

The verifier reconstructs and checks both sides using the
original archive. The exact product interval is
$[57673312826820468473146934408069568,\,
58913655712437573600463301309502258]$.

The tag-17 depth-nine condition uses the original
$g=0\bmod3^{19}$ and $52A=0\bmod3^{19}$. The required lower
radicand residue $3^{18}$ and sign $e\bmod96=17$ give
$e=7745708849\bmod(32\cdot3^{19})$. The product $u$ has the
translated residue after division by $E$ modulo that modulus.
The true stock order 2448 of owner 29 gives $u=1\bmod2448$.
The verifier joins the two congruences and clips them against
both cuts. It checks the true neighboring product addresses.
The largest retained product is
$58913655712437573600462907977893473$.

## Smallest-factor obstruction with multiplicity

The reusable step is to sort the $m$ prime factors of an
allocated product $u\le U$ with multiplicity. Its smallest
factor $a$ satisfies $a^m\le u\le U$. When every factor is in
one owner block $R$, it also satisfies $a\mid R$ and the
owner-order congruence. The product of all projected smallest
factors can use a superset containing composite integers.
A unit gcd with $R$ rules out every genuine smallest factor,
including repeated factors in the original allocation.

Here the signed product upper bound gives
$a\le389109640394$ for $m=3$. The inherited floor and the
owner order give the inclusive smallest-factor progression

$$
a=296728552513+2448j,\qquad 0\le j<37737373 .
$$

The last address is 389109639169. The next address cube is
above the actual signed product upper bound. Any true
smallest prime would divide the exact progression product
and the authentic 1,013-bit reduced $R_{29}$.

The exact product has gcd 1 with that stock. One path reduces
the literal products of 73,706 consecutive half-open blocks.
The other path partitions indices into their seven residues
modulo 7 and reduces after each individual factor. Division
with remainder gives the exact count of every strided class,
including the shortened tail. The paths return the same
numeric residue. The proof uses integer arithmetic over the
actual stock modulus.

## Controls and scope

Omitting the actual final address changes the product
residue and violates coverage, even though the shortened
product still has gcd 1. Dropping the last contiguous block
also violates coverage. The original marker $q$ has
multiplicity exactly one in raw owner 29 and is a unit
against the reduced owner-29 stock. This checks the
distinction between the raw and reduced modulus and tests
multiplicity.

The previous literal projected prime triple is replayed in
both heights and with the actual tag-17 root. It fails
stock membership and $e\mid N$. The archived exact quotient
in phase $j=2$ is replayed separately and both original
integer-square tests fail there. The branch proof above
preserves the literal quotient requirement and rules out
the stock factor before any use of integer-square sufficiency.

This receipt covers exactly the declared branch. The
[archived caps](https://github.com/Samsen879/a303656/pull/2691)
and the [signed height handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
supply the pinned original source. The prime-floor products
remain inherited.

## Clean replay

Use Python 3.9 or newer with the standard library. In an
empty directory apply the exact predecessor files and this
patch. The replay compares the full receipt byte-for-byte.

~~~sh
git apply --include=check_high_s.py /path/to/D13-high-s-one-prime.patch
git apply --include=check_owner35.py /path/to/D13-high-s-owner35-tag17.patch
git apply --include=check_multiprime_allocation.py --include=MULTIPRIME.receipt.json \
  /path/to/D13-high-s-multiprime-allocation.patch
git apply /path/to/D13-multiprime-p3-29triple.patch
bash replay-p3-29triple.sh /path/to/order-caps.zip /path/to/handoff.json
~~~
