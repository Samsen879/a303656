# D13 fixed-U signed order bounds and joint square gates

This certificate treats the original positive-R, negative-L, high-t, low-s qp3 chart at j=1 for receiver 1694572635. It rebuilds both original anchors 1694572635 and 337744603, both signed Gaussian identities, both heads, their ordinary heights, all 49 exact valuations and all 42 inert conditions.

| Original signed key | Newly excluded scope | Previously live oriented arms | CRT classes counted with orientation |
|---|---|---:|---:|
| (693617,1) | All 14 previously live bands | 56 | 112 |
| (443713,17) | All 16 previously live bands outside state 1 | 55 | 107 |

The same j=1 low-s inventory goes from 45 to 44 open signed keys. State 1 of (443713,17) remains open. Its seven residual arms include the owner-31 singleton and the owner-(31,31) pair. The earlier exclusions for its two (31,35) orientations are retained. Other receivers, charts and phases are outside this certificate.

## Reduction

Write the literal original denominator as e=E*u with E=F*s. Check N=E*Q and the pinned inclusive physical bounds. The original prime floor B and F*B^3>EU allow at most two residual primes in u. The pinned source enumerates every admissible owner allocation, state and sign. The still-live rows used above all have mixed owners and therefore strictly ordered distinct primes p<q. Their product u lies between the inclusive native endpoints L and U.

For a prime of owner o, let t(o) be the exact order of 3 for that owner. Then p=1 modulo t(o). Its order has 2-adic depth four. Since p=1 modulo 4, quadratic reciprocity gives (3/p)=1 exactly when p=1 modulo 3, and the order criterion gives (3/p)=1 exactly when p=1 modulo 32. These two necessary conditions compile into CRT classes modulo D=279072. A pair of classes (a,b) survives only if a*b matches the signed u band modulo D. The verifier reproduces the join in both directions. The larger factor can have either owner because each original orientation is replayed.

The carried receipts exclude owner-31 primes from the first address above the original floor in each named CRT class through the following inclusive endpoints.

| Class mod 279072 | Certified last address |
|---:|---:|
| 87857 | 1062207004049 |
| 180881 | 1569812274161 |
| 273905 | 1062207190097 |

Every class of (693617,1) uses owner 31 in one of these three classes. In any surviving pair, either coordinate is at most U/B. The greatest such bound is 679503718255, below every carried endpoint. The proof closes all original live orientations without evaluating a progression product.

For (443713,17) outside state 1, let p0,q0 be the first class addresses after all applicable certified floors. Every possible smaller coordinate satisfies p0<=p<=min(isqrt(U),floor(U/q0)). For each retained p the exact larger-factor interval is max(q0,p+1,ceil(L/p))<=q<=floor(U/p), rounded to its owner class. This leaves eight distinct literal integer pairs across nine owner incidences. The same numerical pair occurs with two owner assignments at state 18, and both assignments stay in the proof. The verifier bounds both loops before taking a step.

For each retained pair and each tested modulus m=p^h, calculate the original signed trace as g*Q/u-13*H*E*u modulo m using the unit u. This also applies at depth one in the original denominator E. Cross-check by clearing u^2 and test both original radicands C-T^2 and C+52*A-T^2. A nonzero residue modulo p^h is square exactly when its valuation is even and its unit is square modulo p. Zero is admitted at that precision. The precisions are 17^3, 19^2, 41^2 and 4297^2. Two distinct pairs, at states 18 and 52, survive the joint gates. In their three owner incidences both exact stock gcds equal one and the literal original remainder N mod e is nonzero. The checker also uses the original k=N/e and both signed squares on a hypothetical quotient hit before halting.

## Omission and scope controls

Omit only the owner-31 prefix in class 87857. The state-35 orientation (29,31) of (693617,1) then again admits the projected prime pair (296729570881,665199734993) under the class, original height and all four joint square gates. Both numbers pass exact trial-division primality. Both owner order half-powers fail and the original remainder is nonzero, so the pair is a false positive for the projection. It lies below the omitted endpoint and above the uncarried floor.

The carried order receipts are byte-pinned inputs. This replay checks their owner, residue, endpoints, emptiness and complete containment and does not repeat their earlier modular-power traversals. The (74593,17) joint-valuation artifact is neither an input nor run here. The four small-prime gates are evaluated directly at the eight retained pairs from (443713,17).

## Offline replay

Run from a directory containing the named dependencies. The first argument is the public #3021 original-input overlay and retains its existing authenticated archives. The second and third are immutable #3158 and #3285 sources. The fourth is the immutable #3038 receiver reader. The final two are the predecessor order receipts. The checker pins their raw bytes.

```sh
python3 -I -B replay.py \
  D13_j9_mixed1268081_sparse_work D13_qp3_lower_phase_transfer \
  d13-owner33-global-floor-pub/PROOF.md D13_j9_951473_two_gates/replay.py \
  d13-j1-111361-17-cross-owner-order-receipt.json \
  d13-j1-443713-17-capped-order-receipt.json | cmp receipt.json -
```
