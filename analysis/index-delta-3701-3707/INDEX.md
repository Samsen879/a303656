# A303656 theorem-index delta · #3701–#3707

Six open, unmerged research drafts at the requested cutoff. [#3704](https://github.com/Samsen879/a303656/blob/964dc1637e47876087f6380c4599dfe1403b360d/analysis/index-delta-3694-3699/INDEX.md) is the maintenance baseline, pinned at `964dc1637e47876087f6380c4599dfe1403b360d`. Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. [Head matrix](HEADS.tsv) · [Typed dependency graph](DELTA.json) · [Immutable byte provenance](READBACK.tsv) · [Re-verification receipts](CHECKS.txt)

## Gap-24 signed estimates

- **#3701** gains \(X^{-7/3000+\xi}\) on the off-diagonal \(\ell^1\) contribution in its pointwise estimate for a **fixed** \(p,g,W,A\) group of \(q=pgr\), the common interior completion band, compatible unit sheets and the literal paired endpoints. Factoring the common \(g\)-Kloosterman term leaves genuinely distinct complementary primes. The finite replay checks eight native atoms and the flat complementary spectrum. A triangle sum over all \(p,g\) and harmonic groups still exceeds \(X^{2/3}\). The theorem uses #3698's CRT structure, #3629's physical weights and #3683's endpoint arithmetic envelope. [#3701 proof](https://github.com/Samsen879/a303656/blob/b386dd78e90e9c1c73930bb0e26c0607332dbf31/analysis/gap24-distinct-complementary-prime-correlation/README.md)
- **#3707** aggregates **only \(p\mid h\) or \(g\mid h\)**, including their overlap, on the stated \(q=pgr\) scales and unit sheets. The lift phase is independent of the original sheet modulus \(W\), so the original signed coefficients combine at each virtual point before the positive support count is applied. The sector exponents for \(p\mid h,\ g\mid h,\ pg\mid h\) are \(329/500,17/30,17/30\). Both literal endpoint corrections are retained. The joint-unit Ramanujan filter leaves the true signed native lift with coefficient \((1-1/p)(1-1/g)\). Cancellation of that term across rows or moduli remains open. #3629 supplies the endpoint and completion inputs. #3701 and #3698 give scope comparisons for the untreated unit contribution. [#3707 proof](https://github.com/Samsen879/a303656/blob/62c97759e374b26f99f6c3402b5aebe2bc6f8f48/analysis/gap24-nonunit-shared-harmonic-projection/README.md)

## D13 prescribed traces and two disjoint excluded bands

- **#3702** bounds a prescribed whole-stock trace fibre in the required height cone by at most two positive rational-square roots, using short integer coefficients. The replay generates three authenticated fibres from exact trace inputs and uses the split Euclidean method. The F equal-trace fibre gives the nonliteral ratio 13. The F fibre with the G trace gives \(212139/6529\) and fails the fixed-receiver integer signed-square test. Reversing the donor recovers the existing F-positive. #3699 supplies both the owner/height parametrization and the native fixture. The generic rank-three method was not run. [#3702 proof](https://github.com/Samsen879/a303656/blob/5bef0d573cb7bcd48008a4fa94a4a43bbd087242/analysis/d13-whole-stock-trace-fibre-generator/PROOF.md)
- **#3706** excludes precisely the **two disjoint F bands** at fixed receiver \(337744603\). The radii have 27,284 and 27,263 bits. Adjacent Euclidean lifts eliminate the common offset, so each band reduces to one ratio at zero offset, with the same two obstructions as #3702. Independent arithmetic regenerated both exact radius hashes and the disjointness inequality. The phase-21186 G control has its own energy \(555970075\), and its actual axes still fail at the fixed receiver in the adverse direction. The separate G-donor band only recovers the existing F-positive at zero offset. #3702 supplies the quartic and fixture, while the two-polynomial band elimination is new. No complement or receiver inventory was searched. [#3706 proof](https://github.com/Samsen879/a303656/blob/222a5f1cf08908bb05d7ef0f1088b6c9cc0cbed8/analysis/d13-paired-short-coefficient-trace-bands/PROOF.md)

## Pell repair and formal terminal depths

- **#3703** replaces #3696's nonintrinsic high-3 cylinder \(B=1468363815\) by two residual failures \(BQ\cdot53\) and \(BQ\cdot89\), where \(Q=19\cdot31\cdot15467\), while the three intrinsic divisors stay fixed. Outside the intrinsic gates on \(B\mid k\), the augmented panel succeeds when \(Q\nmid k\) or both 53 and 89 are absent. The new actual phase \(42\bmod47\) pairs with 283. The independent checker also confirmed the adverse original odd-depth order-47 mark whose two addresses \(0,46\bmod47\) both fail. The structural criterion for uniform coverage of the two even arms uses actual supported marks, all scalar locks and odd terminal depth. The two residual gates are finite-panel failures. [#3703 proof](https://github.com/Samsen879/a303656/blob/9e3f6df404a2d331906696315aab001e2d4978e3/analysis/jr3-high3-47-phase-repair/PROOF.md)
- **#3705** cold-built in official Lean 4.28.0 Std and matched 12 core and seven native axiom rows. It proves the conditional terminal parity equivalence and the unordered reciprocal depth split. The finite #3693 fixture at \(p=59\) has rational primitive depth 2, marked depths \(1,1\), and original units 21 and 30 on the two phases. #3693 supplies that certificate fixture. The abstract Lean lemmas still assume the stated quotient isometry and reciprocal depth hypotheses. The general \(p\)-adic derivations remain external. [#3705 source](https://github.com/Samsen879/a303656/blob/b2b2645e176c19b293f8ddaf0fc627a6b0f7f28a/analysis/lean-terminal-parity-reciprocal-depth-3693/README.md)

## Verification and carried frontier

Verified all 40 cutoff paths and 16 predecessor files or manifests at exact commits. All five Python replays matched their published bytes. The fresh official Lean build authenticated six public source manifests and all 72 entries. The independent checker also tested the shared lift phase in two unit sheets and the nonzero joint-unit native multiplier.

The #367, #356, #693 and #765–774 priorities and the #3599 classification carry forward unchanged. The effective every-real \((X,2X]\) frontier still uses \(\lfloor2X\rfloor-\lfloor X\rfloor\). #3540 gives strict numerator \(224253923505229\) at scale \(10^{18}\) for \(\log_2X\ge71682264748427796\). #3457 B gives the tighter numerator \(224201500981391\) for \(\log_2X\ge(7/30)2^{77}\). [Baseline index](https://github.com/Samsen879/a303656/blob/964dc1637e47876087f6380c4599dfe1403b360d/analysis/index-delta-3694-3699/INDEX.md)

Run the independent arithmetic with `python3 -I -B spotcheck.py`. To rerun the finite Python certificates, materialize each immutable source at its relative `stage_path` using `READBACK.tsv`:

~~~sh
mkdir -p STAGE
tail -n +2 READBACK.tsv | while IFS="$(printf '\t')" read -r source role head path blob sha bytes dest; do
  mkdir -p "STAGE/$(dirname "$dest")"
  git show "$head:$path" > "STAGE/$dest" || exit
done
python3 -I -B spotcheck.py --stage STAGE
~~~

The #3705 standalone core runs with `bash replay.sh --core`. Its full native replay takes the six complete source directories in the order pinned by `SOURCE_PINS.txt`. The readback includes the exact manifest for each directory.
