# Transfer proof

## Signed height and factor orientation

Fix the original receiver and the exact original equations
```text
e divides N, k=N/e, d=He, t=gk,
L^2=sigma-(gk-13He)^2, M^2=L^2+52A.
```
For key ((s,phi)), write (E=Fs), (e=Eu).
The certified inclusive height forces
(l_s=ceil(E_L/E) <= u <= h_s=floor(E_U/E)).
The inherited Hensel roots give the same original signed classes
```text
u ≡ phi E^(-1) (mod 32),
u ≡ rho_phi (1+3^18) E^(-1) (mod 3^19).
```
Indeed (gk=0) at this precision, (sigma=1) mod 3 and the root
squares to (sigma/(13H)^2).
Squaring the lift changes the radicand by
(-2sigma 3^{18}), equal to (3^{18}) mod (3^{19}).
The same-sign solution is unique because the sum of two roots of
the same nonzero class mod 3 is a unit.

The pinned residual-prime floor is (B=296728550909).
The checks (Fs<E_L) and (FB^3>E_U) imply one or two residual
prime factors counted with multiplicity. For each true prime
(p) in block (i), put (O_i=ord_p(3)) and
(ell_i=B+(1-B mod O_i)), where the final operation means
the least nonnegative residue of (1-B) mod (O_i).
Then (p >= ell_i). For a pair ordered by actual sizes (x <= y),
with (x) in (i) and (y) in (k),
```text
x <= min(floor(sqrt(h_s)), floor(h_s/ell_k)),
y <= floor(h_s/ell_i).
```
A singleton has cap (h_s). Both orientations of distinct blocks
are checked. A repeated block is tested with both role bounds.

## Order and 2-adic implications

For each stock (D_i) the replay checks (3^{O_i}=1 mod D_i) and
(gcd(3^{O_i/q}-1,D_i)=1) for each prime (q dividing O_i).
These force exact order modulo every prime divisor of (D_i).
All six orders have (v_2(O_i)=4). Outside block 31 they are
multiples of 9, so (p ≡ 1 mod 12). Quadratic reciprocity gives
((3/p)=1) and Euler's criterion then gives (2O_i divides p-1).
Thus non-31 primes are (1) mod 9 and (1) mod 32.

For block 31, (O_{31}=16*323). Its primes are (1) mod 4,
so ((3/p)=(p/3)). Exact order and Euler's criterion show
(p ≡ 1) mod 32 for (p ≡ 1) mod 3 and (p ≡ 17)
mod 32 for (p ≡ 2) mod 3. In the second case, if (p)
were (1) mod 32 then (O_31 divides (p-1)/2), a contradiction.

## Full-subset coverage

A full certified progression with unit product modulo (D_i)
contains no multiple of any prime of (D_i). This statement
holds irrespective of the original factor ordering or key.
For a new orientation it suffices to prove its eligible prime
set is a subset of that progression.

- **Block 30.** The pure class is (p=1 mod 5472). Its first
  certified address is the first such integer at least (B).
  The orientation is caught whenever its cap is at most
  373968203825665. The final block-30 receipt binds the full fold
  to the original public stock through its modulus digest.
- **Block 31.** A singleton or pair with precisely one 31 prime
  inherits the (u) classes mod 9 and mod 32 for that prime,
  since any partner is (1) at both levels. For
  ((u mod 9,u mod 32)=(5,17)), the additional order class
  (1 mod 323) gives (p=56849 mod 93024).
  The certified progression runs from its first address at least
  (B) through 373968869086193. A pair of two 31 primes needs a
  separate argument.
- **Block 33.** All its primes are (1 mod 16416). If a partner
  has order divisible by 17, or if the prime is a singleton,
  (p=u mod 17). For any covered (r=u mod 17), the exact CRT
  progression starts at its first address at least (B).
  The orientation is caught if its cap fits the lane's literal
  inclusive end. The replay verifies each complete lane partition,
  its exact endpoints, and the aggregate gcd against the stock.

These are sufficient coverage criteria. A larger cap or an address
outside the selected residue leaves that orientation open in this
certificate. No interpolation product is recomputed.

## Exact 74-key count

The authenticated projection stores disjoint bands indexed by
(u mod 323). Their base also fixes the original residue mod 32.
Merge with the exact original class mod (3^{19}). The stride is
(32*323*3^19=12013134522912). For each band, a singleton
label is allowed only if (u=1 mod O_i) and (u >= ell_i).
A paired label needs (u=1 mod gcd(O_i,O_k)) and
(u >= ell_i*ell_k). The replay reconstructs the archived band
labels, lower bounds and original ranks independently by CRT.
All active intervals within a band have one upper endpoint, so their
union count is the maximum of their individual counts. It remains
the maximum after discarding caught orientations. Summing over the
disjoint bands gives the exact necessary projection count used here.
If this count is zero, no original divisor can satisfy the two square
conditions. A nonzero count preserves the division, height and
two exact square tests as obligations for any candidate.

## Product control and singleton separation

At (633313,17), the surviving two-factor allocation is (31,31)
and (u=5 mod 9, u=17 mod 32). The unordered mod-9 classes are
({1,5},{4,8},{7,2}). The first pair contains a prime in the
old covered class (56849 mod 93024) and its cap fits the cover.
This leaves four disjoint classes for the smaller prime (x):

| (x mod 93024) | first (x >= B) | inclusive upper cap | addresses |
|---:|---:|---:|---:|
| 25841 | 296728632209 | 469922510755 | 1861820 |
| 31009 | 296728637377 | 469922510755 | 1861820 |
| 62017 | 296728575361 | 469922510755 | 1861820 |
| 87857 | 296728601201 | 469922510755 | 1861820 |

There are 7,447,280 possible addresses for (x), down from
11,170,920 before the old class was transferred. There is at most
one (y) for each (x). It has (y=1 mod 323) and its other
two CRT classes are obtained by multiplying the signed (u)
classes by (x^{-1}). The cofactor height width is at most
15,668,194,388, less than the resulting stride.
The mod-32 product excludes (x=y) on this key.

The singleton has (u) itself prime in block 31. It has no
smaller-factor cap. The single original congruence (u=1 mod 323)
and the two signed congruences give the one AP recorded in
`scope.json`. Its 387,009,786 addresses are an upper bound before
stock divisibility and the remaining exact tests. This is a
separate structural branch from the paired factor control.
