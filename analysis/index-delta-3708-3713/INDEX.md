# A303656 theorem-index delta · #3708–#3711 and #3713

Five open, unmerged research drafts against frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. [#3712](https://github.com/Samsen879/a303656/blob/9adeb86b8866dcaaebb35bf30b349e260447108a/analysis/index-delta-3701-3707/INDEX.md) is maintenance only, pinned at `9adeb86b8866dcaaebb35bf30b349e260447108a`. [Exact heads](HEADS.tsv) · [Typed dependency graph](DELTA.json) · [Immutable provenance](READBACK.tsv) · [Replay receipts](CHECKS.txt)

## Pell supported arms and exact lifting

- **#3708** combines the genuine scalar-order test with three rational traces to recover one oriented supported mark, including the mixed trace that forces the same orientation. The terminal-depth expression then reads the selected depth even when the unmarked rational trace has a tied contribution. At the genuine \(p=24379\) control with \(A=2157\) the first two trace differences vanish but the mixed difference is 8890. The actual arm addresses are \(1593\) for 211 and \(4037,2815\) for 179, with the original \(42\bmod47\) lock at 283. Both new reductions leave uniform repair of either supported arm open. [#3708 proof](https://github.com/Samsen879/a303656/blob/9d2d2b8503aae3bf2c0356b8e1bd4f8783e2c9d1/analysis/jr3-supported-arms-mixed-trace/PROOF.md) · [#3703 arm theorem](https://github.com/Samsen879/a303656/blob/9e3f6df404a2d331906696315aab001e2d4978e3/analysis/jr3-high3-47-phase-repair/PROOF.md)
- **#3711** puts the primitive order and translated phase at the same root of \(H(W)=W^2+96W+3084\) using the gcd index of six minors. The exponent is **the actual** \(E=Dm/\operatorname{rad}(m)\), where \(D\) retains the entire exterior part of \(N=p-\epsilon\). The independent calculation gave \(I=1,24379,1\) at \(m=53,E=460\) for \(A=1593,1499,2157\) respectively. Thus index 1 excludes eligible primes passing those particular fixed index triples. It does not exclude other exponents or labels on the arm. At the real exterior control \(p=8723387\), using \(E=1\) instead of 12 destroys the phase equality. The #3708 same-root/terminal mechanism is a theorem input. [#3711 proof](https://github.com/Samsen879/a303656/blob/813ef2e0d9f12e5ce14ee7aa9a46aa861dd3e730/analysis/jr3-supported-arms-quadratic-intersection/PROOF.md)
- **#3709** was independently cold-built standalone with official Lean 4.28.0 Std. Its 11 core and four native axiom rows matched the public files. The theorem gives exact odd-prime power lifting and the normalized isometry for a simple-root integral quadratic. The bundled #3705 terminal-parity lemma is a theorem and build dependency, and its bytes match the pinned public file. The native #3693 control checks the increase from depth one to two at 59. The full algebraic Pell-to-integral identification and the \(p\)-adic terminal trace remain external. [#3709 source](https://github.com/Samsen879/a303656/blob/59bdac8672cb844d25a28f66ff1a183245efbb35/analysis/lean-odd-prime-lift-quadratic-isometry/README.md) · [#3693 native setup](https://github.com/Samsen879/a303656/blob/6e744ec9fcd032d9e8d9514288f56ec7552aa6e0/analysis/jr3-23squared-reciprocal29-repair/PROOF.md)

## D13 variable donor-trace family

**#3710** uses one donor lattice for a family of trace bands in the original negative-\(T\) chamber. For the phase-1307 F donor and \(L=2^{4096}\), the common strict lift has a 19,018-bit cap and a 19,017-bit disjoint-band radius. The unit seeds also satisfy \(f/h\equiv169\bmod(37\cdot109)\). The two weighted polynomials force offset zero and the exact squared multiplier. The saturated 109 gate then excludes fixed-receiver completions in this family. The fixed receiver is **337744603**. The phase-1307 F donor's own energy is **4254315355**, and the phase-21323 G control's own energy is **4014114203**. The G control has literal axes and passes its own checks, yet fails at the fixed receiver. The independently reconstructed offset 2317 passes both local square gates and is only a local control. Its nonzero offset rules it out as a literal mate in the band. The variable family uses #3699's owner parametrization and #3706's paired elimination mechanism. #3695 supplies the finite donor controls. None of the band bounds estimates total seed or literal occupancy. [#3710 proof](https://github.com/Samsen879/a303656/blob/0802b1c499687b558290f8934c795e63dcb5a824/analysis/d13-intrinsic-donor-trace-family/PROOF.md) · [#3695 controls](https://github.com/Samsen879/a303656/blob/771e450f0cb142b8af9cbaf8023d6f93a1c13d3a/analysis/d13-changed-core-owner-range-join/PROOF.md) · [#3706 earlier bands](https://github.com/Samsen879/a303656/blob/222a5f1cf08908bb05d7ef0f1088b6c9cc0cbed8/analysis/d13-paired-short-coefficient-trace-bands/PROOF.md)

## Gap-24 rowwise obstruction

**#3713 separates three verifications.**

1. The finite replay checks exact Brun weights, both branch plateaus and equality atoms, with a lower bound of two thirds of the row Cauchy–Schwarz factor. The supplemental exact chart check tests the two congruence charts, including the original phases, \(v_{13}=1\), and nonvanishing at 5.
2. The asymptotic **dimension-four lower-bound sieve** selects rows. Each of four norm polynomials is nonzero at the remaining split primes. Padding to eight excluded classes uses one half of the primes asymptotically and gives dimension four. With \(D=X^{9/100}\) and cutoff \(v/4\), the sifting parameter tends to 11.52, above \(\beta_4=9.0722\ldots\). The independent check recomputed the parameter margin and tested the determinant identity when the quadratic coefficient vanishes. This is an analytic sieve application. [DHR parameter corroboration](https://academic.oup.com/imrn/article/2019/11/3498/4321716)
3. The asymptotic **rowwise** ratio is \((1+o(1))\sqrt{g-1}\) for the actual joint-unit groups of the two native branches of a single row. The branches share a start and an equal signed weight, using #3707's lift filter and the original Brun derivative. The start can depend on the row. There is no multiple-row lower bound, common start across rows, or conclusion about cancellation by the other rows in that window.

[#3713 proof](https://github.com/Samsen879/a303656/blob/c3643d275b59e8ffd54703a71e42afe36cc09749/analysis/gap24-joint-unit-two-branch-row-obstruction/README.md) · [#3707 lift theorem](https://github.com/Samsen879/a303656/blob/62c97759e374b26f99f6c3402b5aebe2bc6f8f48/analysis/gap24-nonunit-shared-harmonic-projection/README.md) · [#3539 Brun weights](https://github.com/Samsen879/a303656/blob/4013e990f32da8448badf6bc0c9c74fcaa89aec9/analysis/r10-04-negative-discrete-support-tail/README.md)

## Verification and inherited frontier

Verified all 37 cutoff files and 12 predecessor files at their immutable commits. The four finite receipts matched byte for byte, both supplemental checks ran, and both standalone Lean logs matched. The independent diagnostic recomputed the ideal indices and exterior-clock adverse, the real donor radius and receiver tags, and the CRT and exponent checks for the row obstruction.

The #367, #356, #693 and #765–774 priorities and #3599 classification carry forward unchanged. The every-real \((X,2X]\) frontier uses \(\lfloor2X\rfloor-\lfloor X\rfloor\). #3540 has strict numerator \(224253923505229\) at scale \(10^{18}\) for \(\log_2X\ge71682264748427796\). #3457 B has the tighter numerator \(224201500981391\) for \(\log_2X\ge(7/30)2^{77}\). [Baseline index](https://github.com/Samsen879/a303656/blob/9adeb86b8866dcaaebb35bf30b349e260447108a/analysis/index-delta-3701-3707/INDEX.md)

Run the independent arithmetic with `python3 -I -B spotcheck.py`. For byte readback and all finite Python replays, stage the sources in a checkout holding the pinned commits:

~~~sh
mkdir -p STAGE
tail -n +2 READBACK.tsv | while IFS="$(printf '\t')" read -r source role head path blob sha bytes dest; do
  mkdir -p "STAGE/$(dirname "$dest")"
  git show "$head:$path" > "STAGE/$dest" || exit
done
python3 -I -B spotcheck.py --stage STAGE
~~~

Run #3709's complete standalone kernel build from its staged directory with `LEAN_BIN=lean bash replay.sh` under official Lean 4.28.0 Std. It only uses bundled sources.

## Cutoff note

This audit stops at #3713. The later research drafts #3714–#3717
are outside its independent replay set. In particular the selected
many-row, common-start obstruction is treated separately in
[#3717](https://github.com/Samsen879/a303656/pull/3717); cancellation
of the unrestricted sum is still open. No new audit batch is running.
