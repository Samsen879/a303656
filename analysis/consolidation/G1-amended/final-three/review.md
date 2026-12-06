# Last three G1 edges: scope decision and replay

This applies only to the candidate derived from the unchanged W1/K03c ledger
in the parent directory's README. The three references survive in
`historical_links.json`. This changes three dependency fields in the derived
ledger, and nothing else. The original ledger, original strict validator, all
85 positively reviewed edges, and prior review receipts remain unchanged.

## #1819 → #1803: method provenance

The operative inputs are distinct. At the immutable heads below:

- [#1803, lines 15–45](https://github.com/Samsen879/a303656/blob/4f17ee4b0f01211a51c824c094e6d7d59d176dd2/analysis/analysis/native_kappa_uniform_shifted_weight_moment/README.md#L15-L45)
  bounds high moments of the earlier retained multiplicity with
  `f_lambda(v)=1_{2∤v} kappa(v) (r_2(v)/4)^lambda`, for fixed
  `lambda>1`. In particular, its weight at a positive inert-prime power
  is zero. Neither its multiplicity inequality nor its Hölder
  deduplication is used in #1819. The parent's list of three related
  sources at line 115 does not identify an additional operand from #1803.
- [#1819, lines 104–110](https://github.com/Samsen879/a303656/blob/8c3b4a873d7412de90402928f78a08020724ebb0/analysis/analysis/native_kappa_one_direction_natural_order/README.md#L104-L110)
  instead removes large inert-square divisibility with the **unfiltered**
  two-representation weight, deduplicates by bounded Gaussian
  allocations after the oriented sieve, then invokes an **unweighted**
  split-prime-marked estimate. The unfiltered weight is genuinely
  different: `r_2(3^2)=4` but the filtered #1803 weight there is zero.
- [#1810, lines 44–52](https://github.com/Samsen879/a303656/blob/4ff5ba8ad8f1c61d34d16da545048a3d1634cea9/analysis/analysis/native_kappa_natural_representation_mass/README.md#L44-L52)
  contains exactly the inert-square input. In either orientation
  write `n-s=p²u` for the stripped side (interchange the shifts as
  needed) and translate/divide **both** physical endpoints. If
  `v_p(h)=1`, the other norm is impossible. If `p²|h`, both sides
  divide by `p²`. Otherwise the primitive affine forms are
  `u,p²u±h`. In the range `p≤X^(1/10)`, the new left endpoint is
  comparable to `X/p²`, and the new interval length `Y/p²` is at
  least a constant times `(X/p²)^(3/4)` for large X. The product
  polynomial norm is `O(X²)`, compatible with the theorem at
  `delta=1/4`. Good odd primes have two distinct roots; the two
  Euler log powers from split-prime first weights 2 cancel the
  two sieve log powers. The bad prime factors are bounded by a
  constant times `∏_{q|h}(1+O(1/q))` (and at most one extra p);
  this is bounded using the actual `sum_{q|h}1/q≤C0` premise.
  For the underlying local convention use [Henriot, Corollary 2](https://arxiv.org/pdf/1102.1643)
  with [the erratum](https://doi.org/10.1017/S0305004114000280).
  The resulting `O_C0(Y/p²)` is the input already proved in
  #1810; it is not derived from the filtered #1803 moment.
- [#1814, lines 25–36](https://github.com/Samsen879/a303656/blob/b502b67fbb540b99115a9829433fc207cced6870/analysis/analysis/native_kappa_true_weight_tilt_obstruction/README.md#L25-L36)
  gives the required exact form `O_C0(Y L^(z-2))` for the
  unweighted marked pairs, for `z∈[1/2,2]`. At `z=1±eta`
  the tail exponent relative to `Y/L` is `z-1-z log z<0`;
  `z=1` gives the unweighted upper bound. Both #1810 and #1814
  remain direct dependencies. No ruling is made on the global A303656
  conjecture or the full correctness of any pre-existing proof.

## #2773 → #2765: proof provenance

[#2773, lines 53–73](https://github.com/Samsen879/a303656/blob/a4e56267fb257f807531df2977ebb01d36592f57/analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md#L53-L73)
contains its own complete-sum proof (prime fourth moment, prime-power
lifting and multiplicativity), and adapts the congruence rectangle
argument to the singular cases and the even/odd charts.
[#2765, lines 3–10 and 58–75](https://github.com/Samsen879/a303656/blob/9b18e294fa932f42e32f5589b74e75bf52d26995/analysis/ordinary-mod3-wide-gap-determinant-twist/PROOF.md#L3-L75)
records the origin of the method but its old theorem assumes H odd
and 3∤H. It is not an input to the new even-H theorem.

## #3661 → #3656: comparison

[#3661, lines 3 and 28–64](https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md#L3-L64)
explicitly compares the earlier upper-estimate saturation
([#3656, line 70](https://github.com/Samsen879/a303656/blob/bb589845af370f660a8a8860d521b2547c59aab9/analysis/gap24-centred-short-start-gram-rms/README.md#L70))
with a lower bound obtained by counting new crossings and applying a
stationary-phase estimate. #3653 still supplies the original geometry
and Fourier degree. No signed RMS statement is transferred.

## Reproduce

From this directory, with the exact original inputs named in the parent
README and immutable historical objects present:

```sh
python3 -I -B scope_controls.py
python3 -I -B rerun.py --seed-dir "$FROZEN" --ledger "$LEDGER" \
  --repo "$REPO" --out /tmp/a303656-g1-final-three
```

The controls verify the three inert-prime valuation cases on 100
finite endpoint/sign fixtures only. The runner independently reproduces
the byte-identical original raw exit-1 report, checks both immutable
source lines for each moved edge, and compares the raw derived report
with exactly the three allowed diagnostics removed. It then checks all
85 immutable supporting receipts under the separately approved narrow
policy. Any extra, missing or changed diagnostic fails the runner.
This package does not change CI, touch main, or advance to G2.

## Replayed result (2026-12-06)

- Exact original raw diagnostic report: exit 1, 88 dependency warnings,
  no structural or quotation warnings; identical bytes to the archived
  independent run.
- Derived raw diagnostic report: exit 1, now exactly the 85 already
  reviewed supporting-edge warnings.
- Derived result **under the approved exact-edge policy**: exit 0,
  3,734 rows, 85 verified exceptions, zero blocking warnings, zero
  structural or policy errors. G1 STOP; G2 not launched.
- The derived ledger is deterministically generated by the replay;
  SHA-256: `588bf41270c30701a080d947b792c84ef518331ac3484d2baed7fc38ccf49dd8`.
  An independent structural diff checked the full original/derived row
  pairs and found exactly the three specified dependency-list edits.
- Four new edit-policy tests and the 13 prior strict-policy tests passed.
  Run `python3 -B -m unittest -v test_rerun` here for the new tests.
