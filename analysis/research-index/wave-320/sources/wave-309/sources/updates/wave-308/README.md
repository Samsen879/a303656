# Wave 308 independent A303656 audit

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The byte pins retain both draft heads, the relevant index proof files at their exact commit, and the earlier scaler, moment and tail lineage. [New source pins](indices/blobs.json) · [Dependency graph](indices/dependencies.json)

## #2454 verified whole-window onsets

Verified at `8bdbd352ff435cc8123aa605836df191a9aceb0d`. Each cap is strict for every real \(X\) at or above its stated threshold. The numerator counts nonrepresentable integers in \((X,2X]\), and the denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\).

| Onset | Safe \(K_{42}<2/3\), ppm | Separate physical \(K_{42}<.277\), ppm |
|---|---:|---:|
| \(2^{3650\cdot2^{50}}\) | **224.202744834915** | 224.202635363780 |
| \(2^{3550\cdot2^{50}}\) | 224.202765088092 | **224.202653929351** |

At 3550 the tighter physical-moment row beats the later #2447 tight cap by 5,611,875 units of \(10^{-18}\) in probability. For the safe moment the improved comparison with #2447 uses 3650. The 3550 safe cap is valid but is above that comparator. The pure \(s=61\) target and the pointwise conjecture remain open. The previously established lower-onset, looser tradeoffs keep their own scopes. [Pinned #2454](https://github.com/Samsen879/a303656/tree/8bdbd352ff435cc8123aa605836df191a9aceb0d/analysis/native-raw-square-3550-earlier-onset) · [Both scaler receipts](receipts/2454-scalers.txt)

### Large primes of an actual gap

The frozen rectangle has both powers at most \(e^c/4\) for \(c=.99\log X\). Consequently any distinct-label gap \(h\) has \(1\le|h|\le e^c/2\). Every distinct \(p>c^2\) dividing \(h\) spends more than \(2\log c\) in \(\log|h|<c\) and satisfies \(p^{-1}<c^{-2}\). Therefore \(\sum_{p\mid h,\ p>c^2}p^{-1}<1/(2c\log c)\). The divisor decomposition splits uniquely into a smooth factor and a nontrivial rough factor. Extend the latter over all powers of the actual rough primes. For \(x=\sum p^{-1}\), the excess Euler product is at most \(x/(1-x)\) by \(\prod(1-1/p)\ge1-x\). Multiplying by the complete reciprocal smooth bound \(T=5G/37\) gives \(T/(2c\log c-1)\). This reduction uses all powers and applies only to nonzero gaps. The marked 5 and 17 rough charges and the repeated-label diagonal are still paid. [Original raw decomposition](sources/proofs/WEIGHTED_RAW_BRIDGE_CANDIDATE.md)

### Complete smooth omitted and retained prefix estimates

For each whole conductor \(d\), write \(D_{i,d}\) for the counting-\(\ell^2\) squared difference between the actual finite axis and its eventual law. Let \(e_i(d)=v_i(d)\) for \(i=3,5\), and let \(L_i\) be the actual prefix length. The pinned finite-group theorem gives the counting-norm upper bound
\[
\sqrt{\tfrac32(D_{3,d}+D_{5,d})}
+\sqrt2(e_3(d)/L_3+e_5(d)/L_5).
\]
For literal prefixes shorter than a transient, the relevant last term is already at least \(\sqrt2\), which bounds the difference of probability laws. In the other case, discard the transient via the exact prefix mixture and use the supported-law three-halves inequality on the cyclic portions. Take one triangle inequality over the weighted conductor direct sum. [Whole-conductor inequality](sources/proofs/UNIVERSAL_THREE_HALVES_CONVOLUTION.md)

On high smooth omitted conductors use weights \(1/d\). They are coprime to \(P_0\), so \(e_3=0\). Their total reciprocal mass is at most \(M=T-2S_-/15\). The lower mass subtraction is justified already by the retained \(q_Z\) divisor subset, whose primes are at most \(Z<c^2\). Reservoir primes above \(c^2\) are not needed for the subtraction. The axis bounds are \(D_{3,d}\le1/L_3\), \(D_{5,d}\le1/L_5+e_5^2/L_5^2\). Summing \(e_5(d)^2/d\) over the enlarged complete smooth Euler product costs at most \(3T/8\), the geometric second moment at 5. Thus with \(a=.91c\), \(b=.621c\),
\[
\sqrt{E_H}\le
\sqrt{\tfrac32\bigl[M(1/a+1/b)+3T/(8b^2)\bigr]}+\sqrt{3T/4}/b.
\]
The finite-tail bridge keeps the cross term as \((\sqrt{B_H}+\sqrt{E_H})^2\), then adds the rough contribution.

On the retained prefix the weights are \(w(d)/d\) with \(w=1,0,4\) in the three dyadic cases. The Gaussian weighted mass is at most \(3S/2\), independent of the separate 3 and 5 Euler factors. The truncated geometric second moments at those primes are bounded by 1 and \(3/8\). The two transient-weight sums are therefore at most \(3S/2\) and \(9S/16\). With \(\Phi\) the old upper bound on **twice** the sum of the axis energies, the new signed-independent prefix square is at most
\[
\left(\sqrt{3\Phi/4}+\sqrt{3S}/a+\sqrt{9S/8}/b\right)^2.
\]
The two conductor sums have disjoint supports, and both retain the complete prime powers. Neither argument introduces independent prime coordinates for the actual exponent axes. The exact toy controls also exercised a prefix shorter than its transient. [Original prefix Parseval proof](sources/proofs/PREFIX_L2_REFINEMENT.md) · [Independent controls](receipts/independent.txt)

At fixed \(Z\), \(T/c^2\) decreases. Writing \(u=\log c\), the sign of \((M/c)'\) is bounded by \((891/1850)(1-u)+(89/375)\log Z<0\) because \(c>Z\) and \(\log Z>41\). The new rough term decreases because the logarithmic derivative of its numerator, multiplied by \(c\), is at most \(1/u\), while that of \(2cu-1\) exceeds one. The full-prefix \(\Phi\) and its added \(1/a,1/b\) terms also decrease with the fixed modulus. These statements justify freezing the payments at the endpoint throughout the real half-line. The signed estimate and other inherited charges retain their original bounds.

### Directed tails, modulus and literal floors

The full \(Q=\operatorname{lcm}(q_Z,L_3(H_3),L_5(H_5))\) and its original \(Q_I\) are retained. Both complete mixed-tail meshes replayed. In particular both use all mixed cofactor and retained-power terms, a same-layer \(p^{-1/2}\) factor in the mixed kernels, and the separate uniform \(19/(4Z)\) contribution. The directed \(H_3=2^{30}\) guard uses \(3^a-1>3^a/2\). The containing LCM has log at least \(a(\log3-\log2/H_3)>a(2197/2000)\), so \(\log\log(\mathrm{LCM})>\log H_3+\log(2197/2000)>250637/12000\). This gives the needed \(2.50637/\log\log(\mathrm{LCM})<.12\). [Prior analytic tail proof and guard](sources/updates/wave-295/README.md)

| Multiplier | Series replay, \(10^{-24}\) units | Atanh replay, \(10^{-24}\) units | Paid ceiling |
|---:|---:|---:|---:|
| 3650 | 1,700,246,939 | 1,693,209,240 | 1,710,000,000 |
| 3550 | 1,732,322,264 | 1,725,184,341 | 1,740,000,000 |

These are the portable mesh outputs. The atanh mesh is the additional one in the draft's replay section and is distinct from the coarser bounds in the headline table. [Series](receipts/2454-series.txt) · [Atanh](receipts/2454-atanh.txt)

The independent 40-term directed atanh guard bounds the Euler inflations by \(9542495495/10^{12}\) and \(9961210235/10^{12}\), respectively. Substituting 38 for \(\log Z\) would put both ratios above \(1/100\). The full lattice slack floors are \(15370015092836698\) and \(10133643147407415\), and the weighted \(680m_0\) AP reserve and both nominal axis floors pass. The first omitted depths at 5 and 17 are 26 and 15. Terminal costs are \((1881,960,874)\) and \((1880,960,878)\) for the actual reservoirs. These costs cover all \(p\le Z\) by the quadratic-residue base-9 order, and every retained \(p>Z\) by membership in at least one of the two reservoirs. The largest group-factor numerator is 802131219569 over \(10^{12}\) at both points. [Guard receipt](receipts/2454-guard.txt)

For every integer shift \(\sigma\), shifting the exact floor endpoints by \(\sigma\) leaves their difference unchanged. The window uses the same actual label multiset, with multiplicities, at \(X-\sigma\) and \(2X-\sigma\). The continuous difference is \(X\) and the integer count is \(N_X\), so the original \(X/N_X\) conversion and endpoint reserves still apply. With \(X=M+s\), \(0\le s<1\), the difference is \(N_X-X=\lfloor2s\rfloor-s\), of absolute value at most \(1/2\). Both unchanged scaler architectures agree on all seven row ceilings and the ceiling of their underlying sum. The 3650 safe sum is 1,159,828,505 and the 3550 physical-moment sum is 1,068,922,941. The frozen numerator \(224201585006408\) and two reserve ticks give the displayed caps. The tight row uses the inherited separate physical moment \(K_{42}\le276048209661/10^{12}<.277\). [Physical moment receipt](sources/updates/wave-295/receipts/physical-moment.raw.json)

## #2457 verified two hard rows at two actual points

Verified at `768796e091a59dd58533f1a40bf36d0091b4deeb`. I reconstructed four exact positive integer fixtures from the pinned factor words, past reference axis and mixed-radix addresses. The witness-level replay independently divides both stock halves, reconstructs integer Gaussian coordinates in the original \(s\equiv8t\bmod13\) orientation, and checks both signed norm identities and the displacement. It verifies \(B<U\le\lfloor\sqrt{2B^2+25}\rfloor\), the two heads \(U\equiv27\bmod64\), \(U\equiv2\bmod3\), all 42 inert tests and every entry of the 49 marked-cell matrix. A marked row passes only if its prescribed nonzero valuations are exactly one, as tested modulo \(p^2\), and the other cells are units. [Pinned #2457](https://github.com/Samsen879/a303656/tree/768796e091a59dd58533f1a40bf36d0091b4deeb/analysis/d13-two-original-joint-hard-row-controls) · [Independent fixture receipts](receipts/independent.txt)

| Tag \(U\bmod2^{32}\) | \(v_3(d)\) | \(v_3(a)\) | Exact passing marked rows |
|---:|---:|---:|---|
| 2248739291 | 0 | 17 | 5301533 |
| 1555109659 | 22610 | 8 | 5301533 |
| **3846546331** | 0 | 8 | **956353, 5301533** |
| **1006844955** | 22610 | 24 | **956353, 5301533** |

The later row in each face uses the same actual plus divisor as its earlier one-row control. The two new fixtures pass exactly two rows. The bundled construction verifier prints two known seven-row points while authenticating its source axes. Those earlier points are distinct from these four fixtures, and no additional seven-row witness follows.

The separate bounded NumPy search also ran to completion. All seven rows of `scope.tsv` reproduced, using only the first 44 listed minus factors and the two fixed plus divisors. The half-list sizes are 6,291,456 and 4,194,304. The phase is modulo 3,876, and the tested exponent intervals are shorter than this period, so each retained class supplies at most one exponent to the exact height check. The finite replay stops at the first successful anchor on each face. It makes no claim on later anchors, other factors, or other plus divisors. The four witness reconstructions above do not rely on an exhaustive search. [Normalized bounded-search receipt](receipts/2457-search.txt)

Run `python3 -IB verify_bundle.py` to authenticate the pins and rerun the two meshes, both scalers, the guard and the four fixtures. Add `--search` to rerun the bounded seven-anchor search. The base audit uses only the Python standard library. That optional search also requires NumPy.
