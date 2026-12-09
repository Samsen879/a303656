# CORE-X43 · Compatible inert scales on both interior classes

Let U tend to infinity through odd integers. Write P for the product of the inert primes p in [7,U], where inert means p ≡ 3 mod 4. The following congruences extend the family of [#3873](https://github.com/Samsen879/a303656/pull/3873):

- n ≡ 1 + 8·3^U mod 12·3^U.
- n ≡ 0 mod 7^U and mod 19^U.
- n ≡ 0 mod P/(7·19).

Use U ≥ 19. The moduli are pairwise coprime. Write M for their product. The least positive CRT solution has n ≥ 1 + 8·3^U and n ≤ M. The elementary prime-product bound in #3873 gives log M = O(U). Thus this canonical choice has log n = Θ(U). The arguments below also allow other positive solutions of height log n = Θ(U).

## Exact X41 survivors

A pair is legal if c,d are nonnegative and 3^c+5^d ≤ n. The residual R=n−3^c−5^d is positive by parity. All even c are blocked modulo 4. For d=0 and c odd, v₃(R)=min(c,U), including c=U because (n−1)/3^U ≡ 8 mod 12. In particular both axes are blocked.

For d even and positive let t=1+v₃(d/2). Then v₃(5^d−1)=t by LTE, and t<U for large U since legal d=O(U). For c≠t we have v₃(R)=min(c,t). For c=t put Q=(5^d−1)/3^t and A=(n−1)/3^U. The exact valuation is t+v₃(A·3^(U−t)−1−Q). Hence the disjoint survivors of the mod-4 and odd-3-valuation tests are precisely the following legal classes:

| Class | Conditions |
| --- | --- |
| I | c odd, d odd. Here R ≡ 1 mod 3. |
| II | c odd, d positive and even, t even and c>t. |
| III | c=t odd, d positive and even, and v₃(A·3^(U−t)−1−Q) odd. |

For III, writing j=(d/2)/3^(t−1), cancellation requires j≡1 mod 3 since Q≡2j mod 3. The displayed valuation criterion distinguishes all higher cancellations. Class III contributes at most one pair per d. The stricter condition c>t in class II is necessary because c<t gives odd valuation even when t is even.

## Compatible moving inert scales

For p=7 or 19 and S=3^c+5^d, the new congruences give v_p(R)=v_p(S) whenever v_p(S)<U. In particular the first odd shell can be counted exactly for each d. The base 3 generates both multiplicative groups modulo p: its order is 6 modulo 7, and modulo 19 it has 3⁹≡−1 and 3⁶≡7, so its order is 18. Also 3⁶≡43 mod 49 and 3¹⁸≡343 mod 361. Thus among the p lifts of the discrete logarithm of −5^d from modulus p−1 to modulus p(p−1), precisely one gives divisibility by p². The other p−1 lifts give valuation one, with the same parity of c.

- At 19, 5 has order 9, so −5^d is a nonsquare for every d. For each odd d, exactly 18 of the 342 c residues give valuation one and all are odd. This blocks 1/38 of the full menu asymptotically, inside I.
- At 7, for every even d, 5^d is a square and −5^d is a nonsquare. For each positive even d with t even, exactly 6 of the 42 c residues give valuation one and all are odd. With c>t, these pairs are in II. The d density is 1/8, so this blocks a further 1/56 of the full menu asymptotically.

To justify the errors, write C=⌊log₃ n⌋ and D=⌊log₅ n⌋. The physical menu differs from [0,C]×[0,D] in O(U) pairs by the n/2 rectangle. The count of even positive d with even t is D/8+O(log D), by summing the odd v₃(d/2) strata. Odd t contributes 3D/8+O(log D). Each fixed residue count along c has O(1) endpoint error. Excluding c≤t in II costs at most O(U log U). The three valuation classes therefore have proportions 1/4, 1/16, and O(1/U), respectively, with errors O(log U/U) in the first two. Adding the two disjoint inert shells gives a blocked proportion of at least

    11/16 + 1/38 + 1/56 − O(log U/U).

This is a lower bound on the actual moving menu at each target, including the canonical CRT solution. Every blocked pair has a positive residual with an odd inert valuation.

## Exact representations in two surviving classes

For each sufficiently large U, choose either c=3 and d≡1 mod 18, or c=5 and d≡6 mod 18, with d in [U/4,U/2]. The first choice is in I. The second has t=2 and is in II. Both choices have a separate construction of a target obeying the same congruences.

Let S=3^c+5^d and let n₀ be the canonical target residue modulo M. We construct a,b solving a²+b²≡n₀−S mod M.

- Modulo 4 the residual is 1, so take residues 1 and 0.
- At 3, in I the residual is a unit. In II it has valuation two modulo 3^(U+1), so divide by 9, solve for the unit, and multiply the coordinates by 3.
- At 7 and 19 the shift sums in the first choice have respective residues 4 and 13. In the second they have residues 6 and 3. The periodicity of 5 modulo the primes makes these residues independent of the chosen lift of d. Thus the residuals are units at both primes.
- For each prime dividing P/(7·19), every residue is a sum of two squares modulo that prime, including zero.

For any odd prime, the squares including zero form a set of size (p+1)/2, which intersects its translate reflected about the target residue. For a unit target at least one of the two coordinates is nonzero modulo p. Its derivative is a unit, so the solution lifts digit by digit to every required prime power. This also proves the unit assertion after dividing by 9. Combine coordinates by CRT. Choose M≤a<2M and 0≤b<M, and set n=S+a²+b². Both powers are legal at that very n, the residual is positive, and n obeys all of the prescribed congruences. Since S=O(3^U) by the chosen range of d, we have M²≤n<5M²+O(3^U), so log n=Θ(U).

These representations occur among lifts of the CRT conditions. They establish that the congruences with both growing inert scales admit exact representations in I and II for every sufficiently large U. Whether the canonical targets themselves always have such representations remains open here.
