# Wave 293 H91 independent audit

The four scoped drafts passed. The finite union is **1,438 original labels**. The original normalized integral ideal and both fixed factor removals are verified. The lcm countercontrol concerns an actual changed origin. The literal \(d=12\) chart and reflected sign are excluded. Original full \(H_B\), a tenth integer and rank-7 \(C/T\) remain unresolved.

| Draft | Immutable head |
|---|---|
| [#2400](https://github.com/Samsen879/a303656/pull/2400) | e88d172c7fadf7e074846381eeab0e5e45f5620e |
| [#2403](https://github.com/Samsen879/a303656/pull/2403) | 80cb1c27f50acc0cbb8ee3c5c40f136013a9290d |
| [#2405](https://github.com/Samsen879/a303656/pull/2405) | 96c7b5cfc9bd32d9efa83af45c06e7813d32e9e1 |
| [#2406](https://github.com/Samsen879/a303656/pull/2406) | f09a27049fef81d8d828a9dfb5e3b0e41ed1efdb |

## Normalized full-input ideal

Use the original \(\gamma=39480499+2496966\sqrt{250}\), \(\beta=\gamma^2\), \(T_n=\beta^n+\beta^{-n}\) and Pell coefficient \(Z_n\). Then \(F(T_n)=10000W(Z_n)\) with \(F(T)=T^2+356T+49284\). Put \(g=\gcd(E,S)=600836544,\ B=S/g,\ e=E/g\) and \(R=\mathbb Z[T]/(F)\). The SHA-pinned prior verifier replayed nine positives, 47 negatives and exact \(e=73\). [Protected replay](receipts/protected.txt)

For every \(ec\equiv1\bmod B\), the two Dickson maps permute the distinct characteristic-zero roots of the monic \(C_B\) as inverses. Monic division and subtraction at \(T_g\) give the integer polynomial ideal equality
\[
 (C_B(T),D_c(T)-T_g)=(C_B(T_g),T-D_e(T_g)).
\]
The evaluations give \(C_B(T_g)=Z_S/Z_g\), \(D_e(T_g)=T_E\), and \(C_B(T_g)\equiv1\bmod2,\ 100\bmod125\). Since \(W(Z_E)\equiv5\bmod Z_g\) and is prime to 10, the ideal in the original order is \((25H_B,T-T_E)\). The normalization \(C_B/25=P K C_{B/25}(D_{25})\) is integral, and its residue is \(2+T\) modulo 5, of value 4 at the repeated root. The normalized ideal is 5-saturated, contains the old ideal and has its 25-fold multiple inside it. Hence it equals \((H_B,T-T_E)\) in the nonmaximal order. Its quotient is \(\mathbb Z/H_B\mathbb Z\), so the normalized unit-entry target is 1.

Independent trace doubling verifies each fixed \(V(D_c-T_g)\equiv1\bmod N(Q)\) for \(Q=P,K\). Then \(Q\bar Q=N(Q)\) yields the integral coefficient \(\bar Q(1-V(D_c-T_g))/N(Q)\). The per-node residue-carry rule follows by expanding the products over the integers, so it preserves the omitted multiples. The authenticated archive compiler built 816,884 integer nodes and rejected two deliberately changed certificates. The original proper factors \(P,K\) can be removed. The variable factor \(C_{B/25}(D_{25})\) remains; every inverse shift preserves the ideal because \(C_B\) divides the shifted trace difference. Independent finite controls include five unit examples, an index-137 nonunit, and four true shifted depths of one at 66587. [Pinned proof](sources/2403/q5_two_trace/NORMALIZED_TWO_GENERATOR_IDEAL.md) · [Fixed-factor compiler](receipts/q5-factor-compiler.raw.json)

## Combined periods

Fresh GMP builds matched both 123,637,019 and 126,813,629-bit norm computations and their 20- and 15-bucket tables. For odd \(m=2j+1\), the adjacent difference is \((T-2)C_m\). The norm therefore includes every nonidentity \(m\)-th trace candidate. The norm \(N(T-2)=50000\) shares only primes 2 and 5, which are stripped. Intersecting with the physical period and saturating gcds over its prime-power divisors places each prime by its actual order \(d\mid m\).

For a bucket \(d\), set \(U=(D_d-2,T(D_d-2))\) and augment it by \(G,TG\), with \(G=\prod_{q\mid d}(D_{d/q}-2)\). Each unramified prime admits a comparison origin exactly when rank increases, which tests the exact order on a single trace component. In the finite norm torus \(d\mid p-1\) or \(p+1\), so the reciprocal trace is rational by Frobenius; the \(d\)-subgroup is the actual cyclic subgroup. The order-two trace at 11 and the identity trace are excluded. The independently computed actual \(P_d\) ideal has full rank in all 35 buckets. At \(p=17{,}304{,}299\), order 96,135, \(U\) itself has full rank.

| Order | Prime | Original address | Comparison addresses |
|---:|---:|---:|---|
| 13 | 181 | 12 | 5, 8 |
| 533 | 44,773 | 337 | 12, 521 |
| 5,423 | 37,581,391 | 905 | 1,985, 3,438 |
| 216,931 | 4,772,483 | 198,080 | 31,732, 185,199 |

The exact unions are 1,343, 1,399 and 1,438. The advertised 56 and 38 uniform comparison counts concern **exact order labels**. A whole period can see a smaller comparison order. For instance, \(E+2415S/5423\) hits 37,581,391 at valuation one and obstructs the whole period 15,862,275. Only 9 and 13 of the two groups' respective new labels avoid every comparison order dividing their periods. The new exact-order exception \(E+108277S/216931\) has valuation one at 4,772,483. Both are genuine comparisons, outside integer translates of the original progression, at primes inert modulo 4. [First GMP replay](receipts/2400-m1.txt) · [Second GMP replay](receipts/2400-m2.txt) · [Independent addresses and scope control](receipts/independent.txt)

## Fixed ideals and comparison lcm obstruction

For \(E'=E+8S/41\), the original gcd \(g\) is preserved and the inverse index stays fixed for every \(m\mid B/41\). The four ideals for \(m=13,41\) and both origins have index 2,000 and contain the scalar 2,000. Adding its column leaves the gcd of all maximal minors fixed. At 13 the inverse is 12 for both; at 41 the change is \(32\to24\). Reducing coefficients of the second generator modulo the first generator's norm preserves the ideal.

At the comparison origin the literal \(T=25147\bmod44773\) kills both generators of \(J_{533}\) and \(J_B\), with certified exact order \(533=13\cdot41\). Direct Pell arithmetic gives \(W(Z_{E'})\equiv23391\cdot44773\bmod44773^2\) while \(F(T_E)\equiv3688\bmod44773\). This prime is split modulo 4. It gives a comparison ideal obstruction and does not supply a two-square veto by itself. The minimal locks 5,863 and 15,457 under divisibility are independently obtained by exhausting agreement with the comparison unit addresses modulo \(\gcd(D,d)\).

The Laurent identity \(D_{u+m}-D_u=C_m(D_{u+r+1}-D_{u+r})\), \(m=2r+1\), verifies the stated division-free transfer to the first \(C_m\) factor. The complementary lcm-order factor needs its own certificate. The original symbolic relation \(b\equiv aE\bmod S\) has 402- and 396-bit endpoints. It yields \(U=D_a(T)-T_b\in(C_B,P_B)\), and a modular evaluation at 101 proves \(U\ne0\). Squaring and multiplying by \(T-2\), then taking the norm, gives the nonzero scalar \(50000N(U)^2\in J_B\). Since \(|T|=222\), its reciprocal root has larger absolute value below \(2^8\), and \(\beta<2^{54}\), the checked inequality \(4\max(8|a|,54|b|)+24<2^{407}\) suffices for the expanded bit-length bound. The scalar stayed symbolic. [Pinned transfer and scope](sources/2406/README.md) · [Exact ideal receipt](receipts/2406.txt)

## Native Q2 chart

The original Q2 report fixes \(C=5Ta+Yb\), \(u=d(2C^2-b^2)\), \(Z=2YT\) at the half index. The frozen exponents give \((Y,T)=(1,4)\bmod5\) uniformly. Therefore \(Z^2\equiv4,\ C\equiv b,\ u\equiv db^2\bmod5\). Substituting the original plus and reflected minus repairs gives radicands \((u+1)(u+2)\) and \(u(u-1)\) modulo 5. The reflected expression is integral since \(11\mid Z\). Both radicands equal 2 for \(db^2\equiv2\), proving the exclusion for \((d,a,b)=(12,2,1)\) and all integral members of those two charts in that residue. The independent mod-307 control gives the nonsquare 296 on the named plus branch. The local calculation does not require a genus-2 rank bound. [Original chart input](sources/Q2-report-zh.md) · [Pinned native proof](sources/2405/README.md)

The theorem index keeps #367, #356, #693 and #765–774 within their historical scopes. Wave 292's \(s=57\) whole-window onset and the tighter later caps retain their separate quantifiers. The manifest covers the mathematical evidence and exact replay. Run python3 -IB verify_bundle.py for the independent controls; --full repeats the large GMP checks and the Q5 compiler.
