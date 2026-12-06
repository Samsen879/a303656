# Joint quadratic-character selectors: a native D13 transfer

Let M be a positive odd integer, coprime to b∏a_i. For each i, let z_i be a root of (z²−a_i)(z²−b)(z²−a_i b) modulo M, and put D_i=gcd(M,z_i²−a_i). Such roots always exist: at each prime p dividing M one of the three radicands is a square unit, so its square root lifts to the entire p-power by Hensel, and CRT combines the choices. One does not need the factors to be disjoint at b-split primes.

For a pattern ε of signs, let D_ε be the gcd of the D_i for plus positions and M/D_i for minus positions. Where (b/p)=−1, exactly one factor in each product can vanish modulo p. Hence it vanishes modulo the entire p-power; D_ε contains exactly the full prime-powers of the b-inert primes with (a_i/p)=ε_i. Thus (b/D_ε) is the sign of the sum of their valuations. A sign +1 may hide two or more local failures. Each selected inert valuation is even if and only if there are integers c,z with c²|D_ε and z²=b mod D_ε/c²: the necessity follows by removing the inert factors in even powers and taking a CRT square root on the remainder, and the converse follows modulo each inert prime.

For the all-plus pattern on F=Q(√a_1,…,√a_r) this identifies exactly the potential unramified local norm obstructions for rational M in F(√b)/F away from the excluded primes. At least one nontrivial base character gives residue degree two in the multiquadratic field, so reduction of the rational unit b is a square there. At completely split primes, the inert local norm test requires even valuation. This is a verification tool, not a fast full-modulus root finder, and not a claim about ramified places.

## Native D13 application

Original receiver tag 1694572635, C=σ+52A, signed T=t−13d. On the pinned f34, τ=4717 input, the normalized upper radicand M=(C−T²)/4 is positive and 146,419 bits. It is 17·53 modulo 53², with gcd(M,σ²)=53. For b=3, a=(13,−1,2), the three selector roots modulo this exact prime-power divisor 53 are 15,23,18. Thus the base character pattern is (+,+,−), inert for b. This is a local norm failure for Q(√13,i) adjoining √3, even though M=217 modulo 312 and (3/M)=+1. Adjoining √2 to the base removes this particular local obstruction. The exact receiver anchor independently has a square upper radicand with normalized residue 1056 modulo 53².

In genuine state 1 (443713,17), the four upper zeros modulo 53 occur at 2,13,40,51, with unique 53² zero lifts 2652,2610,199,157, respectively. The other 208 lifts have odd valuation one and rule out exactly 1,760,718,257,305,253 addresses in the original clipped step-279072 progression of size 23,778,161,465,242,558. One address has upper residue 424 modulo 53², while another has valuation two and square leading unit 6. Both still fail exact stock divisibility. This is an address count in a congruence projection, not a closed owner arm or a claim about all literal stock candidates.

## Replay

The pinned upstream fetch paths are listed in INPUTS.txt. Stage those four files with their basename, then run `python3 -I -B replay.py <input-directory>`. Every fetched file is hashed before use and the outer pinned-parent JSON is independently checked; the replay uses only the Python standard library.

