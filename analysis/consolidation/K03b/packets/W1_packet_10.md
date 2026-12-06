# Adjudication packet 10 (25 disputes)

## PR #3149: Count and select literal H91 odd-depth reentries by signed CRT boxes
https://github.com/Samsen879/a303656/pull/3149 | head 4ba08fdf139b | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/h91_literal_recursive_odd_boxes/PROOF.md`

```text
# Signed finite boxes for recursive odd-depth reentry in H91

Keep the original literal Pell orbit and the three named inert primes of [#3146](https://github.com/Samsen879/a303656/pull/3146), including the retained H91 identities and gates. On a forced depth-four chart, write C_(p,d) for the unique class with valuation at least d. The indicator of odd valuation at least five is the signed sum
C_(p,5) − C_(p,6) + C_(p,7) − C_(p,8) + … .
This telescopes pointwise and includes reentry at higher odd depths. If a class does not meet the actual finite interval, its descendants vanish there. If it contains just one physical point, direct literal valuation determines the remaining contribution. Exact modular Pell evaluation terminates at the first nonzero digit; for the present integral quartic the value is strictly positive.

For two rows, multiply their respective signed columns. Intersect each pair of classes using noncoprime CRT, then count its literal integer representatives by floor differences. A genuine nonnegative prefix count follows from the indicator identity, so binary search finds each rank without scanning every coordinate. The exact window is closed and signed, with original t=C+Kz nonnegative in it. The chart retains the fixed 5039² read and original anchor congruence.

In the native window [-374054205127,245603549], the only nonzero box counts are 1525 at (5,5), −2 at (5,6), −1 at (6,5), and +1 at (5,7), for exactly 1,523 matches. The left endpoint has (1,5,6); the 
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "finite odd-depth reentry counts",
 "headline": "Signed CRT boxes count and rank the two-row odd-depth reentries on the original retained chart, including one depth-seven reentry.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3146
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "total chart matches",
   "value": "1,523"
  },
  {
   "name": "depth-seven reentry rank",
   "value": "1522"
  },
  {
   "name": "first hit",
   "value": "−373562998029"
  },
  {
   "name": "second hit",
   "value": "−373317394480"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "For two rows, multiply their respective signed columns. Intersect each pair of classes using noncoprime CRT, then count its literal integer representatives by"
  },
  {
   "line": 9,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "In the native window [-374054205127,245603549], the only nonzero box counts are 1525 at (5,5), −2 at (5,6), −1 at (6,5), and +1 at"
  },
  {
   "line": 9,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "At z=0 the literal triple (1,5,7) restores one match at rank 1522. Native terminating depth seven at 161263 and depth eight at 1523"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "H91 odd-depth reentry census",
 "headline": "Signed CRT boxes exactly count and index higher odd-depth reentries in the literal H91 window while preserving the original valuation gates.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3146
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "exact matches",
   "value": "1,523"
  },
  {
   "name": "direct intersection controls",
   "value": "1,525"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Direct valuation checks the necessary representatives; the full physical interval is not scanned.",
 "evidence": [
  {
   "line": 4,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "C_(p,5) − C_(p,6) + C_(p,7) − C_(p,8) + … ."
  },
  {
   "line": 7,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "For two rows, multiply their respective signed columns. Intersect each pair of classes using noncoprime CRT, then count its literal integer representatives by floor differences."
  },
  {
   "line": 9,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "In the native window [-374054205127,245603549], the only nonzero box counts are 1525 at (5,5), −2 at (5,6), −1 at (6,5), and +1 at (5,7), for"
  },
  {
   "line": 11,
   "path": "analysis/h91_literal_recursive_odd_boxes/PROOF.md",
   "quote": "The second replay independently evaluates each of the 1,525 necessary intersection points by direct valuation. That is a control on the signed box count; the"
  }
 ]
}
```

## PR #3190: Exclude seven deep phases of the original D13 (951473,1) key
https://github.com/Samsen879/a303656/pull/3190 | head de2599f3e60e | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/d13-951473-tag1-deep-exclusion/README.md`

```text
# Fixed-U D13 (951473,1), deep phases j=2 through j=8

The seven deep keys of this original signature are excluded for
receiver 1694572635 in the fixed-U low-s qp3 positive-R, negative-L,
high-t branch. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d. This extends the
prior exclusion at j=1 for the same signature.

## Native equality before stock evaluation

The original denominator E is 42062010110491686169620305133262001.
The inclusive u=e/E endpoints are
[143890910056347081335826,146985479413395755500363].
At each phase the checker reconstructs e=1 mod 32, the original
phase modulus D_j=10336*3^(2*j+1), the original allocation cut
and inclusive band endpoints. It authenticates the original N,
two receiver anchors, stock owner fingerprints, all inherited
intervals and the sealed shallow result. The six live states
58, 77, 96, 210, 229 and 248 have both native ordered
orientations (31,33) and (33,31). No singleton survives.

At each of j=2 through 8 the sole uncovered interval is
[130491,310523) on lane 0. Its typed numeric image is identical
in all seven phases:

| Owner | Step | Residue | First | Last | Terms |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 31 | 279072 | 211889 | 333145202609 | 383386813841 | 180,032 |

The checker derives this equality separately from each phase's
closed native intervals and exact inherited owner intersections.
Their product congruence mod 27 is stable at 20 in the deep
phases. The individual signed product bands still have th
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "lower-phase signed-key transfer",
 "headline": "The seven independently derived deep-phase gaps share one numerical progression, whose exact stock checks exclude the remaining deep windows of (951473,1).",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3188
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "addresses",
   "value": "180,032"
  },
  {
   "name": "prime candidates",
   "value": "22,641"
  },
  {
   "name": "omission records",
   "value": "21"
  },
  {
   "name": "ledger",
   "value": "155/40/397"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The shallow j=1 exclusion is the separate result in #3188.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The seven separately derived original block-31 typed gaps are the same numerical AP. Verify its 180,032 points exactly once, then retain and replay all 21"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "22,641 exact primes fail real owner order and the three whole stock products have gcd one. Cold canonical receipt reproduced. This closes j=2…8 of this"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "951473 sign-1 deep phase exclusions",
 "headline": "Seven native deep phases share one progression whose prime order and stock checks eliminate each phase, with all phase-specific omission records independently constrained.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3188,
  3038
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "shared progression length",
   "value": "180032"
  },
  {
   "name": "primes failing owner order",
   "value": "22,641"
  },
  {
   "name": "phase-specific omission records",
   "value": "21"
  },
  {
   "name": "ledger nonempty exclusions",
   "value": "155"
  },
  {
   "name": "ledger empty keys",
   "value": "40"
  },
  {
   "name": "ledger open keys",
   "value": "397"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Seven new j=2 through j=8 retirements. The same-sign j=1 and the j=9 two-sign work are distinct scopes.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13-951473-tag1-deep-exclusion/README.md",
   "quote": "The seven deep keys of this original signature are excluded for"
  },
  {
   "line": 54,
   "path": "analysis/d13-951473-tag1-deep-exclusion/README.md",
   "quote": "reproduce the survivor lists in three tiles. There are 22,641"
  },
  {
   "line": 78,
   "path": "analysis/d13-951473-tag1-deep-exclusion/README.md",
   "quote": "and all 21 phase-specific omission rows without repeating"
  },
  {
   "line": 81,
   "path": "analysis/d13-951473-tag1-deep-exclusion/README.md",
   "quote": "ledger now has 155 nonempty exclusions, 40 empty keys and"
  }
 ]
}
```

## PR #3195: Use one authentic stock owner to exclude D13 (1155169,1) in all lower phases
https://github.com/Samsen879/a303656/pull/3195 | head e702058a74c5 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/d13-1155169-single-owner-all-phases/README.md`

```text
# Fixed-U D13 (1155169,1) by a single-owner factor projection

All eight original (j,1155169,1) keys for j=1 through j=8
are excluded for receiver 1694572635 in the fixed-U low-s
qp3 positive-R, negative-L, high-t branch. Frozen main
remains 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Owner selection before evaluation

For any native pair plan, a set of owners covering every
unordered live pair is sufficient for a unit-stock
certificate. For each selected owner include its factor's
interval in every ordered orientation in which that owner
is used. Unit gcd throughout these selected projections
contradicts every eligible pair. The proof uses actual
same-owner membership throughout. It applies independently
of whether the selected factor is the smaller one.
Singleton allocations need their own coverage proof.

Here the only surviving unordered pairs are (29,31) and
(31,32), with both physical directions for each in every
one of the fourteen live states at every phase. No
singleton remains. Owner 31 alone covers all these pairs.
The original denominator E is
51066851247830017899482295620038753, and the global
inclusive u=e/E interval is
[118517996816087279454212,121066887229402710489285].
The original e=1 mod 32, archived states, shallow/deep
allocation labels, signed phase cuts and both physical
band endpoints are reconstructed before evaluating stock.
The actual shallow u is 4 mod 27 and the deeper u is
22 mod 27. The checker retains these separately.

For an original ordere
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "lower-phase signed-key transfer",
 "headline": "Projecting the mandatory owner-31 factor in either true orientation sharply reduces checked terms and excludes all eight lower phases for (1155169,1).",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3190
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "unprojected new terms",
   "value": "10,941,874"
  },
  {
   "name": "projected terms",
   "value": "942,763"
  },
  {
   "name": "prime candidates",
   "value": "118,634"
  },
  {
   "name": "ledger",
   "value": "163 nonempty excluded, 40 empty, 389 open"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Every live native physical pair has exactly one block31 factor. Project its closed interval in either orientation instead of blindly scanning smaller slots, reducing 10,941,874"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Exact prime order check on 118,634 candidates and the complete per-tile inventory gcd prove all eight phases excluded. Actual larger-factor adverse and each missing tail"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 single stock-owner closure",
 "headline": "A covering projection onto the unique block-31 owner proves all eight lower-phase keys excluded for the pinned receiver and physical branch.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3190
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded phases",
   "value": "eight"
  },
  {
   "name": "unique new terms",
   "value": "942,763"
  },
  {
   "name": "exact order candidates",
   "value": "118,634"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact cover includes both possible orientations and preserves inherited bands.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13-1155169-single-owner-all-phases/README.md",
   "quote": "All eight original (j,1155169,1) keys for j=1 through j=8"
  },
  {
   "line": 10,
   "path": "analysis/d13-1155169-single-owner-all-phases/README.md",
   "quote": "For any native pair plan, a set of owners covering every"
  },
  {
   "line": 14,
   "path": "analysis/d13-1155169-single-owner-all-phases/README.md",
   "quote": "is used. Unit gcd throughout these selected projections"
  },
  {
   "line": 118,
   "path": "analysis/d13-1155169-single-owner-all-phases/README.md",
   "quote": "python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py"
  }
 ]
}
```

## PR #3255: D13 state 191: exclude the common p+1 label nonreuse subfamily
https://github.com/Samsen879/a303656/pull/3255 | head 57cfae75ce57 | created 2026-12-03 | disputed fields: status, polarity

Main document: `analysis/d13-state191-shared-plus-nonreuse/README.md`

```text
范围为原固定 \(U\)、\(j=1\)、签名 \((222241,1)\) 的状态 191，接收者为 `1694572635`。设 \(u=pq\)，\(p<q\)，\(L\le u\le U\)，其中

```text
L = 616035366399731492266849
U = 629284043240904691815553
u ≡ 131329 mod 279072
```

两个物理方向为 \((p,q)\equiv(8,9),(9,8)\pmod{17}\)。本证书排除的是**不同 \(p-1\) 阶、相同奇乘数 \(c\ge160\)、两侧的 \((r+1)/2\) 都等于同一素数 \(\lambda>12000\) 乘以 12000-平滑整数**的支路。公共乘数筛留下 \(c=169,171,175\)，对应 \(\lambda\) 上界为 \(39939,32809,19275\)。这些上界低于原 \(p-1\) 阶素数下界 `266663`，所以该支路两阶均未复用。

将以下三个公开文件与 `replay.mjs` 放在同一目录：

| 文件 | 固定输入 |
|---|---|
| `axes.json` | [原两组轴数据](https://raw.githubusercontent.com/Samsen879/a303656/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/axes.json) |
| `arithmetic.json` | [真实块 33 与原物理端点](https://raw.githubusercontent.com/Samsen879/a303656/23bdadf34e1cb363b71da8996e6250a1bf5afd5d/analysis/d13-j9-block33-eight-lanes-and-first-tile/arithmetic.json) |
| `receipt.json` | [浅相位带收据](https://raw.githubusercontent.com/Samsen879/a303656/03bb3a387bfc74ae691a19a558b9770d0f2b9a04/analysis/d13-qp3-222241-j8-singleton/receipt.json) |

运行 `node replay.mjs`。复验无需依赖包或联网。预期输出：

```text
PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106
```

证书使用 \(R=(\mathbb Z/M_{33})[x]/(x^2-3)\) 中的 \(\alpha=V_{W_+}(-4-2x)\)。如果真实库存因子 \(r\) 满足 \((r+1)/2=\lambda s\) 且 \(s\) 为 12000-平滑，那么 \(V_\lambda(\alpha)-2\) 在该因子上为零。700 个允许标签的原迹积和约化积都给出单位范数 gcd。两组反控都通过原高度、签名和四张迹表，但原 \(Epq\nmid N\)。整个状态和总账仍开放，真实命中仍需字面 \(k=N/(Epq)\) 和两条有符号整数平方差。

**分立 \(p+1
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state 191 common plus label",
 "headline": "A two-orientation quadratic-ring stock test rules out different minus orders with the same high odd multiplier and a common large plus label.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  3285
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "large shared label threshold",
   "value": "12000"
  },
  {
   "name": "character-passing labels",
   "value": "700"
  },
  {
   "name": "retained multipliers",
   "value": "169,171,175"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3285 explicitly subsumes the pair exclusion. The separate distinct-label capacity interface does not close that sector on its own.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/d13-state191-shared-plus-nonreuse/README.md",
   "quote": "两个物理方向为 \\((p,q)\\equiv(8,9),(9,8)\\pmod{17}\\)。本证书排除的是**不同 \\(p-1\\) 阶、相同奇乘数 \\(c\\ge160\\)、两侧的 \\((r+1)/2\\) 都等于同一素数 \\(\\lambda>12000\\) 乘以 12000-平滑整数**的支路。公共乘数筛留下 \\(c=169,171,175\\)，对应 \\(\\lambda\\) 上界为 \\(39939,32809,19275\\)。这些上界低于原 \\(p-1\\) 阶素数下界 `266663`，所以该支路两阶均未复用。"
  },
  {
   "line": 22,
   "path": "analysis/d13-state191-shared-plus-nonreuse/README.md",
   "quote": "PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 shared p-plus-one label veto",
 "headline": "Both physical orientations of state 191 fail for equal high odd multiplier and one common large p-plus-one label without order reuse.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2339,
  2988,
  3200
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "character-passing labels",
   "value": "700"
  },
  {
   "name": "distinct-label capacity",
   "value": "106"
  },
  {
   "name": "label cap at c=169",
   "value": "39939"
  },
  {
   "name": "label cap at c=171",
   "value": "32809"
  },
  {
   "name": "label cap at c=175",
   "value": "19275"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite product certificate does not cover distinct labels, reuse or all of state 191.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/d13-state191-shared-plus-nonreuse/README.md",
   "quote": "两个物理方向为 \\((p,q)\\equiv(8,9),(9,8)\\pmod{17}\\)。本证书排除的是**不同 \\(p-1\\) 阶、相同奇乘数 \\(c\\ge160\\)、两侧的 \\((r+1)/2\\) 都等于同一素数 \\(\\lambda>12000\\) 乘以 12000-平滑整数**的支路。公共乘数筛留下 \\(c=169,171,175\\)，对应 \\(\\lambda\\) 上界为 \\(39939,32809,19275\\)。这些上界低于原 \\(p-1\\) 阶素数下界 `266663`，所以该支路两阶均未复用。"
  },
  {
   "line": 25,
   "path": "analysis/d13-state191-shared-plus-nonreuse/README.md",
   "quote": "证书使用 \\(R=(\\mathbb Z/M_{33})[x]/(x^2-3)\\) 中的 \\(\\alpha=V_{W_+}(-4-2x)\\)。如果真实库存因子 \\(r\\) 满足 \\((r+1)/2=\\lambda s\\) 且 \\(s\\) 为 12000-平滑，那么 \\(V_\\lambda(\\alpha)-2\\) 在该因子上为零。700 个允许标签的原迹积和约化积都给出单位范数 gcd。两组反控都通过原高度、签名和四张迹表，但原 \\(Epq\\nmid N\\)。整个状态和总账仍开放，真实命中仍需字面 \\(k=N/(Epq)\\) 和两条有符号整数平方差。"
  },
  {
   "line": 27,
   "path": "analysis/d13-state191-shared-plus-nonreuse/README.md",
   "quote": "**分立 \\(p+1\\) 标签。** 若两侧各有唯一的大素因子 \\(\\lambda_p\\ne\\lambda_q\\)，且两个原阶均未复用，则在 \\(\\lambda_p,\\lambda_q\\) 处都有 \\(u\\not\\equiv\\pm1\\)。例如 \\(p\\equiv-1\\bmod\\lambda_p\\)，若 \\(q\\equiv-1\\)，则两侧共享标签；若 \\(q\\equiv1\\)，则 \\(\\lambda_p=\\ell_q\\)，构成原阶复用。因此共享标签的差值上界及 700 项名单不能用于这个分支。"
  }
 ]
}
```

## PR #3264: D13 state 191: exclude a complete squarefree-kernel upper-band subfamily
https://github.com/Samsen879/a303656/pull/3264 | head 79290a598737 | created 2026-12-03 | disputed fields: status

Main document: `analysis/d13-state191-j1-kernel-closure/PROOF.md`

```text
# A complete j=1 squarefree-kernel subfamily in native state 191

Use the exact equal odd c and equal smooth s, distinct large
p+1 labels, fixed original j=1 signed (222241,1) state 191
of [#3261](https://github.com/Samsen879/a303656/pull/3261).
We impose gap parameter j=1 from
that result, restricting to the upper s band which forces it to be
one; the original 3-adic chart itself remains unchanged.
The result excludes this full subfamily with c>=160 and squarefree
kernel of s dividing the fixed product 5*7*13*41*47*67*71.

Set d=16416, p0=1+d*c*266663 and
Sc=floor((floor(U/p0)-p0)/(2*d*c)). If floor(Sc/2)<s<=Sc,
the gap is q-p=2*d*c*s. Write s=K*t^2, K squarefree and t odd
since (p+1)/2 is odd. For each permitted K, and each first-factor
role r=8,9 modulo 17, solve

    2*d*c*K*t^2 = 17-2*r (mod 17).

The r condition is necessary for the other factor to occupy the
opposite role. Taking each mod-17 root and imposing odd parity
gives one mod-34 t interval. This enumerates the entire specified
kernel subfamily without enumerating any large label interval.

Next gcd(s,d*c)=1 is necessary, and p,q=-1 modulo s, so pq=1
modulo each prime divisor of s. The two original square differences
therefore reduce to the authentic sigma/sigma+52A minus the same
cleared square at pq=1. Requiring both to be squares at every
such prime gives a necessary screen, not a witness assertion.

For the surviving t's the exact congruences of p are

    p=1+d*c (mod 2*d*c), p=-1 (mod 2*s), p=r (mod 17).


```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state 191 equal-cofactor gap sector",
 "headline": "Exact CRT intervals exclude all candidates from the high-multiplier upper band with one gap step and the specified squarefree kernels.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  3255,
  3261
 ],
 "supersedes": [],
 "superseded_by": [
  3268
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "root-extracted addresses",
   "value": "17"
  },
  {
   "name": "coprime addresses",
   "value": "8"
  },
  {
   "name": "square-compatible addresses",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3268 replaces this restricted exclusion with a complete search in the equal smooth-cofactor high-c gap-j=1 sector.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "17 exact root-extracted addresses yield 8 coprime, 6 square-compatible and no in-cut CRT lift."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state-191 squarefree kernel",
 "headline": "An exhaustive two-role CRT lift check excludes the stated squarefree-kernel subfamily in the forced j1 native upper band.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3255,
  3261
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "role addresses",
   "value": "17"
  },
  {
   "name": "coprime addresses",
   "value": "8"
  },
  {
   "name": "square-compatible addresses",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite enumeration covers the stated kernels, closed height cuts and both roles. It neither scans all large labels nor retires the signed key.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state191-j1-kernel-closure/PROOF.md",
   "quote": "of [#3261](https://github.com/Samsen879/a303656/pull/3261)."
  },
  {
   "line": 39,
   "path": "analysis/d13-state191-j1-kernel-closure/PROOF.md",
   "quote": "17 role addresses, 8 coprime, 6 compatible with both necessary square"
  },
  {
   "line": 40,
   "path": "analysis/d13-state191-j1-kernel-closure/PROOF.md",
   "quote": "characters, and zero first CRT lifts inside the exact physical cut."
  }
 ]
}
```

## PR #3271: D13 state 191: weighted midpoint certificate for unequal smooth cofactor ratios
https://github.com/Samsen879/a303656/pull/3271 | head 9d636f6cb424 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/d13-state191-weighted-midpoint-gap2/PROOF.md`

```text
# Weighted midpoint extraction for unequal smooth cofactors

Retain the original signed state 191 (222241,1), receiver 1694572635,
original 3-adic phase j=1, both physical roles, and both exact closed
product bounds of [#3268](https://github.com/Samsen879/a303656/pull/3268).
The normalized p-1 multipliers on both sides are the same odd c>=160.
Write the p+1 smooth cofactors as s*a and s*b with gcd(a,b)=1 and
large prime labels lambda_p,lambda_q. Equality of a and b is not
required; the large labels in this sector are assumed distinct and
not reused from the other p-1 order.

Put w=16416c and h=w/2. Since s divides both (p+1)/2 and (q+1)/2,
and gcd(s,w)=1, the two odd order labels differ by 2*s*J for some
positive integer J. At t=(ell_p+ell_q)/2 we obtain the exact identities

    n_t=1+h*t, s | n_t,
    p=1+w(t-s*J), q=1+w(t+s*J),
    a*lambda_p=n_t/s-h*J, b*lambda_q=n_t/s+h*J.

Thus one factors the midpoint integer, then the two shifted
quantities, instead of scanning the large labels. In the unequal
case the labels need not be ordered the same way as p and q.
The #3268 J=1 stock products were taken before using primality of
the shifted quantities, so already rule out every ratio there.
That prior out-of-kernel projection is recovered at an even
midpoint and is not misclassified into this J=2 certificate.

## Complete scoped J=2 calculation

Here t is odd because the order labels are odd and s is odd.
The original roles force 1+w*t=0 mod 17, hence only one class mod 34.
For 
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state 191 weighted midpoint",
 "headline": "A midpoint factorization handles unequal smooth cofactors and exhausts the distinct-label gap-two sector using full products in both signed roles.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  3255,
  3268
 ],
 "supersedes": [],
 "superseded_by": [
  3285
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "gap",
   "value": "2"
  },
  {
   "name": "midpoint integers",
   "value": "303"
  },
  {
   "name": "physical projections",
   "value": "131"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3285 directly subsumes the stock exclusion; the extraction identity is still a separately useful method.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "303 midpoint integers, 131 actual-height projections, and both full projected products coprime to native M33."
  },
  {
   "line": 18,
   "path": "analysis/d13-state191-weighted-midpoint-gap2/PROOF.md",
   "quote": "a*lambda_p=n_t/s-h*J, b*lambda_q=n_t/s+h*J."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state-191 unequal-cofactor J=2 exclusion",
 "headline": "A weighted midpoint certificate and unit stock gcds exclude the original high odd common-multiplier J=2 sector in both physical orientations.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  3255,
  3268
 ],
 "supersedes": [],
 "superseded_by": [
  3285
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "in-height projections",
   "value": "131"
  },
  {
   "name": "remaining small-mask controls",
   "value": "two"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3285 explicitly subsumes this owner-33 exclusion by a broader stock floor and does not use the weighted-midpoint argument. Other stocks are outside that replacement.",
 "evidence": [
  {
   "line": 45,
   "path": "analysis/d13-state191-weighted-midpoint-gap2/PROOF.md",
   "quote": "The 131 in-height projections cover both physical orientations."
  },
  {
   "line": 53,
   "path": "analysis/d13-state191-weighted-midpoint-gap2/PROOF.md",
   "quote": "factors, separately for p and q, are both coprime to the exact M33"
  },
  {
   "line": 56,
   "path": "analysis/d13-state191-weighted-midpoint-gap2/PROOF.md",
   "quote": "No result is claimed for J>=3, smaller multipliers, other signed"
  }
 ]
}
```

## PR #3275: D13 state 191: recover all high-cofactor gaps by a single CRT lift
https://github.com/Samsen879/a303656/pull/3275 | head cf824b72be2e | created 2026-12-03 | disputed fields: status, polarity

Main document: `analysis/d13-state191-large-cofactor-gap-family/PROOF.md`

```text
# Simultaneous divisor and spacing bound across many original state 191 gaps

Keep state 191 signed (222241,1), original j=1 and both roles, with
the exact physical endpoints, reduced stock and quotient of
[#3271](https://github.com/Samsen879/a303656/pull/3271). This excludes
the common odd high multiplier c=169,171,175, distinct large
p+1 labels, gap J>=3 and common smooth cofactor s with 34s>S_c.
The original 3-adic phase is independent of this gap parameter.

Set w=16416c, h=w/2, r=sJ, and t the midpoint of the two
original p-1 labels. Thus p=1+w(t-r), q=1+w(t+r), and
n_t=1+h*t. The two halves (p+1)/2,(q+1)/2 are n_t∓hr,
both odd. As gcd(n_t,h)=1, their gcd equals gcd(n_t,r).
With distinct unique large primes their gcd is exactly the common
smooth part s. Hence gcd(J,n_t/s)=1. Also the two different prime
order labels t∓r force gcd(J,t)=1. Neither condition by itself
replaces actual stock membership or the literal quotient.

Use p0=1+w*266663 and S_c=floor((floor(U/p0)-p0)/(2w)).
The exact native height gives

    L <= (1+w*t)^2-w^2*r^2 <= U,
    1 <= r <= min(S_c,t-266663).

This is a closed interval for r at each t. The opposite roles
p,q ≡ (8,9) or (9,8) mod 17 force 1+wt=0 mod 17. For the role
b of p, r≡1-t mod 2 and 2wr≡17-2b mod 17. Join this to r≡0
mod s. Since s is coprime to 34 in the native roles, the resulting
CRT step is 34s. In the stated high-s sector there can be at
most one r in the whole true height interval, for each t,s,b.
Dividing this r by s recovers t
```

Claim-marker lines:
```text
analysis/d13-state191-large-cofactor-gap-family/PROOF.md:17: replaces actual stock membership or the literal quotient.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state 191 high-cofactor CRT",
 "headline": "Large common cofactors force at most one gap lift per midpoint and role, allowing exact stock exhaustion of the high-cofactor gap family.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  3271
 ],
 "supersedes": [],
 "superseded_by": [
  3285
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "midpoint factorizations",
   "value": "605"
  },
  {
   "name": "square-compatible projections",
   "value": "37"
  },
  {
   "name": "doubly coprime controls",
   "value": "27"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3285 explicitly subsumes this sector; lower cofactors were outside this computation.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "p+1 labels, gap J>=3 and common smooth cofactor s with 34s>S_c."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "37 square-compatible physical projections have both stock products coprime to authentic reduced M33"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 distinct-label high-cofactor veto",
 "headline": "A divisor and CRT spacing certificate exhausts the high-cofactor distinct-label sector of state 191 and rejects its genuine stock projections.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3271
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "midpoint factorizations",
   "value": "605"
  },
  {
   "name": "square-compatible projections",
   "value": "37"
  },
  {
   "name": "doubly coprime projections",
   "value": "27"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "At most one allowed gap per midpoint, divisor and role. The low-cofactor branch remains open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "[#3271](https://github.com/Samsen879/a303656/pull/3271). This excludes"
  },
  {
   "line": 7,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "p+1 labels, gap J>=3 and common smooth cofactor s with 34s>S_c."
  },
  {
   "line": 34,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "with these same closed endpoints; no low-s exclusion is claimed."
  },
  {
   "line": 50,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "The two products of all 37 square-compatible height projections"
  },
  {
   "line": 53,
   "path": "analysis/d13-state191-large-cofactor-gap-family/PROOF.md",
   "quote": "sector. The 27 doubly coprime projections independently fail"
  }
 ]
}
```

## PR #3276: D13: close native (30,31,35) by the complete canonical stock image
https://github.com/Samsen879/a303656/pull/3276 | head 1cf9ecf64086 | created 2026-12-03 | disputed fields: claim_type

Main document: `analysis/d13_p3_owner31_complete_stock_image/P3-IMAGE31.md`

```text
# One complete stock product for the canonical owner-31 image

This closes the original fixed-U j=9 high-s p3-only
(30,31,35) row with tag 17 and s=3168481. The scoped
ledger moves from 327 to 326 under the inherited
witness-to-quotient, owner-order, stock-allocation and
prime-floor assumptions.

## Projecting all prefixes at once

Let a,b,c be the factors from owners 30,31,35, and
set $y=ac$ and $E=p_3s$. The original candidate uses
$$
e=Eyb,\qquad
k=f_{28}q p_2(P/s)(R_{30}/a)(R_{31}/b)(R_{35}/c)
  \prod_{i\ne30,31,35}R_i,\qquad N=ek .
$$
In particular b must divide the authentic reduced
$R_{31}$. The independent closed cuts for e and k
give the product interval by intersecting
$E_L\le Eyb\le E_U$ and $K_LEyb\le N\le K_UEyb$.
Use its lower endpoint L and the final signed
endpoint U for the exact tagged phase and owner
orders. Here $L=34459251112766155524949642419976512$
and $U=35200344087427676155627688425301777$.

For each fixed prefix ($y\ge Y$), the original full
signed phase gives a class for b modulo
$M=32\cdot3^{19}$ by inverting Ey. Joined with
the owner-31 order class, it has period
12,013,134,522,912. The original upper bound is below
one full period for every allowed prefix, so a valid
b is the literal canonical lift.

The prefix owner orders have gcd 2736, and their
common factor with M is 144. Thus every actual prefix
has $y\equiv1\bmod144$. Reducing the exact signed
phase modulo 144 gives
$$
 b\equiv E^{-1}\theta\equiv17\pmod{144}.
$$
Join with $b\equiv1\bmod516
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=9 p3-only canonical owner-31 projection",
 "headline": "A reverse-room condition gives the exact relaxed owner-31 progression for all prefixes, and its unit stock product closes the signed row.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Inherited witness-to-quotient implication",
  "Original owner-order, stock allocation and prime-floor assumptions"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3266,
  3270
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "addresses",
   "value": "167,825"
  },
  {
   "name": "open after",
   "value": "326"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "",
 "evidence": [
  {
   "line": 4,
   "path": "analysis/d13_p3_owner31_complete_stock_image/P3-IMAGE31.md",
   "quote": "(30,31,35) row with tag 17 and s=3168481. The scoped"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "both physical cuts leave 167,825 addresses evaluated by two exact traversals with gcd 1."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 canonical owner-31 stock image",
 "headline": "Both exact product traversals over a faithful canonical owner-31 image give gcd one, eliminating the named D13 p3-only allocation row.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "tested addresses",
   "value": "167,825"
  },
  {
   "name": "open rows before",
   "value": "327"
  },
  {
   "name": "open rows after",
   "value": "326"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite verification inherits the named classification and stock assumptions. Its reverse projection is exact for the relaxed prefix model, with a separate faithful exclusion of genuine allocations.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13_p3_owner31_complete_stock_image/P3-IMAGE31.md",
   "quote": "This closes the original fixed-U j=9 high-s p3-only"
  },
  {
   "line": 47,
   "path": "analysis/d13_p3_owner31_complete_stock_image/P3-IMAGE31.md",
   "quote": "is covered by 167,825 addresses"
  },
  {
   "line": 73,
   "path": "analysis/d13_p3_owner31_complete_stock_image/P3-IMAGE31.md",
   "quote": "give the same residue and gcd 1"
  }
 ]
}
```

## PR #3280: D13 state 191: grouped CRT closes the s=1 high-multiplier gap family
https://github.com/Samsen879/a303656/pull/3280 | head 4b5d0b517b60 | created 2026-12-03 | disputed fields: status

Main document: `analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md`

```text
# Grouped CRT stock closure for the original state 191 s=1 sector

Retain the original signed chart, physical product cuts, exact
quotient and both physical roles of [#3275](https://github.com/Samsen879/a303656/pull/3275).
This proves the complementary common smooth cofactor s=1 branch
for gap J>=3, high common odd multiplier c=169,171,175, and
distinct large labels with no reuse. Original 3-adic phase j=1
is not the gap parameter J. No whole signed key is retired.

For w=16416c and n=1+w*t/2 the actual labels and candidates are

    ell_p=t-J, ell_q=t+J, p=1+w*ell_p, q=1+w*ell_q.

At each original midpoint t impose the closed J bounds from
L<= (1+wt)^2-w^2 J^2<=U and ell_p>=266663. The original parity
and physical roles give one class mod 34 per role. At primes
3,11,23,37,61 drop local addresses where either large order label
or a proposed p or q vanishes. A genuine pair of prime factors
and prime orders is far above these primes, so this is necessary.
At the latter four primes retain both genuine cleared square
tests with the original signed source constants.

A left mask on 34*3*11*23, or independently 34*37*61, has
period larger than the entire original J interval. Each accepted
left class admits at most one candidate; apply the complementary
masks and gcd(J,t*n)=1 to that candidate. Both groupings produce
the exact same 772 height projections. The grouping is not
equivalent to imposing only separate mean densities.

For a second simultaneous count, apply Möbius inversion
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state 191 unit-cofactor CRT",
 "headline": "Two grouped congruence joins and exact interval counts exhaust the high-multiplier, unit-cofactor gap family for distinct unreused labels.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  3255,
  3271,
  3275
 ],
 "supersedes": [],
 "superseded_by": [
  3285
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "height projections",
   "value": "772"
  },
  {
   "name": "closed addresses before",
   "value": "427,442"
  },
  {
   "name": "closed addresses after",
   "value": "323,175"
  },
  {
   "name": "projections with both prime orders",
   "value": "Eighty-nine"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3285 supersedes the scoped pair closure by using a complete floor on the same stock.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md",
   "quote": "This proves the complementary common smooth cofactor s=1 branch"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Two complementary CRT groupings give identical 772 height projections"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "state-191 grouped stock closure",
 "headline": "Two complementary CRT groupings close the native state-191 s1 sector by exact height counts and a coprime product of projected factors.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3271,
  3275
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "height projections",
   "value": "772"
  },
  {
   "name": "original addresses",
   "value": "427,442"
  },
  {
   "name": "Möbius-coprime addresses",
   "value": "323,175"
  },
  {
   "name": "two order-prime projections",
   "value": "89"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The two roles and three high shared c values are fixed. Other smooth cofactors and other signed-key branches are outside the closure.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md",
   "quote": "This proves the complementary common smooth cofactor s=1 branch"
  },
  {
   "line": 47,
   "path": "analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md",
   "quote": "testing exact order primality, with 89 remaining projections."
  },
  {
   "line": 59,
   "path": "analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md",
   "quote": "As in [#3271](https://github.com/Samsen879/a303656/pull/3271),"
  }
 ]
}
```

## PR #3309: Lean tool: exact ordered partner windows and residue counts
https://github.com/Samsen879/a303656/pull/3309 | head 549e8f115129 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/lean-ordered-factor-partner-window/README.md`

```text
# Ordered factor partner windows

For a fixed positive p, the closed product cut L ≤ p*q ≤ U gives the
integer partner interval from ceil(L/p) to floor(U/p). Take the maximum
of the lower endpoint, B, and the optional floor q0. The exact change
for an order constraint is listed below.

| Constraint | Endpoint change |
| --- | --- |
| p ≤ q | Raise lower endpoint to at least p |
| q ≤ p | Lower upper endpoint to at most p |
| p < q | Raise lower endpoint to at least p+1 |
| q < p | Lower upper endpoint to at most p−1 |

After these changes, write the interval as [lo,hi]. For class r modulo
D > 0 its first eligible address at or above lo is f = lo + ((r−lo) mod D).
The exact count is max(0, 1 + floor((hi−f)/D)). Thus a span at least
D−1 guarantees one address or more, and a span less than D has at most
one. A closed span exactly D−1 has exactly one per class. Both weak
orders may include the diagonal q=p.

The checked example uses p=6, B=2, L=19, U=90, q0=5, and r=0 mod 3.
The weak p≤q list is [6,9,12,15], the strict p<q list is [9,12,15],
the weak q≤p list is [6], and the strict q<p list is empty. Replacing
U=90 by U=89 drops the included endpoint 15 and changes the count from
4 to 3.

This is the Lean counterpart for the generic partner-window problem used by [the atlas #3303](https://github.com/Samsen879/a303656/pull/3303), not a verification of native stock products. The exact pinned CRT module is [#3304](https://github.com/Samsen879/a303656/pull/3304).

## Replay

Use Lean
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "ordered product partner windows",
 "headline": "Exact floor and ceiling cuts yield CRT partner counts for either factor order, including the diagonal overlap and the width needed for a hit.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3304
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "original toy cap",
   "value": "90"
  },
  {
   "name": "one-unit-reduced toy cap",
   "value": "89"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The native atlas #3303 motivates the product-cut shape. The checked tests establish the generic endpoints and do not evaluate native stock.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Proves the diagonal overlap characterization, first eligible CRT residue, cardinality and the exact width threshold."
  },
  {
   "line": 17,
   "path": "analysis/lean-ordered-factor-partner-window/README.md",
   "quote": "The exact count is max(0, 1 + floor((hi−f)/D))."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "formal ordered partner windows",
 "headline": "Lean verifies both ordered factor intervals, exact CRT start and cardinality, and the width threshold for residue coverage with optional floors and diagonal overlap.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3304
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "checked toolchain",
   "value": "4.28.0"
  },
  {
   "name": "exact closed span threshold",
   "value": "D−1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Generic exact arithmetic interface used by the atlas. The new proof verifies endpoints and counts, without asserting native stock membership.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/lean-ordered-factor-partner-window/README.md",
   "quote": "For a fixed positive p, the closed product cut L ≤ p*q ≤ U gives the"
  },
  {
   "line": 19,
   "path": "analysis/lean-ordered-factor-partner-window/README.md",
   "quote": "one. A closed span exactly D−1 has exactly one per class. Both weak"
  },
  {
   "line": 25,
   "path": "analysis/lean-ordered-factor-partner-window/README.md",
   "quote": "U=90 by U=89 drops the included endpoint 15 and changes the count from"
  },
  {
   "line": 28,
   "path": "analysis/lean-ordered-factor-partner-window/README.md",
   "quote": "not a verification of native stock products. The exact pinned CRT module is"
  }
 ]
}
```

## PR #3360: Lean: verify both original D=13 radicands with a reusable modular checker
https://github.com/Samsen879/a303656/pull/3360 | head a8c8d832ba20 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/lean-q6c-independent-two-radicand-local-checker/README.md`

```text
# Original two-radicand obstruction

This Lean 4.28.0 Std module checks the original A-side radicands at an
exact reconstructed trace T. It uses R0 = sigma - T² and R1 = R0 + 52A.

`report` computes the residues of A, sigma and T first. The ensuing
products and the canonical square-root enumeration only use residue-size
integers. Each output bit is true exactly when its radicand has a square
root modulo the supplied positive modulus. The two roots may differ.
Modulus zero returns no report. The proof applies to primes and composite
moduli, including higher powers.

A false bit excludes an integer square for that radicand and rules out
the original A-side at the fixed trace. `aSide_iff_signedInverse` gives
the exact converse at the integer level: in the original window retain
L < 0 < M, M + L > 0, the two exact squares, and the literal divisions
a = (M-L)/26 and b = (M+L)/2. This equivalence is for the A-side. The
S-side and the remaining original D13 witness conditions are external.

## Controls

Both exact traces are imported from the hash-pinned source bundles. The
checker shares their native A and sigma.

| Control | Modulus | R0 residue | R1 residue | Modular square bits |
|---|---:|---:|---:|---|
| f34 | 31 | 11 | 29 | false, false |
| f36 | 37 | 8 | 8 | false, false |
| f34 | 3 | 1 | 1 | true, true |
| f36 | 3 | 1 | 1 | true, true |

The mod-3 passes are genuine native false positives if used to
promote an integer witness. Synthetic controls exercise each single
obstruc
```

Claim-marker lines:
```text
analysis/lean-q6c-independent-two-radicand-local-checker/README.md:1: # Original two-radicand obstruction
analysis/lean-q6c-independent-two-radicand-local-checker/README.md:34: obstruction, a case that passes modulo 3 and fails modulo 9, a genuine
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Q6c reusable two-radicand checker",
 "headline": "Two independent modular flags exactly recognize the local root conditions, so a failed flag rules out the corresponding integer square at the given trace.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Native f34 and f36 examples use the pinned #3353/#3356 inputs. Even two exact squares do not establish the inverse divisions and sign conditions.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the two checker flags are equivalent to modular square-root existence."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "A false flag excludes an integer square,"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean independent D13 radicand gates",
 "headline": "Lean proves that two modular flags exactly detect separate square roots of the original radicands at every positive modulus and verifies native controls.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3353,
  3356
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Both flags can pass without the inverse divisibility and sign conditions needed for an integer witness.",
 "evidence": [
  {
   "line": 4,
   "path": "analysis/lean-q6c-independent-two-radicand-local-checker/README.md",
   "quote": "exact reconstructed trace T. It uses R0 = sigma - T² and R1 = R0 + 52A."
  },
  {
   "line": 8,
   "path": "analysis/lean-q6c-independent-two-radicand-local-checker/README.md",
   "quote": "integers. Each output bit is true exactly when its radicand has a square"
  },
  {
   "line": 13,
   "path": "analysis/lean-q6c-independent-two-radicand-local-checker/README.md",
   "quote": "A false bit excludes an integer square for that radicand and rules out"
  }
 ]
}
```

## PR #3402: A303656: verify the two-sevenths complete-window frontier
https://github.com/Samsen879/a303656/pull/3402 | head babe2c9ec27c | created 2026-12-03 | disputed fields: status

Main document: `analysis/r7-06-complete-window-two-sevenths-ledger/README.md`

```text
# R7-06 — two-sevenths finite-window certificate

For every real \(X\ge 2^{(2/7)2^{77}}\), the assembled bound for the A303656
exceptional proportion in \((X,2X]\) is strictly below
\(224201500994324/10^{18}\) (224.201500994324 ppm), with the denominator
\(\lfloor2X\rfloor-\lfloor X\rfloor\). The exceptional set consists of the
positive integers that have no representation \(a^2+b^2+3^u+5^v\) with
\(a,b,u,v\) nonnegative integers.

[INPUTS.md](INPUTS.md) states the proof interface and the all-real-window
assembly. [PINS.json](PINS.json) identifies the public inputs by commit, path
and Git blob. The raw Gaussian endpoint inequality is taken directly from
[#3395](https://github.com/Samsen879/a303656/blob/85326a30f1182ce91429689b61cb1697537bb9b2/analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md).
The global window conclusion uses that theorem together with the inherited
head, weighted AP, signed-band and complete mixed-tail inputs. It makes no
claim about an optimal onset or a pointwise representation theorem.

From the extracted directory, run:

```sh
python3 -I -B replay.py
```

The offline receipt regenerates the 7,200 mark fibres, both raw and signed
mark constants, complete-tail input and one upward-directed seven-term
ledger. The scaler is the byte-pinned Wave 292 max-slope implementation with
an exact local adapter. The other directed implementation is outside this
package. The receipt checks numerical hypotheses and arithmetic at the
single fixed \(Z,H_3,H_5\) tu
```

Claim-marker lines:
```text
analysis/r7-06-complete-window-two-sevenths-ledger/README.md:5: \(224201500994324/10^{18}\) (224.201500994324 ppm), with the denominator
analysis/r7-06-complete-window-two-sevenths-ledger/INPUTS.md:203: gate improves with \(X\). Finally the seven outward rational charges
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete-window onset tradeoff",
 "headline": "The verified seven-charge rational budget yields a strict global exception cap throughout the two-sevenths physical half-line.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  2214,
  2219,
  3286,
  3395
 ],
 "supersedes": [],
 "superseded_by": [
  3457
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "onset",
   "value": "X≥2^((2/7)2^77)"
  },
  {
   "name": "strict cap",
   "value": "224.201500994324 ppm"
  },
  {
   "name": "aggregate payment ticks",
   "value": "7,715,864"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3457 improves both coordinates with new endpoint and selector arguments. Its references to this PR retain the source pins for common inputs.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "every real X≥2^((2/7)2^77) has strict exception cap 224.201500994324 ppm"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "two-sevenths effective frontier",
 "headline": "A fixed-tuple ledger with the pinned endpoint and mixed-tail proofs certifies a strict actual exception ceiling for every real window beyond the two-sevenths onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2060,
  2214,
  2219,
  3286,
  3395
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "real sufficient onset",
   "value": "2^{(2/7)2^{77}}"
  },
  {
   "name": "strict whole-window numerator",
   "value": "224201500994324"
  },
  {
   "name": "strict cap",
   "unit": "ppm",
   "value": "224.201500994324"
  },
  {
   "name": "rounded total ticks",
   "value": "7715864"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Retains the seven directed payments. Dominates the older s=76 and s=77 tradeoffs; the s=75 tradeoff is earlier.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r7-06-complete-window-two-sevenths-ledger/README.md",
   "quote": "For every real \\(X\\ge 2^{(2/7)2^{77}}\\), the assembled bound for the A303656"
  },
  {
   "line": 5,
   "path": "analysis/r7-06-complete-window-two-sevenths-ledger/README.md",
   "quote": "\\(224201500994324/10^{18}\\) (224.201500994324 ppm), with the denominator"
  },
  {
   "line": 12,
   "path": "analysis/r7-06-complete-window-two-sevenths-ledger/README.md",
   "quote": "and Git blob. The raw Gaussian endpoint inequality is taken directly from"
  },
  {
   "line": 40,
   "path": "analysis/r7-06-complete-window-two-sevenths-ledger/README.md",
   "quote": "| This receipt | \\(2^{78}/7\\) | 224201500994324 |"
  },
  {
   "line": 45,
   "path": "analysis/r7-06-complete-window-two-sevenths-ledger/README.md",
   "quote": "incumbent at its own onset. It dominates the \\(s=76,77\\) points. The"
  }
 ]
}
```

## PR #3415: H91: distinguish rational K-norms from the original integer two-square condition
https://github.com/Samsen879/a303656/pull/3415 | head 7e481f75259e | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md`

```text
# H91 two-subfield norm check

Run `sha256sum -c SHA256SUMS` and `python3 -I -B h91_two_subfield_norm_check.py` after extraction. Both Python files are exact copies of the previously checked sources. The included fixture supplies literal E,S and replays nine positive identities, 47 negative gates, and e=73. No third-party Python packages are needed.

## Scope and conditional equivalence

Use K=Q(sqrt(10)), L=K(sqrt(11)), n=E+S(T0+STEP*u), and Z the sqrt(250) coordinate of gamma^n, with the exact constants in the verifier, u>=0. Put A=50Z^2+9, W=(A^2+44)/25, C=10079*1439*90227, and V=W/(1621*C^2). The locked branch has exact W depths 2,2,2,1 at the four indicated factors, Z=8 mod 25, and V=9 mod 88. In particular V is a positive integer prime to 110. The 25 check is `pell(E+S*T0,25)[1]==8` and `pell(S*STEP,25)==(1,0)` in the included fixture's Pell arithmetic.

Assume an exact witness xi in L^* for N_(L/K)(xi)=V. Write xi=a+b sqrt(10)+c sqrt(11)+d sqrt(110), with rational coordinates. Rationality of its norm gives ab=11cd. If (a,c) is nonzero, write (b,d)=r(11c,a) and obtain xi=(a+c sqrt(11))(1+r sqrt(110)). Otherwise use sqrt(10)=sqrt(110)/sqrt(11) to split xi. Thus xi=alpha beta in the two rational quadratic subfields Q(sqrt(11)) and Q(sqrt(110)). Write B=N_(Q(sqrt(110))/Q)(beta), which may have a sign and denominator.

For p outside {2,5,11} inert in Q(sqrt(11)), the alpha norm has even p-depth, so v_p(V)=v_p(B) mod 2. If p splits in Q(sqrt(10)), it is inert in Q(sqrt(110))
```

Claim-marker lines:
```text
analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md:34: The included frozen fixture matches [#3208 at commit 4cc514239eb6b380e43dfa6002b7a944dd4e380d](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_o
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "signed two-subfield norm parity",
 "headline": "A supplied complete relative norm splits into two rational quadratic norm factors, isolating the hidden prime parities still needed for the signed integer test.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "An exact witness xi for N_(L/K)(xi)=V",
  "The specified original locked branch and frozen signed and bounded reconstruction"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3164,
  3205,
  3208,
  3212
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native hidden-prime example",
   "value": "10531"
  },
  {
   "name": "native example index",
   "value": "1191"
  },
  {
   "name": "unlocked norm-producing exponent",
   "value": "1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The hidden-prime control does not establish a complete relative norm on any native index. The complete norm example is outside the lock.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "Assume an exact witness xi in L^* for N_(L/K)(xi)=V. Write xi=a+b sqrt(10)+c sqrt(11)+d sqrt(110), with rational coordinates. Rationality of its norm gives ab=11cd."
  },
  {
   "line": 11,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "For p outside {2,5,11} inert in Q(sqrt(11)), the alpha norm has even p-depth, so v_p(V)=v_p(B) mod 2. If p splits in Q(sqrt(10)), it"
  },
  {
   "line": 13,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "The norm split and parity equivalence above are elementary; the original signed/bounded iff is conditional on that reconstruction and on the specified locked"
  },
  {
   "line": 23,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "At original locked u=1191, V=10531*2608 mod 10531^2 and both characters at 10531 are -1. Hence the original signed integer norm fails. But 10531=321^2-110*29^2"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "relative norm and inert parity",
 "headline": "Given a rational relative norm witness, its quadratic-subfield factorization isolates an additional inert parity test for the original signed integer norm.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "An exact xi in L* with N_(L/K)(xi)=V for the specified locked branch"
 ],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3208
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "locked index",
   "value": "1191"
  },
  {
   "name": "inert prime in the failed integer test",
   "value": "10531"
  },
  {
   "name": "off-branch Pell exponent",
   "value": "1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The locked integer test fails, but membership of the whole frozen V in the relative norm image remains unknown. Off-branch norm witness and prime norm are controls only.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "Assume an exact witness xi in L^* for N_(L/K)(xi)=V. Write xi=a+b sqrt(10)+c sqrt(11)+d sqrt(110), with rational coordinates. Rationality of its norm gives ab=11cd. If (a,c)"
  },
  {
   "line": 11,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "Therefore W is an integer sum of two squares iff v_p(B) is even at every odd p outside {5,11} with (10/p)=(11/p)=-1. This follows by the"
  },
  {
   "line": 23,
   "path": "analysis/h91-two-quadratic-subfields-signed-norm/PROOF.md",
   "quote": "Membership of this **entire frozen V** in N_(L/K)(L^*) remains undetermined."
  }
 ]
}
```

## PR #3424: Verify bounded no-missing-word certificates in Lean on a native D13 slice
https://github.com/Samsen879/a303656/pull/3424 | head 3b7438187ca2 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/d13-observation-closure-lean/README.md`

```text
# Exact bounded observation closure certificates

`ObservationClosure.lean` extends the unchanged Std-only powerset
observer. A certificate is a pool of reference/target endpoint-set
pairs at each depth, including depth zero and the requested bound.
The checker verifies the initial singleton, both inclusions against
the next pool under every allowed letter, and the absence of a
nonempty-reference/empty-target pair. It rejects missing and spurious
states, truncation and out-of-range claims. No word or predecessor
history is required.

`exact_readback` proves that each accepted pool is exactly the
reachable pool as a set. `verify_sound` certifies that there is no
missing reference word up to and including the bound.
`certificate_exists_iff` proves the converse for in-range bounds
by constructing the exact visited pools. An accepted certificate
also forces the earlier word search to return `none` on that prefix
(`verified_seek_none`). The absence claim comes from the certificate
and does not rely on an unaccompanied search result.

`verified_language_inclusion` guarantees existence of a target path
for each driven word admitting a reference path. The endpoint sets
contain no choice of concrete path or predecessor. Multiple concrete
paths can realize the same word.

## Original D=13 control

The state-58 chart of the original j=1 key (279089,17) comes from
[#3296 at 290c034ea5a4ad49fbd3e0c8aee84af51458bab9](https://github.com/Samsen879/a303656/blob/290c034ea5a4ad49fbd3e0c8aee84af
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "D13 bounded observation closure",
 "headline": "An exact bounded endpoint-set closure certificate proves observation inclusion through the stated depth and rejects omitted pairs and changed transitions.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3374,
  3418
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native key",
   "value": "(279089,17)"
  },
  {
   "name": "native class modulus",
   "value": "520"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The #3296 native control preserves signed geometry and quotient. This establishes bounded observation closure for the supplied tables, which is separate from the completeness of the earlier search.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Proves soundness and completeness of the bounded certificate, with exact layer coverage and omission/altered-reader controls"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean bounded observation closure",
 "headline": "Lean proves soundness and completeness of exact bounded no-missing-word certificates, with a native D13 example and rejected omission and reader mutations.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3418
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite-language theorem and controls concern projected addresses. The certificate does not imply stock membership.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/d13-observation-closure-lean/README.md",
   "quote": "certifies that there is no"
  },
  {
   "line": 14,
   "path": "analysis/d13-observation-closure-lean/README.md",
   "quote": "missing reference word up to and including the bound."
  },
  {
   "line": 15,
   "path": "analysis/d13-observation-closure-lean/README.md",
   "quote": "proves the converse for in-range bounds"
  }
 ]
}
```

## PR #3431: Index #3426 and verify the fixed #356 wing release-depth edge
https://github.com/Samsen879/a303656/pull/3431 | head 5fd2c7b05522 | created 2026-12-03 | disputed fields: route, status, claim_type

Main document: `analysis/research-index-3426-356-wing-delta/AUDIT.md`

```text
# Independent index delta: the #356 finite-wing attachment

[DEPENDENCIES.json](DEPENDENCIES.json) pins the frozen main, exact
proofs and short re-verification routes. It records #3426 as a
completed dependency composition for the 121 original fixed q=4
charts of #693. The public proof, verifier and receipt were authenticated
by Git blob. The eleven polynomial lines, signed-root census and
earlier chart controls were outside this run. The #3411 fixed-shift
obstruction concerns a different quantifier from the #3426 bijection
after re-solving unit pivots.

## Selected historical edge

[#356](https://github.com/Samsen879/a303656/blob/20b4b6ceca75cec0750a76140e3c2dfe3e7bf745/analysis/r12_global_fixed68_fibre_discounts/README.md)
inherits the common-parent finite-wing attachment from
[#239](https://github.com/Samsen879/a303656/blob/c89bbda84d9a7e1b7b16e2dff4fc7e80ec05e21a/analysis/r12_joint_frontier_348437/README.md)
through the fixed-period packings and the fixed-67 upgrade. The edge
requires that the newly enforced rows still depend only on the full
frozen \(P_0,Q_0\) reads. A change of any later high wing digit then
preserves the chosen parent and the new constraints.

The replay computes the exact orders of 9 and \(5^{18}\) on the
authenticated fixed panel, modulo \(p\) for inert rows and \(p^2\)
for split rows. All 68 pairs divide \(P_0,Q_0\), including new
row 223 with \((111,37)\). The 5/29 pair has periods \((10,1)\)
modulo 25 and \((406,203)\) modulo 841, with the 5-term 
```

Claim-marker lines:
```text
analysis/research-index-3426-356-wing-delta/AUDIT.md:9: obstruction concerns a different quantifier from the #3426 bijection
```

**pass1**
```json
{
 "route": "META",
 "route_proposal": null,
 "subroute": "chart composition and wing-depth audit",
 "headline": "Pins the all-chart composition and rechecks the release-depth edge for the fixed #356 wing, separating the historical fixed-shift obstruction from root re-solving.",
 "claim_type": "NONE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "INFRA",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This index audit authenticates #3426 and verifies a scoped #356 dependency. The eleven source polynomial lines and root census were not rerun.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "charts of #693. The public proof, verifier and receipt were authenticated"
  },
  {
   "line": 8,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "earlier chart controls were outside this run. The #3411 fixed-shift"
  },
  {
   "line": 18,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "requires that the newly enforced rows still depend only on the full"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "fixed wing release-depth replay",
 "headline": "Exact reconstruction checks the 68 native axis periods and exhibits a literal depth-two control where releasing the bridge too early changes the original hit.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  239,
  356
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "axis-period pairs",
   "value": "68"
  },
  {
   "name": "inherited ledger corners",
   "value": "4,788"
  },
  {
   "name": "release prime",
   "value": "163"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The dependency index is accompanied by new finite checks. The 4,788-corner ledger is inherited.",
 "evidence": [
  {
   "line": 24,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "for split rows. All 68 pairs divide \\(P_0,Q_0\\), including new"
  },
  {
   "line": 30,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "by \\(P_0\\) gives label 2 at \\(89^2\\) again. Shifting by the odd part"
  },
  {
   "line": 81,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "digit 1 hits the requested row, and digit 2 avoids all four."
  },
  {
   "line": 82,
   "path": "analysis/research-index-3426-356-wing-delta/AUDIT.md",
   "quote": "The premature step \\(s_x/163\\) hits the retained row at its"
  }
 ]
}
```

## PR #3434: Exclude six native state-1 D13 stock allocations and deep singleton shells
https://github.com/Samsen879/a303656/pull/3434 | head afa974bf7866 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/d13-state1-stock-depth53/README.md`

```text
# Exact stock exclusions for the D13 state-1 signed (443713,17) row

This follows the seven open allocations in the pinned state-1 receipt, not just the relaxed address count of #3430. Keep e=E u, Q=N/E, T=gQ/u−13HEu, receiver tag 1694572635, step 279072, and the original inclusive signed height endpoints. The inherited prefix results and stock are those of the exact public inputs in INPUTS.txt.

For each of the five mixed two-owner arms, the compatible ordered classes follow from the owner orders in the pinned receipt. Round their inherited strict factor floors to their corresponding residue classes. In each arm the minimum product exceeds the original upper u bound by 13,584,238,317,130,176, so all five are empty.

For (31,31), the smaller factor cannot exceed floor(sqrt U)=561415468629. The residue join and inherited floors put it in one of 25841,31009,56849,62017 mod 93024. Compute the product of each entire clipped progression modulo the exact M31. All four products are units. No possible smaller factor on a literal (31,31) arm can divide M31, so this arm is empty without a primality scan.

For the remaining owner-31 singleton, define C=σ+52A and P(u)=C u²−(gQ−13HEu²)². A genuine singleton divides M31 and is a unit at 53. Thus P(u) and C−T² have the same 53-adic valuation. The four simple roots mod 53 uniquely lift to 15011514945,18719934231,3444426898,7152846184 mod 53⁶. Intersect each lift with the actual signed progression and original endpoints, and fold the exact pr
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=1 owner-31 singleton depth",
 "headline": "Five mixed allocations fail the signed height, the repeated-owner pair fails stock, and four checked stock lifts eliminate singleton depths at least six.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3351,
  3430
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "addresses per deep lift",
   "value": "1,072,811"
  },
  {
   "name": "checked stock products",
   "value": "eight"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The receipt retains singleton depths zero through five. The separate pair work in #3358 uses a wider two-key scope.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "For each of the five mixed two-owner arms, the compatible ordered classes follow from the owner orders in the pinned receipt. Round their inherited"
  },
  {
   "line": 7,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "For (31,31), the smaller factor cannot exceed floor(sqrt U)=561415468629. The residue join and inherited floors put it in one of 25841,31009,56849,62017 mod 93024. Compute"
  },
  {
   "line": 9,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "This excludes all original singleton shells of depth at least six"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 state-one allocation exclusions",
 "headline": "Five mixed stock arms miss literal height, the equal-owner arm fails exact stock, and four clipped singleton lifts rule out depth six and deeper.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3430
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "mixed-arm height margin",
   "value": "13,584,238,317,130,176"
  },
  {
   "name": "singleton lift prime",
   "value": "53"
  },
  {
   "name": "minimum excluded depth",
   "value": "six"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Shallower singleton cases are not settled by the shell exclusion.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "For each of the five mixed two-owner arms, the compatible ordered classes follow from the owner orders in the pinned receipt. Round their inherited strict"
  },
  {
   "line": 7,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "For (31,31), the smaller factor cannot exceed floor(sqrt U)=561415468629. The residue join and inherited floors put it in one of 25841,31009,56849,62017 mod 93024. Compute the"
  },
  {
   "line": 9,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "For the remaining owner-31 singleton, define C=σ+52A and P(u)=C u²−(gQ−13HEu²)². A genuine singleton divides M31 and is a unit at 53. Thus P(u) and C−T²"
  },
  {
   "line": 11,
   "path": "analysis/d13-state1-stock-depth53/README.md",
   "quote": "The exact address u=308551685218576397240849 meets the projected sign and physical cuts, and P(u)=6·53⁷ mod 53⁸. It has gcd(u,M31)=1 and E u does not divide N."
  }
 ]
}
```

## PR #3481: Verify the original #356 shared stripe after literal row-163 deletion
https://github.com/Samsen879/a303656/pull/3481 | head f66b2aa32cbe | created 2026-12-03 | disputed fields: route, status, claim_type

Main document: `analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md`

```text
# A303656 priority index delta — #331 to #356 shared-stripe deletion

This is a bounded independent replay of the 31/271 union at the actual phase (1,0), targets 34, 109, and 130 modulo 133, and one original legal x-mod-9 domain for each target. The shared x-mod-5 coordinate and literal deletion by row 163 are both material. This audits a different charge from #356's 5/29 opposing-sign example, its three exact ordinary readers, and the inherited #3431 wing-release check.

## Exact compatibility

The literal label at an inert row p is 3^(1+2x)+5^(18y) modulo p. A mixed-grid cell in the 405-by-3 grid and a guard cell in the h-by-h grid, h=25 or 125, have a common lift if and only if their x residues agree modulo 5. The y moduli are coprime. Each compatible pair lifts once in the common period rectangle. For each mixed cell there are h^2/5 guard cells in the original denominator, including the cells that fail a guard. The restriction x mod 9 in D is already fixed by the mixed cell. The checker also verifies the literal mod-7 and mod-19 constraints on each D.

Let G_s count live guard cells in stripe s, C_s count the 31/271 union in that stripe before deletion, and C'_s count the same union after deleting the *actual* 163 target. The exact mixed charge is
    sum_s G_s C'_s / (405 h^2/5).
For h=25 this is the #356 at() calculation: q5() returns 25G, and at() divides the dot product by 3125 times 405. For h=125 the checker also retains the literal targets of rows 251 and 2251. Tha
```

**pass1**
```json
{
 "route": "META",
 "route_proposal": null,
 "subroute": "literal row-163 deletion audit",
 "headline": "Replays the frozen mixed-grid charge after literal deletion and compares two factored approximations that misprice the shared stripe.",
 "claim_type": "NONE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "INFRA",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "two-row charge at target 34",
   "value": "682/3375"
  },
  {
   "name": "two-row charge at targets 109 and 130",
   "value": "2003/10125"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The fresh finite mutations check the #356 calculation at three prescribed states. They do not evaluate the full frozen score.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "Let G_s count live guard cells in stripe s, C_s count the 31/271 union in that stripe before deletion, and C'_s count the same union"
  },
  {
   "line": 15,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "the deletion remains correlated with the 31/271 event"
  },
  {
   "line": 27,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "python3 -B verify.py | diff -u EXPECTED.txt -"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "mixed stripe literal deletion replay",
 "headline": "Independent literal rectangles verify three original mixed-stripe charges after row-163 deletion and expose exact errors from two simplifying mutations.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  331,
  356
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first native charge",
   "value": "682/3375"
  },
  {
   "name": "other two native charges",
   "value": "2003/10125"
  },
  {
   "name": "first erasure error",
   "value": "59/3375"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bounded reproduction is principal and the deliberately incorrect mutations are controls. It verifies neither all original cells nor the global score.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "This is a bounded independent replay of the 31/271 union"
  },
  {
   "line": 19,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "independently counts the corresponding uncompressed common rectangle"
  },
  {
   "line": 21,
   "path": "analysis/index-356-literal-delete-before-shared-stripe/AUDIT.md",
   "quote": "Mutation 1 undercharges by 59/3375."
  }
 ]
}
```

## PR #3496: Certify original-menu arithmetic-progression claims and the frozen-menu limit
https://github.com/Samsen879/a303656/pull/3496 | head 0dd876b080e9 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/pointwise-parametric-ap-certificates/README.md`

```text
# Parametric certificates for the original A303656 menu

A target is represented when
`n = a² + b² + 3^c + 5^d` with nonnegative integer parameters.
The active menu at `n` consists of **all ordered pairs** `(c,d)` with
`3^c + 5^d ≤ n`. Two different pairs with the same shift are still two
labels. Equality is active and has the witness `a = b = 0`.

## Obstruction transport theorem

Let `n(t) = A + Bt`, with `A > 1`, `B > 0`, and integer indices
`0 ≤ t ≤ H` or `t ≥ 0`. For a label of shift `s`, the first active
index is `t₀ = max(0, ceil((s − A)/B))`. The equivalence
`s ≤ n(t) iff t ≥ t₀` follows by division by the positive integer `B`.

For each claimed label, check the original pointwise obstruction at
`n(t₀)`, reconstructing `s` and `m₀ = n(t₀) − s`. The checker requires a
positive residual and fails closed at zero. The supported obstructions are:

| Test at the first active residual | Sufficient period |
| --- | --- |
| Certified prime `p ≡ 3 mod 4`, exact odd valuation `v_p(m₀) = e` | `p^(e+1)` |
| Exact `v₂(m₀) = v`, odd part `m₀/2^v ≡ 3 mod 4` | `2^(v+2)` |

If a later active target exists in scope, require its AP step `B` to be
divisible by the corresponding period. At every later target the residual
is `m₀ + B(t − t₀)`. Modulo `p^(e+1)` this preserves divisibility by
`p^e` and nondivisibility by `p^(e+1)`. Modulo `2^(v+2)` it
preserves the exact valuation and the odd part modulo 4.

A sum of two squares cannot have odd valuation at a prime `p ≡ 3 mod 4`.
If `p` divide
```

Claim-marker lines:
```text
analysis/pointwise-parametric-ap-certificates/README.md:16: For each claimed label, check the original pointwise obstruction at
analysis/pointwise-parametric-ap-certificates/README.md:42: certify a finite full-menu obstruction if all the needed rows pass.
analysis/pointwise-parametric-ap-certificates/README.md:43: The replay supplies no accepted full-menu obstruction. For an infinite
analysis/pointwise-parametric-ap-certificates/README.md:97: obstruction. The exact original witness is `8 = 0² + 0² + 3 + 5`.
analysis/pointwise-parametric-ap-certificates/README.md:102: target, even when its obstruction at a forged later target is valid.
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "fixed-menu arithmetic progression barrier",
 "headline": "Every fixed finite exponent menu misses an infinite subprogression of any original arithmetic progression, even though a growing menu permits infinitely many explicit witnesses.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3449
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The fixed-menu barrier is the main universal claim. The exact AP checker and the two infinite represented families are additional positive results.",
 "evidence": [
  {
   "line": 72,
   "path": "analysis/pointwise-parametric-ap-certificates/README.md",
   "quote": "Any fixed finite menu misses an infinite subprogression"
  },
  {
   "line": 83,
   "path": "analysis/pointwise-parametric-ap-certificates/README.md",
   "quote": "Starting sufficiently far along the class makes every residual positive,"
  }
 ]
}
```

**pass2**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "parametric original-menu families",
 "headline": "Exact parametric certificates produce two infinite represented subfamilies in one original progression and show why a fixed menu cannot certify the full progression.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3449
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "target progression",
   "value": "19 + 9ℕ"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The positive witness-family theorem is new pointwise progress. Fixed finite menus can miss an infinite subprogression, which is a separate barrier to that method.",
 "evidence": [
  {
   "line": 62,
   "path": "analysis/pointwise-parametric-ap-certificates/README.md",
   "quote": "Two distinct infinite families in `19 + 9ℕ` are"
  },
  {
   "line": 72,
   "path": "analysis/pointwise-parametric-ap-certificates/README.md",
   "quote": "## Any fixed finite menu misses an infinite subprogression"
  },
  {
   "line": 89,
   "path": "analysis/pointwise-parametric-ap-certificates/README.md",
   "quote": "`19 + 9ℕ`. It certifies failure of those fixed labels. The growing"
  }
 ]
}
```

## PR #3520: Classify fixed-support original failure certificates by eventual periodicity
https://github.com/Samsen879/a303656/pull/3520 | head 1ad1ef666fdc | created 2026-12-03 | disputed fields: route

Main document: `analysis/r9-05-fixed-cardinality-periodicity/README.md`

```text
# Eventual periodicity at fixed failure-prime support size

For each fixed K, the candidate integers admitting a complete
failure certificate using Q4 and at most K distinct inert primes
are effectively eventually periodic. The primes need not be
preselected or bounded, and may vary with the integer. Every
progression in the resulting finite residue union also supplies
genuine exceptions at its members n>1 below the general onset.

See [the proof](FIXED_CARDINALITY_THEOREM.md). Its reusable steps
are a finite-conductor transport with the exact repeat period
(not merely the length of a bounded lift), and a finitely branching
factor tree for palettes whose prime values can vary. All rows
refer to the same integer, the actual active menu is used, zero is
success, and both original labels of shift 28 remain present.

Offline exact arithmetic controls (Python standard library):

    python3 -B -O reduced_conductor.py
    python3 -B -O k2_tree_replay.py

The tree replay regenerates the adjacent results JSON. It finds
the empty six-node eventual union for K=2. The proof, not the
finite test, gives the general fixed-K conclusion. There is no
uniform support bound, no general emptiness result, and no proof
of the original conjecture. An independent theorem audit checked
the high-depth lift (including carries), Q4, initial nonunit
powers of 3, the exact repeating period, and finite branching.
```

Claim-marker lines:
```text
analysis/r9-05-fixed-cardinality-periodicity/COMPILER_AND_RESIDUE_HEIGHT.md:4: It is a structural theorem, not an assertion that any actual original counterexample
analysis/r9-05-fixed-cardinality-periodicity/COMPILER_AND_RESIDUE_HEIGHT.md:63: Any verified periods may replace exact orders if a larger search rectangle is
analysis/r9-05-fixed-cardinality-periodicity/COMPILER_AND_RESIDUE_HEIGHT.md:74: `m=n modM` is an original counterexample.
analysis/r9-05-fixed-cardinality-periodicity/COMPILER_AND_RESIDUE_HEIGHT.md:85: cannot stay bounded along a counterexample sequence unless they give an AP.
analysis/r9-05-fixed-cardinality-periodicity/COMPILER_AND_RESIDUE_HEIGHT.md:111: An exact sigma computation can replace the first smooth witness and gives
analysis/r9-05-fixed-cardinality-periodicity/FINITE_PALETTE_THEOREM.md:34: Every `F_P(n)` would be a genuine original counterexample, because every active
analysis/r9-05-fixed-cardinality-periodicity/FINITE_PALETTE_THEOREM.md:35: residual is positive and has a certified obstruction. The converse need not hold:
analysis/r9-05-fixed-cardinality-periodicity/FINITE_PALETTE_THEOREM.md:36: an actual counterexample may require primes outside P.
analysis/r9-05-fixed-cardinality-periodicity/FINITE_PALETTE_THEOREM.md:38: ### Theorem
analysis/r9-05-fixed-cardinality-periodicity/FINITE_PALETTE_THEOREM.md:93: **Lemma.** Fix any integer n and nonnegative c,d, and write
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "Q4 fixed-cardinality failure certificates",
 "headline": "A reduced conductor and forced-prime tree give effective eventual periodicity for original Q4 failure certificates with any fixed support cardinality.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "replayed support size",
   "value": "K=2"
  },
  {
   "name": "finite tree size",
   "value": "six-node"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The variable prime values and exact repeating period are essential. The empty eventual union is shown for the generic K=2 control only.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The exact low conductor and repeat period give a finitely branching forced-prime tree"
  },
  {
   "line": 3,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/README.md",
   "quote": "For each fixed K, the candidate integers admitting a complete"
  },
  {
   "line": 5,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/README.md",
   "quote": "are effectively eventually periodic."
  }
 ]
}
```

**pass2**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "fixed-cardinality failure periodicity",
 "headline": "For each fixed bound on inert failure primes, original counterexample certificates form an effectively eventually periodic set even though the prime values may depend on the integer.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "replayed support size",
   "value": "K=2"
  },
  {
   "name": "eventual-tree nodes",
   "value": "six-node"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "An unconditional theorem for each fixed K; eventual emptiness is checked at K=2 only. #3521 proves the stronger all-height K=2 specialization, leaving this generic theorem intact.",
 "evidence": [
  {
   "line": 4,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/README.md",
   "quote": "failure certificate using Q4 and at most K distinct inert primes"
  },
  {
   "line": 5,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/README.md",
   "quote": "are effectively eventually periodic. The primes need not be"
  },
  {
   "line": 23,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/README.md",
   "quote": "the empty six-node eventual union for K=2. The proof, not the"
  },
  {
   "line": 24,
   "path": "analysis/r9-05-fixed-cardinality-periodicity/FIXED_CARDINALITY_THEOREM.md",
   "quote": "The existential set P is finite and may depend on n. B_P includes the Q4"
  }
 ]
}
```

## PR #3523: Certify the earlier A-sharp whole-window tradeoff
https://github.com/Samsen879/a303656/pull/3523 | head f95b4c80d87d | created 2026-12-03 | disputed fields: status

Main document: `analysis/r9-06-complete-window-a-sharp/README.md`

```text
# R9-06 A-sharp whole-window certificate

Let \(\mathcal E\) be the integers \(n>1\) with no representation
\(n=a^2+b^2+3^u+5^v\) for nonnegative integers \(a,b,u,v\). With the frozen
physical head, low-history moments, raw/diagonal bounds, weighted AP
input, and signed test-tail theorem listed in [PINS.json](PINS.json), the
A-sharp transfer proves
\[
\frac{\#(\mathcal E\cap(X,2X])}{\lfloor2X\rfloor-\lfloor X\rfloor}
 <\frac{224254626443762}{10^{18}}
 \qquad\text{for every real }X\ge 2^{71682264820174295}.
\]
This is a global window bound of **224.254626443762 ppm**. The proof
uses the complete moduli and both shifted physical endpoints for the
original ordered exponent labels, including the two labels at shift 28.

## Offline replay

Run from this directory with Python 3.10 or later.

```sh
python3 -I -B replay.py
```

This checks the manifest, rebuilds all 7,200 selector boxes and 180
Walsh energy rows, verifies the endpoint and length guards, rebuilds
all 62 signed bands and 63 tail constraints from the small initial
histogram, recomputes the head aggregate and both signed payments, and
rounds the seven-charge total once. It uses only the standard library
and creates no files. The compact inputs are literal arithmetic data
in JSON. No checkout, network request, or full historical replay is
needed.

Use `--details` for a deterministic JSON receipt with all seven unrounded
rational fees. Use `--cold` with a C++17 compiler named `g++` to regenerate
the initial histogram from 
```

Claim-marker lines:
```text
analysis/r9-06-complete-window-a-sharp/README.md:13: This is a global window bound of **224.254626443762 ppm**. The proof
analysis/r9-06-complete-window-a-sharp/ENDPOINT.md:25: The prime bound is from BMOR Corollary 1.7 at \(q=1\).
analysis/r9-06-complete-window-a-sharp/ENDPOINT.md:90: \(Q\). BMOR Theorem 1.2 at \(q=4,a=1\) therefore gives
analysis/r9-06-complete-window-a-sharp/PROOF.md:99: commute with \(p\). Jensen for the entire companion law replaces \(p\)
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "early complete-window onset tradeoff",
 "headline": "The A-sharp transport trades a looser global exception cap for a much earlier all-real onset, tightening both coordinates of the old A point.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  2060,
  3286,
  3457
 ],
 "supersedes": [],
 "superseded_by": [
  3540
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "onset",
   "value": "X≥2^71682264820174295"
  },
  {
   "name": "strict cap",
   "value": "224.254626443762 ppm"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#3540 improves both early-window coordinates by new shared pricing. The later tighter B cap remains a separate tradeoff.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "For every real X≥2^71682264820174295, the original full window exception fraction is strictly below 224.254626443762 ppm."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "A-sharp actual-window frontier",
 "headline": "Exact seven-charge assembly proves a strict whole-window exception cap from the earlier A-sharp onset using the original integer denominator and physical endpoints.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2060,
  2138,
  2214,
  2219,
  3286,
  3457
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "real sufficient onset",
   "value": "2^{71682264820174295}"
  },
  {
   "name": "strict cap",
   "unit": "ppm",
   "value": "224.254626443762"
  },
  {
   "name": "A-point numerator improvement",
   "value": "6,744,066"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Improves the prior A point in both coordinates. The tighter later B point retains a different onset.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/r9-06-complete-window-a-sharp/README.md",
   "quote": "\\frac{\\#(\\mathcal E\\cap(X,2X])}{\\lfloor2X\\rfloor-\\lfloor X\\rfloor}"
  },
  {
   "line": 11,
   "path": "analysis/r9-06-complete-window-a-sharp/README.md",
   "quote": "\\qquad\\text{for every real }X\\ge 2^{71682264820174295}."
  },
  {
   "line": 13,
   "path": "analysis/r9-06-complete-window-a-sharp/README.md",
   "quote": "This is a global window bound of **224.254626443762 ppm**. The proof"
  },
  {
   "line": 53,
   "path": "analysis/r9-06-complete-window-a-sharp/README.md",
   "quote": "A-sharp moves A's onset earlier and lowers its numerator by 6,744,066."
  }
 ]
}
```

## PR #3529: Formalize reusable H91 finite residue certificates in Lean
https://github.com/Samsen879/a303656/pull/3529 | head abab9f9c8b33 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/lean-h91-finite-residue-3525-2605/README.md`

```text
# Lean finite residue certificates for H91 #3525

This bundle contains two Lean 4.28.0 modules. The reusable module
imports only Std. The native module imports only the reusable module.
No Mathlib, native-decision axiom, or generated object is included.

## Checked declarations

- **Quadratic-power period.** The reusable multiplication theorem
  relates exact natural-coefficient powers and modular Pell pairs.
  A period advances every future modular state to the corresponding
  state. For the finite #3525 input, the first positive return is
  exactly 24, with Gamma^8 = (11,11), Gamma^12 = (22,0) and
  Gamma^24 = (1,0) modulo 23. The full literal frozen E and S are
  multiples of 24. Lean proves reduction to (1,0) at every E+S*t
  with t a natural number, directly on the exact-power definition.
- **Polynomial certificate.** The checker represents an integer
  polynomial by its ascending coefficient list. Horner evaluation
  respects addition, scalar multiplication, multiplication and
  reduction of the input residue. Verified coefficientwise identities
  give pointwise congruences. The reusable Bézout veto takes a
  quotient/remainder certificate and a Bézout certificate and proves
  nonvanishing wherever the auxiliary polynomial vanishes. It needs
  no assumption that the residue modulus is prime beyond the specific
  use of the auxiliary polynomial; the theorem explicitly requires
  that 1 remain nonzero.
- **Actual mod 23.** Checked inverses and chart arithmetic give
  c=5,
```

Claim-marker lines:
```text
analysis/lean-h91-finite-residue-3525-2605/README.md:65: | `source/3208-original.py` | [Original #3208 Pell source](https://github.com/Samsen879/a303656/blob/4cc514239eb6b380e43dfa6002b7a944dd4e380d/analysis/h91-even-rational-chart-obstruction/h91_first_joint_odd_veto.py) | `62db55876adee42d0aeea
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "H91 finite residue certificate checker",
 "headline": "Reusable finite certificates verify the mod-23 Pell and cubic checks and an independent marked mod-11 radicand, including explicit roots and rejected mutations.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2605,
  3208,
  3525
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "Pell and cubic modulus",
   "value": "mod-23"
  },
  {
   "name": "marked radicand modulus",
   "value": "mod-11"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The portable replay checks finite arithmetic. The outer Hensel and field arguments remain with the original proof.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the exact mod-23 Pell and cubic check from #3525, and transfer to an actual marked mod-11 radicand from #2605."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Finite arithmetic only; Hensel, field embedding and the original global theorem remain in the external proof."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean H91 residue certificates",
 "headline": "Kernel-checked residue certificates verify the original mod-23 Pell and cubic cases and the separate native mod-11 marked radicand.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2605,
  3208,
  3525
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "mod-23 period",
   "value": "24"
  },
  {
   "name": "mod-11 period",
   "value": "12"
  },
  {
   "name": "mod-11 radicand",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The main native results are finite kernel checks. Generic certificates are reusable, while Hensel lifting and the global bridge remain external.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/lean-h91-finite-residue-3525-2605/README.md",
   "quote": "exactly 24, with Gamma^8 = (11,11), Gamma^12 = (22,0) and"
  },
  {
   "line": 34,
   "path": "analysis/lean-h91-finite-residue-3525-2605/README.md",
   "quote": "direct root-free check proves f is nonzero on every integer residue."
  },
  {
   "line": 43,
   "path": "analysis/lean-h91-finite-residue-3525-2605/README.md",
   "quote": "6 for arbitrary integral u. The common checker rejects all residue"
  }
 ]
}
```

## PR #3537: Exclude an order-varying rational coefficient lattice on the native D13 bridge
https://github.com/Samsen879/a303656/pull/3537 | head 58e761cef658 | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/r10-01-variable-coefficient-d13-exclusion/README.md`

```text
# R10-01 原整数 D13 变系数排除

在原物理整数母域内，对所有整数 `n ≥ 2`，以下最简系数对定义的耦合图均被排除。

- `gcd(r,s)=1`，`s≠0`，`r²≠s²`。
- `(n−1)r−(n+1)s≡0 (mod P)`，其中 `P` 是固定 29 素数面板的积。
- `|r|+|s|≤2K₂₉n`，其中 `K₂₉` 由 662551 阶的准确高度比较定义。

这包括自然族 `(n+1)/(n−1)`。在实际有符号整数负圆源
`(85407175557−118189244324i)/145818665165` 上，自然族的每一阶也避开
旧 `1103/1000` 图的所有正、负及零幂取值。这个源通过原方向和两组物理窗口，
完整原整数点还需要正圆耦合、四正整数逆切及准确 stock。

## 离线复验

把固定提交中的
[原始 pinned-parent.json](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/pinned-parent.json)
保存到本地。固定源提交为 `34e9a45740dab59c18303239e30d568f2b555aa5`，
文件 SHA-256 为 `5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c`。
Git blob 为 `5a541a3eee71498db73adc02ffbef07018fcbc32`。原始固定源仅作为字节数据读取。

```sh
sha256sum -c SHA256SUMS
python3 -I -B -O replay.py --parent-json /path/to/pinned-parent.json | diff -u RECEIPT.json -
```

回放使用 Python 3.10+ 标准库和显式失败检查。它重建原始三个输入、完整整数、
原物理端点和全部 662,549 个首见证。它通过反向匹配有限域目标半角坐标，
独立于交付原包的正向范数圆及齐次半角检查来复算首见证。
同时重算首缺口、`K₂₉`、实际负圆源及有符号轨道比较常数。
[原量词、结构证明和边界](PROOF.md)

冻结 main 为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。
[PR #3519](https://github.com/Samsen879/a303656/pull/3519) 在核查时是未合并 draft，
head 为 `b1658309a62627db4650789dbb80bcbfb09a2c01`。
本证明不使用该 PR 的固定系数全阶结论或证书表。
原 R10-01 ZIP 的 SHA-256 为 `27e8ff6836e4211af73a0dc51adf592c61d2ee3d4a75f74e621ce183268a745b`。
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "variable-coefficient D13 source coupling",
 "headline": "The fixed prime panel and a primitive height bridge exclude the prescribed coefficient lattice for every order, including its natural varying-ratio family.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3519
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "prime panel size",
   "value": "29"
  },
  {
   "name": "height bridge order",
   "value": "662551"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The integer exclusion and disjointness from the old orbit are separate scoped claims. The relaxed real and rational domains remain open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "在原物理整数母域内，对所有整数 `n ≥ 2`，以下最简系数对定义的耦合图均被排除。"
  },
  {
   "line": 6,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "- `(n−1)r−(n+1)s≡0 (mod P)`，其中 `P` 是固定 29 素数面板的积。"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The natural family (n+1)/(n−1) is excluded at every n≥2"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "order-varying coefficient-lattice exclusion",
 "headline": "A fixed prime panel and an exact height bridge exclude the specified growing primitive coefficient lattice on the original D13 chart, including the natural rational family.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3519
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "prime panel count",
   "value": "29"
  },
  {
   "name": "first gap order",
   "value": "662551"
  },
  {
   "name": "old fixed coefficient",
   "value": "1103/1000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Uses original signed physical intervals and a particular genuine negative-circle source. SourceCoverage and relaxed rational geometry are still open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "在原物理整数母域内，对所有整数 `n ≥ 2`，以下最简系数对定义的耦合图均被排除。"
  },
  {
   "line": 6,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "- `(n−1)r−(n+1)s≡0 (mod P)`，其中 `P` 是固定 29 素数面板的积。"
  },
  {
   "line": 7,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "- `|r|+|s|≤2K₂₉n`，其中 `K₂₉` 由 662551 阶的准确高度比较定义。"
  },
  {
   "line": 11,
   "path": "analysis/r10-01-variable-coefficient-d13-exclusion/README.md",
   "quote": "旧 `1103/1000` 图的所有正、负及零幂取值。这个源通过原方向和两组物理窗口，"
  }
 ]
}
```

## PR #3588: JR3: fresh odd support and a conditional route to inert witnesses
https://github.com/Samsen879/a303656/pull/3588 | head 7f315ff77cd0 | created 2026-12-04 | disputed fields: polarity

Main document: `analysis/jr3-fresh-odd-support-artin/PROOF.md`

```text
# Fresh odd prime divisors and inert witnesses for the Pell hard shifts

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), and \(n_j=70u_j^2+4=42v_j^2+32\) for \(j\ge0\).
Put \(R_s(j)=n_j-s\), \(s\in\{2,6,10\}\). These residuals are positive.

## 1. Unconditional fresh odd support

For any finite prime set \(P\), every sufficiently large \(j\) simultaneously has three distinct primes outside \(P\), each to odd depth in its respective residual. This holds on any full native return progression. The primes in this assertion can have either odd residue class modulo 4.

Adjoin 2 to \(P\). If all primes occurring to odd depth in \(R_s(j)\) are in \(P\), then \(R_s(j)=d z^2\) with \(d\) from the finite set of squarefree products of primes in \(P\). The native equalities give
\[
 [210d\,u_jv_jz]^2=15d(n_j-4)(n_j-32)(n_j-s).
\]
For each \(d,s\) the right-hand side as a polynomial in \(n_j\) has three distinct roots. Siegel's integral-point theorem gives finitely many possible \(n_j\), and \(n_j\) is strictly increasing. This proves a finite exceptional set of indices. Any common prime divisor of two selected residuals divides 4 or 8. The three fresh primes are therefore distinct. The proof provides no computed onset.

## 2. Prime classes valid inside any locked progression

Put \(K=\mathbb Q(\sqrt{15})\), \(\lambda=4+\sqrt{15}\), and \(Y_j=\lambda^{2j+1}\). Multiplication by \(\lambda\) sends \(5u_j+\sqrt{15}v_j\) to its successor. The in
```

Claim-marker lines:
```text
analysis/jr3-fresh-odd-support-artin/PROOF.md:50: and \(b=v_p(\beta_s^{p-1}-1)\). They are finite and positive. The two choices of sign in either square root preserve the respective depths since they replace the base by its inverse. The target is no root of unity by Section 6, and \(\lambd
analysis/jr3-fresh-odd-support-artin/PROOF.md:68: Within \(p=c\bmod C\), the residue \(p\bmod\ell\) is uniform by the cyclotomic CRT and Chebotarev. Only \(p=1\bmod\ell\) permits an \(\ell\)-th-power obstruction. In that residue the Frobenius on \(K(\zeta_\ell)\) is trivial, and exactly on
analysis/jr3-fresh-odd-support-artin/PROOF.md:72: At 2 the obstruction is excluded by the nonsquare property, and at odd \(\ell\mid C\) it is excluded by the chosen residue.
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "conditional fresh inert witnesses",
 "headline": "Unconditional fresh odd prime support is supplemented by an Artin and lifting route to three distinct depth-one inert witnesses on a common full return.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Generalized Artin density from Lenstra Theorem 3.1 under GRH for the squarefree Kummer fields, or the stated Artin tail bound",
  "Zero upper density of simultaneous split Wieferich primes for each shift, or the stated density bound below the Artin supply"
 ],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The Siegel result supplies odd prime valuations without inertness. GRH only addresses Artin supply; a separate lifting hypothesis is required.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "For any finite prime set \\(P\\), every sufficiently large \\(j\\) simultaneously has three distinct primes outside \\(P\\), each to odd depth in its respective residual."
  },
  {
   "line": 82,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "has upper natural density zero relative to all rational primes. This is a simultaneous Wieferich-type hypothesis. Ordinary zero density for split \\(\\lambda\\)-Wieferich primes would suffice."
  },
  {
   "line": 84,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "With these two inputs there are infinitely many admissible primes \\(p\\equiv3\\bmod4\\) for each \\(s\\) on each prescribed progression, with depth one realized at an actual"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "fresh JR3 inert witnesses",
 "headline": "Fresh depth-one inert witnesses on every locked return progression follow under generalized Artin and a simultaneous Wieferich density assumption; fresh odd support is unconditional.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "GRH for the Dedekind zeta functions in Lenstra's generalized Artin input",
  "Zero upper natural density for the simultaneous split lambda and beta_s Wieferich conditions for each shift"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "Siegel supplies distinct fresh odd-depth primes with no inertness guarantee. The two hypotheses enter the stronger simultaneous inert result.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "For any finite prime set \\(P\\), every sufficiently large \\(j\\) simultaneously has three distinct primes outside \\(P\\), each to odd depth in its respective residual."
  },
  {
   "line": 74,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "For the all-prime limit use the generalized Artin density assertion for \\(\\langle\\lambda\\rangle\\) in the prescribed class. Lenstra's theorem (3.1) supplies this assertion under GRH for"
  },
  {
   "line": 82,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "has upper natural density zero relative to all rational primes. This is a simultaneous Wieferich-type hypothesis. Ordinary zero density for split \\(\\lambda\\)-Wieferich primes would suffice."
  },
  {
   "line": 84,
   "path": "analysis/jr3-fresh-odd-support-artin/PROOF.md",
   "quote": "With these two inputs there are infinitely many admissible primes \\(p\\equiv3\\bmod4\\) for each \\(s\\) on each prescribed progression, with depth one realized at an actual"
  }
 ]
}
```

## PR #3650: Gap-24: growing-edge Farey fan unions and a sharp method aperture limit
https://github.com/Samsen879/a303656/pull/3650 | head b88a34878b5f | created 2026-12-04 | disputed fields: polarity

Main document: `analysis/gap24-growing-edge-fan-aperture/README.md`

```text
# Gap-24: growing-edge fan unions and an aperture limit for separate costs

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Retains the original fixed-13 geometric subset and builds on [the common Farey completion #3647](https://github.com/Samsen879/a303656/blob/2359c0fc5578608065d716f7e6938f33a4142757/analysis/gap24-joint-adjacent-farey-fan/README.md).

The joint fan method extends to growing primitive edges, but its positive cost budget has a sharp coverage limit. At primitive norm \(B=X^{9/20}\), I obtain a disjoint union of fans with edge lengths \(S\asymp X^{1/50}\), total aperture \(\asymp X^{-17/200}\), and original fixed-\(13\) geometric contribution
\[
 O_{C,\epsilon,\xi}\!\left(Ha_vX^{-1/150+\xi}\right).
\]
For this family, wedges centred on the short edges have the same cost order. More generally, any union paid by the present joint-chart costs, using edges of length at least \(S_0\), has angular measure
\[
 \boxed{\displaystyle O\!\left(\frac{X^{3/8}}B\,S_0^{-1/4}\right).}
\]
The construction approaches this bound up to an arbitrarily small power loss. The barrier is for the positive costs of the method, even with overlaps allowed.

### Growing-edge completion

Let \(e\) be a primitive edge of length \(S\), choose \(u\) with \(\det(e,u)=1\) and \(\|u\|\asymp R\), and take \(J\) adjacent cells from \(u\) to \(u+Je\), with \(JS\ll R\). In the common chart
\[
 r=wu+te,\qquad 0<t<Jw,\qquad P=B/R,\qquad w\asymp P,
\]
the exact primitive norm is
\[
 Q=w^2\|u\|^2
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "growing-edge fan aperture",
 "headline": "Joint native completion pays a growing-edge fan union and yields a sharp aperture limit for the corresponding positive chart-cost budget.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3647
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "row exponent",
   "value": "9/20"
  },
  {
   "name": "edge length exponent",
   "value": "1/50"
  },
  {
   "name": "union aperture exponent",
   "value": "-17/200"
  },
  {
   "name": "saving exponent",
   "value": "-1/150"
  },
  {
   "name": "edge cutoff aperture penalty",
   "value": "-1/4"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The aperture bound includes overlapping charts and concerns the stated budget. Signed cross-row cancellation remains outside it.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "The joint fan method extends to growing primitive edges, but its positive cost budget has a sharp coverage limit. At primitive norm"
  },
  {
   "line": 7,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "O_{C,\\epsilon,\\xi}\\!\\left(Ha_vX^{-1/150+\\xi}\\right)."
  },
  {
   "line": 11,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "\\boxed{\\displaystyle O\\!\\left(\\frac{X^{3/8}}B\\,S_0^{-1/4}\\right).}"
  },
  {
   "line": 13,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "The construction approaches this bound up to an arbitrarily small power loss. The barrier is for the positive costs of the method,"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "Farey fan aperture limitation",
 "headline": "Separately paid Farey fan charts obey a sharp aperture limit even with overlaps, and a growing-edge construction approaches it up to arbitrary power loss.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3647
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "aperture of example",
   "value": "X^{-17/200}"
  },
  {
   "name": "saving exponent",
   "value": "1/150"
  },
  {
   "name": "separate-cost ceiling",
   "value": "O\\!\\left(\\frac{X^{3/8}}B\\,S_0^{-1/4}\\right)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The positive fan family near-matches a method limitation for independent positive chart costs. Cross-row cancellation is outside that barrier.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "More generally, any union paid by the present joint-chart costs, using edges of length at least \\(S_0\\), has angular measure"
  },
  {
   "line": 11,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "\\boxed{\\displaystyle O\\!\\left(\\frac{X^{3/8}}B\\,S_0^{-1/4}\\right).}"
  },
  {
   "line": 13,
   "path": "analysis/gap24-growing-edge-fan-aperture/README.md",
   "quote": "The construction approaches this bound up to an arbitrarily small power loss. The barrier is for the positive costs of the method, even with overlaps"
  }
 ]
}
```

## PR #3708: Pell: mix rational traces to verify orientation and depth on both supported arms
https://github.com/Samsen879/a303656/pull/3708 | head 9d2d2b8503aa | created 2026-12-04 | disputed fields: polarity

Main document: `analysis/jr3-supported-arms-mixed-trace/PROOF.md`

```text
# A mixed-trace certificate for the two supported Pell arms

Let \(B=1468363815\), \(Q=9110063\), and let \(k\) be the actual
full order of \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\).
Write \((u_j,v_j)^t=T^j(1,1)^t\) and \(R_s(j)=70u_j^2+4-s\).
On the remaining \(BQ\)-divisible orders outside the intrinsic
obstructions, \(47\nmid k\) and \(53\cdot89\nmid k\).
The 211 arm has \(89\mid k,\ 53\nmid k\), and the 179 arm has
\(53\mid k,\ 89\nmid k\). Work first with even orders, which force
the 211 phase \(56\bmod106\). Both arms force the 283 phase
\(42\bmod141\). The 179 phases are \(32,56\bmod89\).

A supported shift-6 mark has order \(m>1\) with prime support in
\(S=\{47,\ell\}\), where \(\ell=53\) or 89 on the corresponding arm.
The relevant phase representatives \(A\) modulo \(47\ell\) are
\[
\begin{array}{c|c|c}
\text{arm}& A\bmod\ell&A\\ \hline
211&3&1593\\
179&32&4037\\
179&56&2815
\end{array}
\]
All have \(A=42\bmod47\); both \(A\) and \(2A+1\) are units
at the two primes of \(S\).

## Scalar order and oriented phase using rational traces

Put \(\lambda=4+\sqrt{15}\), \(g=\lambda^2\), and
\(\beta=(-6+\sqrt{-13})/7\). The identity
\(R_s=18-s+7(Y+Y^{-1})\) at \(Y=\lambda^{2j+1}\)
makes the two shift-6 targets \(\beta^{\pm1}\).
At a good inert prime \(p\equiv3\bmod4\), a hit requires
\((15/p)=(-13/p)=\epsilon\). The targets and \(\lambda\)
then lie in the cyclic torus of order \(N=p-\epsilon\).
In the following test assume \(m\mid N\), and set
\[
 D=N/\
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "mixed trace on two supported arms",
 "headline": "A rational mixed-trace criterion checks the oriented phase and selected terminal depth for prescribed supported marks without factoring the exterior scalar order.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3703
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "first native control order",
   "value": "2381085861359521410"
  },
  {
   "name": "second native control order",
   "value": "1417950007326456570"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Native examples verify exact depths for 6 and 10 while the forced shift-2 clock fails. Neither supported arm receives a uniform repair.",
 "evidence": [
  {
   "line": 72,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "The mixed trace resolves the sign by"
  },
  {
   "line": 78,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "and \\((\\beta_0/\\lambda)^E=g^{AE}\\). The latter has order \\(C\\),"
  },
  {
   "line": 189,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "Both rows give depth one at shifts 6 and 10 while the required"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "supported Pell arms mixed traces",
 "headline": "Mixed rational traces recover the orientation and selected terminal depth on two supported Pell arms without factoring the exterior scalar order.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native depth control prime",
   "value": "59"
  },
  {
   "name": "native complete orders",
   "value": "two"
  },
  {
   "name": "supplemental finite orbits",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem verifies marks on the supported arms with retained locks. It does not supply a uniformly repairing mark.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "Let \\(B=1468363815\\), \\(Q=9110063\\), and let \\(k\\) be the actual"
  },
  {
   "line": 27,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "## Scalar order and oriented phase using rational traces"
  },
  {
   "line": 196,
   "path": "analysis/jr3-supported-arms-mixed-trace/PROOF.md",
   "quote": "Run `python3 -I -B replay.py` for the certificates,"
  }
 ]
}
```

