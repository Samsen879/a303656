# A303656 independent theorem-index audit, Wave 347

| Draft and immutable head | Independently checked scope |
| --- | --- |
| [#2778](https://github.com/Samsen879/a303656/tree/672e6ac1a2852f451a1a8259c4df73301987ce0c) | All six ordinary labeled second-moment limits modulo 6 on both original integer windows and directed bounds. |
| [#2780](https://github.com/Samsen879/a303656/tree/cf7fb5fb16099c833336a05df4cc55a6c94533bf) | Sharp optimum in the specified relaxed moment problem and the resulting asymptotic support lower bound. |
| [#2781](https://github.com/Samsen879/a303656/tree/9ee605ce163fca79b21d8bb7ec344e42651f529c) | The two remaining \(s=1\) signs of the original D=13 fixed-\(U\), low-\(s\) qp3 \(j=11\) domain. |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. I checked the published #787 Wave 346 head `c959d763a9370897a2f8daf59f64424236ef9bfb`, root tree `fc6469592e2dbfb1f7effeb3f0e0667bf7315968`, nontruncated 61-path subtree `cb141bcbb5a9bce9d5921107d1d3e81fa2955a8d`, and manifest blob `f9ea7b22ec7abbf81e13d585c91b91822bf14a0c`. The predecessor README and manifest matched the public bytes. The prior local seal is `394ad70cdd74ce3602959b42ebc94654fc932940`. Priority chains #367, #356, #693 and #765–774 remain intact. Both explicit-onset files are unchanged. [Dependency graph](index/followup-dependencies-347.json) · [Source pins](indices/immutable-pins.json) · [Release readback](indices/release-readback.json)

## #2778 · Six ordinary mod-6 limits

For nonnegative original exponent labels \(\lambda=(c,d)\), keep \(s_\lambda=3^c+5^d\) and \(a(n)=\sum_\lambda r(n-s_\lambda)\), with canonical \(r(0)=1\). Normalize by \(WN^2\) where \(W\) is the number of physical integers and \(N\) counts labels through the upper cut. The normalized second moment in each represented residue \(0,\ldots,5\bmod 6\) converges on both \([1,X]\cap\mathbb Z\) and \((X,2X]\cap\mathbb Z\).

The map of canonical pairs \((a,b)\mapsto(b-a,b+a)\) is a bijection onto the canonical representations at double the norm, since both new coordinates have the same parity. Thus \(r(2k)=r(k)\) includes zero. For half-shifts \(u<v\) of odd gap \(h\), doubling shifts and represented integers transfers to the proved even-gap individual theorem with odd half-gap. Any odd doubled integer would require two norms both \(1\bmod4\), inconsistent with their difference \(2h\equiv2\bmod4\). The represented residue doubles modulo 3, and the doubled main length gives the odd-gap coefficient \(\sigma_{-1}(h)/8\) with the same share. Half-shifts of even gap use the individual theorem directly. The original even cut is the integer interval \((\lfloor L/2\rfloor,\lfloor U/2\rfloor]\), where \(L,U\) are the original integer cuts. Label incidence and the zero-norm endpoint are preserved, including all four ordered equal-shift pairs at 28. I independently checked the native \((26,53]\) window.

For an original nonzero even gap \(h\), the even contribution carries \(F(h/2)/2\); the odd contribution carries \(F(h)-F(h/2)/2=\mathbf1_{4\mid h}\sigma_{-1}(h_{\rm odd})/8\). In the even divisor expansion the \(v_2(q)=2\) weight is \(-1/8\), so its negative companion at \(4q\) must stay paired with each odd \(q\), including companions beyond 4096. The projection from \(4q\) to \(q\) has at most two occupied slots per residue since all shifts are even. It bounds the squared masses in either direction. For cross mass one only needs nonnegativity at \(4q\) in the upper bound. The high-order factors \(9/128,8192/131071,1/8\) apply to whole weighted 2-primary reciprocal-divisor sums. The order series controls the absolute tail for finite limit exchange. The odd numerical interval intersects the positive coefficientwise interval with the directed difference \(T-E\), using the even lower bound in the upper subtraction.

An independent convolution at modulus \(3q\), projected afterward to the two conditional classes, reproduces all six brackets. In the order \(0,\ldots,5\) at scale \(10^{12}\) they are
\[
(46535166084,48967503332),\quad(19114746826,20651139111),\quad
(19963747605,21806506462),\quad(48751486545,50799377600),\quad
(19905955366,21748697709),\quad(19163401468,20699793753).
\]
No explicit support onset follows from these moment limits. [Proof and source](sources/2778/PROOF.md) · [Exact replay](sources/2778/ROOT_REPLAY.txt) · [Independent replay](receipts/independent.txt)

## #2780 · Coupled allocation

At class \(r\bmod60\), the original first moment is \(\mu f_r\), \(\mu=\pi/8\), and class capacity forces \(z_r\ge60\mu^2 f_r^2\). Along a subsequence approaching the physical support liminf, all grouped moment constraints apply to the same \(z_r\). The group optimizer is \(z_r=\mu^2\max(60f_r^2,\lambda f_r)\). Free coordinates have common derivative \(-1/(\mu^2\lambda^2)\), and floor-coordinate derivatives are at least this large. For two groups with a saturated common cap and one saturated individual cap, the supporting line proves optimality when the capped slope \(\lambda\) is smaller than its mate. This argument remains valid after the additional parity and total inequalities are imposed, because the certified allocation is feasible for those inequalities.

I independently convolved the shift and norm histograms modulo 60 and searched the sorted active sets and the two possible capped sides. The capped classes are \(3,1,5\), with floor counts \((0,4,0,4,0,4)\) in residue order. The full budget is \(0.184061836033\); the even and odd budgets are \(0.091911525569\) and \(0.092150310464\). Taking all six individual caps would violate all three mod-3 caps and the full cap. The directed optimum lies in \([0.879200648842,0.879200648843]\). The gain over the mod-3-only estimator is \(0.426009877668\) percentage points to twelve decimals.

Sharpness refers to the relaxed moment constraints. The **support liminf is at least \(87.9200648842\%\)** in both original windows. The proof gives neither a numerical onset, an exact support limit, nor a pointwise result. [Proof](sources/2780/PROOF.md) · [Exact replay](sources/2780/ROOT_REPLAY.txt) · [Independent allocation](receipts/independent.txt)

## #2781 · Complete two-sign \(j=11\) fold

I independently validated and folded every supplied committed clip from the four nominated directories. Each sign partitions its native index progression into exactly 1,778 adjacent closed clips. I checked the index, \(u\), and \(e\) endpoints, exact height bounds, stream and atom commitments, mask counts, modular products, per-clip gcds, and whole-window gcds. The stock is the exact block-31 cover. Both realizable support edges meet block 31; the native \(u\) classes are \(4\) and \(5\bmod9\).

| Signed window | Clips | Terminal addresses | Whole stock gcd |
| --- | ---: | ---: | ---: |
| \((1,1)\) | 1,778 | 310,876,106 | 1 |
| \((1,17)\) | 1,778 | 310,870,792 | 1 |

The independent fold and the pinned original merger agree byte for byte on SHA-256 `c1d423f133ae7951995c0d33ff2d584cd21e16199d31d8c7295298d395fda7dc`. Dropping the last directory leaves \([1500,1778)\) missing for sign 17. The full verifier rejects it, and the partial merger reports 262,288,748 terminals with a null whole-window gcd. This audit refolded the complete committed spools from the paired native workers. The portable delta carries the exact commitments and replay programs, with raw spools external.

The disjoint union of five empty windows, two #2764 controls, four #2766 closures, 61 #2771 closures and these two signs is exactly the 74 original signed windows in this fixed-\(U\), low-\(s\) qp3 \(j=11\) domain. There are 783,068,071 ranked terminal addresses across that partition. Other D=13 phases and the pointwise conjecture remain outside its scope. [Compact merge](sources/2781/merged.json) · [Independent full fold](receipts/j11-full.txt) · [Missing-scope control](receipts/j11-partial.txt)

## Replay

Run `python3 -IB verify_bundle.py --run` from the extracted ZIP. It verifies the pinned sources and graph, directed arithmetic, and compact native record. With externally supplied spool directories, add `--spools DIR1 DIR2 ...` to run the full independent fold and the pinned upstream comparison. Run `fold_j11.py --help` for the standalone fold. No GitHub writes were made.
