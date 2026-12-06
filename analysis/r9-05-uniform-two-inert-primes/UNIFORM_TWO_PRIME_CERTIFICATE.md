# Arbitrary two-prime certificates cannot certify an original counterexample

## Exact statement

For every ordinary integer n>1 and every set P of at most two distinct primes
p=3 mod4, it is impossible that every active original residual is certified bad
by Q4 or by an odd valuation at some p in P.

Equivalently,

\[
 \boxed{\forall n>1\ \forall P,\ |P|\le2:
 \exists(c,d)\in D(n),\quad \neg B_P(n-3^c-5^d).}
\tag{1}
\]

The prime values are completely unbounded and may be selected after n. Q4 is
allowed as a free additional channel at any valuation depth. A true original
counterexample, if one exists, therefore needs at least three distinct explicit
inert-prime witnesses in every such complete certificate, even with Q4 available.

This is not a proof of original representability: the row surviving P may fail
at primes outside P. The result closes a complete, unbounded support-cardinality
class of potential full certificates.

The unbounded proof covers n>=3126 by two elementary arguments below. A separate
finite base certificate gives original representations for2<=n<=3125. That base
is inherited in scale and used only to close the finite initial interval; it is
not presented as the source of unbounded progress.

## 1. At most two primes excluding3 cannot cover three actual Q4-safe rows

For n>=128 use the following three distinct original numerical shifts according
to n modulo8:

| n mod8 | Three shifts |
|---:|---|
|0|6,14,86|
|1|4,8,28|
|2|8,32,128|
|3|2,6,10|
|4|2,10,26|
|5|4,8,28|
|6|4,28,52|
|7|2,6,10|

Every displayed shift is an actual `3^c+5^d`. Each residual is either1 modulo4
or2 modulo8, hence Q4-safe. It is positive: all shifts are at most128, and a
zero residual would contradict those specified nonzero congruences.

Every difference between two shifts within one triple factors entirely over
{2,3,5}. Thus an inert prime p>3 cannot divide two residuals in the same triple:
otherwise it would divide their difference. At most two such primes can cover
at most two of the three rows. Therefore any complete certificate with at most
two inert primes must contain3.

This is a same-n pigeonhole argument. It neither treats repeated labels as extra
rows nor replaces actual activation by a modular existence assertion.

## 2. The case P subset {3,q}, q>3 arbitrary

Let S be all40 distinct original shifts at most3126, retaining41 labels because
28 occurs at both(1,2) and(3,0). For each residue r modulo864=32*27, retain the
shifts s in S for which

\[
 (r-s)\bmod32\in\{1,2,4,5,8,9,10,13,17,18,20,21,25,26,29\},
\tag{2}
\]

and

\[
 (r-s)\bmod27\in\{x:3\nmid x\}\cup\{9,18\}.
\tag{3}
\]

Call this nonempty set S_r. Condition(2) means that the residual has v2 at most3
and odd part1 modulo4. Condition(3) means v3 is0 or2. Both statements are exact
for every ordinary n=r modulo864, not only for the representative r.

The independent finite residue verifier calculates

\[
 G_r=\gcd\{s-s_0:s\in S_r\},\qquad s_0=\min S_r,
\]

and certifies the following complete result for all864 residue classes:

| G_r | Number of classes |
|---:|---:|
|2|408|
|4|414|
|6|8|
|12|2|
|24|32|

In particular every S_r has at least two distinct shifts, and no inert prime
q>3 divides G_r.

Take any n>=3126 and r=n modulo864. All rows in S_r are active, positive,
Q4-safe, and have even3 valuation. If a single further inert prime q>3 covered
all of them, q would divide every residual n-s and therefore every difference
s-s0. This would force q to divide G_r, a contradiction. Thus no palette
contained in{3,q} can certify the complete original menu.

Together with Section1, this proves(1) for every n>=3126, uniformly over the
unbounded choice of primes P.

## 3. Actual arithmetic controls

Deleting shift3126 from this particular bounded-valuation residue certificate
leaves a genuine gap at r=842 modulo864. The remaining retained shifts are

\[
 S_{842}^{<3126}=\{6,34,706\},\qquad G_{842}^{<3126}=28.
\]

The same ordinary integer n=6026 satisfies n=842 modulo864 and n=6 modulo7,
so all three residuals are divisible by7. This is an actual simultaneous failure
of the proposed q-unit escape if that last row is omitted.

It is not an original counterexample. Indeed

\[
 6026=64^2+36^2+3^2+5^4
\]

uses shift634, whose residual has v2=4, outside the bounded robust cap in(2).
Also

\[
 6026=20^2+50^2+3^0+5^5
\]

uses the added shift3126. These controls distinguish an incomplete finite row
certificate from the complete original problem.

At n=28, both original labels(1,2) and(3,0) give zero success. They are retained
in the source menu and never counted as two distinct arithmetic residuals.

## 4. Separate finite base and replay

The replay constructs explicit original witnesses for every n from2 to3125 by
enumerating nonnegative square pairs, then verifies each exact identity. All3124
integers appear exactly once. This is the finite base for the final all-n form
of(1); the unbounded proof is Sections1-2.

Shortest independent proof check:

```
python3 -O -B verify_two_prime_linear_certificate.py
```

It consumes `two_prime_linear_certificate.json`, checking864 integer Bezout
identities and the3124 already supplied finite-base identities. It does not run
the gcd producer or a two-square search. A full regeneration is available with
`python3 -O -B uniform_two_prime.py` followed by
`python3 -B build_two_prime_linear_certificate.py`.

The regeneration script imports no finite-palette producer functions. It independently
generates every original shift at most3126 and all labels; checks each triple's
congruences and literal prime factors; verifies all864 gcds using literal sets
modulo32 and27; checks the actual omission control; and checks the separate
finite base. No optimizer-sensitive `assert` is used.

The JSON output stores every finite base witness and every residue's actual
safe-shift set, so another implementation can verify the arithmetic without
sharing either generator or primality/valuation code. The short verifier checks
integer linear combinations of shift differences equal to `2^alpha 3^beta`,
rather than recomputing the producer's gcds.

The integrality check is necessary. At residue842, using shifts6 and34, the
fake coefficient1/14 would give `(34-6)/14=2` and incorrectly eliminate7.
The actual n=6026 has both residuals divisible by7. The verifier rejects that
rational relaxation as well as a changed coefficient, a missing residue and a
negative original exponent, including under Python optimization.

No historical-first or repository-wide optimality claim is made. The value3126
is a sufficient threshold for this explicit certificate, not a claimed smallest
threshold for the unrestricted original local condition.
