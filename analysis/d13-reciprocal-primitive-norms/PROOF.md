# Coprime primitive norms give a cross-family D=13 certificate

## Two residue tests equivalent to the fixed energy

Use the native constants B=3^92378, g=3^22610, A=(B−g)/2 and S=(B+g)/2. In particular gcd(A,S)=g and A²−S²=−Bg. Let a,b,d,t be any positive literal stock axes with ab=A and dt=S. Write

    h+=gcd(b,t),        (v,u)=(b/h+,t/h+),
    h−=gcd(a,d),        (w,c)=(a/h−,d/h−),
    m+=u²+v²,           m−=c²+w².

These are the primitive norms of the two reciprocal directions t/b and d/a=S/(A(t/b)). They can be computed from a proposed rational direction without factoring either large norm. The already selected ternary member of a 3-free family supplies t/b. Both scales are powers of three, and in fact h+ h− divides g because that product divides both original axis products.

Here the two moduli are automatically coprime. Indeed, modulo m+,

    b²(a²+d²) = A² + h+² v² d²
               = A² − h+² u² d² = A²−S² = −Bg.

The congruences use u²+v²=0 modulo m+. Also b is a unit modulo m+. Its unit part v is coprime to the primitive norm, and 3 never divides the sum of the squares of a primitive pair. The right side is a signed pure power of three. Therefore gcd(m+,a²+d²)=1 and gcd(m+,m−)=1. Interchanging axes gives

    a²(b²+t²)=−Bg mod m−,

with a a unit modulo m−.

At fixed U the two reciprocal tests are

    26U b² + 169Bg = 0 mod m+,
    26U a² + Bg    = 0 mod m−.

Each is exactly the fixed-trace congruence at its modulus because b²+t² vanishes modulo m+ and a²+d² vanishes modulo m−. More precisely their left sides reduce to b²D and a²D, respectively, for

    D=26U−[169(a²+d²)+b²+t²].

The two unit multipliers and the coprimality imply that passing both tests is equivalent to m+ m− dividing D.

The original Cauchy identity gives the decisive size comparison:

    (b²+t²)(a²+d²) >= (ab+dt)²=B²,
    m+ m− >= (B/g)² > 26(Vmax−B).

Here Vmax=floor(sqrt(2B²+25)), and the strict inequality uses the actual source integers. Even just the two signed endpoint boxes at fixed U suffice for the comparison. If L=b−13a and T=t−13d, each square is at most 26(U−B) in that box. Since D=26(U−B)−L²−T², its absolute value is at most 26(U−B). Thus both reciprocal tests together force D=0. The converse is immediate. This is an exact replacement for the fixed-energy gate on the stated literal signed stock domain. It retains the original orientation and e k=N as separate exact conditions.

A middle-plus phase fixes both scales from its owner exponents. Thus the two residue tests can also be evaluated from the two reduced directions and the prescribed scales. On the actual G phase of this certificate the scales are 1 and 3^13. No phase menu is needed. These statements are stronger than a one-sided discriminant square test, and they make no claim of a universal numerical speedup.

## An infinite cross-family quadratic obstruction

Every odd prime q dividing either primitive norm is 1 modulo 4. In either reciprocal congruence the right-hand side after moving the constant is a nonzero square at q, provided q is not 13. This follows from q!=3, −1 being a square there, and Bg=3^114988 being an exact square. The respective b or a multiplier is a unit and a square after squaring. Therefore every such q must see 26U as a nonzero square.

In particular, for a prime q=1 modulo 4 where 26U is a nonsquare or zero, both reduced direction cylinders with rho=t/b an actual unit and rho²=−1 modulo q are forbidden. This obstruction depends only on the direction address. It applies to the representative selected from any 3-free ternary family and excludes whole cylinders of such addresses before a phase or stock sweep. It does not assert infinitely many literal stock divisors.

Removing the known 13 factor from the first primitive norm gives a factorization-free preliminary test. Both remaining primitive moduli are odd in the original orientation. The two Jacobi symbols of 26U against them must both be +1. A positive aggregate can hide even multiplicity or cancellation of local obstructions. The replay includes an actual source control which passes both aggregate signs and still fails at the single prime 29. Here 29 has valuation one and its complementary quotient in the first norm has Jacobi symbol −1, proving actual cancellation. The exact pair of reciprocal congruences remains conclusive.

## Distinct actual receiver and controls

This replay uses the #2217 receiver with tag 3605247835 at immutable head 1d86172c73d27378b2fe492e37253ed31b9d05ba, frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d. This is a different receiver from the two #2339 anchors. It uses the original L>0>T sheet with label G and tau=22597. The literal source fixes d=3^13 d_*/5641553. The verifier reconstructs F,G and the true N, then checks d=3^13 G e, t=3^22597 F k and e k=N by exact division. It verifies the five source rows 73,29,5501,53,956353, the other exact valuation cells from the immutable source, all 42 inert conditions, the two heads, and both signed Gaussian norms.

For W=floor(sqrt(26(U−B)−1)) the original directed outer cuts here are 1<=L<=W and −W<=T<=−1. The corresponding b and t intervals use the increasing root inversions of b−13A/b and t−13S/t. Both directed endpoint roundings and the immediately exterior integers are checked exactly. All controls retain the original plus axes and phase, and reconstruct literal minus divisors. They meet both exact original endpoint windows, the orientation, both Gaussian norm products, ordinary height, both heads and all 42 inert conditions at their own receivers. Their own physical row profiles are recorded separately.

| Removed from a | Added to a | Own U tag | Obstructing q at the fixed target | Both aggregate Jacobi symbols |
| --- | --- | ---: | ---: | --- |
| 19, 103, 3079 | 647, 12853 | 2459397019 | 29 | +1, +1 |
| 5, 41, 738721 | 6481, 25309 | 2262672219 | 197 | −1, −1 |

These are exact reciprocal transfers with d,t and literal e k=N held fixed. They keep the anchor's ratio modulo 169 and its dyadic address. At q=29, the first control's ratio is 17, a root of −1, while 26U is 3 and is nonsquare. The other root is 12. The two cylinders at 12 and 17 are therefore excluded for this fixed U across all native direction families, even though the concrete control passes both Jacobi aggregates. The second control exercises an aggregate rejection as well. Neither control is a fixed-U witness. The pinned receiver succeeds at both exact reciprocal congruences.

## Offline replay

Run with Python's standard library and the single pinned immutable source from sources.json. The replay verifies the Git blob and SHA-256 of that file before running it. No allocation chart, phase window or other anchor file is used.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py LITERAL_2217.py | cmp - receipt.json
~~~
