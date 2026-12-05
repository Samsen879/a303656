# Adjudication packet 11 (1 disputes)

## PR #3728: Wave 3 REF-N1a: independent same-coset referee
https://github.com/Samsen879/a303656/pull/3728 | head 2e06e5c57beb | created 2026-12-04 | disputed fields: route

Main document: `analysis/wave3/REF-N1a/card.md`

```text
=== REFEREE CARD ===

**Report refereed (lane, session id, date):** Wave 3 N1a，审稿会话 `W3-REF-N1a`，2026-12-04。**总判定 ACCEPT。** R2 达到 **TARGET REACHED**，R3 提交报告，R4 结卡。被审报告的完整 head 为 `75a9f606000b77cfa6592e15880e9d2fdc8e21af`，ACP packet #50 的核对 head 为 `4548059e32dbbec29cc6bf597bea3591698a380c`，frozen main 为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。R1、R2 有记录的墙钟区间合计 **9 分 33 秒**。R3、R4 未单独计时，平台没有可核验的净研究时长记录，不能认证 90 分钟。[固定 N1a 报告](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md)

**Claims and verdicts (one line each):**

- **ACCEPT — Same-coset bound。** 对每个奇数 \(M>1\)、素数 \(p\) 满足 \(M\mid p-1\)、阶为 \(M\) 的子群 \(H\le\mathbb F_p^\times\) 及 \(u,z\in\mathbb F_p^\times\)，\((uH)^2\) 中满足 \(x+y=z\) 的有序对至多有 \((M+1)/2\) 个。包括 odd composite \(M\) 和指定的 inert-prime 范围。
- **ACCEPT — Gcd-and-derivative proof。** 缩放后取 \(w=z/u\)，公共根数 \(N\) 等于 gcd 的次数。若 \(N>0\)，令 \(d=M-N\)，共同的 \(d+1\) 阶导数首项系数为 \((-1)^M\prod_{j=M}^{M+d}j\ne0\)，因 \(M+d\le2M-1<p\)。其次数恰为 \(M-1\)，在不同的 \(0,w\) 处各有至少 \(N-1\) 重根，故 \(2(N-1)\le M-1\)。[固定证明，第 11–17 行](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md#L11-L17)
- **ACCEPT — Attribution。** Betsumiya、Hirasaka、Komatsu、Munemasa，*Upper bounds on cyclotomic numbers*，Theorem 1.1(i)。取 \(q=p,\ k=M,\ C_0=H,\ C_j=wH\)，由 \(r=x/y\) 得 \(N=(0,j)\)。原定理要求特征 \(p>3k/2-1\)，此处 \(p\ge2M+1\) 已满足。数值上界已有出处。[原论文](https://arxiv.org/pdf/1109.6539)
- **ACCEPT — Sharp in general。** \(p=11,M=
```

Claim-marker lines:
```text
analysis/wave3/REF-N1a/card.md:1: === REFEREE CARD ===
analysis/wave3/REF-N1a/card.md:3: **Report refereed (lane, session id, date):** Wave 3 N1a，审稿会话 `W3-REF-N1a`，2026-12-04。**总判定 ACCEPT。** R2 达到 **TARGET REACHED**，R3 提交报告，R4 结卡。被审报告的完整 head 为 `75a9f606000b77cfa6592e15880e9d2fdc8e21af`，ACP packet #50 的核对 head 为 `4548059e32dbbe
analysis/wave3/REF-N1a/card.md:7: - **ACCEPT — Same-coset bound。** 对每个奇数 \(M>1\)、素数 \(p\) 满足 \(M\mid p-1\)、阶为 \(M\) 的子群 \(H\le\mathbb F_p^\times\) 及 \(u,z\in\mathbb F_p^\times\)，\((uH)^2\) 中满足 \(x+y=z\) 的有序对至多有 \((M+1)/2\) 个。包括 odd composite \(M\) 和指定的 inert-prime 范围。
analysis/wave3/REF-N1a/card.md:8: - **ACCEPT — Gcd-and-derivative proof。** 缩放后取 \(w=z/u\)，公共根数 \(N\) 等于 gcd 的次数。若 \(N>0\)，令 \(d=M-N\)，共同的 \(d+1\) 阶导数首项系数为 \((-1)^M\prod_{j=M}^{M+d}j\ne0\)，因 \(M+d\le2M-1<p\)。其次数恰为 \(M-1\)，在不同的 \(0,w\) 处各有至少 \(N-1\) 重根，故 \(2(N-1)\le M-1\)。[固定
analysis/wave3/REF-N1a/card.md:9: - **ACCEPT — Attribution。** Betsumiya、Hirasaka、Komatsu、Munemasa，*Upper bounds on cyclotomic numbers*，Theorem 1.1(i)。取 \(q=p,\ k=M,\ C_0=H,\ C_j=wH\)，由 \(r=x/y\) 得 \(N=(0,j)\)。原定理要求特征 \(p>3k/2-1\)，此处 \(p\ge2M+1\) 已满足。数值上界已有出处。[原论文](https://a
analysis/wave3/REF-N1a/card.md:10: - **ACCEPT — Sharp in general。** \(p=11,M=5,u=1,z=10\) 恰有 \((1,9),(5,5),(9,1)\) 三个有序解，统一上界取等。等号无需对每组 \((M,p)\) 都能达到。
analysis/wave3/REF-N1a/card.md:11: - **ACCEPT — §5.3 的条件性 fibre transport。** 对奇素数 \(M\)，若完整 \(M\times M\) 指数乘积上的映射 \((s,t)\mapsto(X(s),Y(t))\) 双射到 \(A\times B\)，其中 \(A,B\) 是阶 \(M\) 子群的 cosets，则非零目标在 \(A=B\) 时至多命中 \((M+1)/2\) 点，占比至多 \((M+1)/(2M^2)\)；在 \(A\ne B\) 时至多命中 \((M-1)
analysis/wave3/REF-N1a/card.md:12: - **ACCEPT — Zero target；REJECT 将非零界延至零目标。** 零目标在 \(B=-A\) 时恰有 \(M\) 解，其余为 0。原底数 \(p=7,M=3,c=(0,1)\) 给出 \(9^a+5\cdot25^b\equiv0\iff a\equiv1+2b\pmod3\)，是一条完整的三点直线。
analysis/wave3/REF-N1a/card.md:13: - **REJECT — 将单块点界延至高层整层、低位投影或任意 lift 截面。** 原底数 \(p=19,M=3,c=(0,0),z=2\) 的两个指数周期均为 9。整个 \(9\times9\) quotient 有五解，模 3 投影有四点，截面 \(\{0,7,8\}\times\{0,4,2\}\) 有三解；合法 terminal block \(a\equiv b\equiv2\pmod3\) 恰有两解。四项使用同一目标。
analysis/wave3/REF-N1a/card.md:14: - **ACCEPT — §5.3 的局部直线数推论。** 在同一张 first-level 平面上，若 \(M+s\) 条 traces 覆盖全部 \(M^2\) 点，其中 \(L\) 条为完整直线、其余各至多有 \((M+1)/2\) 点，则 \(L\ge M-s-\lfloor2s/(M-1)\rfloor\)。当 \(s=0\) 时，全部 \(M\) 条线须平行。
```

**pass1**
```json
{
 "route": "META",
 "route_proposal": null,
 "subroute": "same-coset referee and scope controls",
 "headline": "Accepts the fixed N1a same-coset proof and attribution, and documents controls on zero targets and the limits of fibre transport.",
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
 "notes": "Independent referee of #3726 plus local adverse controls, not a resolution of global (N). The local full-line count in the card is ancillary.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "ACCEPT of the fixed theorem, proof, and literature attribution in #3726."
  },
  {
   "line": 18,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "固定 N1a 定理无需修订。"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LOCAL_POSITIVITY",
 "route_proposal": null,
 "subroute": "Wave 3 same-coset referee card",
 "headline": "An independent Wave 3 referee accepts the fixed same-coset bound, proof, and literature attribution, and checks sharp and terminal-digit controls.",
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
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Referee material in the local positivity route. The numerical upper bound is credited to the cited theorem and there is no P1 or global noncovering result.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "- **ACCEPT — Same-coset bound。** 对每个奇数 \\(M>1\\)、素数 \\(p\\) 满足 \\(M\\mid p-1\\)、阶为 \\(M\\) 的子群"
  },
  {
   "line": 9,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "- **ACCEPT — Attribution。** Betsumiya、Hirasaka、Komatsu、Munemasa，*Upper bounds on cyclotomic"
  },
  {
   "line": 10,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "- **ACCEPT — Sharp in general。** \\(p=11,M=5,u=1,z=10\\) 恰有 \\((1,9),(5,5),(9,1)\\) 三个有序解，统一上界取等。"
  },
  {
   "line": 12,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "零目标。** 零目标在 \\(B=-A\\) 时恰有 \\(M\\) 解，其余为 0。原底数 \\(p=7,M=3,c=(0,1)\\) 给出 \\(9^a+5\\cdot25^b\\equiv0\\iff"
  },
  {
   "line": 18,
   "path": "analysis/wave3/REF-N1a/card.md",
   "quote": "另有一处 **FIXABLE** 的旧 packet 文字省略：L4 第 98 行的系数反证还需比较 \\(T^{M-3}\\) 项。N1a 的导数证明独立于该步骤。"
  }
 ]
}
```

