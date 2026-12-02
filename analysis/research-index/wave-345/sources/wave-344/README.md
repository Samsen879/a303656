# A303656 independent theorem-index audit, Wave 344

| Exact draft head | Verified result and scope |
| --- | --- |
| [#2765](https://github.com/Samsen879/a303656/tree/9b18e294fa932f42e32f5589b74e75bf52d26995) | Wider ordinary mod-3 correlation for individual nonsingular gaps \(2H\), \(H\) odd and \(3\nmid H\), with error \(O_\epsilon((1+Y+H)^{15/16+\epsilon})\). |
| [#2766](https://github.com/Samsen879/a303656/tree/2a4026858f64a70815dd7cc30d2b08644bd3c13c) | Four complete original signed j11 windows excluded. All 18 dual clips, the one-clip open result, resume, identical deduplication and conflicting duplicate rejection reproduced. |
| [#2767](https://github.com/Samsen879/a303656/tree/7fd8b698f2bde28bc2878f742ce936a6373f1f6f) | Exact degree-one affine projection in the frozen #2646 safe row. Its undoubled upper envelope is too large for the remaining allowance. A retained \(4p\) mode survives a complete \(p\)-marginal on one branch. |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The published Wave 343 README and manifest at #787 head `6b0c3c99ef9efcfd2b31a11aa9630350a4c43806` match the prior local seal `8a80f8cdc17203cbe88c676b402964d2910df091`. The maintainer separately verified root tree `c11e65f4d39afd9161eb7478a774d778da276a61` and the 1,225-path subtree `819a3aa351bcaafd4d62b8806573b261dce60802`. The exact prior manifest blob is `12169e1cff770ac4e457f19ff69815e9d3b383f5`. Priority antecedents #367, #356, #693 and #765–774 remain explicit. The explicit-onset table is byte-identical.

## #2765 · Wide nonsingular mod-3 gaps

For \(t=s+2H\), put \(Y=X-t\) and \(T^2=2(Y+H)\). The inherited odd-\(H\) difference/sum bijection gives \(\det M=H\) in the two exact parity classes, with the physical cutoff \(\|M\|_F^2\le T^2\). At a strict positive largest pivot \(a\) the true region includes \(|d|<a\) and the exact Frobenius norm. The ties cost \(O_\epsilon(T^{1+\epsilon})\) by counting divisors of \(\pm a^2-H\) and treating \(bc=0\) separately. In the native wide-gap example \((s,t,X)=(4,134,160)\), every pivot would fail the old \(a>H\) cutoff, but signed enumeration has 80 pairs. The tied example at \(H=13\) and the example with \(a>\sqrt H\) but \(d>a\) reproduce as well.

I independently evaluated the determinant slice with the orthogonal coordinates \((a+d,b-c)/\sqrt2\) and \((a-d,b+c)/\sqrt2\). Their squared radii \(u,v\) give \(u+v=\|M\|_F^2\), \((u-v)/2=\det M\), and radial measure \(\pi^2\,du\,dv\). The transformation to \(u+v,(u-v)/2\) has unit absolute Jacobian. Thus the complete slice density is \(\pi^2(T^2-2H)\). Its strict positive top-left pivot part is one eighth by the rotations, with the continuous ties of measure zero. This checks the exact volume without approximating the radius or charging an \(O(H)\) main-length replacement.

The mod-\(p\) affine substitution and lifted modulus \(pq\) give the same matrix density \(1/[p(p^2-1)]\) after weighting the unit and divisible pivot progressions. The completed sums retain \((A,H/g)^{1/4}\). Using divisor majorization, their sum over \(A\le T/g\) is \(O_\epsilon((T/g)^{7/4+\epsilon}(H/g)^\epsilon)\) before the factor \(g\). The true norm region has bounded-variation vertical cutoffs, and its area has bounded variation in \(a\) since at each fixed \((x,y)\) the admissible \(a^2\) lie in one interval. The \(O(K)\) rectangles with area gap \(O(1/K)\) balance at \(K\asymp T^{1/8}\), giving \(T^{15/8+\epsilon}\). This yields the announced uniform error and a power saving for \(H\le(1+Y)^{16/15-\delta}\) at each fixed \(0<\delta<1/15\).

The nonsingular local counts are \(16,4,4\), with 16 at the physical residue distinct from \(s,t\bmod3\). Signed-to-canonical conversion divides the main term by 64 and the area is \(T^2-2H=2Y\). The three coefficients are \(\sigma_{-1}(H)/24,\sigma_{-1}(H)/96,\sigma_{-1}(H)/96\). At \(H\equiv0\bmod3\) the local counts differ. The exact dyadic endpoint replay includes the two labels of 28 and gives the two-copy canonical profile \([4,2,2]\) on \((30,61]\) for the gap-2 control. The result concerns individual gaps in the stated nonsingular class. Arbitrary gaps and a full A303656 aggregate remain outside its scope. [Proof](sources/2765/PROOF.md) · [Exact replay](receipts/2765.txt)

## #2766 · Four native j11 windows and resumable merge

I rebuilt the exact C++17/GMP workers from #2757 and #2764, regenerated the pinned four-window plan, ran clip zero of \((1649,1)\), and merged it. The bytes of the partial report reproduced the published result. It has one clip, a missing interval \([1,2)\) on that window and no closed windows or whole-window gcds. Resuming the same spool skipped the verified clip and generated the remaining 17. The full merge SHA-256 is `c99d4247c43151a766bbbb475e97054fd49cd6026b005763425907d077372e45`, byte-identical to the published receipt.

| Window | Complete clips | Terminal addresses | Cover blocks |
| --- | ---: | ---: | --- |
| \((1649,1)\) | 2 | 235,554 | 31 |
| \((3281,17)\) | 9 | 1,657,562 | 29, 30, 31, 35 |
| \((6529,1)\) | 4 | 665,427 | 29, 32 |
| \((13073,17)\) | 3 | 415,521 | 29, 30, 31, 32, 33, 35 |

The bitset and quotient-wheel workers compared complete terminal index-and-mask streams and each exact mask product. I folded all 18 immutable clip receipts independently, including their signed physical endpoints, graph covers, rank controls, mask commitments and stocks. Every complete-window gcd is 1, excluding any actual screened divisor because its admissible factor allocation must meet the selected stock cover. Total terminal count is 2,974,064. A separate merge test deduplicated an identical clip across spools. A different commitment with a recomputed self-hash reached the duplicate-conflict check and was rejected without writing a merge output. These controls show why neither a partially covered window nor a conflicting retry certifies closure.

The two previous nonempty window closures in #2764 and the five inherited empty windows remain separate. There are 63 nonempty original j11 windows still open. The supplied receipts let the merger run on Python alone. The native regeneration is optional. [Plan and merger](sources/2766/README.md) · [Stock cover antecedent](sources/2764/PROOF.md) · [Complete merge](receipts/2766-merge-full.txt) · [Independent controls](receipts/independent.txt)

## #2767 · Frozen degree-one projection and allowance

For \(2^{290000000}\le X\le2^{293000000}\), keep the actual augmented low target \(q_0\), signed test, marks and posterior. Centering the degree-one term gives \(C_1=\sum_p\langle P_{q_0p}D-P_{q_0}D,G_p\rangle_Q\), with no factor two in \(C_1\) itself. Under the uniform \(p\)-mean the centered Gaussian density pairs with \(p(\pi_{\omega,p}(t)-1/p)\) as \(-(\pi_{\omega,p}(\sigma)-1/p)\). The minus sign and the canceling \(p\) are essential. In the physical square the contribution is \(-2C_1\). The original floor denominator and both shifted endpoints remain part of the old transfer.

The posterior norm uses the fixed \(K_{32}\) bound and the larger actual phase order. On each primitive conductor \(kp\), the Gaussian energy leaves the outer \(1/p\) after count-law Parseval. The two cyclic remainders obey the pinned coefficient-one convolution inequality, and only the replaced preperiod entries cost the transient norm. I independently recomputed the 1,883 low divisors and exact piecewise-linear rebates, advancing at their breakpoints and summing directed square roots over the same decreasing reciprocal-order allocation. It fills the last slot at odd order 6627 and gives the published strict undoubled bound \(15559390726488/10^{18}\). This exceeds the remaining allowance \(6911483782151/10^{18}\) by 8,647,906,944,337 ticks even if the clipping contribution is put to zero. This compares upper envelopes. It does not determine the value or sign of \(C_1\).

For the actual retained \(p=81944351\), \(\operatorname{ord}_p3=24461\) is odd and the pinned base-3 length is 7451 complete \(p\)-cycles. The parity imbalance leaves a primitive \(4p\) mode in the base-3 branch even though its \(p\)-marginal is complete. The rational fresh vector is nonconstant, so a nontrivial primitive coefficient cannot vanish by the prime cyclotomic polynomial. The eventual base-5 law and Gaussian multiplier preserve that mode on this branch. Cancellation with the other branch and the full pairing sign remain open. The finite marked mod-7 control reproduces both signs, with the original literal shift multiplicity. This result does not replace the other frozen signed payments or improve the cap. [Proof](sources/2767/PROOF.md) · [Exact replay](receipts/2767.txt)

## Replay

`python3 -IB verify_bundle.py --run` checks the immutable manifest, scope graph, the published arithmetic and the independent committed-clip merger offline. Add `--j11-native` to compile C++17/GMP and regenerate the four windows through the partial run and exact resume. No GitHub edits were made.
