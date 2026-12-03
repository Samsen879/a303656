# Fixed-U D13 (951473,17) across j=1 through j=8

The eight original signed keys (j,951473,17) are excluded for
receiver 1694572635 in the fixed-U low-s qp3 positive-R, negative-L,
high-t branch. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d.
The (951473,1) key was used for arithmetic ranking only.

## Ranking and phase-to-source implication

The shortlist is ranked by the union of omitted pair-stock terms
across all eight phases, after authentic unit-interval inheritance.

| Signed key | Unique uncovered pair terms | Singleton bands at j=1 / each j>=2 |
| --- | ---: | ---: |
| (951473,17) | 1,447,779 | 0 / 0 |
| (951473,1) | 1,447,779 | 0 / 0 |
| (633313,17) | 7,447,279 | 1 / 1 |
| (279089,17) | 10,884,305 | 0 / 0 |
| (1155169,1) | 10,941,874 | 0 / 0 |
| (222241,1) | 30,247,667 | 16 / 8 |

A singleton is a separate allocation. The corresponding pair
count gives no coverage of it. The selected key is tied for
the shortest complete pair plan and has no singleton branch.

At any common state modulo 323, two native keys with the same
phase j and equal normalized residues

    phi/E mod 32, rho_phi/E mod 27

have the same native product u modulo W=279072. Indeed,
u=e/E satisfies the first normalized residue modulo 32, the
archived state modulo 323, and
u=(rho_phi/E)*(1+3^(2*j)) modulo 27. These three moduli are
coprime and multiply to W. For a pair whose original owned
factor moduli divide W, the product has the same projected
factor-slot constraints in the two keys. Transfer of an actual
unit interval separately requires matching stock ownership,
matching residue and inclusive endpoint containment.

For (951473,17) and source (1260097,1), the normalized values
are [1,7]. Thus u is 16 mod 27 at j=1 and 7 mod 27 for
j>=2, with e=17 mod 32 in the target. The checker authenticates
the shallow table independently and verifies every original
archived count, orientation digest and signed endpoint. The
six live states 58, 77, 96, 210, 229 and 248 each have both
(31,33) and (33,31) directions. In particular, states 58 and
248 require source-specific stock coverage as they are outside
the smaller signature's live state set.

The denominator is E=42062010110491686169620305133262001.
The inclusive u=e/E endpoints are
[143890910056347081335826,146985479413395755500363].
The exact stock containment matches cover 905,914 smaller
terms at j=1 and 905,913 at each deeper phase. The remaining
eight disjoint stock jobs are the union of all residual gaps.
The two owner-31 first-gap numerical pairs are checked in actual
native j=1 and j=2 bands of the target, with nonzero N mod e.
Both witness that residue alignment alone gives insufficient
coverage past the older stock endpoint.

## Native order certificate

The source archive certifies that each prime factor of the
original residual stocks is at least B=296728550909. A composite
integer v<2*B is coprime to either stock, since a stock prime
dividing a composite v would give v>=2*B. Each of the 1,447,779
new terms lies between B and 383386815361, strictly below 2*B.
The checker asserts this premise on every job. This premise
must be established anew when transferring the composite
coprimality argument to different ranges.

An ordinary Eratosthenes table up to 619182 supplies the
50,554 possible small prime divisors. For each short progression
tile a prime l either divides the stride or marks a single
index class -first/stride mod l. Removing those classes
for l<=sqrt(last) is exact because all terms exceed the table cap.
Even/odd retiling reproduces the entire surviving prime list.
It has 183,149 primes across the eight jobs.

The authentic block-31 and block-33 stocks divide
3^5168-1 and 3^8208-1, respectively. Each surviving prime is
tested at its own stock's power modulus. No prime passes.
For every tile, gcd of the prime product with the exact
power modulus reproduces the modular-power exception list.
Gcd with the actual stock independently gives 1.
The composite lemma then gives unit gcd for every entire
tile in the native progression. No original divisor e|N
survives. The code preserves the physical band, actual N,
literal quotient and both signed square equations on the
fallback for any genuine stock hit.

Removing each job's last tile reproduces exact target gaps.
For owner-31 residue 155041, it reopens j=2 through j=8 only.
For owner-31 residue 248065, it reopens j=1 only.
Each owner-33 omission reopens all eight keyed phases.
No broad signed phase is certified by a partial coverage fold.

The cold replay reproduced the complete receipt byte for byte
in 9.259 seconds under a 40-second wall guard and a 384 MiB
virtual address cap. The fixed 592-key ledger now has
147 nonempty exclusions, 40 empty keys and 405 open keys.

## Reproduce

Keep this directory beside the [#3181 exact proof folder](https://github.com/Samsen879/a303656/commit/6c07e54ac59c8e52439947b3f3e08d4499cdbbc1), named D13_qp3_1260097_sign1,
D13_qp3_1260097_sign17, D13_qp3_1268081_phase_transfer,
D13_qp3_j8_one_key, D13_qp3_j8_55777_stream and
D13_qp3_lower_phase_transfer. The latter contains the
native input manifest. All source receipts, exact owner stocks,
original scope and receiver readers are pinned by the replay.
Only Python 3.11+ and its standard library are needed.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --verify-stock --compare receipt.json >/dev/null
```

The first command after the checksum verification performs
arithmetic ranking and coverage proof only. The complete
command adds the bounded exact sieve, products and omissions.
