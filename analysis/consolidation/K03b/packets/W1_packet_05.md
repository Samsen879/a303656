# Adjudication packet 05 (25 disputes)

## PR #3563: Split Pell labels: complete classification by synchronized residue refinement
https://github.com/Samsen879/a303656/pull/3563 | head 4aa5f66b167e | created 2026-12-04 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/pell-split-label-full-classification/PROOF.md`

```text
# The complete list of split original labels above 32

**Theorem.** For all nonnegative integers a,b with s=3^a+5^b>32, the number 15(s−4)(s−32) is a square exactly for (a,b)=(2,2),(3,2),(6,2), giving shifts 34,52,754.

The [small-slice proof, #3560](https://github.com/Samsen879/a303656/commit/58e6718cf266d75118f9d5afcbb27f0774f75fa9) gives exactly those solutions if a≤7 or b≤2. For the rest, a≥8,b≥3. The [parity invariant, #3561](https://github.com/Samsen879/a303656/commit/41e92f87753f128104eb7f2ca115d0dc9edd5a41) and [odd-b exclusion and masks, #3562](https://github.com/Samsen879/a303656/commit/695148696c7979194a4d412b77b62f7e244604c7) now give four charts. Let S_j be the shift in the specified chart, j≥0, with S_(j+2)=62 S_(j+1)−S_j−1080. We must have 3^a+5^b=S_j in at least one chart.

| Adjacent seeds (S_0,S_1) | a mod 4 | b mod 60 |
|---|---:|---|
| (34,754) | 2 | 2 |
| (274,15874) | 2 | 2 |
| (112,5812) | 3 | 2 or 22 |
| (52,2032) | 3 | 2 or 22 |

## Synchronized residues, not separate projections

Start with class moduli (A,B,J)=(4,60,1) and the table's residue rows (a,b,0). At modulus m form three ordered cycles: the powers of 3 starting from 3^8 mod m, powers of 5 starting from 5^3 mod m, and shift pairs starting with the chart's ordered seed. The replay checks that both power orbits return to the initial tail value and that the shift orbit returns to the whole initial ordered pair. This certifies periods (p,q,h) respectively with the ordered offsets a−8, b−3 and j;
```

Claim-marker lines:
```text
analysis/pell-split-label-full-classification/PROOF.md:3: **Theorem.** For all nonnegative integers a,b with s=3^a+5^b>32, the number 15(s−4)(s−32) is a square exactly for (a,b)=(2,2),(3,2),(6,2), giving shifts 34,52,754.
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "complete original split-label classification",
 "headline": "Synchronized triple residues close the high-exponent charts and, with the low slices, prove that 34, 52 and 754 are the only original split labels above 32.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3560,
  3561,
  3562
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "complete split labels",
   "value": "34,52,754"
  },
  {
   "name": "high-exponent charts",
   "value": "four"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Definitive split-label classification with no height cutoff. The finite certificate covers all exponents by synchronized periods; the three hard shifts are a separate problem.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "**Theorem.** For all nonnegative integers a,b with s=3^a+5^b>32, the number 15(s−4)(s−32) is a square exactly for (a,b)=(2,2),(3,2),(6,2), giving shifts 34,52,754."
  },
  {
   "line": 18,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "Refine the three class moduli to (lcm(A,p),lcm(B,q),lcm(J,h)). Enumerate every lift of every current triple to the new product of residue spaces. Retain a lift exactly"
  },
  {
   "line": 24,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "This is a finite certificate for the full unbounded high-exponent region, not a finite search over a,b,j. The literal low-exponent controls give roots 30,120,2850 of"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "complete split Pell label classification",
 "headline": "Exactly three original labels above 32 pass the split square test, with synchronized residue refinement removing every remaining high-exponent case.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3560,
  3561,
  3562
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "classified shifts",
   "value": "34,52,754"
  },
  {
   "name": "cutoff",
   "value": "32"
  },
  {
   "name": "surviving exponent pairs",
   "value": "(2,2),(3,2),(6,2)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The classification is uniform with no height cutoff, for the split-label test only. The lower-slice and mask results are imported, not superseded.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "**Theorem.** For all nonnegative integers a,b with s=3^a+5^b>32, the number 15(s−4)(s−32) is a square exactly for (a,b)=(2,2),(3,2),(6,2), giving shifts 34,52,754."
  },
  {
   "line": 5,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "The [small-slice proof, #3560](https://github.com/Samsen879/a303656/commit/58e6718cf266d75118f9d5afcbb27f0774f75fa9) gives exactly those solutions if a≤7 or b≤2. For the rest, a≥8,b≥3. The [parity invariant, #3561](https://github.com/Samsen879/a303656/commit/41e92f87753f128104eb7f2ca115d0dc9edd5a41) and [odd-b exclusion and masks,"
  },
  {
   "line": 14,
   "path": "analysis/pell-split-label-full-classification/PROOF.md",
   "quote": "## Synchronized residues, not separate projections"
  }
 ]
}
```

## PR #3570: D13: unique Gaussian gcd lift in two original zero-phase slots
https://github.com/Samsen879/a303656/pull/3570 | head 10735c66c4be | created 2026-12-04 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/d13-zero-gaussian-descent/README.md`

```text
# D13 真零相位的一变量 Gaussian 整数下降

固定原 main `21ca85cc4eb2058ea165ceedabeb60425532a54d`、
#3550 head `955694f0ffd06e8650890ed85ce531b0ef8b64e3`，
及完整 146417 位接收者 U（低 32 位 1694572635）。
令 m=22610、g=3^m、B=3^92378、A=(B−g)/2、S=(B+g)/2、
F=f34、G=f36、N=S/(gFG)。源文件与字节固定见 sources.json。

## 精确量词与结论

对下列**每一个**正整数 Y，给出的确定性提升规则在相应支路产生
至多一组原整数轴。成功当且仅当该 Y 来自满足该支路全部原条件的轴。
两支路的 Y 定义不同；每一支路单独应用其公式。

| 原标签 | tau | v3(a), v3(b) | 真 plus 分配 | 小侧范数 Y |
|---|---:|---|---|---|
| F | 0 | (22609,1) | d=gFe, t=Gk，且 k≡1 mod 96 | (a/j)^2+(d/j)^2 |
| G | 22610 | (1,22609) | d=Ge, t=gFk | (b/j)^2+(t/j)^2 |

其中 j=3^(m−1)。要求 a,b,d,t,e,k 为普通正整数，字面
ab=A、dt=S、ek=N，保留原 L=b−13a、M=b+13a、T=t−13d、V=t+13d，
L0≤L≤L1<0、t0≤t≤t1、T,V>0，两原平方差与下圆
L²+T²=26(U−B)，以及 (3L+2T)/26、(3T−2L)/26 为整数。
固定完整 U 保留原 ordinary height、两 heads、49 真赋值及 42 惰性条件。
两支路都排除整个正 W 地址 W≡128 mod 169；完整零相位仍未决。

## 整数分解与唯一提升

展开原下圆，用真实 ab、dt 得 26U=169(a²+d²)+b²+t²。
设 h1=min(v3(a),v3(d))、h2=min(v3(b),v3(t))、h=h1+h2≤m，并置

    p=(a+i*d)/3^h1, q=(b+i*t)/3^h2,
    P=Norm(p), Q=Norm(q), c=3^(m−h), W=(a*t+b*d)/3^h.

于是

    p*q = −c+i*W, W>0,
    P*Q = c²+W²,
    169*3^(2h1)*P + 3^(2h2)*Q = 26U.

P,Q 均为奇 3 单位。规范化的每对坐标至少有一个 3 单位，
故该对平方和为 3 单位。S≡1 mod 4 强迫 T≡0 mod 4；
接收者的 26(U−B)≡4 mod 16 强迫 L 偶，配合 ab 偶
得 a,b 均偶，d,t 均奇。若 p0 是 P,Q 的共同素因子，
p0≠3，便由

    a²(b²+t²)−t²(a²+d²)=A²−S²=−Bg

得矛盾。因此 gcd(P,Q)=1。两规范化 Gaussian 因子也各是本原坐标对，
因为 gcd(A,S)=g。

**Gaussian gcd 引理。** 对普通正整数 X,Y,c,W，若
XY=c²+W² 且 gcd(Y,2c)=1，则 Norm(gcd_Z[i](Y,−c+iW))=Y。
对任意素数 l|Y，W/c 是模 l 的 −1 平方根，所以奇素数 l 在 Z[i] 分裂。
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "native zero-phase Gaussian descent",
 "headline": "For either original zero-phase slot a given norm has at most one exact Gaussian lift, characterized by the signed stock, height and square conditions.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3550
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "local oriented exclusion modulus",
   "value": "169"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The iff reconstruction is load-bearing for #3578, #3583 and #3587. #3550 supplies a pinned local slot and control. Candidate generation remains open.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/d13-zero-gaussian-descent/README.md",
   "quote": "对下列**每一个**正整数 Y，给出的确定性提升规则在相应支路产生"
  },
  {
   "line": 12,
   "path": "analysis/d13-zero-gaussian-descent/README.md",
   "quote": "至多一组原整数轴。成功当且仅当该 Y 来自满足该支路全部原条件的轴。"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Includes an oriented mod-169 exclusion"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 zero-phase oriented Gaussian descent",
 "headline": "For each candidate norm in either original zero-phase slot, a Gaussian gcd recovers at most one oriented lift and checks all native conditions exactly.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3550
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded oriented class",
   "value": "128 mod 169"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The lift is exact once the candidate norm is supplied. It does not enumerate all norms or settle either slot.",
 "evidence": [
  {
   "line": 12,
   "path": "analysis/d13-zero-gaussian-descent/README.md",
   "quote": "至多一组原整数轴。"
  },
  {
   "line": 25,
   "path": "analysis/d13-zero-gaussian-descent/README.md",
   "quote": "W≡128 mod 169"
  },
  {
   "line": 53,
   "path": "analysis/d13-zero-gaussian-descent/README.md",
   "quote": "Norm(gcd_Z[i](Y,−c+iW))=Y。"
  }
 ]
}
```

## PR #3599: Lean: complete unconditional split-label square classification
https://github.com/Samsen879/a303656/pull/3599 | head f11183a12389 | created 2026-12-04 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/lean-complete-split-label-classification/README.md`

```text
# Complete split-label square classification above 32

This source bundle proves the signed split-label classification in
Lean 4.28.0 Std. For natural exponents a,b and
s=3^a+5^b>32, there exists an integer r with
r²=15(s−4)(s−32) exactly at (a,b)=(2,2),(3,2),(6,2).
The shifts are 34,52,754 and the signed roots are
±30, ±120, ±2850, respectively.

SplitLabels3563.exponent_classification, value_classification and
signed_classification expose the three forms of the theorem.
The strict s>32 premise is explicit in all three. The bundle includes a
boundary control at (a,b)=(3,1), where s=32 and r=0 passes the square
test. The theorem concerns the split-label square condition.

## The last a=3 slice

The pinned #3584 reduction gives even b≥2 and v²+1=5^(b−1).
Write b−1=2t+1. Orient the signed pair (v,±1) so that
4x−3y≡0 mod 5. Since y is prime to 5, the complementary factor
4x+3y is prime to 5. Their product is 16(x²+y²)−25y².
Exact prime-power cancellation establishes the divisibility of both
numerators for division by γ=3+4i. This reduces the norm from
5·25^(t+1) to 5·25^t and preserves the line, primitivity of y
at 5, and evenness of x. The two oriented norm-5 states are
(2,1) and (−2,−1).

The signed residual therefore requires a coefficient of ±1 in the
orbit of (2,1) under multiplication by γ. Modulo 4, coefficient +1
requires an even index. The square γ²=(−7,24) has the shape
(1+8sA,8sB), with s=1 and A odd. Squaring doubles the scale s,
and an odd number of factors at a fix
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Pell strict split-label classification",
 "headline": "The original square equation above the strict threshold has exactly three exponent pairs and their signed roots, with all low- and high-exponent cases proved.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3580,
  3584,
  3589,
  3591
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "exponent pairs",
   "value": "(2,2),(3,2),(6,2)"
  },
  {
   "name": "strict shifts",
   "value": "34,52,754"
  },
  {
   "name": "signed roots",
   "value": "±30, ±120, ±2850"
  },
  {
   "name": "boundary shift",
   "value": "32"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Complete strict-label classification used in #3617 and the #3622 norm exclusions. The supporting dependencies are the indispensable high-exponent bridge, low-slice reduction, and the b=2 and a=2 components.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "r²=15(s−4)(s−32) exactly at (a,b)=(2,2),(3,2),(6,2)."
  },
  {
   "line": 8,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "±30, ±120, ±2850, respectively."
  },
  {
   "line": 12,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "The strict s>32 premise is explicit in all three."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "formal complete split-label classification",
 "headline": "Lean completes the exact split-label square classification above 32, including exponent pairs, signed square roots, and the strict boundary.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3568,
  3573,
  3574,
  3580,
  3584,
  3589,
  3591
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict threshold",
   "value": "32"
  },
  {
   "name": "exponent pairs",
   "value": "(2,2),(3,2),(6,2)"
  },
  {
   "name": "represented shifts",
   "value": "34,52,754"
  },
  {
   "name": "signed roots",
   "value": "±30, ±120, ±2850"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Kernel-checked composition with the previously formalized cases, completing a split-label subproblem. It adds no hard-shift JR6 witness.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "s=3^a+5^b>32, there exists an integer r with"
  },
  {
   "line": 6,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "r²=15(s−4)(s−32) exactly at (a,b)=(2,2),(3,2),(6,2)."
  },
  {
   "line": 7,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "The shifts are 34,52,754 and the signed roots are"
  },
  {
   "line": 46,
   "path": "analysis/lean-complete-split-label-classification/README.md",
   "quote": "The final theorem combines the last slice with high exponents (#3580),"
  }
 ]
}
```

## PR #3622: Lean: prove the odd inert valuation obstruction and discharge all split-shift residuals
https://github.com/Samsen879/a303656/pull/3622 | head c8d3c85d4701 | created 2026-12-04 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/lean-odd-inert-norm-exclusion/README.md`

```text
# Odd inert valuations exclude two integer squares

Lean 4.28.0 Std. Three new Lean files connect the archived square-factor descent to the nested #3557 return progression. The descent module under `prior/` is byte-identical to the corresponding file in the checked #3534 proof (#3532 is an upstream input).

## Exact arithmetic theorem

`OddInertNorm.odd_depth_natAbs` takes an integer n≥0, an ordinary natural prime p with p%4=3, and an odd natural exponent e. Its exact-depth premise is p^e ∣ n.natAbs and p^(e+1) ∤ n.natAbs. It proves ¬∃ x y : Int, n=x*x+y*y. `depth_iff_natAbs` identifies this premise with ordinary signed divisibility by the same powers. The zero boundary proves that zero is represented by (0,0) and has no finite exact depth.

The new modular ingredient proves that −1 has no square root modulo any positive p congruent to 3 mod 4. A hypothetical root acts by multiplication on the nonzero residues. Its square sends x to p−x, so its fourth iterate is the identity and its second iterate fixes no residue. Deleting each orbit of four gives cardinality divisible by four, contradicting p−1≡2 mod 4. The prime hypothesis enters in the Bézout step, which converts a nonzero partner in a square sum to such a root. Thus p dividing a sum of squares forces p to divide both squares' coordinates. For odd e, the target factors as p·c·u² with p not dividing c; the checked natural descent excludes the representation.

## Pell application

`SplitNoTwoSquares3557.split_exclusions_on_
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Pell all-strict-split norm exclusion",
 "headline": "A general odd inert valuation obstructs a sum of two integer squares and excludes all strict split residuals on one refinement of a full-return progression.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3534,
  3599,
  3612,
  3617
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "obstructed splits",
   "value": "34, 52 and 754"
  },
  {
   "name": "native origin",
   "value": "347536890"
  },
  {
   "name": "native step",
   "value": "89256597474000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Applies the exact descent, reflected freshness and simultaneous-lock supporting components to the complete strict split set. The three hard locks hold on the archived control only, where separately supplied.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/lean-odd-inert-norm-exclusion/README.md",
   "quote": "It proves ¬∃ x y : Int, n=x*x+y*y."
  },
  {
   "line": 13,
   "path": "analysis/lean-odd-inert-norm-exclusion/README.md",
   "quote": "the residuals for shifts 34, 52 and 754 are positive and admit no two integer squares."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean odd-inert norm obstruction",
 "headline": "Lean connects the odd inert valuation theorem to one arbitrary full-return refinement excluding the three original split residuals as sums of two squares.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3534,
  3599,
  3612,
  3617
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "archived origin",
   "value": "347536890"
  },
  {
   "name": "archived stride",
   "value": "89256597474000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The archived modulus-30 case retains the earlier shifts. A universal growing-menu claim remains open.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/lean-odd-inert-norm-exclusion/README.md",
   "quote": "`OddInertNorm.odd_depth_natAbs` takes an integer n≥0, an ordinary natural prime p with p%4=3, and an odd natural exponent e. Its exact-depth premise is p^e ∣ n.natAbs"
  },
  {
   "line": 13,
   "path": "analysis/lean-odd-inert-norm-exclusion/README.md",
   "quote": "`SplitNoTwoSquares3557.split_exclusions_on_returns` takes a positive stride and both-column return data at the original origin and stride. It returns a single positive-stride refinement that keeps the supplied"
  },
  {
   "line": 15,
   "path": "analysis/lean-odd-inert-norm-exclusion/README.md",
   "quote": "`archived_split_exclusions` specializes this to the already checked modulus-30 return at origin 347536890 and stride 89256597474000. The earlier witnesses for 2, 6 and 10 stay on"
  }
 ]
}
```

## PR #3661: Exhibit the native endpoint-paired Gap-24 absolute Gram barrier
https://github.com/Samsen879/a303656/pull/3661 | head dfb83b9b3512 | created 2026-12-04 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md`

```text
# Endpoint-first absolute Gram barrier for native Gap-24 modes

Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The target is the **entrywise-absolute** normalized start Gram of the principal Fourier modes, not the signed start second moment. Use the fixed-13 residual geometry and Fourier degree `floor(X^(1/4))` from the exact-norm method in [#3653](https://github.com/Samsen879/a303656/blob/dec6fd498e7bef3fb41318271643febc726e7bdb/analysis/gap24-exact-norm-two-coordinate-start-rms/README.md). The principal saturation in [#3656](https://github.com/Samsen879/a303656/pull/3656) alone was an upper-comparison limit; the following gives a matching power-scale lower obstruction to this specific absolute-value comparison.

Taking the endpoint difference first still leaves an **absolute Gram obstruction at \(B=X^{2/5}\)**. On the native block \(1/2\le c/q\le3/4\), for either original phase, the entrywise-absolute principal Gram sum is
\[
 \boxed{\displaystyle \gg \frac{H^2}{(\log X)^2}.}
\]
This holds on the original start interval \([X/3,X]\), after combining both radial branches and both Fourier signs, with the four-disk average inside each paired mode. It is a lower bound for the comparison that takes absolute values of Gram entries. Cancellation in the signed Gram sum remains open.

### Native modes and exact crossings

Use the \(d=1\) fibre and squared norms \(Q=2p\), where \(p\) is an odd prime. Choose the unique positive row in the angular block with \(c\equiv q\equiv1
```

Claim-marker lines:
```text
analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md:3: Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The target is the **entrywise-absolute** normalized start Gram of the principal Fourier modes, not the signed start second moment. Use the fixed-13 residual geometry and Fourier degre
analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md:5: Taking the endpoint difference first still leaves an **absolute Gram obstruction at \(B=X^{2/5}\)**. On the native block \(1/2\le c/q\le3/4\), for either original phase, the entrywise-absolute principal Gram sum is
analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md:82: This obstruction concerns the native principal support comparison. It gives neither a signed Brun lower bound nor a pointwise conclusion. GitHub remained read-only.
analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md:86: The start integral is divided by the length of `[X/3,X]`. The absolute comparison is for the original principal modes of the exact-norm geometrical decomposition before multiplying by any outer sieve weights, and uses the full composite she
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "endpoint-paired absolute Gram barrier",
 "headline": "A native prime-norm crossing gives a lower bound on the absolute Gram cost even after the physical endpoints, Fourier signs and radial branches are paired.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3653,
  3656
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "norm scale",
   "value": "X^(2/5)"
  },
  {
   "name": "absolute Gram lower scale",
   "value": "H²/log² X"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A barrier to taking absolute values entry by entry in the native principal Gram comparison after endpoint pairing. It leaves signed cancellation available.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "a prime-norm crossing subfamily gives an entrywise-absolute principal Gram lower bound"
  },
  {
   "line": 5,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "On the native block"
  },
  {
   "line": 7,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "\\gg \\frac{H^2}{(\\log X)^2}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "endpoint-paired absolute Gram obstruction",
 "headline": "At the true Gap-24 norm scale, a prime-norm crossing subfamily forces the entrywise-absolute Gram comparison to retain its full scale after combining endpoints, branches and signs.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3653,
  3656
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "norm scale",
   "value": "X^{2/5}"
  },
  {
   "name": "absolute Gram scale",
   "value": "\\frac{H^2}{(\\log X)^2}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Limits the entrywise-absolute comparison on the original start interval only. The signed Gram and every-window Boolean target are unresolved.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "Taking the endpoint difference first still leaves an **absolute Gram obstruction at \\(B=X^{2/5}\\)**. On the native block \\(1/2\\le c/q\\le3/4\\), for either original phase, the entrywise-absolute"
  },
  {
   "line": 7,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "\\boxed{\\displaystyle \\gg \\frac{H^2}{(\\log X)^2}.}"
  },
  {
   "line": 9,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "This holds on the original start interval \\([X/3,X]\\), after combining both radial branches and both Fourier signs, with the four-disk average inside each paired mode."
  },
  {
   "line": 64,
   "path": "analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md",
   "quote": "Sharpening the endpoint-pair estimate without signed averaging cannot give a power saving in this comparison."
  }
 ]
}
```

## PR #3678: Lean: certify the exact fundamental order at every native Pell modulus
https://github.com/Samsen879/a303656/pull/3678 | head 7e56ff680539 | created 2026-12-04 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/lean-exact-native-pell-fundamental-order/README.md`

```text
# Exact order at the native Pell modulus

Lean 4.28.0 Std. `NativePellOrder.lean` proves that for the original
matrix T = [[4,3],[5,4]] and every natural m ≥ 2, the full matrix returns
modulo y_m occur exactly at multiples of 2m. In particular its least
positive order is 2m.

The file defines the coefficients of (4 + sqrt(15))^m by the original
two-coordinate integer recurrence. Lean proves the full matrix shape,
the norm-one identity, strict growth of y, and 3y_m < x_m−1 < 4y_m for
m ≥ 2. The norm-one identity supplies an integral witness for the return
at 2m. A smaller positive exponent below m would force y_m to divide
y_v from the two off-diagonal entries. At m, the strict diagonal bounds
exclude divisibility. The reusable `half_period_exact` theorem handles
indices beyond the first half by reducing the known return modulo a
hypothetical intermediate return. The m=1 control has y_1=1, the
diagonal lower bound is an equality, and the return at index 1 holds.

`NativeOrderRepair3665.lean` connects this proof to the existing
two-column evaluator. It proves the least order 23782 of the literal
modulus y_11891 and the isolated repair on the original labels. The
exact source index j = 529409247004 is a full return with the original
depth-one witnesses at 211, 23, and 107. At this index the three residual
digits are 92·211 modulo 211², 6·23 modulo 23², and 13·107 modulo 107².
All three signed residuals are positive and excluded as sums of two
integer squares. The result concerns
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Pell fundamental native return order",
 "headline": "At every original Pell modulus y_m with m at least two, the full matrix returns exactly at multiples of 2m, including an actual exact native order.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3663,
  3673
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "minimal supported index",
   "value": "m≥2"
  },
  {
   "name": "native exact order",
   "value": "23782"
  },
  {
   "name": "native index",
   "value": "529409247004"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The universal theorem is used by later exact-order composition. The supporting matrix and repaired-panel layers supply the native application, with m=1 rejected as an extension.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the original full matrix T^j returns modulo y_m exactly when 2m divides j."
  },
  {
   "line": 20,
   "path": "analysis/lean-exact-native-pell-fundamental-order/README.md",
   "quote": "It proves the least order 23782 of the literal"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean native Pell fundamental return order",
 "headline": "Lean verifies that the original Pell matrix returns modulo each native coefficient exactly at multiples of twice its index and certifies one original three-witness repair.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3665
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal least order",
   "value": "23782"
  },
  {
   "name": "literal repair index",
   "value": "529409247004"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The m≥2 guard matters. This strengthens the evidence for the return order also proved in #3554 and adds a fixed repair.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/lean-exact-native-pell-fundamental-order/README.md",
   "quote": "modulo y_m occur exactly at multiples of 2m."
  },
  {
   "line": 20,
   "path": "analysis/lean-exact-native-pell-fundamental-order/README.md",
   "quote": "It proves the least order 23782 of the literal"
  },
  {
   "line": 22,
   "path": "analysis/lean-exact-native-pell-fundamental-order/README.md",
   "quote": "j = 529409247004"
  }
 ]
}
```

## PR #3734: Wave 3 W: conditional density-one manuscript and replay receipt
https://github.com/Samsen879/a303656/pull/3734 | head d9f9a98f2657 | created 2026-12-04 | disputed fields: route, status, claim_type, polarity | SPINE DISAGREEMENT

Main document: `analysis/wave3/W/A303656-extraction-receipt.md`

```text
# A303656 · Wave 3 W extraction receipt

**These arguments were produced and checked by AI systems; human review is pending**

The 21-page English manuscript owes its authority to the final review cards and the STOP decision. “Accepted” in these records denotes internal AI review. Two structural inputs were kept distinct, [frozen main](https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d) at `21ca85cc4eb2058ea165ceedabeb60425532a54d` and [unmerged PR #50](https://github.com/Samsen879/a303656/tree/4548059e32dbbec29cc6bf597bea3591698a380c) at `4548059e32dbbec29cc6bf597bea3591698a380c`. The W manuscript was written from the listed proofs and certificates. The earlier four-page synopsis is a separate deliverable.

| Location in W | Extracted claim and decisive source |
|---|---|
| §1; Thm. 1.2, proved in §4 | Sun's original Conj. 4.1(i), finite ledger F-001, conditional density theorem. [Sun](https://arxiv.org/pdf/1701.05868v10#page=24) · [historical verification](https://oeis.org/A303656) · [frozen scan](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/docs/FINITE_COMPUTATIONS.md) · [TRIAGE report](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/report.md) · [STATUS](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) |
| Thm. 2.1, Prop. 2.2, Lemma 2.3 | V's fixed-modulus limit and (Q.15) squared 
```

Claim-marker lines:
```text
analysis/wave3/W/A303656-extraction-receipt.md:10: | Thm. 2.1, Prop. 2.2, Lemma 2.3 | V's fixed-modulus limit and (Q.15) squared error, the closed integer window and an elementary halving proof for arbitrary upper endpoints. [V, PDF pp. 7–8, 11–19, 20–24](https://github.com/Samsen879/a30365
analysis/wave3/W/A303656-extraction-receipt.md:13: | Thms. 3.4–3.5 and Prop. 3.6 | Theorem A for strict half-period bound 16384, R(146) with arbitrarily many finite regular conditions, and the scope of Proposition H. [C21](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedab
analysis/wave3/W/A303656-extraction-receipt.md:14: | §5 | L3, local SC and Theorem F with their original quantifiers. Nonzero target and bijection onto the actual product of cosets are essential to SC transport. [N1a proof](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e158
analysis/wave3/W/A303656-extraction-receipt.md:23: - Ran C21, C22, both the producer and independent Haar-only checks, and the X2 bounded-memory Theorem A verifier (257 integer contributions for each of four parities). The Proposition H crossing matched at 473899.
analysis/wave3/W/A303656-extraction-receipt.md:29: Section 6.3 gives commands, checkout guards and the short public Theorem A replay. The original R1 and R3 supplements remain separate from the repository cards. From the extracted R1 package the endpoint/terminal/transfer route is
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "conditional natural-density theorem",
 "headline": "If there are at most 146 joint-nonregular inert primes above 3 for bases 3 and 5, the exceptional integers in Sun’s problem have natural density zero.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "At most 146 primes p>3 with p≡3 (mod 4) satisfy 3^(p−1)≡5^(p−1)≡1 (mod p²)."
 ],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  50
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint-nonregular prime cap",
   "value": "146"
  },
  {
   "name": "genuine-zero obstruction threshold",
   "value": "147"
  },
  {
   "name": "separate unconditional limsup cap",
   "value": "664964/10^9"
  },
  {
   "name": "review manuscript pages",
   "value": "21"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The manuscript states and derives the conditional theorem via typed R(146), A2, V, and dyadic halving. #50 supplies the finite R(146) certificate. Replays cover finite components; the command builds the manuscript. N2a is outside the proof.",
 "evidence": [
  {
   "line": 119,
   "path": "analysis/wave3/W/A303656-Wave3.tex",
   "quote": "If $\\#\\W\\le146$, the natural density of $\\E$ is zero."
  },
  {
   "line": 446,
   "path": "analysis/wave3/W/A303656-Wave3.tex",
   "quote": "Apply Lemma~\\ref{th:dyadic} with $\\eta=0$ to obtain the asserted natural density."
  }
 ]
}
```

**pass2**
```json
{
 "route": "META",
 "route_proposal": null,
 "subroute": "Wave 3 manuscript and custody",
 "headline": "The Wave 3 manuscript and extraction receipt assemble reviewed conditional density-one arguments and record portability and replay checks.",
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
 "notes": "This is the manuscript archive of previously accepted components, not a new proof role for the conditional result. Its global prime-count hypothesis remains open.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/wave3/W/A303656-extraction-receipt.md",
   "quote": "The 21-page English manuscript owes its authority to the final review cards and the STOP decision. “Accepted” in these records denotes internal AI review. Two"
  },
  {
   "line": 25,
   "path": "analysis/wave3/W/A303656-extraction-receipt.md",
   "quote": "No N2a result is a premise. There was no outreach or GitHub write."
  },
  {
   "line": 50,
   "path": "analysis/wave3/W/A303656-extraction-receipt.md",
   "quote": "## Delivery verification"
  }
 ]
}
```

## PR #9: [Audit] Add minimal saturated odd-coordinate inverse classification
https://github.com/Samsen879/a303656/pull/9 | head 83adfb227c99 | created 2026-08-30 | disputed fields: status, polarity

Main document: `analysis/c1_minimal_saturated_coordinate_inverse/README.md`

```text
# Minimal saturated odd-coordinate inverse classification — Phase A

This Draft-PR module prepares the local inverse theorem for independent
repository review. It does not promote a project route and does not claim a
complete `C=1` certificate or a solution of A303656.

## Review entry points

- `DEFINITIONS.md`: the three-layer formal model and minimality conventions;
- `ABSTRACT_CLASSIFICATION.md`: a concise theorem index and package locator;
- `COUNTEREXAMPLES.md`: exact adversarial separations and failure modes;
- `PACKAGE_PARTS.md`: deterministic reconstruction and validation commands;
- `REPOSITORY_INTEGRATION.md`: provenance and connector-transport boundary.

The complete authenticated package—including `REPORT.md`, the full theorem
proofs, `REALIZABILITY_AUDIT.md`, all three reference implementations, tests,
compact result records, manifests, and internal hashes—is losslessly stored in
`package_parts/`. Run:

```bash
python3 unpack_repository_package.py /tmp/a303656-coordinate-inverse
cd /tmp/a303656-coordinate-inverse/package
```

The reconstructed `tar.xz` has SHA-256:

```text
1aba57b1b27f9564e840f2271b50a3090598e18266c300142d77bde0f3276efc
```

The originating web-research ZIP has SHA-256:

```text
cf6e7a5dfb6287129fa1df501e4691c0d10fe2163d3572a2ca4502947fbaf9f1
```

## Structural result under review

The package proves, subject to independent referee review:

1. an exact rational deletion-minimal classifier `0 <= Delta < mu`;
2. the unique two-atom equality `D_1 
```

Claim-marker lines:
```text
analysis/c1_minimal_saturated_coordinate_inverse/README.md:88: A303656: UNRESOLVED
analysis/c1_minimal_saturated_coordinate_inverse/COUNTEREXAMPLES.md:17: uncovered. This is the minimal counterexample to treating rational equality as
analysis/c1_minimal_saturated_coordinate_inverse/COUNTEREXAMPLES.md:91: For `K_2=2`, an unsafe row is a constant boundary obstruction even when two is
analysis/c1_minimal_saturated_coordinate_inverse/DEFINITIONS.md:19: A303656: UNRESOLVED
analysis/c1_minimal_saturated_coordinate_inverse/DEFINITIONS.md:148: - **PROVED**: a complete mathematical proof is supplied in this package.
analysis/c1_minimal_saturated_coordinate_inverse/DEFINITIONS.md:149: - **EXACT FINITE COMPUTATION**: exhaustive only on the displayed frozen domain.
analysis/c1_minimal_saturated_coordinate_inverse/DEFINITIONS.md:150: - **CONDITIONAL REALIZABILITY LEMMA**: a proof conditional on the existence of
analysis/c1_minimal_saturated_coordinate_inverse/REPOSITORY_INTEGRATION.md:30: A303656: UNRESOLVED
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "centered prefix-frontier inverse",
 "headline": "The authenticated package classifies minimal covered odd fibers into three frontier families and extracts such a frontier from any complete certificate.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  7
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The browsable material indexes the authenticated proof. #7 explicitly consolidates the theorem into its normal-Git package with selected replayed examples.",
 "evidence": [
  {
   "line": 39,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/ABSTRACT_CLASSIFICATION.md",
   "quote": "1. a center cutoff with complete prefix codes on uncovered side subtrees;"
  },
  {
   "line": 54,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/ABSTRACT_CLASSIFICATION.md",
   "quote": "Completeness—not the mass inequality alone—forces the coordinate decision tree"
  },
  {
   "line": 15,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/README.md",
   "quote": "The complete authenticated package—including `REPORT.md`, the full theorem"
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "Phase A inverse classification",
 "headline": "Exact inverse classifications describe deletion-minimal rational budgets and odd-prime fibre frontiers, with an extraction theorem for admitted certificates.",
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
   "name": "deletion minimality",
   "value": "0 <= Delta < mu"
  },
  {
   "name": "two-atom equality",
   "value": "D_1 + R_1 = 1"
  },
  {
   "name": "package tests",
   "value": "24/24"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The authenticated archive supplies the abstract proof. Arithmetic realization remains open.",
 "evidence": [
  {
   "line": 41,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/README.md",
   "quote": "1. an exact rational deletion-minimal classifier `0 <= Delta < mu`;"
  },
  {
   "line": 44,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/README.md",
   "quote": "4. an arbitrary-beta parameterized prefix-frontier inverse theorem;"
  },
  {
   "line": 47,
   "path": "analysis/c1_minimal_saturated_coordinate_inverse/README.md",
   "quote": "at some odd coordinate and fixed lower assignment, of a pointwise minimal"
  }
 ]
}
```

## PR #51: AJT5 round 1: exact replay and second-gate discrepancy
https://github.com/Samsen879/a303656/pull/51 | head 9e371d1ef471 | created 2026-11-23 | disputed fields: polarity

Main document: `analysis/ajt5_exact_audit/README.md`

```text
# Bounded AJT5 audit, round 1

**A303656: UNRESOLVED. No general proof or new interval record.**
This is an independently implemented, explicitly authorized finite experiment
from `main` at `f6fe000b84c349f6a0f2b64dcf47db39bd799c0c`. It uses no code or
authority from unmerged PR #50. It leaves the frozen authority unchanged.

The two native replays agree entry by entry, but the supplied reference's
**second counting-gate survivor count is not reproduced**. The literal gate
leaves **2**, not 47. Enlargement stopped; this package preserves that bounded
negative comparison rather than changing the gate or assuming its answer.

## Experiment and results

For integers `n>1`, define

```text
D(n) = {d >= 0 : n - 5^d = a^2 + b^2 + 3^c, a,b,c >= 0}.
AJT5: D(m) nonempty => D(5m+r) intersects (D(m) union (D(m)+1)),
      m >= 2, 0 <= r <= 4.
```

Every `m=2..10,000,000` and all five `r` were tested: **49,999,995 cases**.
The largest child is **50,000,004**. The historical `+6` variant is outside this
experiment. All powers and bounds use exact integer arithmetic and guarded
multiplication. Both squares may be zero; residual zero is a valid sum of
two squares. Since `3^0=1`, no negative residual is admissible.

All 9,999,999 parent masks are nonempty. The failure counts below are thus
nonvacuous. Counts and minima are computed, never fed into the engines.

| Quantity, indexed by r | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Combined AJT5 failures | 0 | 0 | 0 | 0 |
```

Claim-marker lines:
```text
analysis/ajt5_exact_audit/README.md:3: **A303656: UNRESOLVED. No general proof or new interval record.**
```

**pass1**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 second-gate discrepancy",
 "headline": "Two exact replays agree throughout the bounded AJT5 audit and leave two cases under the literal two-gate test, versus the reference count of 47.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "nonvacuous pairs",
   "value": "49,999,995"
  },
  {
   "name": "largest child",
   "value": "50,000,004"
  },
  {
   "name": "literal second-gate survivors",
   "value": "2"
  },
  {
   "name": "supplied reference survivors",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The main claim is a bounded replay and accounting discrepancy. The absence of combined failures does not resolve uniform AJT5.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/ajt5_exact_audit/README.md",
   "quote": "leaves **2**, not 47. Enlargement stopped; this package preserves that bounded"
  },
  {
   "line": 23,
   "path": "analysis/ajt5_exact_audit/README.md",
   "quote": "Every `m=2..10,000,000` and all five `r` were tested: **49,999,995 cases**."
  },
  {
   "line": 34,
   "path": "analysis/ajt5_exact_audit/README.md",
   "quote": "| Combined AJT5 failures | 0 | 0 | 0 | 0 | 0 |"
  }
 ]
}
```

**pass2**
```json
{
 "route": "EARLY_PHASES",
 "route_proposal": null,
 "subroute": "AJT5 literal second gate",
 "headline": "Two exact finite AJT5 implementations agree case by case, but the literal second bridge-counting gate leaves two survivors against the reference count of 47.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal second-gate survivors",
   "value": "2"
  },
  {
   "name": "second-gate reference count",
   "value": "47"
  },
  {
   "name": "nonvacuous cases",
   "value": "49,999,995"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bounded discrepancy is the reported result. It does not negate the bounded combined AJT5 check.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/ajt5_exact_audit/README.md",
   "quote": "The literal gate"
  },
  {
   "line": 10,
   "path": "analysis/ajt5_exact_audit/README.md",
   "quote": "leaves **2**, not 47."
  }
 ]
}
```

## PR #66: Research: exact seven-prime shared-order obstruction
https://github.com/Samsen879/a303656/pull/66 | head 76aa7fe9d0be | created 2026-11-27 | disputed fields: claim_type

Main document: `analysis/seven_prime_shared_order_helly.md`

```text
# Exact shared-order Helly bound and a deletion-minimal seven-prime panel

This is a finite obstruction result for simultaneous exact valuation-one hits at unrestricted exponent pairs. It does not obstruct all ordinary two-square representations, and it is separate from CRT panels blocking shifts inside a prescribed height window.

## A shared-order bound for unrestricted simultaneous hits

Let \(P\) be a finite panel of primes \(p>5\), \(p\equiv3\bmod4\). A hit means \(v_p(n-3^c-5^d)=1\), with no height restriction. Put \(L_{p,q}=\operatorname{ord}_{p^2}(q)\) for \(q=3,5\).

Start \(E\) with every prime \(p\) for which \(p\nmid n\). Repeatedly add any \(p\in P\) with \(v_p(n)=1\) that divides an order \(L_{r,q}\) for some \(r\in E\). Define
\[
D_q=\gcd\!\left(\operatorname{lcm}_{r\in E}L_{r,q},
                 \operatorname{lcm}_{p\notin E}L_{p,q}\right).
\]
Let \(m\) count the distinct jointly feasible pairs \((c\bmod D_3,d\bmod D_5)\) for the hits in \(E\). In particular, \(m\le D_3D_5\).

**Bound.** If the full panel is inconsistent, there is an inconsistent subpanel of size at most \(|E|+3m\). If \(m=0\), \(E\) itself is inconsistent.

To prove it, fix one of the \(m\) residue pairs. For \(p\notin E\), take discrete logs \(A_p=\log 3\), \(B_p=\log 5\) to a primitive root modulo \(p^2\). The prime-level condition is
\[
A_pc-B_pd\equiv(p-1)/2\pmod{p-1}.
\]
Together with the fixed residue pair, this is an affine linear system on each primary component of the exponent perio
```

Claim-marker lines:
```text
analysis/seven_prime_shared_order_helly.md:3: This is a finite obstruction result for simultaneous exact valuation-one hits at unrestricted exponent pairs. It does not obstruct all ordinary two-square representations, and it is separate from CRT panels blocking shifts inside a prescrib
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "shared-order Helly obstruction",
 "headline": "An exact seven-prime panel loses simultaneous valuation-one hits only when all rows are imposed; a one-residue change restores a common label.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "deletion-minimal panel size",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The entry takes the finite panel as its main result. The accompanying Helly upper bound is panel-dependent, and ordinary-height coverage is separate.",
 "evidence": [
  {
   "line": 26,
   "path": "analysis/seven_prime_shared_order_helly.md",
   "quote": "Here are two realized obstructions. In each row, the listed residues are taken modulo the corresponding **prime squares** and joined by CRT. Each proper subpanel"
  },
  {
   "line": 31,
   "path": "analysis/seven_prime_shared_order_helly.md",
   "quote": "| \\(7,79,139,151,163,191,199\\) | \\(0,77,138,146,127,162,188\\) | \\(188\\to2\\) at 199 |"
  },
  {
   "line": 33,
   "path": "analysis/seven_prime_shared_order_helly.md",
   "quote": "The first example shows that **one** nonzero target residue modulo its prime suffices to exceed the three-prime bound from the all-divisible stratum. The second gives"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "shared-order simultaneous hits",
 "headline": "The shared-order construction bounds the size of an inconsistent subpanel by its own lattice data and gives a deletion-minimal actual seven-prime obstruction.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "deletion-minimal panel size",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The claimed bound concerns simultaneous exact hits, not an obstruction to individual representations.",
 "evidence": [
  {
   "line": 16,
   "path": "analysis/seven_prime_shared_order_helly.md",
   "quote": "there is an inconsistent subpanel of size at most"
  },
  {
   "line": 33,
   "path": "analysis/seven_prime_shared_order_helly.md",
   "quote": "The second gives a lower bound of seven for any uniform Helly bound"
  }
 ]
}
```

## PR #68: Research: certify all-direction K700 chord obstruction
https://github.com/Samsen879/a303656/pull/68 | head 2563798c6f01 | created 2026-11-27 | disputed fields: route

Main document: `analysis/k700_all_direction_certificate.md`

```text
# K700: exact all-direction exclusion despite two Gaussian endpoint norms

At one explicitly specified 701-bit ordinary target, the lower and upper first-label residuals are both sums of two squares, and both prescribed switch factors are present. Three genuine primitive second-label chords pass at the same target. Nevertheless **every** first direction misses the strict window. The smallest attainable \(q\) is more than \(93 S/(64K^2)\), already greater than the upper cutoff, even before filtering for primitivity. This is a finite obstruction to the chord-window mechanism, not a counterexample to A303656.

For the two first-label norms \(S,R=S+2D\), any first chord \((P,Q)\) produces a Gaussian integer \(Z=\overline P Q\) with norm \(SR\) and \(q=S+D-\Re Z\). The exact product factorization is \(2^6\) times nine distinct split primes. In the Gaussian integers this yields \(2^9\) conjugate choices up to four units. The verifier exhausts all 512 choices and uses \(\max(|\Re Z|,|\Im Z|)\) per choice to account for those units. This upper bounds \(\Re Z\) for all directions, including any solutions the narrower algorithm would omit.

The replay uses trial division and Pratt certificates for small end-of-chain primes, and [the elliptic Hasse criterion](https://algo.inria.fr/seminars/sem97-98/morain.html) for the large ones. Each curve row checks an invertible discriminant and constructs an affine point killed by a prime \(q>(N^{1/4}+1)^2\), remaining affine and nonidentity modulo
```

Claim-marker lines:
```text
analysis/k700_all_direction_certificate.md:3: At one explicitly specified 701-bit ordinary target, the lower and upper first-label residuals are both sums of two squares, and both prescribed switch factors are present. Three genuine primitive second-label chords pass at the same target
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "Gaussian all-direction obstruction",
 "headline": "At a 701-bit target with both first norms and three second chords, an exhaustive Gaussian product check excludes every first direction in the strict window.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "target bit length",
   "value": "701"
  },
  {
   "name": "choices up to units",
   "value": "512"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "It excludes the narrow chord-window mechanism at one target whose endpoint norms already exist.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/k700_all_direction_certificate.md",
   "quote": "Nevertheless **every** first direction misses the strict window. The smallest attainable \\(q\\) is more than \\(93 S/(64K^2)\\), already greater than the upper cutoff, even before"
  },
  {
   "line": 5,
   "path": "analysis/k700_all_direction_certificate.md",
   "quote": "The verifier exhausts all 512 choices and uses \\(\\max(|\\Re Z|,|\\Im Z|)\\) per choice to account for those units. This upper bounds \\(\\Re Z\\) for all"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "ordinary K700 chord window",
 "headline": "At one 701-bit ordinary target, all first-chord directions miss the required window despite two first endpoint norms and three valid second chords.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "Gaussian conjugate choices up to units",
   "value": "512"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite result tests a chord-window mechanism at a single actual target.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/k700_all_direction_certificate.md",
   "quote": "every** first direction misses the strict window"
  },
  {
   "line": 5,
   "path": "analysis/k700_all_direction_certificate.md",
   "quote": "The verifier exhausts all 512 choices"
  }
 ]
}
```

## PR #108: Research: distinguish formal and polynomial four-label pole branches
https://github.com/Samsen879/a303656/pull/108 | head a5a27214bc82 | created 2026-11-28 | disputed fields: polarity

Main document: `analysis/formal_linear_pole_boundary.md`

```text
# Formal pole lifts versus polynomial pole obstructions

This refines the boundary in [#98](https://github.com/Samsen879/a303656/pull/98). The four fixed anchors are \(A_i=\ell_i S^2+m_iR^2\), with the coefficients in the replay. The question is whether \(P_i/(S+\lambda R)\) can share the same norm-plus-label identity while keeping \(P_i(S,R,0)=(S+\lambda R)A_i\), and have a true pole. At \(\lambda=\pm3\), complete formal solutions exist over \(\mathbb Z_7[[S+\lambda]]\) after setting \(R=1\). At those slopes a homogeneous cubic jet exists through \(t^2\), but a homogeneous polynomial numerator with only one positive \(t\)-power is impossible at *any* slope. Neither statement gives a full cubic solution, unbounded integer labels, or a pointwise representation theorem.

## 全深度局部解

在 \(R=1\) 置 \(X=S+\lambda\)，记 \(a_i(X)=A_i(X-\lambda,1)\)，令 \(J(x,y)=(-y,x)\)。两个斜率在极点的锚点相同，因为 \(A_i\) 只含 \(S^2,R^2\)。四个锚点的范数模 7 为 \((6,2,2,1)\)，所以
\[
3N(a_i(0))-9\equiv(2,4,4,1)\pmod7.
\]
四项都是非零平方。先提升常数平方根，再逐次解幂级数系数，得到 \(d_i(X)\in\mathbb Z_7[[X]]\)，满足
\[
d_i^2=3N(a_i)-9.
\]
每一步的线性系数都是单位 \(2d_i(0)\)。定义
\[
b_i(X)=\frac{3a_i(X)+d_i(X)J a_i(X)}{N(a_i(X))},
\qquad P_i=Xa_i+t b_i.
\]
则 \(N(b_i)=3,\ a_i\cdot b_i=3\)，从而 **精确地**
\[
N(P_i)=X^2N(a_i)+6Xt+3t^2 .
\]
因此四行满足完整范数差恒等式，且 \(b_i(0)\ne0\) 给出真极点。这个公式也解释了为何继续加深 7-adic 精度不会否决首项。取 \(b_i\) 的 \(X^2\) 截断，齐次化后已在三次分子次数上界内满足全部 \(X^0,X^1,X^2\) 层。

另一个惯性素数 3 也不能仅靠首项否决。用半锚点的范数
\[
D_i=(13725,13626,13241,11034)
\]
取 \(G=2,\ L^2=2D_4=9\cdot2452\)。四个 \(GD_i-L^2\) 为
\((9\
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "formal poles and polynomial descent",
 "headline": "Both exceptional slopes have full 7-adic formal poles, while any homogeneous polynomial deformation using only one positive parameter power is excluded.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  98
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "exceptional slopes",
   "value": "±3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The formal success and the restricted polynomial failure concern different coefficient rings. The full cubic case is separately handled in #110.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/formal_linear_pole_boundary.md",
   "quote": "At \\(\\lambda=\\pm3\\), complete formal solutions exist over \\(\\mathbb Z_7[[S+\\lambda]]\\) after setting \\(R=1\\). At those slopes a homogeneous cubic jet exists through \\(t^2\\), but a homogeneous"
  },
  {
   "line": 9,
   "path": "analysis/formal_linear_pole_boundary.md",
   "quote": "3N(a_i(0))-9\\equiv(2,4,4,1)\\pmod7."
  }
 ]
}
```

**pass2**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "four-label rational poles",
 "headline": "Both remaining four-label slopes admit full formal 7-adic pole lifts and cubic two-term jets, while every one-term polynomial branch collapses.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  98
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The polynomial construction is a jet; full homogeneous cubic solvability is open.",
 "evidence": [
  {
   "line": 24,
   "path": "analysis/formal_linear_pole_boundary.md",
   "quote": "因此四行满足完整范数差恒等式，且 \\(b_i(0)\\ne0\\) 给出真极点。这个公式也解释了为何继续加深 7-adic 精度不会否决首项。取 \\(b_i\\) 的 \\(X^2\\) 截断，齐次化后已在三次分子次数上界内满足全部 \\(X^0,X^1,X^2\\) 层。"
  },
  {
   "line": 43,
   "path": "analysis/formal_linear_pole_boundary.md",
   "quote": "此处线性映射可逆，因为 \\(\\ell_i,m_i\\) 独立，恰好控制 \\(S^3,S^2R,SR^2,R^3\\) 四项。故 \\(P_i=DA_i+tB_i+t^2C_i\\) 有真极点，并精确满足模 \\(t^3\\) 的范数恒等式。更高的 \\(t\\) 项仍须检验。"
  },
  {
   "line": 45,
   "path": "analysis/formal_linear_pole_boundary.md",
   "quote": "**单项分支则无解。** 若 \\(P_i=DA_i+t^r B_i\\) 且 \\(r\\ge1\\)，比较 \\(t^r,t^{2r}\\) 得 \\(A_i\\cdot B_i\\) 与 \\(N(B_i)\\) 各自共同。这两个条件与 \\(\\lambda\\) 无关。在 \\(S=-R\\) 使用 #98 的模 7 投影障碍，得到四个 \\(B_i\\) 都被 \\(S+R\\) 整除。共同除掉该因子后，两条件继续成立。按次数下降得到"
  }
 ]
}
```

## PR #184: Sharp 35/13 nine-shift bound through length 90 and an exact length-91 gate
https://github.com/Samsen879/a303656/pull/184 | head 16fede18a64c | created 2026-11-29 | disputed fields: route, claim_type

Main document: `analysis/r8_short_window_90_and_gate_91/README.md`

```text
# Sharp expansion through length 90 and the gate for length 91

Use the ordinary-window definitions and real source boundary in #180: $I=[x+1,x+H]$, $J=[x-1,x+H-34]$, nine shifts $S=\{2,4,6,8,10,14,26,28,34\}$, $B_{\rm in}$ the number of **true** two-square sources in $J$, and $U$ the number of actual targets in $I$ using any allowed source. Fix an integer $x\ge34$.

For all $33\le H\le90$,

$$
U\ge\lceil35 B_{\rm in}/13\rceil.
$$

This uniform coefficient is sharp: #180 certifies an actual window at $H=73$ with 13 inner sources and 35 targets, including the boundary sources. For $H=91$ the program below certifies, without any upper bound on $x$, the only way a strictly smaller ratio can occur. It does **not** prove that the smaller ratio is attained.

## Small finite arithmetic proof

All shifts are even, so treat the two disjoint parity outputs separately. An even norm $2r$ has $r$ also a norm. Its allowed normalized residues modulo 64 are generated from sums of two squares, and residues 3 and 6 modulo 9 are forbidden. For $H\le90$, $J$ contains at most 58 integers, so the possible even-source half-interval embeds in 29 consecutive positions. Enumerate the CRT phases mod 576, and for each of the distinct allowed masks test every nonempty subset using **ordinary integer** images with shifts $S/2$ (no wraparound). The smallest ratio in these finite models is $35/13$.

An odd norm is 1 mod 4 and avoids 3 and 6 mod 9. There are at most 15 candidate positions in its mod-4 progre
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "nine-shift expansion and length-91 gate",
 "headline": "Finite periodic-mask enumeration proves the sharp nine-shift expansion ratio for lengths 33 through 90 and isolates the only possible smaller-ratio mask at length 91.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  180
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sharp expansion ratio",
   "value": "35/13"
  },
  {
   "name": "largest certified length",
   "value": "90"
  },
  {
   "name": "candidate inner sources at length 91",
   "value": "16"
  },
  {
   "name": "candidate targets at length 91",
   "value": "43"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Finite mask enumeration implies a uniform inequality in the target start. Whether the length-91 candidate is realized remains open.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/r8_short_window_90_and_gate_91/README.md",
   "quote": "U\\ge\\lceil35 B_{\\rm in}/13\\rceil."
  },
  {
   "line": 11,
   "path": "analysis/r8_short_window_90_and_gate_91/README.md",
   "quote": "only way a strictly smaller ratio can occur. It does **not** prove that the smaller ratio is attained."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "nine-shift window expansion",
 "headline": "The sharp ordinary-window expansion factor is 35/13 through length 90, and a finite test isolates the only candidate for a smaller ratio at length 91.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  180
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sharp expansion factor",
   "value": "35/13"
  },
  {
   "name": "proved length range",
   "value": "33\\le H\\le90"
  },
  {
   "name": "next gate length",
   "value": "91"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "All integer windows with x>=34 are covered by finite periodic controls and an arithmetic reduction. Attainment of the length-91 pattern remains open here.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r8_short_window_90_and_gate_91/README.md",
   "quote": "For all $33\\le H\\le90$,"
  },
  {
   "line": 8,
   "path": "analysis/r8_short_window_90_and_gate_91/README.md",
   "quote": "U\\ge\\lceil35 B_{\\rm in}/13\\rceil."
  },
  {
   "line": 11,
   "path": "analysis/r8_short_window_90_and_gate_91/README.md",
   "quote": "For $H=91$ the program below certifies, without any upper bound on $x$, the only way a strictly smaller ratio can occur. It does **not** prove"
  }
 ]
}
```

## PR #187: Exact one-variable image of all Gaussian left-block descents
https://github.com/Samsen879/a303656/pull/187 | head bced8411a061 | created 2026-11-29 | disputed fields: route

Main document: `analysis/r9_gaussian_left_block_image/README.md`

```text
# Reduce all Gaussian left-block descents to one variable

Work over $G=\mathbb Z[i]$. Let odd $C>1$ have a verified three-square decomposition $C=N(a)+b^2$, $a=X+iY$, with $\gcd(C,b)=1$. For a nonzero left block $(u,v)$ define
$$
A=au-bv,\quad B=bu+\bar a v,\quad L=N(u)+N(v),\quad d=\gcd_G(A,B).
$$
In the right multiplication convention the second component is $As+B\bar r$. Its entire kernel is $(r,s)=(\overline{(A/d)k},-(B/d)k)$ and the surviving first component ranges over $z_0G$, where $z_0=CL/\bar d$. This follows from coprimality of $A/d,B/d$ and $N(A)+N(B)=CL$.

Write $\delta=\gcd_G(C,z_0)$ and $\eta=C/\delta$. Formula #181 gives $\tau_C(z_0)=C/N(\eta)$; for any further nonzero right multiplier $w$,
$$
\tau_C(z_0w)=\frac{C}{N(\eta)}N(\gcd_G(\eta,w)).
$$
Indeed after the common factor $\delta$ is removed, $z_0/\delta$ is relatively prime to $\eta$. The generator is the best right-block descent.

## The complement is primitive

First divide out $\gcd_G(u,v)$. The inverse equations $Cu=\bar a A+bB$ and $Cv=-bA+aB$ imply $d\mid C$. Consequently $\eta$ is associated to $\bar d/\gcd_G(\bar d,L)$. If $r_0=\gcd(\Re d,\Im d)$ then $r_0\mid C$ and $bv=au\bmod r_0$, so $b^2 L=CN(u)=0\bmod r_0$ and $r_0\mid L$. This cancels the entire rational content of $d$; $\eta$ is primitive. Restoring a common left factor $e$ replaces $z_0$ by $ez_0$, so only removes factors from $\eta$. Because $C$ is odd, $N(\eta)$ can contain only the rational split primes of $C$. It also divides $C$ by #1
```

Claim-marker lines:
```text
analysis/r9_gaussian_left_block_image/README.md:17: First divide out $\gcd_G(u,v)$. The inverse equations $Cu=\bar a A+bB$ and $Cv=-bA+aB$ imply $d\mid C$. Consequently $\eta$ is associated to $\bar d/\gcd_G(\bar d,L)$. If $r_0=\gcd(\Re d,\Im d)$ then $r_0\mid C$ and $bv=au\bmod r_0$, so $b^
analysis/r9_gaussian_left_block_image/README.md:33: Run `python3 replay.py`. It verifies the original rank-seven three-square decomposition directly, two entire no-descent non-perpendicular examples on that same cofactor, good and bad ideal combinations, and complete one-variable periods plu
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "Gaussian left-block image",
 "headline": "A primitive complement constraint reduces the attainable descent image of arbitrary Gaussian left blocks to one-variable gcds when the specified decomposition is coprime.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  181
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "smaller complete controls",
   "value": "six"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem is proved on its stated arithmetic domain. The original three-square identity and checks provide no rank-7 norm decision.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r9_gaussian_left_block_image/README.md",
   "quote": "Work over $G=\\mathbb Z[i]$. Let odd $C>1$ have a verified three-square decomposition $C=N(a)+b^2$, $a=X+iY$, with $\\gcd(C,b)=1$. For a nonzero left block $(u,v)$"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the whole attainable image is already obtained by gcd(C,w²+1) when gcd(C,bY)=1."
  },
  {
   "line": 33,
   "path": "analysis/r9_gaussian_left_block_image/README.md",
   "quote": "Run `python3 replay.py`. It verifies the original rank-seven three-square decomposition directly, two entire no-descent non-perpendicular examples on that same cofactor, good and"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "Gaussian left-block descent image",
 "headline": "For the rank-seven cofactor descent with gcd(C,bY)=1, all attainable primitive complement norms already arise as gcd(C,w²+1) along one integer parameter.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  181
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The cofactor's two-square status remains UNKNOWN. The principal claim is the exact image reduction.",
 "evidence": [
  {
   "line": 25,
   "path": "analysis/r9_gaussian_left_block_image/README.md",
   "quote": "N(\\eta)=\\gcd(C,w^2+1),\\qquad w=(bt-X)Y^{-1}\\bmod C."
  },
  {
   "line": 33,
   "path": "analysis/r9_gaussian_left_block_image/README.md",
   "quote": "No two-square certificate or odd inert factor for the original rank-seven cofactor has been found: **UNKNOWN**."
  }
 ]
}
```

## PR #246: Certify the 348,481-row weighted frontier and its exact menu-ledger limit
https://github.com/Samsen879/a303656/pull/246 | head 41285f8f0b1d | created 2026-11-29 | disputed fields: route, claim_type

Main document: `analysis/r12_weighted_frontier_348477/README.md`

```text
# Anchor-weighted re-selection certifies 50 previously frozen congruence rows

The initial 46-row certificate is retained below as a baseline; the 48-row refinement and final 50-row exact menu certificate follow in later sections. This is a distinct low-parent selector on top of [#239](https://github.com/Samsen879/a303656/pull/239), not a larger search on its own. For any fixed phase and any independently assigned row targets, it reselects **one common parent** to avoid the previous infinite family of finite qualified requests, together with the 46 explicit additional rows. The finite prefix through 5,000,000 now has 348,477 jointly admissible rows; 34 remain outside this certificate. The statement gives no exponent height, no simultaneous infinite witness and no pointwise theorem.

### Why the weighted certificate is valid

Let \(D\) be an admissible domain whose only restriction is on \(x\bmod9\). The remaining odd CRT axes factor conditioned on \(D\); the \(3\)-component simply uses its restricted distribution. The four anchor events \(A_q\) for \(q=3,5,11,17\) read disjoint CRT components, and have conditional survival at least \(\beta_q\). Any bad event \(B\) depending on anchor components only in \(S_B\) and having conditional mass at most \(\alpha_B\), has joint mass with all four anchors at most \(\alpha_B\prod_{q\notin S_B}\beta_q^{\rm actual}\). Dividing by the exact joint anchor success probability cancels the unused factors and shows \(\Pr(B\mid D,\cap A_q)\le\alp
```

Claim-marker lines:
```text
analysis/r12_weighted_frontier_348477/README.md:20: Here \(r\) is the class excluded by row 7, with \(r=0\) used if its target is outside the image. The class \(j\) is excluded by row 19, with \(j=-1\) used if its target is outside the image. For \((c,d,r)=(1,6,0)\), replace the sets for \(j
analysis/r12_weighted_frontier_348477/README.md:57: The original full-domain additive ledger cannot certify even 47 here **even if the original six rows are optional**. Its available budget is 21,706,624,879 units, and the 47 cheapest costs among all 80 candidates total 22,915,375,553. The p
analysis/r12_weighted_frontier_348477/README.md:109: Run `python3 -B menus50.py` after the same inputs are prepared. This certifies a fixed 50-row set and an obstruction to 51 within the specified additive certificate; it is not a global impossibility theorem. The new set trades three rows fo
```

**pass1**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "weighted common-parent menu frontier",
 "headline": "A solver-free weighted menu certifies 348,481 jointly avoiding rows, and a genuine phase branch rules out gaining a 51st gap row within the additive menu certificate.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  239
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint frontier rows",
   "value": "348,481"
  },
  {
   "name": "added gap rows",
   "value": "50"
  },
  {
   "name": "remaining gaps",
   "value": "30"
  },
  {
   "name": "original branches",
   "value": "180"
  },
  {
   "name": "computed views",
   "value": "900"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The positive 50-row extension exchanges rows rather than containing the former 48. The 51-row obstruction is restricted to this ledger method; replay consumes pinned parent inputs.",
 "evidence": [
  {
   "line": 80,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "**50 rows is the exact optimum of the inherited additive certificate when each hard branch may choose any nonempty subset of its"
  },
  {
   "line": 86,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "348,481 jointly certified rows and 30 gaps"
  },
  {
   "line": 98,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "This rules out 51 for this ledger."
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "weighted native frontier",
 "headline": "A common-parent selector adds 50 frozen rows for all admitted phases and targets, and its additive subdomain menu cannot certify 51.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  239
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "added rows",
   "value": "50"
  },
  {
   "name": "gaps",
   "value": "30"
  },
  {
   "name": "branches",
   "value": "180"
  },
  {
   "name": "view charges",
   "value": "900"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Earlier selectors are retained as baselines. The 51-row obstruction belongs to the menu class.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "The initial 46-row certificate is retained below as a baseline; the 48-row refinement and final 50-row exact menu certificate follow in later sections. This is"
  },
  {
   "line": 86,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "For any fixed phase and any assignment of row targets, take its original branch \\(E\\), then use a certified \\(D\\subseteq E\\). The ledger bounds the"
  },
  {
   "line": 109,
   "path": "analysis/r12_weighted_frontier_348477/README.md",
   "quote": "Run `python3 -B menus50.py` after the same inputs are prepared. This certifies a fixed 50-row set and an obstruction to 51 within the specified additive"
  }
 ]
}
```

## PR #306: Exhaust eleven full native mod-121 parent balls at 11^10
https://github.com/Samsen879/a303656/pull/306 | head 2ab434dd8cec | created 2026-11-29 | disputed fields: polarity

Main document: `analysis/research/r12_native_eleven_parent_exhaustion/README.md`

```text
# Exact seventh-layer coverage of eleven full native parent balls

**The eleven designated graphs exhaust the roots modulo \(11^7\) in their eleven literal mod-\(121\) parents.** In each parent, exactly \(11^{22}\) of the \(11^{25}\) original-coordinate roots modulo \(11^6\) can lift. The other \(11^{25}-11^{22}\) die at the seventh layer. Combined with the existing tenth-layer graph closures, this gives **zero roots modulo \(11^{10}\) in each of the eleven full parent balls**.

I checked native index 76 with constants \((1740,1722,1688,1362)\), twist \(1\), and the original gauge \(x_0=1\). The parent labels are exactly the pinned \((\alpha,\beta)\) with \(\beta=1+3\alpha\) over \(\mathbb F_{11}\). The new calculation uses original rows **15, 27, and 26**, numbered from zero. [Frozen seventh-layer evaluator and parent frame](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Pinned parent indexing](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

### Coverage proof

Put \(p=11\). The 25 unit rows determine the 25 regular coordinates uniquely at each precision once the seven free coordinates are given. Write the free coordinates as \(X_{\rm free}+p^2t\), and let \(G(t)\) be the eight remaining original rows on that graph, divided by \(p^4\). The checker independently reconstructs the unit graph by digit-wise lifting and checks its 
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-76 q=1 full-parent closure",
 "headline": "Original-row coefficient checks show that the designated graphs cover all seventh-layer roots in eleven q=1 parent balls, transferring their tenth-layer veto to the full balls.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  217,
  223,
  303
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "sixth roots per ball",
   "value": "11^{25}"
  },
  {
   "name": "liftable sixth roots per ball",
   "value": "11^{22}"
  },
  {
   "name": "seventh roots per ball",
   "value": "p^29"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The bridge needs the earlier tenth-layer chart closure in #303. Other index-76 parent slices remain separate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_native_eleven_parent_exhaustion/README.md",
   "quote": "**The eleven designated graphs exhaust the roots modulo"
  },
  {
   "line": 57,
   "path": "analysis/research/r12_native_eleven_parent_exhaustion/README.md",
   "quote": "The p^29 count is at level seven in each literal parent."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-76 parent extinction",
 "headline": "Seventh-layer graphs exhaust eleven literal parent balls at native index 76 and the existing graph closures eliminate all their tenth-layer roots.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  303
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "parent balls",
   "value": "eleven"
  },
  {
   "name": "roots at layer seven per parent",
   "value": "p^29"
  },
  {
   "name": "sixth roots with lifts per parent",
   "value": "p^22"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "These are eleven enumerated parent balls. This excludes a possible surviving root in those balls, with no conclusion about the other parents.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_native_eleven_parent_exhaustion/README.md",
   "quote": "**The eleven designated graphs exhaust the roots modulo \\(11^7\\) in their eleven literal mod-\\(121\\) parents.** In each parent, exactly \\(11^{22}\\) of the \\(11^{25}\\) original-coordinate roots"
  },
  {
   "line": 57,
   "path": "analysis/research/r12_native_eleven_parent_exhaustion/README.md",
   "quote": "Combined with #303 this excludes every tenth descendant of these eleven parent balls, not the other native mod-121 parents."
  }
 ]
}
```

## PR #319: Lower the actual exception ceiling below 227.688 ppm
https://github.com/Samsen879/a303656/pull/319 | head 6f47e0b9a2e5 | created 2026-11-29 | disputed fields: status

Main document: `analysis/research/r12_fresh_tail_227688ppm/README.md`

```text
# A complete-prefix fresh-coordinate improvement below 227.688 ppm

**完整前缀核验通过。** 对 #238 有限尾预算中最大的单项 \(p=36343\)，完整旧筛保留该行所读指数位的全部自由度。因此在所选 \(E\) 格中，可以用精确的带符号碰撞率替换原来的最坏原子上界，单项预算降到原来的 **0.129% 以下**。

同一投影还给出全部相位的统一上界。仅替换这一项，沿用 #238 的其他冻结输入及真实整数转移，全局上极限降至 **227.688 ppm 以下**，每个固定模 \(216\) 格降至 **230.418 ppm 以下**。

## 完整旧纤维的精确投影

在 #238 的最坏低格之一 \(n\equiv11\bmod216\)，取种子 \(B=(7,19,31,11,71)\) 上五个目标皆为 \(3\)。实际子格为
\[
 E=\{n\equiv566731091\bmod695533608\}.
\]
原选择器在此取相位 \((c_0,d_0)=(0,5)\)，种子存活质量为 \(m_B=1341/1575\)。以下使用 #238 方差步骤的惯性行存活过程。 [#238 的冻结证明与复验](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md)

令 \(\ell=673\)。在 \(p=36343\) 上，\(9\) 和 \(5^{18}\) 的精确阶均为 \(\ell\)。任何较早惯性行 \(q\) 若读取这一指数位，必有 \(\ell\mid q-1\)。所有候选 \(7\le q<p\) 为
\[
 q=2\ell+1+4j\ell,\qquad 0\le j\le12.
\]
这十三个数全部为合数。检查范围包括完整的 \(35801\) 前缀，也包括 \(35801<q<36343\) 的额外尾行。

因此，固定所有旧行所读的 \(u,v\) 指数剩余类后，CRT 留下 **全部 \(673^2\) 个** \((u\bmod673,v\bmod673)\) 提升，等权。旧筛在每个这样的纤维上要么全保留，要么全删除。条件于任一完整非零旧后验，\(36343\) 行的标签分布都精确等于其相位先验。前次构造的单原子子纤维另外固定了这两个自由位。

## 替换最大尾项

令 \(m\) 为该行之前的实际存活质量，\(\delta\) 为旧归一化乘积，\(S=m/\delta\)。若 \(\rho_\phi\) 为该相位在 \(p\) 上的先验碰撞率，则由精确一步方差公式，
\[
 \operatorname{Var}(\Delta S\mid\mathcal F_{p^-})
 =\frac{p}{(p-1)^2}S^2(\rho_\phi-1/p)
 =\frac{p}{\delta(p-1)^2}\,m(\rho_\phi-1/p)\,S .
\]
因此在 \(E\) 内可将旧系数中的 \(1/673\) 换成 \(m_B(\rho_\phi-1/p)\)。

两个幂轨道是同一个阶 \(673\) 的子群 \(H\)。写 \(D(t)=\#\{(x,y)\in H^2:x-y=t\}\)。对于相位 \((c_0,d_0)\)，其碰撞率是 \(\ell^{
```

Claim-marker lines:
```text
analysis/research/r12_fresh_tail_227688ppm/README.md:1: # A complete-prefix fresh-coordinate improvement below 227.688 ppm
analysis/research/r12_fresh_tail_227688ppm/README.md:5: 同一投影还给出全部相位的统一上界。仅替换这一项，沿用 #238 的其他冻结输入及真实整数转移，全局上极限降至 **227.688 ppm 以下**，每个固定模 \(216\) 格降至 **230.418 ppm 以下**。
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fresh row 36343 tail replacement",
 "headline": "A fresh coordinate at prime 36343 permits an exact posterior collision calculation that lowers the single largest certified term in the linear tail.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  208,
  212,
  238
 ],
 "supersedes": [],
 "superseded_by": [
  326
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "227.688"
  },
  {
   "name": "fixed-slice ceiling",
   "unit": "ppm",
   "value": "230.418"
  },
  {
   "name": "replaced prime",
   "value": "36343"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#326 explicitly compares with the one-row result and independently replaces the tail on the same selector using broader complete-prefix calculations.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/research/r12_fresh_tail_227688ppm/README.md",
   "quote": "p=36343\\)，完整旧筛保留该行所读指数位的全部自由度。因此在所选 \\(E\\) 格中，可以用精确的带符号碰撞率替换原来的最坏原子上界，单项预算降到原来的 **0.129% 以下**。"
  },
  {
   "line": 5,
   "path": "analysis/research/r12_fresh_tail_227688ppm/README.md",
   "quote": "227.688 ppm 以下**，每个固定模 \\(216\\) 格降至 **230.418 ppm 以下**。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fresh-coordinate ppm refinement",
 "headline": "Replacing the p=36343 tail summand by an exact posterior collision lowers the actual exception limsup below 227.688 ppm overall and 230.418 ppm per fixed slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  208,
  212,
  238
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "refined prime",
   "value": "36343"
  },
  {
   "name": "overall ceiling",
   "unit": "ppm",
   "value": "227.688"
  },
  {
   "name": "fixed-slice ceiling",
   "unit": "ppm",
   "value": "230.418"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Local improvement of #238 with its method and frozen inputs retained.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/research/r12_fresh_tail_227688ppm/README.md",
   "quote": "同一投影还给出全部相位的统一上界。仅替换这一项，沿用 #238 的其他冻结输入及真实整数转移，全局上极限降至 **227.688 ppm 以下**，每个固定模 \\(216\\) 格降至"
  },
  {
   "line": 52,
   "path": "analysis/research/r12_fresh_tail_227688ppm/README.md",
   "quote": "完整逆矩积、旧全尾证书和解析转移作为冻结输入使用。 [#208 的真实整数均方转移](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile) [#212 的零事件转移](https://github.com/Samsen879/a303656/pull/212)"
  }
 ]
}
```

## PR #336: A303656: exact shared 43/127 seed refinement gives a 225.510 ppm bound
https://github.com/Samsen879/a303656/pull/336 | head 386fddce3763 | created 2026-11-29 | disputed fields: status

Main document: `analysis/r12_actual_seed_43127/README.md`

```text
# A303656: sharpen the actual seed inverse moment with rows 43 and 127

Combined with the verified fresh-row tail of [#327](https://github.com/Samsen879/a303656/pull/327), the genuine integer exception fraction in X < n <= 2X has limit superior at most 225509069888291/10^18 (less than 225.510 ppm). In each fixed mod-216 slice, normalized within the slice, its limit superior is at most 228191727072713/10^18 (less than 228.192 ppm). This does not yield a finite threshold, a zero-density result, or a pointwise theorem.

## Actual seed law and coupled orders

Use the exact five native rows, 36 phases, mod-216 gates and lexicographic tie-break in [#238](https://github.com/Samsen879/a303656/pull/238). The frozen inverse-moment order starts with (7,19,31,11,71,43,127); 43 and 127 are the first two rows of the next ell=7 axis block in [#166](https://github.com/Samsen879/a303656/tree/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665). The five seed order LCMs are (315,5), and 43/127 orders are (21,7) and (63,7). Both read the same v mod 7, not independent new positions. Given a fixed old exponent pair, row 43 removes at most one of the seven new v values, and row 127 therefore has atom cap at most 1/6 after conditioning; 43 has cap 1/7.

For a conditional target distribution w with atom cap b<1 and a uniformly chosen new target, the normalized mass multiplier R satisfies E(1/R)<=F_p(b)=1+(pb-1)/(p^2*(1-b)). Indeed, average the exact identity 1/(1-w)=1+w+w^2/(1-w), 
```

Claim-marker lines:
```text
analysis/r12_actual_seed_43127/README.md:3: Combined with the verified fresh-row tail of [#327](https://github.com/Samsen879/a303656/pull/327), the genuine integer exception fraction in X < n <= 2X has limit superior at most 225509069888291/10^18 (less than 225.510 ppm). In each fixe
analysis/r12_actual_seed_43127/README.md:13: ## A bounded stopping obstruction
analysis/r12_actual_seed_43127/README.md:15: For the three reveal filtrations let J_j=E(1/S_Y | F_j). The exact two-row law and the retained inverse product give the envelope L_j <= J_j <= K2*L_j for L_j=E(1/S_2 | F_j). The lower bound uses conditional Jensen on the positive mass mart
analysis/r12_actual_seed_43127/README.md:19: Run `OPENBLAS_NUM_THREADS=1 python3 replay.py` with NumPy. The first four output rows respectively show the frozen tail and the #327 fresh-row tail, each before and after refining the seed. All 216 refined slices improve relative to the cor
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "shared 43/127 seed inverse-moment refinement",
 "headline": "A two-row refinement of the frozen selector's inverse factor improves the exact overall and per-slice ceilings when paired with the fully fresh tail.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  166,
  208,
  212,
  238,
  327
 ],
 "supersedes": [],
 "superseded_by": [
  340
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "value": "225509069888291/10^18"
  },
  {
   "name": "fixed-slice ceiling",
   "value": "228191727072713/10^18"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#340 replaces the overlapping two-row factor with a strictly better five-row factor on each seed, using #336 as a comparison.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_actual_seed_43127/README.md",
   "quote": "225509069888291/10^18 (less than 225.510 ppm). In each fixed mod-216 slice, normalized within the slice, its limit superior is at most 228191727072713/10^18 (less than 228.192 ppm)."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Early stopping does not improve this certificate for this fixed pair; no pointwise or density-zero claim."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ppm seed refinement",
 "headline": "Shared seed rows 43 and 127 sharpen the true dyadic-window limsup to 225509069888291/10^18 overall and 228191727072713/10^18 within each mod-216 slice.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  166,
  208,
  212,
  238,
  327
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "overall ceiling",
   "value": "225509069888291/10^18"
  },
  {
   "name": "per-slice ceiling",
   "value": "228191727072713/10^18"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A historical quantitative improvement under the pinned transfer. The auxiliary stopping obstruction applies to this inverse-moment certificate, not to the true exception probability.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_actual_seed_43127/README.md",
   "quote": "the genuine integer exception fraction in X < n <= 2X has limit superior at most 225509069888291/10^18 (less than 225.510 ppm). In each fixed mod-216"
  },
  {
   "line": 19,
   "path": "analysis/r12_actual_seed_43127/README.md",
   "quote": "All 216 refined slices improve relative to the corresponding seed-only control. The final rows are a literal joint seed-branch check. The numerical ceilings use the"
  }
 ]
}
```

## PR #353: A303656: exact eighth-layer carry in eleven native index-1 parents
https://github.com/Samsen879/a303656/pull/353 | head 5271ed23b32f | created 2026-11-29 | disputed fields: polarity

Main document: `analysis/r12_index1_eighth_row28/README.md`

```text
# Index-1 eighth-layer count on the eleven specified parents

The eleven literal u+v=-1 parents of [#350](https://github.com/Samsen879/a303656/pull/350) each have exactly 31*11^22 genuine roots modulo 11^8. Their prior count is 31*11^19; precisely 1/121 of those seventh-layer roots extend. Original row 28 blocks every seventh-layer branch with reduced rank two. Scope: native index 1, twist 1, gauge x_2=1 and constants (1740,1722,1688,1362). Later lifts and all other parents are outside this result.

A 27-unit-row graph leaves five free coordinates and original rows 14,15,28,29,30,31. Along the physical parent line, displacements in u are of order p and in h of order p^2. The 168 weighted Newton nodes (weights 1,2,2,2,2,2, cutoff 7, all factorials units) recover the residual packet H=F_out/p^4 mod p^4, with coefficient divisibility certified by the nodes. In a fixed parent, P(h)=H(u,h). For a surviving rank-zero low point h0 with P(h0)=0 mod p^2 and DP(h0)=0 mod p, the next two layers use

    B(t)=P(h0+p*t)/p^2
        = P(h0)/p^2 + DP(h0)*t/p + P^(2)_(h0)(t) mod p^2.

The constant, linear and quadratic input precisions are p^4,p^3,p^2. Cubic coefficients in h vanish modulo p^2, so the translated quadratic term modulo p^2 is shared across h0. On an affine root class t=b+Dv of B mod p, the eighth gate is B(b+Dv)/p projected to the cokernel of its reduced Jacobian L. Every compatible v supplies p^(20-rank L) original roots, counting the free correction digit and all three remai
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 rank-zero eighth layer",
 "headline": "The eighth-layer projected carry vetoes all reduced rank-two classes and leaves exact rank-zero and rank-one contributions in each surviving literal index-1 parent.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  217,
  350
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "eighth roots per parent",
   "value": "31*11^22"
  },
  {
   "name": "seventh-layer fraction lifting",
   "value": "1/121"
  },
  {
   "name": "rank-two cosets excluded per parent",
   "value": "2,420"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact count concerns the eleven previously certified u+v=-1 parents.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_index1_eighth_row28/README.md",
   "quote": "each have exactly 31*11^22 genuine roots modulo 11^8."
  },
  {
   "line": 3,
   "path": "analysis/r12_index1_eighth_row28/README.md",
   "quote": "Original row 28 blocks every seventh-layer branch with reduced rank two."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-1 eighth-layer count",
 "headline": "On eleven specified native index-1 parents, an exact coefficient replay counts 31*11^22 roots per parent modulo 11^8 and isolates the row-28 veto on rank-two cosets.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  350
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "scoped parents",
   "value": "eleven"
  },
  {
   "name": "roots per parent",
   "value": "31*11^22"
  },
  {
   "name": "seventh-layer extension fraction",
   "value": "1/121"
  },
  {
   "name": "coefficient nodes",
   "value": "168"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Principal output is a complete lift census with positive and negative branches. Scope is the eleven literal parents at twist 1 and gauge x_2=1.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r12_index1_eighth_row28/README.md",
   "quote": "each have exactly 31*11^22 genuine roots modulo 11^8. Their prior count is 31*11^19; precisely 1/121 of those seventh-layer roots extend. Original row 28 blocks every"
  },
  {
   "line": 12,
   "path": "analysis/r12_index1_eighth_row28/README.md",
   "quote": "In each parent, 2,420 rank-two cosets are uniformly excluded by the coefficientwise nonzero original row-28 carry. The row annihilates L, so a correction digit cannot"
  }
 ]
}
```

## PR #398: Bound and certify sparse multi-point lobe corrections
https://github.com/Samsen879/a303656/pull/398 | head 6efe3be9b27a | created 2026-11-29 | disputed fields: polarity

Main document: `analysis/.r12_multi_point_lobe/README.md`

```text
**The sparse join extends to multi-point lobe labels, and its quadratic dependence on label size is unavoidable for explicit exception tables.** A lobe whose largest admitted mask has $k$ points needs at most $3k^2$ candidate pair corrections. A family of genuine modular label partitions forces at least $k^2/4$ exceptions for **every** additive unary baseline.

On a different native three-slice packet with 21 points, the extended join gives the exact full-panel cap **6**. Omitting the lobe corrections gives 7.


### Exact join with multi-point labels

Let $A_a,B_b$ be the separator masks. For a lobe consisting of one row with allowed masks $C_c$, write
$
h(U)=\max_c w(C_c\setminus U),\qquad
\Delta_{ab}=h(A_a\cup B_b)-h(A_a)-h(B_b)+h(\varnothing).
$
The full objective adds separator union weight and the lobe messages. Lobe supports must be disjoint after removing the separator rows. Their masks may each contain several points.

Choose a maximum-weight lobe mask $C_*$. Mark separator labels that meet its positive-weight support. Each row has at most $k$ marked labels because its label classes are disjoint. For each marked $a$, retain one maximizing mask $C_a$ for $h(A_a)$, and do the symmetric calculation for marked $b$. Then the only possible exceptions are:

- Both labels are marked.
- Only $a$ is marked and $B_b$ meets the positive support of $C_a$.
- Only $b$ is marked and $A_a$ meets the corresponding maximizing mask.

Indeed, two unmarked labels leave $C_*$ intact. If onl
```

**pass1**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "multi-point lobe correction complexity",
 "headline": "The exact sparse join extends to multi-point masks with at most quadratic exception work, and a modular family forces quadratic explicit exception tables.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  392
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "candidate pair corrections upper bound",
   "value": "3k^2"
  },
  {
   "name": "exception lower bound",
   "value": "k^2/4"
  },
  {
   "name": "native exact cap",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The quadratic lower bound limits explicit exception tables even with arbitrary additive unary baselines. An exact native cap tests the extended join.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/.r12_multi_point_lobe/README.md",
   "quote": "**The sparse join extends to multi-point lobe labels, and its quadratic dependence on label size is unavoidable for explicit exception tables.** A lobe whose largest"
  },
  {
   "line": 3,
   "path": "analysis/.r12_multi_point_lobe/README.md",
   "quote": "On a different native three-slice packet with 21 points, the extended join gives the exact full-panel cap **6**. Omitting the lobe corrections gives 7."
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "sparse lobe mask joins",
 "headline": "An exact weighted join extends to multi-point lobe masks with a quadratic correction table, and a native panel has exact cap six.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  392
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "join correction cap",
   "value": "$3k^2$"
  },
  {
   "name": "explicit table lower bound",
   "value": "$k^2/4$"
  },
  {
   "name": "native panel cap",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The positive join is the principal construction. The quadratic lower bound applies to explicit additive-baseline correction tables.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/.r12_multi_point_lobe/README.md",
   "quote": "A lobe whose largest admitted mask has $k$ points needs at most $3k^2$ candidate pair corrections. A family of genuine modular label partitions forces at"
  },
  {
   "line": 3,
   "path": "analysis/.r12_multi_point_lobe/README.md",
   "quote": "On a different native three-slice packet with 21 points, the extended join gives the exact full-panel cap **6**. Omitting the lobe corrections gives 7."
  }
 ]
}
```

## PR #406: Classify local consecutive-norm distances by signed square classes
https://github.com/Samsen879/a303656/pull/406 | head c28c2d11819c | created 2026-11-29 | disputed fields: route

Main document: `analysis/.r12_signed_distance_classes/README.md`

```text
# Classify local distance square classes for consecutive norms

**At the literal all-active index $K$, no squared distance of the form $D u^2$ with squarefree $D\mid145$ can join witnesses for $t(K)+8$ and $t(K)+9$.** The two sides are separately feasible on that support, but their character conditions conflict. This excludes whole square classes, with no bound on $u$.

### Exact local square-class criterion

Write $A=t+8$, $B=A+1$, and assume $64\mid t$, as in the frozen family. For a positive squarefree $D$, set $Q=D u^2$. The distance equation is
$
4J^2=4QA-(Q-1)^2=4QB-(Q+1)^2. \tag{1}
$
With positive odd $Q$, an integer solution gives the two true Gaussian witnesses by the preceding gcd descent: take $g=\gcd_{\mathbb Z[i]}(Q,(1-Q)/2+iJ)$, which has norm $Q$, then recover $w=((1-Q)/2+iJ)/g$ and $w+\bar g$.

The conditions for (1) to have integral local solutions at every prime, with $u$ odd at 2, are exactly these:

- $D\equiv5\bmod8$, and every prime dividing $D$ is $1\bmod4$.
- At an inert prime $p\mid AB$, the nonzero valuation is even. The required $(D/p)$ is $+1$ when $p\mid A$ and $-1$ when $p\mid B$.
- An inert prime with $p\nmid AB$ imposes no character condition. Split primes impose no further condition.

Here is the sufficiency argument, including the normalized even valuations. If $C=A$ or $B$ has $v_p(C)=2e>0$, put $\epsilon=+1$ or $-1$, respectively, write $C=p^{2e}c$, and set $Q=\epsilon+p^e x$, $2J=p^e y$. Equation (1) becomes
$
y^2+(x-2p^e c)^2=4c(\epsilon+
```

Claim-marker lines:
```text
analysis/.r12_signed_distance_classes/README.md:33: ### Coupled obstruction and strict control
analysis/.r12_signed_distance_classes/README.md:38: - Both generators satisfy $(r/79)=(r/77171)$. Every product on that support inherits the equality, while $K$ requires opposite signs. The same obstruction applies to **any** permitted prime support contained in this character equality.
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "consecutive Gaussian norm distance classes",
 "headline": "Coupled local square-class characters rule out the classes supported on 5 and 29 for the literal consecutive-norm pair at the all-active index.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "relaxed supported class passing the panel",
   "value": "2117"
  },
  {
   "name": "active inert primes",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exclusion is over unbounded multipliers. The class passing the named panel is local only. The strict local-versus-integer control is off the literal progression.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/.r12_signed_distance_classes/README.md",
   "quote": "no squared distance of the form $D u^2$ with squarefree $D\\mid145$ can join witnesses for $t(K)+8$ and $t(K)+9$.** The two sides are separately feasible on"
  },
  {
   "line": 39,
   "path": "analysis/.r12_signed_distance_classes/README.md",
   "quote": "The class $2117=29\\cdot73$ passes the named panel. The replay constructs solutions modulo $p^3$ at all seven active primes. It gives no integer witness at $K$."
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "consecutive-norm distance classes",
 "headline": "At the frozen all-active index, coupled inert-prime characters rule out every consecutive-witness distance class supported on 145.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "excluded support",
   "value": "145"
  },
  {
   "name": "panel surviving class",
   "value": "2117"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The scale is unbounded. The 2117 panel does not give all-prime or integer feasibility at the frozen index.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/.r12_signed_distance_classes/README.md",
   "quote": "**At the literal all-active index $K$, no squared distance of the form $D u^2$ with squarefree $D\\mid145$ can join witnesses for $t(K)+8$ and $t(K)+9$.** The"
  },
  {
   "line": 15,
   "path": "analysis/.r12_signed_distance_classes/README.md",
   "quote": "- $D\\equiv5\\bmod8$, and every prime dividing $D$ is $1\\bmod4$."
  },
  {
   "line": 16,
   "path": "analysis/.r12_signed_distance_classes/README.md",
   "quote": "- At an inert prime $p\\mid AB$, the nonzero valuation is even. The required $(D/p)$ is $+1$ when $p\\mid A$ and $-1$ when $p\\mid B$."
  }
 ]
}
```

## PR #466: Classify the terminal layers on a native index-22 parent plane
https://github.com/Samsen879/a303656/pull/466 | head 7134d5e1c316 | created 2026-11-29 | disputed fields: polarity

Main document: `analysis/index22_parent_plane_classification/README.md`

```text
**A 121-parent affine plane at native index 22 is completely classified.** Of its mod-\(121\) parents, 119 first fail at \(11^3\), one first fails at \(11^7\), and one first fails at \(11^8\). The plane contains every possible value of \(x_3\) above the seed. It also contains two distinct parents with \(x_3=49\) whose terminal levels differ.

### The parent-plane certificate

Put \(p=11\). Use the frozen index-22 seed, twist \(1\), gauge \(x_0=1\), and zero-based original row indices. The rank-25 unit block gives an original-coordinate graph over the seven free coordinates \(x_{25},\ldots,x_{31}\). Define the family by the free coordinates
\[
h(t,u)=(76,82,115,23,13,44,0)+p(tV+uW),
\qquad V=(3,-4,-4,2,6,0,0),\qquad W=7V+(0,0,0,0,0,1,0).
\]
The parameters \(t,u\in\mathbf F_{11}\) give 121 distinct mod-\(121\) parents, with \(x_3=49-22t\bmod121\).

On this plane the eight uneliminated rows, divided by \(p^2\) and read modulo \(p\), vanish except for
\[
P_{26}=10t(t-1)+u(4t+6u-1),\qquad
P_{27}=10t(t-1)+u(6t+4u).
\]
The reversible replacement of \(F_{26}\) by \(F_{26}-F_{27}\) gives the normalized row \(u(2u-2t-1)\). On \(u=0\), the surviving values are \(t=0,1\). On \(u=t+6\), \(P_{26}\) reduces to \(9t^2+8t+1\), with discriminant \(6\), a nonsquare modulo 11. Thus **only \((0,0)\) and \((1,0)\) reach \(11^3\)**.

The six degree-\(\le2\) Newton nodes certify this packet. The graph is integral and its free-coordinate increments here carry a factor \(p\), so terms of degree at lea
```

**pass1**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 affine parent-plane closure",
 "headline": "All parents on one 121-point affine plane are ruled out by layer eight, with two deeper branches and an original counterexample to using x3 alone as a label.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  217,
  456,
  464
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "parents first failing at layer three",
   "value": "119"
  },
  {
   "name": "roots before x3=49 terminal layer",
   "value": "11^{18}"
  },
  {
   "name": "roots before x3=27 terminal layer",
   "value": "2\\cdot11^{16}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The plane projects onto every x3 residue. The range of that projection does not give coverage of the full seed.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22_parent_plane_classification/README.md",
   "quote": "119 first fail at"
  },
  {
   "line": 1,
   "path": "analysis/index22_parent_plane_classification/README.md",
   "quote": "It also contains two distinct parents with"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PADIC_LIFTS",
 "route_proposal": null,
 "subroute": "index-22 terminal-layer plane",
 "headline": "An exact census places the 121 parents on one native index-22 plane into terminal layers three, seven and eight; equal x3 values can give different terminal layers.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "parent plane size",
   "value": "121"
  },
  {
   "name": "first fail at layer three",
   "value": "119"
  },
  {
   "name": "later first failure modulus",
   "value": "11^7"
  },
  {
   "name": "last first failure modulus",
   "value": "11^8"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Principal claim is a complete plane classification. The same-x3 pair is a secondary negative transport control. Replay is bundled with this PR.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/index22_parent_plane_classification/README.md",
   "quote": "**A 121-parent affine plane at native index 22 is completely classified.** Of its mod-\\(121\\) parents, 119 first fail at \\(11^3\\), one first fails at \\(11^7\\),"
  },
  {
   "line": 32,
   "path": "analysis/index22_parent_plane_classification/README.md",
   "quote": "Run `python3 -B index22_parent_plane.py`. The plane covers every value of coordinate x3, not all parents sharing those values; the same-x3 negative control shows that distinction"
  }
 ]
}
```

## PR #494: Prove an almost-all lower bound for the least CRT certificate modulus
https://github.com/Samsen879/a303656/pull/494 | head 866e58495e88 | created 2026-11-29 | disputed fields: route

Main document: `analysis/almost_all_certificate_modulus/README.md`

```text
**The least deterministic CRT certificate modulus has a growing lower bound for almost all actual endpoint shifts.** Put
\[
\mathcal H=\{3^c+5^d:c,d\ge0\},\qquad
L=\log X,\quad \ell=\log\log X,
\]
and let \(M_*(H)\) be the least modulus of a residue class whose local two-square tests admit \(H\) and exclude every distinct lower shift. The modulus may use arbitrary dyadic depth and arbitrary odd prime-power depths. Then
\[
\boxed{\displaystyle
\#\{H\in\mathcal H:H\le X,\ M_*(H)\le B\}
\ll
L+\frac{B^{3/2}}
{\sqrt{\log(2B)}\,\sqrt\ell\,(\log\ell)^{3/2}}
+B^{5/4}.}
\]
In particular, for every \(B(X)=o\!\left(L^{4/3}\ell^{2/3}\log\ell\right)\), all but a vanishing fraction of the distinct shifts \(H\le X\) have \(M_*(H)>B(X)\).

The new step is to count a requirement inside each fixed small-prime CRT class. If its first admitted shift is below the proposed endpoint, a larger prime must reject that particular shift. This saves a factor \(Z\log Z\) over counting all residue classes, where \(Z\) is the small-prime cutoff.

## Proof

**Effective moduli.** Split odd primes impose no local two-square constraint, since a square root of \(-1\) modulo \(p^e\) gives coordinates for any residue. At an inert prime, odd depth pulls back from the preceding even depth. Thus a least certificate modulus has the form \(2^a m^2\), with every prime factor of \(m\) inert. The dyadic test keeps zero and the last unresolved odd bit, and otherwise requires the odd part to be \(1\bmod4\). A finite certifi
```

Claim-marker lines:
```text
analysis/almost_all_certificate_modulus/README.md:56: follows from the Euler-product bound \(\sum_{m\le Y,\ m\text{ inert-supported}}1/m\ll\sqrt{\log(2Y)}\). Indeed, expand \(\log m=\sum_{p^k\mid m}\log p\) and apply \(\sum_{p^k\le u}\log p\ll u\). This bounds the log-weighted count by \(O(Y\s
```

**pass1**
```json
{
 "route": "POINTWISE",
 "route_proposal": null,
 "subroute": "almost-all local certificate modulus barrier",
 "headline": "Conditioning on the small-prime class forces separate rejection of its first admitted label and yields an almost-all lower bound for physical CRT certificate size.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native all-modulus control shift",
   "value": "14"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The counted object is the least modulus of a local exclusion certificate. This is a limitation of the certificate method.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "and let \\(M_*(H)\\) be the least modulus of a residue class whose local two-square tests admit \\(H\\) and exclude every distinct lower shift. The modulus"
  },
  {
   "line": 9,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "\\#\\{H\\in\\mathcal H:H\\le X,\\ M_*(H)\\le B\\}"
  },
  {
   "line": 11,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "L+\\frac{B^{3/2}}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "least endpoint CRT certificate modulus",
 "headline": "For almost all distinct actual shifts, the least CRT modulus admitting that endpoint and rejecting all smaller shifts exceeds every little-o threshold at the stated logarithmic scale.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "threshold scale",
   "value": "L^{4/3}\\ell^{2/3}\\log\\ell"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Lower bound limits a deterministic certificate method. The population is endpoint shifts, with no conclusion on actual-witness height or exceptional density.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "and let \\(M_*(H)\\) be the least modulus of a residue class whose local two-square tests admit \\(H\\) and exclude every distinct lower shift. The modulus"
  },
  {
   "line": 15,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "In particular, for every \\(B(X)=o\\!\\left(L^{4/3}\\ell^{2/3}\\log\\ell\\right)\\), all but a vanishing fraction of the distinct shifts \\(H\\le X\\) have \\(M_*(H)>B(X)\\)."
  },
  {
   "line": 46,
   "path": "analysis/almost_all_certificate_modulus/README.md",
   "quote": "**Count the forced large-prime rejection.** For a fixed modulus \\(M=2^a m^2\\), split off its prime powers at primes \\(\\le Z\\). Fix one class on this"
  }
 ]
}
```

## PR #522: Rule out integral targets on the rational double-trace branch
https://github.com/Samsen879/a303656/pull/522 | head 8983822362dc | created 2026-11-29 | disputed fields: status

Main document: `analysis/h91-doubles-integral-trace-denominator/README.md`

```text
**None of the compatible \(631/227/431\) index classes can give integral \(Z\) or integral \(t\).** In fact, every nonidentity rational double on \(E:y^2=x(x-5)(x-10)\) has nonintegral \(Z\) and \(t\), where
\[
Z=\frac{2y}{5(x^2-20x+50)},\qquad t=500Z^4+180Z^2.
\]
The proof is elementary and uses no bound on the point’s height. The compatible classes are all even, so they fall in this domain.

### Denominator obstruction

Let \(Q=[2]R\ne O\). The three numbers \(x(Q),x(Q)-5,x(Q)-10\) are rational squares. To see this directly, let \(L(X)\) be the tangent line at \(R=(u,v)\). Then
\[
X(X-5)(X-10)-L(X)^2=(X-u)^2(X-x(Q)).
\]
Evaluating at \(a=0,5,10\) gives \(x(Q)-a=(L(a)/(a-u))^2\).

Write \(x=m/d^2\), \(y=k/d^3\) with \(m,k,d\) integers, \(d>0\), and \(\gcd(m,d)=1\). This denominator shape follows from the monic cubic: at a prime where \(x\) has negative valuation, \(2v(y)=3v(x)\). There are no other primes in the denominator of \(y\).

If \(x\) were integral at 2, the three square conditions would require \(x,x-5,x-10\) all to lie in \(\{0,1,4\}\bmod8\), which is impossible. Thus \(d\) is even and \(m\) odd. Also \(5\nmid m\). Otherwise \(v_5(x)\) would be positive and even, and \(v_5(x-5)=1\) would contradict the second square condition.

Define
\[
C=m^2-20md^2+50d^4.
\]
Then
\[
 Z=\frac{2kd}{5C},\qquad
 k^2=m(m-5d^2)(m-10d^2),\qquad C\equiv1\pmod8.
\]
We have \(\gcd(C,d)=1\) and \(\gcd(C,10)=1\). If a prime \(\ell\mid C\) also divides \(k\), then \(m/d^2\bmod\ell\) is \(0,5
```

Claim-marker lines:
```text
analysis/h91-doubles-integral-trace-denominator/README.md:7: ### Denominator obstruction
analysis/h91-doubles-integral-trace-denominator/README.md:47: There is also a shorter obstruction on the selected classes. At the even \(631\) hits, \(x\equiv455\bmod631\), and \(455^2-20\cdot455+50\equiv472\) is a nonsquare. Since \(d\) is a unit there, \(C/d^4\equiv472\) excludes \(C=1\) directly. T
analysis/h91-doubles-integral-trace-denominator/README.md:49: At the genuine rational point \([8]P\), the reduced denominator of \(Z\) has **354 bits**. Both trace equations hold, \(Z\equiv0\bmod49\), and \(2t+73\equiv414\cdot631\bmod631^2\). The joint seed \(n=10752\) still gives second digits \(548,
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "common-trace integrality",
 "headline": "An uncancelled denominator excludes every nonidentity elliptic double from giving either an integral trace or an integral target.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  524
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The rational three-gate classes fall in this domain. #524 extends the obstruction across all common-trace cosets.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Proves by uncancelled denominators that every nonidentity rational double has nonintegral trace and target. In particular all the previously compatible rational H91 three-gate"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "double-trace integrality obstruction",
 "headline": "Every nonidentity rational double on the H91 trace curve has nonintegral trace and target; the jointly compatible even-index classes therefore fail.",
 "claim_type": "PROVED",
 "conditions": [],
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
 "confidence": "HIGH",
 "notes": "The global denominator argument holds at all heights in the double coset.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-doubles-integral-trace-denominator/README.md",
   "quote": "**None of the compatible \\(631/227/431\\) index classes can give integral \\(Z\\) or integral \\(t\\).** In fact, every nonidentity rational double on \\(E:y^2=x(x-5)(x-10)\\) has nonintegral \\(Z\\)"
  },
  {
   "line": 5,
   "path": "analysis/h91-doubles-integral-trace-denominator/README.md",
   "quote": "The proof is elementary and uses no bound on the point’s height. The compatible classes are all even, so they fall in this domain."
  },
  {
   "line": 17,
   "path": "analysis/h91-doubles-integral-trace-denominator/README.md",
   "quote": "If \\(x\\) were integral at 2, the three square conditions would require \\(x,x-5,x-10\\) all to lie in \\(\\{0,1,4\\}\\bmod8\\), which is impossible. Thus \\(d\\) is even"
  }
 ]
}
```

## PR #551: Construct a new seven-positive integral Pell torus avoiding all four old vetoes
https://github.com/Samsen879/a303656/pull/551 | head 03d8109057f8 | created 2026-11-29 | disputed fields: route

Main document: `analysis/h91-new-integral-pell-torus/README.md`

```text
**Changing the starting index or period on the old Pell model cannot evade the four small-prime tests. Changing the torus can.** I constructed a distinct integral Pell progression that removes all four named valuation obstructions, preserves the original 47 negative gates and the exact \(e=73\) residue, and has seven proved positive offsets \(\{0,5,16,17,18,26,29\}\). The construction leaves \(+4\) and the four candidate offsets uncertified on the new progression.

### A criterion for changing the phase or the torus

Write the effective conic as \(Y^2=1+\lambda Z^2\), with \(t(Z)=500Z^4+180Z^2\). At an odd prime \(p\nmid10\) where the torus has good reduction, let \(U\bmod p^2\) be a witness with \(v_p(t(U)+e)=1\). For a translated power chart \(u=Bv^{2^j}\), it suffices to check whether \(U/B\bmod p\) belongs to the image of the \(2^j\)-power map. A root modulo \(p\) lifts modulo \(p^2\) because the reduction kernel has order \(p\). Rational conic parameters in the resulting class supply valuation-one witnesses while avoiding any finitely many poles.

For the old model \(\lambda=125\), the four tests use \(p=11,31,179\). At all three primes, \(5\) is square and \(p\equiv3\bmod4\). The split torus modulo \(p^2\) has order \(p(p-1)\), with 2-part exactly 2. Thus one of \(U/B\) and \(-U/B\) lies in its odd-order subgroup, for **every integral base phase \(B\)**. The sign changes \(Z\) to \(-Z\) and preserves \(t\). Hence all four tests survive every such phase change and every 
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "changed integral Pell torus",
 "headline": "A different integral Pell torus preserves seven norm offsets and all 47 negative gates while evading the four previously named local chart vetoes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  469
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The new torus establishes seven witnesses. Avoiding local vetoes does not give an eighth witness.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-new-integral-pell-torus/README.md",
   "quote": "I constructed a distinct integral Pell progression that removes all four named valuation obstructions, preserves the original 47 negative gates and the exact \\(e=73\\) residue,"
  },
  {
   "line": 17,
   "path": "analysis/h91-new-integral-pell-torus/README.md",
   "quote": "All entries in the last column are nonsquares. At 31, \\(17\\) is nonsquare and \\(5\\) is square, so the new torus has a different quadratic"
  },
  {
   "line": 56,
   "path": "analysis/h91-new-integral-pell-torus/README.md",
   "quote": "The product gives literal integer norm coordinates for \\(+16\\). The other six offsets retain their polynomial identities. The replay constructs a 3064-bit \\(z\\), checks all"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "new integral Pell torus",
 "headline": "A different integral Pell progression preserves seven proved positive norms, all 47 negative gates and the exact residue while evading the four old local vetoes.",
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
   "name": "positive offsets",
   "value": "0,5,16,17,18,26,29"
  },
  {
   "name": "negative gates",
   "value": "47"
  },
  {
   "name": "residue label",
   "value": "e=73"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The new torus avoids the named local vetoes without establishing an eighth norm offset.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/h91-new-integral-pell-torus/README.md",
   "quote": "I constructed a distinct integral Pell progression that removes all four named valuation obstructions, preserves the original 47 negative gates and the exact \\(e=73\\) residue,"
  },
  {
   "line": 1,
   "path": "analysis/h91-new-integral-pell-torus/README.md",
   "quote": "has seven proved positive offsets \\(\\{0,5,16,17,18,26,29\\}\\). The construction leaves \\(+4\\) and the four candidate offsets uncertified on the new progression."
  }
 ]
}
```

