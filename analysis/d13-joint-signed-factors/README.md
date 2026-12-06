# Native D13 signed-factor loads across the two stock coordinates

This extends the literal coefficient interface in #3469 for
receiver 1694572635. It applies to original physical axes in the
inherited large-prime, single-loss 11305 phase. The two surviving
stock phases are F=f34 with tau=3124 and G=f36 with tau=19486.
The separate E2 and E4 W stocks stay separate throughout.

## The two factor alphabets

Use g=3^22610, F=f34, G=f36, S=g*F*G*N, and the literal N/e=k.
Let ks=t_*/(3^3124 G) be the original F-anchor coefficient.
For the proposed physical axes put z=k on F and z=13e on G.
Write J=13*3^16362*F*N. The two signed root identities are

    T_* * ks = 3^3124 (G*ks²-J),
    V_* * ks = 3^3124 (G*ks²+J).

The corresponding candidate V is always 3^3124*(G*z²+J)/z.
The corresponding T is 3^3124*(G*z²-J)/z on F and its negative
on G. Keep that physical sign when interpreting the candidate.

For the signed R8 coordinate q, choose auxiliary roots lambda,
mu of L'^2,M'^2 that are both 1 mod 3. Let a0=52A/g, and let
qs denote the same normalized coordinate on the literal
anchor. Then q=(mu-lambda)/g, q|a0, and

    g*q²-a0=-2*q*lambda,    g*q²+a0=2*q*mu.

In each following list the slots are numbered 0 through 3:

    z slots = (z-ks, z+ks, G*z*ks-J, G*z*ks+J)
    q slots = (q-qs, q+qs, g*q*qs-a0, g*q*qs+a0)

The common signed difference gives the two exact products

    Delta*z²*ks² = 3^6248 * product(z slots),
    4*Delta*q²*qs² = -product(q slots).

These compare the two coordinates at the same signed Delta.
The prior exact ternary identity still holds:
s=v3(z²-ks²)=v3(Delta)-6248 and v3(q-qs)=6248+s.
The entire 3^s load on the two low z slots is in one of
them, while the ternary q load is in q-qs.

## Where each actual retained prime power must go

Let d_T,d_V be the retained positive cofactors of the
respective good ordinate stocks. The W cofactor is d_W on
the chosen line, using L on E2 and M on E4. Let p^a be one
of their prime powers. All unit premises below follow from
the six exact gcds in the receipt. In particular every such
p is odd and prime to the explicit coefficient denominators,
since z divides 13N and q divides a0.

For T or V put eta=+1 or -1, respectively. Retention gives

    G*z² = eta*J = G*ks²  mod p^a.

The sign epsilon for z=epsilon*ks mod p^a is unique.
The p^a divides that low z slot and the high z slot
G*z*ks-epsilon*eta*J. On the q side all four residues
for a zero slot are distinct mod p. The only possible
cross collision would require g*qs²=±a0 mod p. At the
anchor these two differences are 2*qs*L_* and 2*qs*M_*,
and p is prime to both. Thus the whole p^(2a) from
retained T or V must be carried by exactly one q slot.

For W on E2 or E4 put eta=+1 or -1, respectively. Retention
now gives

    g*q² = eta*a0 = g*qs²  mod p^a.

Again the sign epsilon for q=epsilon*qs mod p^a is unique.
The p^a divides that low q slot and the high q slot
g*q*qs-epsilon*eta*a0. On the z side, the four residues
for a zero slot are distinct because p does not divide
G*ks²±J, as witnessed by the anchor T and V identities.
Thus a single z slot carries the entire p^(2a).

This is a cross-divisibility condition on an original packet,
without a factorization requirement for checking a proposed
allocation. For example, gcd(d_T*d_V,z-ks) and
gcd(d_T*d_V,z+ks) recover the exact two signed low loads.
Gcds of d_W² against the four z slots recover four pairwise
coprime square loads whose product must be d_W². Interchanging
q and z gives the TV square loads. Each declared slot receives
the indicated product of all contributions, including the
specified powers of three, so its exact endpoint magnitude
bounds that product. No argument combines W2 and W4 here.

In particular d_T*d_V divides z²-ks². The exact native
height bounds for d_T*d_V have 5097 bits on F and 5096 on G
after the mandatory ternary factor. The largest possible
single retained W prime power is at most the integer square
root of the largest absolute z slot. Both exact bounds have
35404 bits, strictly below the previous 37376-bit
prime-power bound on the q side. These are necessary capacity
bounds for literal retained divisors. They do not establish
that any divisor lies in the newly rejected size region.

## A complete additional lower-depth exclusion

The four actual simple T,V primes are

    T: 101, 131, 139           V: 9187

and R0=16895894383 is their product. The replay certifies
exact ownership, depth one and good reduction on both native
curves. In the inherited large-prime range ell exceeds 9187.
The finite group orders are divisible by four and strictly
less than 4p by Hasse, so each named p survives. The prime
is also distinct from ell. This gives R0|z²-ks² on either
phase.

Take only one depth for each branch. It is the least s0 for
which R0*3^s0 exceeds the corresponding *original* coefficient
interval width. The tested variable is k for F and e for G,
with z=k or z=13e as above. There are exactly 32 CRT sign
classes from the four primes and 3^s0, and one or zero
interval representatives per class. The Hensel signs are
calculated for the actual ks and converted to the actual
variable, including inverse 13 on G. Both directed endpoints
are inclusive. All finite candidates must divide N.

| Stock | s0 | Ternary-only addresses | Joint candidates | Divisors of N |
|---|---:|---:|---:|---:|
| F | 1584 | 19530643165 | 18 | 0 |
| G | 1581 | 13636168019 | 11 | 0 |

The receipt records the sign tuple, exact integer digest and
nonzero remainder digest of every joint candidate. The two
ternary-only counts use a closed floor/ceiling formula. No
address scan produced them.

Thus the full scoped F branch is excluded at v3(Delta)>=7832,
and the G branch at v3(Delta)>=7829. Relative to #3469 this
adds exactly the layers 7832 through 7852 on F, and 7829
through 7849 on G. It also gives v3(h)<=1582 and <=1579,
respectively, for the normalized genuine packet Delta=C*D²*h.
No assertion across the remaining lower depths follows.

## Native controls and replay

The checker reuses the SHA-pinned #3469 reconstruction,
including both original anchors, Gaussian norms, heads,
physical endpoints and both actual stock controls with k=N/e.
It checks W2 and W4 separately. Four explicit modulo-p²
controls use the actual interval coordinates and genuine
owner primes 244843 (W2), 10477 (W4), 101 (T), and 9187 (V).
For each, the paired slots agree with the signed equations
and the reciprocal slot receives p². A single p-digit mutation
leaves its first-level sign unchanged and removes the square
load. The modular controls do not divide the actual stock
or a0 and are not original integer axes.

Use the exact local paths, public commits and SHA values in
sources.json. With the five original inputs grouped under
one root and the pinned phase-interface source to hand:

    set -o pipefail
    sha256sum -c SHA256SUMS
    python3 -I -B replay.py /path/to/inputs /path/to/phase-replay.py | cmp receipt.json -

The saved checker was independently replayed using the
original public bytes and verified physical endpoint inputs.
This is a source-only package, with no new genus-two
synchronization claim and no GitHub write.
