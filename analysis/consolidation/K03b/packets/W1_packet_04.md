# Adjudication packet 04 (25 disputes)

## PR #2646: Transfer the original adaptive signed test below its full period
https://github.com/Samsen879/a303656/pull/2646 | head 58090ac5fdd5 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md`

```text
The frozen survivor test uses **rejection by equality mod \(p\)** at every inert \(p\ge7\), including primes retained in \(Q\) at higher powers. The Bonferroni transfer therefore needs no change to its auxiliary periods. I charged the mixed polynomial error in both strict scalers. They passed for **every real \(X\ge 2^{290\,000\,000}\)**.

| Scaler | Strict exception ceiling in \((X,2X]\) | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **20.3805795756262130%** | `203805795756262130` |
| Safe moment | **20.3858810181591795%** | `203858810181591795` |

The denominator is \(\lfloor2X\rfloor-\lfloor X\rfloor\). This advances the onset by \(3{,}000{,}000\) in \(\log_2X\). The tighter ceilings at \(2^{293\,000\,000}\) retain their original onset. 

### Why the gate reads only mod \(p\)

The frozen low-head proof keeps the **unit part** of the Gaussian norm kernel at each inert \(p\ge7\). The signed continuation proof independently specifies the same leaf factor:
\[
1+\frac{1-p\mathbf1_{n\equiv h\pmod p}}{p-1}
=\frac{p}{p-1}\mathbf1_{p\nmid n-h}.
\]
The label \(h\) keeps its simultaneous exponent residues. The factor reads its residue mod \(p\). The adaptive clipping switch changes how the resulting survivor mass enters the score.  · 

For every inert \(p\) and every \(e\ge1\), normalize the Gaussian kernel by
\[
\nu_{p^e}(r)=p^{-e}\#\{(u,v)\bmod p^e:u^2+v^2\equiv r\bmod p^e\}.
\]
Its exact values are
\[
\nu_{p^e}(r)=
\begin{cases}
1+1/p,&v_p(r)<e\text{ is ev
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "early-onset signed Bonferroni transfer",
 "headline": "A mod-p survivor read and repeated-label signed Bonferroni transfer certify separate physical and safe strict exception caps at the earlier all-real onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2623,
  2637
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "physical exception ceiling",
   "value": "20.3805795756262130%"
  },
  {
   "name": "safe exception ceiling",
   "value": "20.3858810181591795%"
  },
  {
   "name": "base-two onset exponent",
   "value": "290000000"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Preserves full Gaussian moduli and charges the mixed polynomial. The tighter cap at the prior higher onset remains applicable there.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "every real \\(X\\ge 2^{290\\,000\\,000}\\)"
  },
  {
   "line": 5,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "20.3805795756262130%"
  },
  {
   "line": 6,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "20.3858810181591795%"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "adaptive signed effective exception bound",
 "headline": "A repeated-label Bonferroni transfer of the original adaptive test certifies strict physical and safe whole-window ceilings from the earlier fixed onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2623,
  2637
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "earlier onset exponent",
   "value": "290\\,000\\,000"
  },
  {
   "name": "physical ceiling",
   "value": "20.3805795756262130%"
  },
  {
   "name": "safe ceiling",
   "value": "20.3858810181591795%"
  },
  {
   "name": "added mixed error charge",
   "value": "400297218182577"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Retains the original mod-p inert gate and original physical denominator. #2637's later onset still carries stronger caps.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "The frozen survivor test uses **rejection by equality mod \\(p\\)** at every inert \\(p\\ge7\\), including primes retained in \\(Q\\) at higher powers. The Bonferroni transfer"
  },
  {
   "line": 5,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "| Physical moment | **20.3805795756262130%** | `203805795756262130` |"
  },
  {
   "line": 6,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "| Safe moment | **20.3858810181591795%** | `203858810181591795` |"
  },
  {
   "line": 67,
   "path": "analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md",
   "quote": "Both runs used the complete tail `375913635795596043` at scale \\(10^{-24}\\). The full \\(Q,Q_I\\), both shifted endpoints \\(X-\\sigma,2X-\\sigma\\), and all literal label multiplicities remain in the"
  }
 ]
}
```

## PR #2704: Apply the original mod-8 conditional bulk payment at the 79-million onset
https://github.com/Samsen879/a303656/pull/2704 | head 9742e40495cd | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/q1-conditional-mod8-bulk-at-79m/README.md`

```text
# Conditional cyclic convolution on the actual mod-8 phases

Run `python3 -I -B replay_mod8_conditional_bulk.py REPLAY_ROOT full hex`. The wrapper pins the preceding actual rank ledgers and replays both strict outward caps. The phase masses are not assumed uniform, and the cross term with actual phase rounding remains paid. The literal d=840 test distinguishes those choices. The original true endpoint count remains unchanged.
```

Claim-marker lines:
```text
analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md:8: The physical ceiling improves by **2.7597 percentage points**. The new bound applies the coupled convolution estimate to the full high-conductor class \(8\mid d\). The replay uses complete \(Q,Q_I\), the literal label multiset, and complete
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective whole-window exception caps",
 "headline": "Actual mod-eight conditional phase convolution tightens the 79-million-exponent exception ceiling while paying the phase-rounding cross term.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2690,
  2698
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "all-real onset X",
   "value": "2^79000000"
  },
  {
   "name": "safe strict ceiling",
   "value": "53.4178578502167097%"
  },
  {
   "name": "physical strict ceiling",
   "value": "53.4068352042085318%"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is the tightest B11 whole-window cap at the earliest onset in the batch. #2690 and #2698 provide retained rank ledgers rather than competing proofs of its phase gain.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md",
   "quote": "53.4068352042085318%"
  },
  {
   "line": 12,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md",
   "quote": "the four conditional convolution differences have disjoint supports"
  },
  {
   "line": 3,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/README.md",
   "quote": "the cross term with actual phase rounding remains paid"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "mod-8 conditional bulk at 79 million",
 "headline": "Nonuniform actual mod-eight phase weights and a rounding cross term give improved strict safe and physical exception caps at the fixed early onset.",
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
   "name": "physical cap",
   "value": "53.4068352042085318%"
  },
  {
   "name": "safe cap",
   "value": "53.4178578502167097%"
  },
  {
   "name": "onset",
   "value": "2^{79\\,000\\,000}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is an actual every-window bound on the stated half-line, certified with both scalers and literal endpoints.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md",
   "quote": "Both strict scalers passed at the fixed onset"
  },
  {
   "line": 5,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md",
   "quote": "53.4068352042085318%"
  },
  {
   "line": 6,
   "path": "analysis/q1-conditional-mod8-bulk-at-79m/PROOF.md",
   "quote": "53.4178578502167097%"
  }
 ]
}
```

## PR #2748: Identify the exact leading constant of the ordinary A303656 second moment
https://github.com/Samsen879/a303656/pull/2748 | head 67cb0a88fd9d | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ordinary-second-moment-leading-constant/DETERMINANT.md`

```text
# Elementary determinant proof for fixed gaps \(2\bmod4\)

With \(r\) as in [MOMENT.md](MOMENT.md), let \(H\) be odd and positive. For each fixed \(H_0\ge1\), uniformly for \(H\le H_0\) and \(s+2H\le X\), the elementary determinant count gives
\[
 C_{s,s+2H}(X)=
 \frac{\sigma_{-1}(H)}{16}(X-s-H)
 +O_{\epsilon,H_0}\bigl((1+X-s)^{15/16+\epsilon}\bigr).
\]
This gives gap \(2\) coefficient \(1/16\) for original labels \((0,0),(1,0)\), and gap \(6\) coefficient \(1/12\) for \((0,0),(1,1)\). The theorem in MOMENT.md uses the published uniform estimate for all gaps and obtains a stronger error.

## Exact matrix count and parity

Count signed vectors \(U,V\) of squared lengths \(n-s,n-s-2H\), with \(s+2H\le n\le X\). Write \(D=U-V\) and \(S=U+V\), so \(D\cdot S=2H\) and \(D\equiv S\bmod2\). The even dot product forces \(D\)'s component parities to agree. Both even would give \(4\mid2H\), so both are odd. Writing \(D=(a+b,a-b)\) and \(S=(d-c,d+c)\) now gives an exact bijection with
\[
 M=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
 \det M=H,\qquad M\bmod2\in
 \left\{I,\begin{pmatrix}0&1\\1&0\end{pmatrix}\right\},\qquad
 \|M\|_F^2\le T^2=2(X-s-H).
\]
The inverse is \(U=(S+D)/2,\ V=(S-D)/2\). The norm identity is \(\|M\|_F^2=2(n-s-H)\), so the lower endpoint is present. For \(H=1,\ X=s+2\), the four matrices of squared norm \(2\) account for the four signed pairs with \(V=0\) and the one canonical witness pair.

Matrices whose largest absolute entry is at most \(H\) cost \(O_{H_0}(1)\).
```

Claim-marker lines:
```text
analysis/ordinary-second-moment-leading-constant/MOMENT.md:26: Let \(R(k)=\#\{U\in\mathbb Z^2:\|U\|^2=k\}\), including \(R(0)=1\). For \(s<t\le X\), \(h=t-s\), and \(x=X-t\), the signed count equals \(\sum_{0\le k\le x}R(k)R(k+h)\). Chamizo's equation (1.2) gives the signed main coefficient for \(h=2^j
analysis/ordinary-second-moment-leading-constant/MOMENT.md:77: The uniform correlation errors sum to \(O_\epsilon(N_X^2 X^{71/96+\epsilon})\). In the main term one can replace \(X-\max(s_\lambda,s_\mu)\) by \(X\) at cost \(O(X(\log X)^3(1+\log\log X))\). Indeed the shift sum is \(O(X\log X)\) by geomet
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary witness second moment",
 "headline": "The ordinary second moment has an exact positive leading constant given by a convergent joint collision series on the original shift labels.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "uniform signed-correlation error exponent",
   "value": "71/96"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The ordinary leading constant and signed-to-canonical conversion underlie the interval and weighting analyses. DETERMINANT.md is a companion fixed-gap check, not the main theorem.",
 "evidence": [
  {
   "line": 12,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "\\sum_{n\\le X} a(n)^2\\sim \\mathfrak C\\, X N_X^2"
  },
  {
   "line": 22,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "The series converges absolutely"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary labelled second moment",
 "headline": "Uniform shifted correlations give an exact collision-series leading constant for the original labelled second moment, yielding an unconditional lower support proportion.",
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
 "notes": "Preserves duplicate shift labels and canonical conversion. The fixed-gap determinant note is an auxiliary case.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "In particular the two labels \\((1,2),(3,0)\\) at shift \\(28\\) remain distinct. [Public A303656 definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)"
  },
  {
   "line": 12,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "\\sum_{n\\le X} a(n)^2\\sim \\mathfrak C\\, X N_X^2"
  },
  {
   "line": 14,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "\\mathfrak C=\\frac18\\sum_{q\\ge1} b_q\\kappa_q,"
  },
  {
   "line": 83,
   "path": "analysis/ordinary-second-moment-leading-constant/MOMENT.md",
   "quote": "Combining the distinct-shift limiting average, the uniform analytic error and the equal-shift bound proves the theorem. One consequence by Cauchy–Schwarz is a lower support proportion"
  }
 ]
}
```

## PR #2752: Certify the ordinary second-moment constant and its Cauchy–Schwarz support fraction
https://github.com/Samsen879/a303656/pull/2752 | head 58f46317fc04 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ordinary-moment-leading-constant-interval/PROOF.md`

```text
# Effective interval for the ordinary A303656 second-moment constant

The ordinary count \(a(n)\) counts \(n=x^2+y^2+3^c+5^d\) with \(0\le x\le y\) and all coordinates nonnegative integers. All exponent labels are retained, including \((1,2)\) and \((3,0)\) at shift \(28\). Define \(\mathcal L_X=\{(c,d):3^c+5^d\le X\}\) and \(N_X=|\mathcal L_X|\). The leading coefficient \(\mathfrak C\) in the normalization \(\sum_{n\le X}a(n)^2\sim \mathfrak C X N_X^2\) satisfies
\[
 0.173417618558<\mathfrak C<0.184361195934 .
\]
The corresponding limiting Cauchy–Schwarz lower bound on the support fraction satisfies
\[
 0.83646977<\frac{\pi^2}{64\mathfrak C}<0.88925549 .
\]
In particular the lower support limit is above \(83.646977\%\), both in \([1,X]\) and in \((X,2X]\). This is a lower limit. [Public witness definition](https://github.com/oeis/oeisdata/blob/main/seq/A303/A303656.seq#L5)

## Exact pairing and weighted order certificate

Let \(\kappa_q=\sum_r\nu_q(r)^2\), where \(\nu_q\) is the distribution of \(3^c+5^d\bmod q\) over the Cartesian product of the two eventual exponent cycles. The original signed correlation coefficient for gap \(h\) becomes \(\tfrac18\sum_{q\mid h}b_q\) after dividing by \(64\) for canonical squares, with \(b_q=1/q\) for odd \(q\), \(-1/q\) for \(q\equiv2\bmod4\), and \(3/q\) for \(4\mid q\). This is the divisor expansion of equation (1.2), with the factor of \(64\) removed from the signed main term. [Chamizo, equation (1.2) and Theorem 1.1](https://doi.org/
```

Claim-marker lines:
```text
analysis/ordinary-moment-leading-constant-interval/PROOF.md:15: Let \(\kappa_q=\sum_r\nu_q(r)^2\), where \(\nu_q\) is the distribution of \(3^c+5^d\bmod q\) over the Cartesian product of the two eventual exponent cycles. The original signed correlation coefficient for gap \(h\) becomes \(\tfrac18\sum_{q
analysis/ordinary-moment-leading-constant-interval/PROOF.md:76: For the transfer to the actual moment, Chamizo's theorem gives a uniform error \(O_\epsilon(X^{71/96+\epsilon})\) per distinct numerical shift pair for \(0\le x=X-\max(s,t)\le X,\ 1\le |s-t|\le X\). The four exponents after bounding in term
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary second-moment leading constant",
 "headline": "Paired two-adic collisions and a weighted-order tail enclose the ordinary second-moment constant and give a Cauchy–Schwarz support liminf above 83.646977 percent.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2623,
  2631,
  2634,
  2743
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "leading constant lower",
   "value": "0.173417618558"
  },
  {
   "name": "leading constant upper",
   "value": "0.184361195934"
  },
  {
   "name": "strict Cauchy–Schwarz support lower",
   "value": "0.83646977"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Load-bearing exact leading-constant enclosure in the ordinary second-moment route. The broader project has separate stronger whole-window bounds.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/ordinary-moment-leading-constant-interval/PROOF.md",
   "quote": "0.173417618558<\\mathfrak C<0.184361195934"
  },
  {
   "line": 9,
   "path": "analysis/ordinary-moment-leading-constant-interval/PROOF.md",
   "quote": "0.83646977<\\frac{\\pi^2}{64\\mathfrak C}<0.88925549"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary second-moment leading constant",
 "headline": "Exact weight and order-tail bounds enclose the ordinary second-moment constant and prove a support liminf above 83.646977 percent on both integer windows.",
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
   "name": "constant lower bound",
   "value": "0.173417618558"
  },
  {
   "name": "constant upper bound",
   "value": "0.184361195934"
  },
  {
   "name": "support liminf percent",
   "value": "83.646977"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The ordinary count retains repeated numeric shifts as separate labels. This is a support lower limit, weaker than the separate whole-window bounds.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/ordinary-moment-leading-constant-interval/PROOF.md",
   "quote": "0.173417618558<\\mathfrak C<0.184361195934 ."
  },
  {
   "line": 9,
   "path": "analysis/ordinary-moment-leading-constant-interval/PROOF.md",
   "quote": "0.83646977<\\frac{\\pi^2}{64\\mathfrak C}<0.88925549 ."
  },
  {
   "line": 11,
   "path": "analysis/ordinary-moment-leading-constant-interval/PROOF.md",
   "quote": "both in"
  }
 ]
}
```

## PR #2773: Complete the mod-3 correlation for even half-gaps by two canonical charts
https://github.com/Samsen879/a303656/pull/2773 | head a4e56267fb25 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md`

```text
# The even-half-gap mod-3 theorem for ordinary canonical two squares

Let \(r(k)\) count integer \(0\le x\le y\) with \(x^2+y^2=k\); \(r(0)=1\), and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+2H\) be integer shifts with \(H\) positive and even, and \(Y=X-t\ge0\). Write \(H_{\rm odd}=H/2^{v_2(H)}\) and \(\sigma_{-1}(m)=\sum_{g\mid m}1/g\). Within the canonical pair correlation at represented residue \(j\bmod3\), let \(C_{E,j}\) and \(C_{O,j}\) count pairs with even and odd components, respectively, of both \(D=U-V\) and \(S=U+V\). Then
\[
\begin{aligned}
 C_{E,j}(X)&=Y\lambda_j\frac{3}{32}\sigma_{-1}(H/2)
      +O_\epsilon((1+Y+H)^{15/16+\epsilon}),\\
 C_{O,j}(X)&=Y\lambda_j\frac1{16}\sigma_{-1}(H_{\rm odd})
      +O_\epsilon((1+Y+H)^{15/16+\epsilon}).
\end{aligned}
\]
These are separate **canonical** asymptotics, uniform in \(H,Y,s\). In the corresponding signed counts the main coefficients are \(6\,\sigma_{-1}(H/2)\lambda_j\) and \(4\,\sigma_{-1}(H_{\rm odd})\lambda_j\). With \(e=v_3(H)\), the shares \(\lambda_j\) are common to both charts.

- If \(e=0\), the residue distinct from \(s,t\bmod3\) has share \(2/3\), and each other residue has share \(1/6\).
- If \(e=1\), the common residue \(s\equiv t\bmod3\) has count exactly zero, and the other shares are \(1/2,1/2\).
- If \(e\ge2\), put \(S_e=\sum_{i=0}^e3^{-i}\). The common residue has share \(S_{e-2}/(9S_e)\), and each other residue has share \(2/(3S_e)\).

The power saving holds in particular for \(H\le(1+Y)^{16/15-\delta}\
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary even-gap mod-3 charts",
 "headline": "Two canonical parity charts provide separate uniform mod-three pair correlations at every even half-gap, completing the aggregate-ready mod-three kernel alongside the odd cases.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2765
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "even-chart multiplier",
   "value": "\\frac{3}{32}"
  },
  {
   "name": "wide error exponent",
   "value": "15/16"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The coefficient uses canonical angular volume, and the proof includes a counterexample to assigning chart mass by a pointwise orbit factor.",
 "evidence": [
  {
   "line": 12,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "These are separate **canonical** asymptotics, uniform in \\(H,Y,s\\)."
  },
  {
   "line": 12,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "the shares \\(\\lambda_j\\) are common to both charts."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary mod-3 even-half-gap correlation",
 "headline": "Two canonical parity charts give a uniform ordinary norm correlation for every even half-gap in each represented mod-3 residue, including all ternary depth strata.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2765
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "even-chart factor",
   "value": "\\frac{3}{32}"
  },
  {
   "name": "odd-chart factor",
   "value": "\\frac1{16}"
  },
  {
   "name": "uniform error exponent",
   "value": "15/16+\\epsilon"
  },
  {
   "name": "angular volume factor",
   "value": "1/64"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The 1/64 factor is angular volume, not a pointwise orbit proportion. The theorem is an individual-pair input rather than an aggregate estimate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "Let \\(r(k)\\) count integer \\(0\\le x\\le y\\) with \\(x^2+y^2=k\\); \\(r(0)=1\\), and \\(r(k)=0\\) for \\(k<0\\). Let \\(0\\le s<t=s+2H\\) be integer shifts with \\(H\\) positive and even,"
  },
  {
   "line": 6,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "C_{E,j}(X)&=Y\\lambda_j\\frac{3}{32}\\sigma_{-1}(H/2)"
  },
  {
   "line": 8,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "C_{O,j}(X)&=Y\\lambda_j\\frac1{16}\\sigma_{-1}(H_{\\rm odd})"
  },
  {
   "line": 148,
   "path": "analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md",
   "quote": "Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The controls use finite exact arithmetic. The analytic argument proves the uniform"
  }
 ]
}
```

## PR #2784: Prove the joint mod-15 two-square pair correlation
https://github.com/Samsen879/a303656/pull/2784 | head 22fa31a1606c | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md`

```text
# Joint mod-15 determinant theorem for ordinary two-square pairs

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+h\) be integer shifts with \(h=2H>0\). Put \(Y=(X-t)_+\), \(H_{\rm odd}=H/2^{v_2(H)}\), and \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). For any fixed odd squarefree modulus \(m\), including \(15\), and \(j\bmod m\),
\[
 \sum_{\substack{n\le X\\ n\equiv j\ (m)}}r(n-s)r(n-t)
 =Y\,\frac{4-3\cdot2^{-v_2(H)}}{16}\,
 \sigma_{-1}(H_{\rm odd})\prod_{p\mid m}\lambda_{p,j}(s,t)
 +O_{\epsilon,m}((1+Y+H)^{15/16+\epsilon}).
\]
Here \(e=v_p(h)\), \(S_{p,e}=\sum_{i=0}^{e}p^{-i}\), and \(N_p(u)=\#\{(x,y)\bmod p:x^2+y^2=u\}\). For \(\chi_p=(-1\mid p)\),
\[
 N_p(u)=p-\chi_p+p\chi_p\,\mathbf1_{u=0}.
\]
This counts products of two linear factors at split primes and fibers of the quadratic field norm at inert primes. The closed local mass is
\[
\lambda_{p,j}(s,t)=
\begin{cases}
 \dfrac{N_p(j-s)N_p(j-t)}{p(p^2-1)}, &e=0,\\[6pt]
 \dfrac{N_p(j-s)^2+
 \mathbf1_{j\equiv s\;(p)}\left((p^2-1)\sum_{i=1}^{e-1}p^{-i}-1\right)}
 {p(p^2-1)S_{p,e}}, &e\ge1 .
\end{cases}
\]
In particular the mod-\(15\) coefficient is a product obtained from a single count with all residues simultaneously pinned. The even chart, for even \(H\), has scalar coefficient \(3\sigma_{-1}(H/2)/32\) before the length and the shares. The odd chart has scalar coefficient \(\sigma_{-1}(H_{\rm odd})/16\) for every \(H\).

For \((L,U]\) subtract the actu
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary fixed-pair norm correlation",
 "headline": "A single determinant count with simultaneously pinned residues gives the joint local shares for every fixed odd squarefree modulus and even gap.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "illustrated joint modulus",
   "value": "15"
  },
  {
   "name": "uniform error exponent",
   "value": "15/16+epsilon"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The individual joint theorem is an explicit analytic input to the mod-15 aggregate and to the fixed-pair mod-60 theorem. The finite controls certify local identities.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md",
   "quote": "\\prod_{p\\mid m}\\lambda_{p,j}(s,t)"
  },
  {
   "line": 24,
   "path": "analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md",
   "quote": "a product obtained from a single count with all residues simultaneously pinned."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "joint ordinary determinant correlation",
 "headline": "The full matrix CRT graph yields ordinary individual-pair correlations on residue classes of a fixed odd squarefree modulus, with explicit local factors.",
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
   "name": "pair error power",
   "value": "15/16"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The joint mod-15 example includes mixed zero and rank-one atoms. The claim is an individual-pair theorem, with a modulus-dependent error constant.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md",
   "quote": "\\sum_{\\substack{n\\le X\\\\ n\\equiv j\\ (m)}}r(n-s)r(n-t)"
  },
  {
   "line": 7,
   "path": "analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md",
   "quote": "\\sigma_{-1}(H_{\\rm odd})\\prod_{p\\mid m}\\lambda_{p,j}(s,t)"
  },
  {
   "line": 8,
   "path": "analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md",
   "quote": "+O_{\\epsilon,m}((1+Y+H)^{15/16+\\epsilon})."
  }
 ]
}
```

## PR #2790: Derive the full fixed-pair ordinary norm-correlation coefficient modulo 60
https://github.com/Samsen879/a303656/pull/2790 | head 910235b00ee2 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/individual-ordinary-norm-mod60/ODD_INPUT.md`

```text
# Joint mod-15 determinant theorem for ordinary two-square pairs

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+h\) be integer shifts with \(h=2H>0\). Put \(Y=(X-t)_+\), \(H_{\rm odd}=H/2^{v_2(H)}\), and \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). For any fixed odd squarefree modulus \(m\), including \(15\), and \(j\bmod m\),
\[
 \sum_{\substack{n\le X\\ n\equiv j\ (m)}}r(n-s)r(n-t)
 =Y\,\frac{4-3\cdot2^{-v_2(H)}}{16}\,
 \sigma_{-1}(H_{\rm odd})\prod_{p\mid m}\lambda_{p,j}(s,t)
 +O_{\epsilon,m}((1+Y+H)^{15/16+\epsilon}).
\]
Here \(e=v_p(h)\), \(S_{p,e}=\sum_{i=0}^{e}p^{-i}\), and \(N_p(u)=\#\{(x,y)\bmod p:x^2+y^2=u\}\). For \(\chi_p=(-1\mid p)\),
\[
 N_p(u)=p-\chi_p+p\chi_p\,\mathbf1_{u=0}.
\]
This counts products of two linear factors at split primes and fibers of the quadratic field norm at inert primes. The closed local mass is
\[
\lambda_{p,j}(s,t)=
\begin{cases}
 \dfrac{N_p(j-s)N_p(j-t)}{p(p^2-1)}, &e=0,\\[6pt]
 \dfrac{N_p(j-s)^2+
 \mathbf1_{j\equiv s\;(p)}\left((p^2-1)\sum_{i=1}^{e-1}p^{-i}-1\right)}
 {p(p^2-1)S_{p,e}}, &e\ge1 .
\end{cases}
\]
In particular the mod-\(15\) coefficient is a product obtained from a single count with all residues simultaneously pinned. The even chart, for even \(H\), has scalar coefficient \(3\sigma_{-1}(H/2)/32\) before the length and the shares. The odd chart has scalar coefficient \(\sigma_{-1}(H_{\rm odd})/16\) for every \(H\).

For \((L,U]\) subtract the actu
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary fixed-pair norm correlation",
 "headline": "Exact dyadic valuation cases combine with the joint odd shares to give the full fixed unequal-pair modulo-sixty coefficient with uniform error.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2784
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint modulus",
   "value": "60"
  },
  {
   "name": "uniform error exponent",
   "value": "15/16+epsilon"
  },
  {
   "name": "native negative-control shifts",
   "value": "4 and 8"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "ODD_INPUT.md is inherited. The analytic theorem for unequal shifts supplies the main coefficient used by the mod-60 aggregate and the targeted mod-120 refinement.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/individual-ordinary-norm-mod60/PROOF.md",
   "quote": "multiply by the two odd-prime weights from the individual joint theorem."
  },
  {
   "line": 17,
   "path": "analysis/individual-ordinary-norm-mod60/PROOF.md",
   "quote": "\\lambda_3(h,j-t)\\lambda_5(h,j-t)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "fixed-pair ordinary mod-60 correlation",
 "headline": "The canonical ordinary norm correlation for an unequal pair has a full joint coefficient modulo 60, with exact dyadic and odd factors and actual cut endpoints.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2784,
  2788
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint modulus",
   "value": "60"
  },
  {
   "name": "error exponent",
   "value": "15/16+\\epsilon"
  },
  {
   "name": "first dyadic-stratum nonzero coefficient",
   "value": "1/32"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Main document in the seed is the odd-prime input, so the full historical proof supplies the joint scope. The main theorem is fixed unequal pairs with no quantitative aggregate onset.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/individual-ordinary-norm-mod60/PROOF.md",
   "quote": "Write the table entry as \\(b_{v,r_4}\\). If \\(j\\) is specified modulo \\(60\\), multiply by the two odd-prime weights from the individual joint theorem. In precise"
  },
  {
   "line": 17,
   "path": "analysis/individual-ordinary-norm-mod60/PROOF.md",
   "quote": "\\lambda_3(h,j-t)\\lambda_5(h,j-t)"
  },
  {
   "line": 32,
   "path": "analysis/individual-ordinary-norm-mod60/PROOF.md",
   "quote": "The formula is uniform in the gap and the gap valuations. For an initial cut of available length \\(Y=(U-t)_+\\), the error gives a power saving"
  }
 ]
}
```

## PR #2792: Aggregate all sixty ordinary norm-correlation moments with joint dyadic clocks
https://github.com/Samsen879/a303656/pull/2792 | head 26832d368733 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/aggregate-mod60-ordinary-norm-moments/ODD_INPUT.md`

```text
# Joint mod-15 determinant theorem for ordinary two-square pairs

Let \(r(k)\) count integer pairs \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Let \(0\le s<t=s+h\) be integer shifts with \(h=2H>0\). Put \(Y=(X-t)_+\), \(H_{\rm odd}=H/2^{v_2(H)}\), and \(\sigma_{-1}(d)=\sum_{g\mid d}1/g\). For any fixed odd squarefree modulus \(m\), including \(15\), and \(j\bmod m\),
\[
 \sum_{\substack{n\le X\\ n\equiv j\ (m)}}r(n-s)r(n-t)
 =Y\,\frac{4-3\cdot2^{-v_2(H)}}{16}\,
 \sigma_{-1}(H_{\rm odd})\prod_{p\mid m}\lambda_{p,j}(s,t)
 +O_{\epsilon,m}((1+Y+H)^{15/16+\epsilon}).
\]
Here \(e=v_p(h)\), \(S_{p,e}=\sum_{i=0}^{e}p^{-i}\), and \(N_p(u)=\#\{(x,y)\bmod p:x^2+y^2=u\}\). For \(\chi_p=(-1\mid p)\),
\[
 N_p(u)=p-\chi_p+p\chi_p\,\mathbf1_{u=0}.
\]
This counts products of two linear factors at split primes and fibers of the quadratic field norm at inert primes. The closed local mass is
\[
\lambda_{p,j}(s,t)=
\begin{cases}
 \dfrac{N_p(j-s)N_p(j-t)}{p(p^2-1)}, &e=0,\\[6pt]
 \dfrac{N_p(j-s)^2+
 \mathbf1_{j\equiv s\;(p)}\left((p^2-1)\sum_{i=1}^{e-1}p^{-i}-1\right)}
 {p(p^2-1)S_{p,e}}, &e\ge1 .
\end{cases}
\]
In particular the mod-\(15\) coefficient is a product obtained from a single count with all residues simultaneously pinned. The even chart, for even \(H\), has scalar coefficient \(3\sigma_{-1}(H/2)/32\) before the length and the shares. The odd chart has scalar coefficient \(\sigma_{-1}(H_{\rm odd})/16\) for every \(H\).

For \((L,U]\) subtract the actu
```

Claim-marker lines:
```text
analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md:99: Run `python3 -B verify.py | diff -u ROOT_REPLAY.txt -` and `sha256sum -c SHA256SUMS`. The standard-library replay checks the positive finite expansion against the fixed-pair coefficient through dyadic valuation eight, exact availability on 
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary residue moment support",
 "headline": "A positive joint dyadic and divisor expansion gives sixty actual residue moment limits and a directed lower bound for ordinary support.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2743,
  2776,
  2778,
  2788,
  2790
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "support liminf floor",
   "value": "89.58281042%"
  },
  {
   "name": "classes",
   "value": "60"
  },
  {
   "name": "native joint local fraction",
   "value": "4/315"
  },
  {
   "name": "incorrect product in native control",
   "value": "19/840"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "ODD_INPUT.md is inherited. The matched joint clocks and all sixty directed caps form the reusable baseline for later refinements, including #2813.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md",
   "quote": "\\frac{1}{WN^2}\\sum_{\\substack{n\\in I\\\\n\\equiv j\\ (60)}}a(n)^2"
  },
  {
   "line": 8,
   "path": "analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md",
   "quote": "a support liminf of at least **89.58281042%**"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary sixty-class moment aggregation",
 "headline": "A positive joint-clock expansion gives all limiting mod-60 second moments on both physical cuts and improves the certified support liminf for this route.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2788,
  2790
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "support liminf",
   "value": "89.58281042%"
  },
  {
   "name": "lower certificate endpoint",
   "value": "0.8958281042"
  },
  {
   "name": "upper certificate endpoint",
   "value": "0.8958281043"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Uses earlier class caps in the support certificate. Neither a numerical onset nor the best overall exception bound is asserted.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md",
   "quote": "\\frac{1}{WN^2}\\sum_{\\substack{n\\in I\\\\n\\equiv j\\ (60)}}a(n)^2"
  },
  {
   "line": 8,
   "path": "analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md",
   "quote": "The convergent positive series below gives all sixty limits. The exact replay lists an outward-rounded interval for each and certifies a support liminf of at"
  },
  {
   "line": 95,
   "path": "analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md",
   "quote": "All bounds constrain the same second-moment vector. Exact arithmetic encloses this particular lower certificate in \\([0.8958281042,0.8958281043]\\). This is about \\(1.09637\\) percentage points above the previous"
  }
 ]
}
```

## PR #2805: Bound the full ordinary labelled third moment on both original integer windows
https://github.com/Samsen879/a303656/pull/2805 | head 98b7f098c363 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/ordinary-full-third-moment-bound/PROOF.md`

```text
# A uniform full third-moment bound for ordinary A303656 witnesses

Let \(r(k)\) count integer \(0\le x\le y\) with \(x^2+y^2=k\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Each original label \(\lambda=(c,d)\), \(c,d\ge0\), has shift \(s_\lambda=3^c+5^d\). On either \([1,X]\) or \((X,2X]\) on the integers, write \(I=(L,U]\cap\mathbb Z\) with integer endpoints, \(W=U-L\), and \(N=\#\{\lambda:s_\lambda\le U\}\). Let \(a(n)=\sum_\lambda r(n-s_\lambda)\). All label sums are ordered and keep the two different labels of shift \(28\). [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

Then on both windows
\[
 \sum_{n\in I}a(n)^3\ll WN^3.
\]
This order of magnitude is sharp, and the all-distinct-numerical-shift part also has order \(WN^3\). There is additionally a residue-conditioned bound
\[
 \sum_{\substack{n\in I\\n\equiv j\ (9)}}a(n)^3\ll (W/9)\,N_j^3,\qquad
 N_j=\#\{\lambda:s_\lambda\le U,\ \gcd(9,j-s_\lambda)\ne3\}.
\]
The implied constant can be chosen uniformly over the nine residues. Here \(N_j/N\to1\) for \(3\mid j\) and \(N_j/N\to2/3\) for \(3\nmid j\). The resulting \(8/27\) factor in the unit classes is a factor in the label-count upper envelope. The sieve constant is left implicit.

## Three actual primitive linears

Put \(\chi=\chi_4\) and \(f=1*\chi\). By Gaussian factorization \(f(k)\) is one quarter of the signed ordered two-square count for \(k>0\). Every canonical representation has at least four signed image
```

Claim-marker lines:
```text
analysis/ordinary-full-third-moment-bound/PROOF.md:28: Use Henriot's corrected Theorem 5 with \(x=y=M\), \(\alpha=1/2,\ \delta=1/6\). On both original windows \(W\asymp U\) and \(q\) is fixed, so \(M\asymp U\) and \(M\ge C_0\|Q\|^{1/6}\) for all sufficiently large \(U\), uniformly in the shifts
analysis/ordinary-full-third-moment-bound/REPEAT_INPUT.md:105: Apply Henriot's corrected Theorem 5 to \(Q_1(z)=z-U,\ Q_2(z)=z-U+h\), evaluated for \(U<z\le2U\). They are distinct primitive monic irreducible linears. Their product has degree two, discriminant \(h^2\), and coefficient norm \(O(U^2)\). Th
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "full ordinary third-moment bound",
 "headline": "The original labelled third moment has matching upper and lower order on both integer windows, including a residue-conditioned upper bound and negligible repeated shifts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2802
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "unit-class label-envelope factor",
   "value": "8/27"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This controls the full normalized third moment used in higher-moment support arguments. It gives order of magnitude without a limiting constant.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/ordinary-full-third-moment-bound/PROOF.md",
   "quote": "\\sum_{n\\in I}a(n)^3\\ll WN^3."
  },
  {
   "line": 9,
   "path": "analysis/ordinary-full-third-moment-bound/PROOF.md",
   "quote": "This order of magnitude is sharp, and the all-distinct-numerical-shift part also has order \\(WN^3\\)."
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary full labelled third moment",
 "headline": "Corrected sieve bounds and exact gap-row collision controls prove sharp third-moment order for ordinary labelled witnesses on each of the two original windows.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2802
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "third-moment order",
   "value": "WN^3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Repeated numerical shifts contribute negligibly. The sharp-order result gives no leading constant or limiting third moment.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/ordinary-full-third-moment-bound/PROOF.md",
   "quote": "\\sum_{n\\in I}a(n)^3\\ll WN^3."
  },
  {
   "line": 9,
   "path": "analysis/ordinary-full-third-moment-bound/PROOF.md",
   "quote": "the all-distinct-numerical-shift part also has order"
  }
 ]
}
```

## PR #2885: Class 8: exact bit onset at X >= 2^1402086
https://github.com/Samsen879/a303656/pull/2885 | head d6e3bd2c6de7 | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/class8-exact-bit-onset-1402086/PROOF.md`

```text
# An exact integer bit-length onset for the class-8 ledger

This proof uses the frozen positive phase score, original labels
\((c,d)\), and shifts \(3^c+5^d\) of the
[pinned retained-mass certificate](sources/PREFIX22_PROOF.md).
The two literal cuts are \((L,U]=(0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\). Each has its own
\(B=\lfloor\log_2 U\rfloor\), number \(N\) of eligible labels,
and physical integer width \(W=U-L\). Counts use class \(8\bmod60\).
The two labels of shift 28 have their separate original tags
28 and 52. Genuine preperiods keep their actual residues, for
example shift 6 having original phase 86.

## 1. Evaluate at an integer lower bound for \(B\)

For \(2^{20}\le B<2^{22}\) set \(q=\lfloor\log_2 B\rfloor\).
Substitute this integer \(B\) directly into the inverse-\(B\)
polynomials for the first moments, prefix and signed order and
harmonic tails. This is justified by the bounds at the physical
\(B\) from the phase proof. The former choice \(B=2^q\) was only a
common lower bound for a block. Throughout these two blocks the
carried reciprocal cutoff and far sum are \(T=2^{560}\) and
\(2^{-28}\). Indeed every gap satisfies
\(0<|s-t|\le U<2^{2^{22}}<2^{2^{24}}\), the hypotheses of the
[pinned Rankin bound](sources/RANKIN23_PROOF.md).
The signed row computation retains all eight phases and the exact
tail divisor types. The near and far cut still partitions the
integer divisor interval at \(T\).

For the weighted prefix let \(P_\infty\) be th
```

Claim-marker lines:
```text
analysis/class8-exact-bit-onset-1402086/sources/DIRECTED_REPEAT_INPUT.md:199: Use the two actual endpoints. Then replace the singleton entries
analysis/class8-exact-bit-onset-1402086/sources/PREFIX22_PROOF.md:104: upper bound. This replaces the adverse total-variation deletion
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "class-8 weighted effective support",
 "headline": "A direct integer bit-length evaluation finds the first passing half-line in the fixed class-eight ledger and retains both literal cuts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2881
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "all-real onset X",
   "value": "2^1402086"
  },
  {
   "name": "strict class support floor",
   "value": "86.8%"
  },
  {
   "name": "last failing adjacent ledger bit",
   "value": "1402085"
  },
  {
   "name": "first passing adjacent ledger bit",
   "value": "1402086"
  },
  {
   "name": "first-passing directed support lower endpoint",
   "value": "0.868000000439946046"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Earliest B11 onset for this fixed class-8 target. The adjacent ledger failure is method-specific, and #2881 supplies the retained-mass bridge to higher blocks.",
 "evidence": [
  {
   "line": 203,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "X\\ \\ge\\ 2^{1402086}."
  },
  {
   "line": 200,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "Therefore the frozen score proves **more than 86.8%** support"
  },
  {
   "line": 206,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "This is the first half-line"
  }
 ]
}
```

**pass2**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "class-eight exact bit onset",
 "headline": "The frozen positive phase score certifies over 86.8 percent support in class eight on both real integer cuts from the exact adjacent-ledger onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2881
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "previous failing B",
   "value": "1402085"
  },
  {
   "name": "first passing B",
   "value": "1402086"
  },
  {
   "name": "support floor",
   "value": "86.8%"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Adjacent failure is specific to the fixed split and does not establish mathematical optimality.",
 "evidence": [
  {
   "line": 6,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "The two literal cuts are \\((L,U]=(0,\\lfloor X\\rfloor]\\) and"
  },
  {
   "line": 182,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "| 1402085 | \\([-1.493391,-1.493390]\\,10^{-12}\\) | \\([0.867999999428202543,0.867999999428202544]\\) |"
  },
  {
   "line": 183,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "| 1402086 | \\([1.149027,1.149028]\\,10^{-12}\\) | \\([0.868000000439946046,0.868000000439946047]\\) |"
  },
  {
   "line": 200,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "Therefore the frozen score proves **more than 86.8%** support"
  },
  {
   "line": 203,
   "path": "analysis/class8-exact-bit-onset-1402086/PROOF.md",
   "quote": "X\\ \\ge\\ 2^{1402086}."
  }
 ]
}
```

## PR #2981: Class 8: cover the positive near tail on both sides of the exact fibre
https://github.com/Samsen879/a303656/pull/2981 | head b382c96b921f | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/class8-positive-double-fibre-4096/README.md`

```text
# Exact public replay
Take the pinned [#2976](https://github.com/Samsen879/a303656/tree/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096) subtree as `a303656-joint-signed-rows`. Assemble its pinned public antecedents as sibling directories under the same common parent, following the parent READMEs and keeping all manifests.
```sh
sha256sum -c SHA256SUMS.txt
python3 -B verify_positive_cover.py COMMON_PARENT | cmp - ROOT_REPLAY.txt
```
The replay needs ordinary pinned source files and standard-library Python only.
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "class-8 two-sided positive fibre cover",
 "headline": "Two capacities on the same marked collision fibre close the direct-support gap and join the existing strict comparison from 2^4096 on both original cuts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2976,
  2972
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "joint onset exponent",
   "value": "4096"
  },
  {
   "name": "uniform class support floor",
   "value": "86.89629375%"
  },
  {
   "name": "two-capacity budget margin lower endpoint",
   "value": "0.000002502641108658"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#2985"
 ],
 "confidence": "HIGH",
 "notes": "Earliest joint onset established in B30. It relies on #2976 for the signed comparator and #2972 for the earlier-block schedule and stronger later floors, which retain separate results.",
 "evidence": [
  {
   "line": 249,
   "path": "analysis/class8-positive-double-fibre-4096/PROOF.md",
   "quote": "The two-direction bound therefore pays for the direct"
  },
  {
   "line": 259,
   "path": "analysis/class8-positive-double-fibre-4096/PROOF.md",
   "quote": "original literal cuts have **over 86.89629375% support"
  },
  {
   "line": 262,
   "path": "analysis/class8-positive-double-fibre-4096/PROOF.md",
   "quote": "unweighted quotient for every real **\\(X\\ge2^{4096}\\)**."
  }
 ]
}
```

**pass2**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "class-8 double-fibre near tail",
 "headline": "Simultaneous capacities on both ends of the same positive collision fibre yield a strict class-8 support floor on both original integer cuts from the stated onset.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2976
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "onset",
   "value": "X≥2^4096"
  },
  {
   "name": "support floor",
   "value": "86.89629375%"
  },
  {
   "name": "lower block floor",
   "value": "4096"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The strict support comparator is for class 8 and retains the two physical cuts. It does not give a global or pointwise bound.",
 "evidence": [
  {
   "line": 259,
   "path": "analysis/class8-positive-double-fibre-4096/PROOF.md",
   "quote": "over 86.89629375% support"
  },
  {
   "line": 234,
   "path": "analysis/class8-positive-double-fibre-4096/PROOF.md",
   "quote": "At the lower block floor \\(B=4096\\), the old direct"
  }
 ]
}
```

## PR #3066: Gap 24: bound every nonzero harmonic in the balanced bulk split-semiprime block
https://github.com/Samsen879/a303656/pull/3066 | head 6d807438f67e | created 2026-12-02 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/gap24_all_nonzero_balanced_bulk/PROOF.md`

```text
# All nonzero frequencies in the balanced bulk block

Fix \(H=CX^{2/3}\) with \(C>0\) fixed, \(G=\log\log X\), \(B=H/G\), \(L=1+\log X\), \(v=X^\beta\) with \(0<\beta<1/87\), and \(P=X^{\beta/2}\). Use the original window \((Z,Z+H]\) for any real \(Z\in[X/3,X]\), the bulk rows \(a_0\le Z-H\), and each phase \(73,181\bmod216\) separately. The denominator block consists of all \(D=pq\) for distinct split primes \(P\le p<q\le2P\). The original frequencies in this block are \(k/(108D)\) with \((k,D)=1\). [The natural-scale predecessor, exact #3062 head](https://github.com/Samsen879/a303656/commit/6b060c3cdd301d9a0aef3e6f5158d8e5b915f388)

**Theorem.** The signed contribution in either open sign of frequency, within any clipped magnitude interval \([a,b)\), \(0\le a<b\le\infty\), is
\[
 O_{C,\beta}\bigl(H(1+\log L)/L^2\bigr)=o(H/\log v).
\]
In particular one may include all nonzero original harmonics of this balanced bulk block. The theorem uses the original optional Brun factors, projected signs and two literal physical endpoint profiles. It gives no estimate for other denominator blocks, turning rows, or the full pointwise Boolean target.

## The period bound starts at the first projected harmonic

Use the native variables \(A=s^2+t^2\), \(g=1,3\), \(n=6/g\), \(sb-tc=n\), \(x=(sc+tb)/A\), \(a_0=g^2A+n^2/A-12\) and \(m(j)=a_0+A(x+j)^2\). At \(Y_i=Z+iH\) put \(R_i=Y_i-a_0\), \(F_i=\sqrt{R_i/A}\), \(S=\sqrt{AR_0}\), and \(\lambda_i=\sqrt{A/B}+\sqrt{AR_i}/B\). In the bulk \(H\le R_0
```

Claim-marker lines:
```text
analysis/gap24_all_nonzero_balanced_bulk/PROOF.md:5: **Theorem.** The signed contribution in either open sign of frequency, within any clipped magnitude interval \([a,b)\), \(0\le a<b\le\infty\), is
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "complete balanced bulk nonzero spectrum",
 "headline": "A signed sweep cancels complete projected periods and bounds every nonzero harmonic of the balanced bulk semiprime block, including arbitrary clipped intervals.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3039,
  3054,
  3058,
  3062
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "uniform order",
   "value": "O(H(1+log L)/L^2)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "First complete separate-sign balanced bulk nonzero bound in B22 and the endpoint-sweep input to #3071. The supporting dependencies supply the projection weights and prior interval and pivot estimates. Turning rows and zero frequency are outside scope.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "**Theorem.** The signed contribution in either open sign of frequency, within any clipped magnitude interval \\([a,b)\\), \\(0\\le a<b\\le\\infty\\), is"
  },
  {
   "line": 7,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "O_{C,\\beta}\\bigl(H(1+\\log L)/L^2\\bigr)=o(H/\\log v)."
  },
  {
   "line": 9,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "In particular one may include all nonzero original harmonics of this balanced bulk block."
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "balanced bulk nonzero harmonics",
 "headline": "A signed endpoint sweep bounds every nonzero harmonic in the specified balanced bulk semiprime block for both physical phases and all real starts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3039,
  3054,
  3058,
  3062
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "harmonic bound",
   "value": "O(H(1+log L)/L^2)"
  },
  {
   "name": "native phases",
   "value": "73,181\\bmod216"
  },
  {
   "name": "superseded lower cutoff in this scope",
   "value": "X^(1/6)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem covers either sign and all clipped magnitude ranges in the named bulk block. Zero harmonic, turning terms and other blocks are outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "Fix \\(H=CX^{2/3}\\) with \\(C>0\\) fixed, \\(G=\\log\\log X\\), \\(B=H/G\\), \\(L=1+\\log X\\), \\(v=X^\\beta\\) with \\(0<\\beta<1/87\\), and \\(P=X^{\\beta/2}\\). Use the original window \\((Z,Z+H]\\) for any real \\(Z\\in[X/3,X]\\), the"
  },
  {
   "line": 5,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "**Theorem.** The signed contribution in either open sign of frequency, within any clipped magnitude interval \\([a,b)\\), \\(0\\le a<b\\le\\infty\\), is"
  },
  {
   "line": 60,
   "path": "analysis/gap24_all_nonzero_balanced_bulk/PROOF.md",
   "quote": "This is the same complete marked conductor as in #3062. In particular the larger radius is an interval width, not an increase in \\(Q\\) or"
  }
 ]
}
```

## PR #3153: Close the last two signed keys of the original fixed-U D13 j=9 sector
https://github.com/Samsen879/a303656/pull/3153 | head 9a05d4e98b49 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/d13_j9_final_two_signed_keys/README.md`

```text
# Final two original D13 j=9 signed keys

The exact #3144 predecessor is
[b3031fab2bbddced4ebc673fb05d6ef6567f410f](https://github.com/Samsen879/a303656/tree/b3031fab2bbddced4ebc673fb05d6ef6567f410f/analysis/d13_j9_post3134_mod227).
Both remaining keys are excluded. This closes the original
74-key low-s signed scope of the fixed-U j=9 ledger.

| Key | Original live addresses | Live bands | Existing-gate remainder | Stock tests | Group gcd |
|---|---:|---:|---:|---:|---:|
| (17,17) | 331,603,620,714,430 | 23 | 6,327 | 6,327 | 1 |
| (1,1) | 1,960,786,626,833,142 | 8 | 37,849 | 8,245 | 1 |

The combined scalar count is 14,572. Every scalar test on the
actual block-31 stock was unit. Both products were independently
reconstructed. The sole additional prime is 239, applied to
(1,1). Its two original square tests accept 52 unit e classes.
The native constants gN, 13H and the two square constants are
185, 134, 207 and 130 modulo 239. Both the direct and cleared
form of that unit test agree. The (17,17) count uses the exact
17-adic depth-one branch and retains the adverse residue u=3,
for which the scaled upper radical gives the nonsquare 14.

For (1,1), each original band has one complete base wheel and
one exact short tail. The 16 chunks have a combined base-result
count of 31,826,154,982. Grouping the two existing gates 29 and
223 takes 2,066,951,276 of those into the remaining tests. Each
chunk's two CRT traversal orders agree on its full terminal list.
Four short original sample
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=9 terminal original low-s ledger",
 "headline": "The two remaining signed keys close, completing the fixed-U low-s j=9 ledger after exact stock tests and a new mod-239 gate for (1,1).",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3144
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "scope keys",
   "value": "74"
  },
  {
   "name": "open keys",
   "value": "zero"
  },
  {
   "name": "stock tests",
   "value": "14,572"
  },
  {
   "name": "terminal chunks",
   "value": "16"
  },
  {
   "name": "mod-239 classes",
   "value": "52"
  }
 ],
 "verification": "INDEPENDENT_REPLAY",
 "verification_refs": [
  "#3156 (pinned terminal audit and individual stock gcds)"
 ],
 "confidence": "HIGH",
 "notes": "The terminal result is load-bearing for the scoped 74-key ledger. It consumes #3144's exact signed frontier and seals the final indices, with no broader SourceCoverage implication.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "Both remaining keys are excluded. This closes the original"
  },
  {
   "line": 6,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "74-key low-s signed scope of the fixed-U j=9 ledger."
  },
  {
   "line": 13,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "The combined scalar count is 14,572. Every scalar test on the"
  },
  {
   "line": 16,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "(1,1). Its two original square tests accept 52 unit e classes."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 fixed-U j9 final signed keys",
 "headline": "Exact literal masks and stock products exclude the last two keys of the original 74-key signed low-s D13 ledger.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3144
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "signed low-s scope",
   "value": "74"
  },
  {
   "name": "additional gate",
   "value": "239"
  },
  {
   "name": "combined stock tests",
   "value": "14,572"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A complete closure inside the fixed-U signed low-s scope. Other original D13 sectors are outside this ledger.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "Both remaining keys are excluded."
  },
  {
   "line": 6,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "74-key low-s signed scope of the fixed-U j=9 ledger."
  },
  {
   "line": 33,
   "path": "analysis/d13_j9_final_two_signed_keys/README.md",
   "quote": "eight actual block-31 products independently."
  }
 ]
}
```

## PR #3164: Give H91 a bounded positively oriented relative-norm criterion
https://github.com/Samsen879/a303656/pull/3164 | head 37f1eef3cb7d | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-bounded-oriented-relative-norm/PROOF.md`

```text
# A bounded positively oriented relative-norm test for H91

The accompanying Python source develops the proof. On the original frozen orbit n=E+St, t≥0, Z=Z_n is even and 11 does not divide W=100Z⁴+36Z²+5. Put A=50Z²+9. Then W is a sum of two integer squares if and only if there are integers R>0, R≡2 mod 8, and D with D²=11R²+4AR−16 and (11R+2A)²≤10000W. Neither the existence of R on the frozen orbit nor a tenth witness is claimed.

For the forward implication, use K=Q(s), s²=−11, and L=K(i). Any odd prime dividing A+2s and its conjugate in K would divide 4s, which is impossible here: 11 does not divide W. The primes dividing the element therefore split in K, and the relative inert ones contribute exactly the p≡3 mod 4 constraints of the Gaussian norm of W. The quadratic discriminants −4 and −11 are coprime, giving the integral basis 1,i,w,iw with w=(1+s)/2 and discriminant 1936. The Minkowski bound 66/pi² is less than seven; the norm-four prime is generated by 1+i, there is no norm-three prime, and the norm-five primes are generated by the conjugates of w+i. Thus an ideal of the required norm is principal. Its relative generator norm may differ by a unit of K, necessarily ±1; the integral unit (3+sqrt(11))/(1+i) corrects the negative sign.

Write v=x+yw for an integral generator and l=2x+y. Then Re(l conjugate(y))=4 implies the coordinates of y have the same parity, and the explicit mod-8 control rules out both even. Thus R=|y|²≡2 mod 8. The other coordinate of l conjugate(y
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "positive oriented relative norm",
 "headline": "A Gaussian two-square witness is equivalent to an explicitly bounded oriented scalar square test, and a Gaussian gcd constructs the reverse witness.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Load-bearing exact reduction used for the later scalar pruning results. A tenth frozen witness and the search for R remain open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-bounded-oriented-relative-norm/PROOF.md",
   "quote": "Then W is a sum of two integer squares if and only if there are integers R>0, R≡2 mod 8, and D with"
  },
  {
   "line": 9,
   "path": "analysis/h91-bounded-oriented-relative-norm/PROOF.md",
   "quote": "Consequently G=gcd(R,(4+iD)/(1+i)) has norm R. Let y=conjugate(G), l=(4+iD)/G and x=(l−y)/2. Both l and y have two odd coordinates, so x is integral. The"
  },
  {
   "line": 9,
   "path": "analysis/h91-bounded-oriented-relative-norm/PROOF.md",
   "quote": "This constructs the certificate without prior factorization of W; the search for R remains open."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "H91 oriented relative norm test",
 "headline": "An exact bounded scalar criterion is equivalent to the frozen H91 Gaussian norm condition and constructs integral coordinates by recovering the oriented Gaussian gcd.",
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
 "notes": "The constructive equivalence is primary. The variable primitive Pell-indexed family exclusion is secondary and yields no tenth witness.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-bounded-oriented-relative-norm/PROOF.md",
   "quote": "W is a sum of two integer squares if and only if"
  },
  {
   "line": 11,
   "path": "analysis/h91-bounded-oriented-relative-norm/PROOF.md",
   "quote": "excludes the variable primitive family"
  }
 ]
}
```

## PR #3230: D13: compose the fixed-U mixed qp3 j=9 exclusion in one certificate
https://github.com/Samsen879/a303656/pull/3230 | head ed8eef6311fb | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `None`

```text

```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "complete original mixed qp3 j=9 chart",
 "headline": "A fresh pure-stock exclusion and the pinned low- and high-s closures jointly exhaust the original fixed-U mixed qp3 j=9 chart under named premises.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Entry into original fixed-U receiver 1694572635 positive-trace, negative-lower-root, high-t mixed qp3 chart, phase j=9",
  "Original witness-to-exact-quotient, signed tags, and authentic stock exclusion gcd(e,C)=1",
  "Archived residual-prime floor B=296728550909"
 ],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2691,
  2757,
  3016,
  3021,
  3153,
  3160,
  3165,
  3209
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "packets",
   "value": "33"
  },
  {
   "name": "low-s keys",
   "value": "74"
  },
  {
   "name": "high-s sectors",
   "value": "12"
  },
  {
   "name": "high-s signed lanes",
   "value": "5,000"
  },
  {
   "name": "residual-prime floor",
   "value": "296728550909"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The certificate discharges pure-stock exclusion by two independent joins and uses the earlier terminal stock receipts. General SourceCoverage is outside the chart.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "The pinned original exact integer chart has no candidate subject to its"
  },
  {
   "line": 47,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "zero divisors at both j=9 residues. They each recover the genuine"
  },
  {
   "line": 79,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "pinned #3153 closes the last two keys and records zero open."
  },
  {
   "line": 87,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "exclusions leave zero open. In particular, the high theorem is"
  },
  {
   "line": 93,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "entry into this fixed receiver, signed mixed qp3 sector and phase 9."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "fixed-U mixed qp3 j9 composition",
 "headline": "The pure-stock exclusion and both signed residual certificates leave no candidate in the precise fixed-U mixed qp3 j9 chart under its entry hypotheses.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Original witness-to-exact-quotient implication and entry into the fixed-U mixed qp3 j9 chart with its signed source restrictions",
  "Inherited residual-prime floor authenticated by the pinned archive"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2691,
  2757,
  3016,
  3021,
  3153,
  3160,
  3165,
  3209
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "receiver tag",
   "value": "1694572635"
  },
  {
   "name": "low keys",
   "value": "74"
  },
  {
   "name": "high owner/sign sectors",
   "value": "12"
  },
  {
   "name": "original packets",
   "value": "33"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact head proves the pure-stock branch anew and imports prior low/high receipts. General source entry and other phases are outside the result.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "The pinned original exact integer chart has no candidate subject to its"
  },
  {
   "line": 6,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "source-entry hypotheses and the inherited residual-prime floor. The"
  },
  {
   "line": 98,
   "path": "analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt",
   "quote": "residual-prime floor is authenticated as an inherited archive"
  }
 ]
}
```

## PR #3251: Gap 24: angular incidence and a macroscopic absolute-covariance barrier
https://github.com/Samsen879/a303656/pull/3251 | head aaac3249ae5f | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/gap24-macroscopic-absolute-barrier/PROOF.md`

```text
# Angular incidence across macroscopic offsets in the native gap-24 overlap

Retain the original high-top \(F_3\) chart. Fix one of the two phases \(73,181\bmod216\) and norm residue \(3\bmod5\). The primitive top is \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\). The two bottom coordinates satisfy \(Qw-uz=6\). The physical norm is \(m=(Q-w)^2+(u+z)^2\), with companion \(m+24=(Q+w)^2+(u-z)^2\). Each label \(i=((Q,u),q)\) uses its actual split anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), true gate \(q\mid m(m+24)\) and complete Brun weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). Use \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), \(J=[U,V]\subset[X/3,X]\), \(\Delta=V-U\ge GX^{17/20}\), and \(a_0=A+36/A-12\). A hit has support \(I=J\cap[m-H,m)\cap[a_0+H,\infty)\). The bulk cut is automatic on this high-top chart for sufficiently large \(X\).

Let \(F_i,\Lambda_i,R_i=F_i-\Lambda_i\) be the native sharp, continuous and residual masses. Write \(\mu=\mathbb E_J\sum_i F_i\asymp H/L^2\). The following inherited inputs keep every original mark:
\[
 \begin{gathered}
 c/L\le w_q(A)\ll(1+\log L)/L,\qquad
 \mathbb E_J\sum_i(F_i+\Lambda_i)\ll\mu,\\
 0\le\Lambda_i\ll w_qH/(qX),\qquad
 |\Lambda_i'|\ll \Lambda_i/X,\qquad
 \sum_q1/q\asymp1/L .
 \end{gathered}
 \tag{1}
\]
These are the native first-mass and continuous-density inputs for the historical physical-row decomposition. Covariances use the physical probability measure \(dZ/\Delta\) and independent-s
```

Claim-marker lines:
```text
analysis/gap24-macroscopic-absolute-barrier/PROOF.md:67: One can replace a single angle interval by a finite union and charge each interval according to its length. For source-dependent bands, one can average those charges with the actual weights \(\mathbb E_JG_i\), since the proof is linear in t
analysis/gap24-macroscopic-absolute-barrier/PROOF.md:131: There is also an obstruction on genuinely macroscopic offsets alone. For any fixed \(\eta>0\), let \(\mathcal D_{\eta,0}\) be the complement pairs with \(|A'-A|\ge\eta X\) and disjoint supports. There is a finite constant \(C_0\), independe
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "F3 absolute covariance barrier",
 "headline": "Absolute residual covariance in the full macroscopic one-bottom complement already exceeds the available signed budget, while narrow angular sectors admit an incidence saving.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3092,
  3138,
  3246
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "absolute residual floor",
   "value": "(2-o(1))mu²"
  },
  {
   "name": "overlap target coefficient",
   "value": "215/112"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This rules out a full absolute-charge argument for the remaining native F3 covariance. The supporting inputs supply its first mass, weights and one-bottom physical reduction.",
 "evidence": [
  {
   "line": 25,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "\\mu^2 X^\\epsilon L(1+\\log L)\\left(X^{-1/9}+\\sigma X^{2/9}\\right)."
  },
  {
   "line": 125,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "=\\mathcal P_{\\mathcal D}+\\mu^2+o(\\mu^2)"
  },
  {
   "line": 126,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "\\ \\ge\\ (2-o(1))\\mu^2."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "at least (2-o(1))mu²; disjoint supports already overspend the signed residual budget with negative sign at fixed macroscopic offsets."
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "macroscopic absolute-covariance barrier",
 "headline": "The absolute covariance of the remaining macroscopic Gap-24 pairs exceeds the target budget even after paying the short-angle incidence band.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3246
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "absolute lower bound",
   "value": "(2-o(1))\\mu^2"
  },
  {
   "name": "target overlap coefficient",
   "value": "215/112"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The positive angle-band bound is subsidiary. The principal result bars the absolute-cost approach on the stated complement, not signed cancellation.",
 "evidence": [
  {
   "line": 126,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "\\ \\ge\\ (2-o(1))\\mu^2."
  },
  {
   "line": 129,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "In particular the absolute residual covariance sum cannot pay even a \\(215/112\\) budget. The target \\(215/112\\) is on the sharp overlap, whose signed residual target"
  },
  {
   "line": 152,
   "path": "analysis/gap24-macroscopic-absolute-barrier/PROOF.md",
   "quote": "The sharp positive overlap still requires its own estimate. The prior exact variance partition extends the reduction to longer \\(J\\). The pointwise assertion here concerns"
  }
 ]
}
```

## PR #3285: D13: prove 800000008705 prime floor for the exact reduced owner-33 stock
https://github.com/Samsen879/a303656/pull/3285 | head d92dd0478747 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md`

```text
# A complete prime floor for the exact reduced owner-33 stock

Let M be the authentic reduced owner-33 stock of
[#3255](https://github.com/Samsen879/a303656/pull/3255) and the
same reduced R33 pinned in
[#3239](https://github.com/Samsen879/a303656/pull/3239):

    M = (3^4104+1)(3^72+1) / ((3^1368+1)(3^216+1)*34226703361).

The quotient is exact, positive and 4074 bits. Its unprefixed
lowercase hexadecimal SHA-256 is
9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878.
Every prime divisor of this literal integer is at least
800000008705. This integer claim needs no inherited lower floor.

## Complete congruence progression and exact products

The verifier checks 3^8208=1 mod M and, for each prime divisor
r of 8208 (2, 3, 19), gcd(3^(8208/r)-1,M)=1. Thus the order
of 3 at every prime p|M is precisely 8208. In particular p=1
modulo 8208 gives p=1 modulo 12. By quadratic reciprocity 3 is
a square modulo p; hence 8208 divides (p-1)/2. It follows that
p=1 modulo 16416. The first possible integer p>1 is 16417.

The full progression is evaluated exactly as three adjacent
blocks, without assuming primality of any address:

| Block | First | Last | Count | Product modulo M, low 64 bits | gcd with M |
|---|---:|---:|---:|---:|---:|
| Below old global floor |16417|296728540705|18075569|8995553345836124442|1|
| Through native pair root |296728557121|793274242177|30247667|4586758726558671415|1|
| Tail |793274258593|799999992289|409707|8533915348324933888|1|

The 48,732,943 te
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "reduced owner-33 complete prime floor",
 "headline": "Three exact products cover every possible prime-divisor address below the new owner-33 floor, eliminating all pairs on the original state-191 stock allocation.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [
  3255,
  3268,
  3271,
  3275,
  3280
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "prime-divisor floor",
   "value": "800000008705"
  },
  {
   "name": "complete progression addresses",
   "value": "48,732,943"
  },
  {
   "name": "progression modulus",
   "value": "16416"
  },
  {
   "name": "native smaller-factor ceiling",
   "value": "793274254744"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The primary integer floor is unconditional and load-bearing for #3287 and #3295. Its chart consequences use the original allocation contracts.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "Every prime divisor of this literal integer is at least"
  },
  {
   "line": 14,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "800000008705. This integer claim needs no inherited lower floor."
  },
  {
   "line": 34,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "The 48,732,943 terms cover every eligible address before"
  },
  {
   "line": 51,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "exclusions in #3255, #3268, #3271, #3275 and #3280."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "complete reduced owner-33 prime floor",
 "headline": "Three exact progression products establish a prime floor of 800000008705 for the authentic reduced owner-33 stock, excluding two- and three-factor allocations in stated native charts.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3239,
  3255
 ],
 "supersedes": [
  3271
 ],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "prime floor",
   "value": "800000008705"
  },
  {
   "name": "eligible addresses",
   "value": "48,732,943"
  },
  {
   "name": "last evaluated address",
   "value": "799999992289"
  },
  {
   "name": "forced progression modulus",
   "value": "16416"
  },
  {
   "name": "state-191 smaller-factor upper bound",
   "value": "793274254744"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The primary floor independently covers the full progression. The chart consequences retain exact prior stock-entry and allocation premises. The PR explicitly subsumes other scoped exclusions.",
 "evidence": [
  {
   "line": 14,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "800000008705. This integer claim needs no inherited lower floor."
  },
  {
   "line": 34,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "The 48,732,943 terms cover every eligible address before"
  },
  {
   "line": 50,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "(including p=q). It subsumes the specific owner-33 pair"
  },
  {
   "line": 58,
   "path": "analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md",
   "quote": "Even one owner-33 factor gives u≥800000008705*(296728550909)^2."
  }
 ]
}
```

## PR #3333: H91: rank-one disk exclusion closes the original reciprocal norm family
https://github.com/Samsen879/a303656/pull/3333 | head 6ae13ffb2b51 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md`

```text
# No ordinary rational point on the final H91 B+ square pullback

Use the exact original reciprocal branch statement [#3321](https://github.com/Samsen879/a303656/pull/3321) and the sole surviving genus-one/square reduction [#3330](https://github.com/Samsen879/a303656/pull/3330). This closes that specifically identified family of reciprocal changes with nonzero rational product, not arbitrary integer cofactors or A303656 itself.

**The surviving \(B_+/\delta=11\) square test has no ordinary rational point.** The genus-one quotient has rank exactly one. At \(47\), its rational points reduce into ten certified disks. Nine give a nonsquare unit in the exact square test. In the tenth, the test has order four and leading coefficient \(-25\), again a nonsquare at \(47\).

### Elliptic model and rank

Set \(t=m-1\) on \(w^2=3036m^4-6160m^2+3125\). An explicit birational map is
\[
X_0=\frac{2(w+1)-176t}{t^2},\qquad
Y'=\frac{(X_0^2-12144)t+176X_0-24288}{2},\qquad X'=X_0-88.
\]
It gives
\[
E':\quad Y'^2=X'(X'^2+12320X'-4400).
\]
At \(O\), the inverse chart tends to \((m,w)=(1,1)\): the inverse numerator has pole order three and the denominator pole order four, and substitution gives \(m-1\) tending to zero and \(w\) to one. At the other nine residue disks the inverse denominator and the norm-line denominator are units, as replayed. The points \((m,w)=(1,1)\) and \((-1,-1)\) map to \(O\) and \(T'=(0,0)\), respectively. The map back to the original curve is \(Q=(3036m^2,-3036mw)-U\), usin
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "final rational reciprocal norm barrier",
 "headline": "Rank-one descent and an exhaustive local-disk argument eliminate the last reciprocal B square pullback, closing the named nonzero rational-product changes.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3321,
  3330
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "elliptic quotient rank",
   "value": "one"
  },
  {
   "name": "reduction prime",
   "value": "47"
  },
  {
   "name": "remaining residue disks",
   "value": "ten"
  },
  {
   "name": "leading residue obstruction",
   "value": "\\(-25\\)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Completes the stated reciprocal-change obstruction using both A and B closures. Arbitrary integer cofactors are outside the claim.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "Use the exact original reciprocal branch statement [#3321](https://github.com/Samsen879/a303656/pull/3321) and the sole surviving genus-one/square reduction [#3330](https://github.com/Samsen879/a303656/pull/3330). This closes that specifically identified family of reciprocal"
  },
  {
   "line": 5,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "**The surviving \\(B_+/\\delta=11\\) square test has no ordinary rational point.** The genus-one quotient has rank exactly one. At \\(47\\), its rational points reduce"
  },
  {
   "line": 33,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "An odd saturation index therefore cannot enlarge the rational reduction image."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "reciprocal rational norm obstruction",
 "headline": "The final reciprocal norm branch has no ordinary rational point because every certified reduction disk fails the square test on a rank-one elliptic quotient.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3321,
  3330
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "reduction prime",
   "value": "47"
  },
  {
   "name": "certified disks",
   "value": "ten"
  },
  {
   "name": "last leading coefficient",
   "value": "-25"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The rank and disk checks close the original reciprocal transformations with nonzero rational product. Arbitrary integer cofactors are outside this method.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "Use the exact original reciprocal branch statement [#3321](https://github.com/Samsen879/a303656/pull/3321) and the sole surviving genus-one/square reduction [#3330](https://github.com/Samsen879/a303656/pull/3330). This closes that specifically identified family of reciprocal changes with"
  },
  {
   "line": 5,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "**The surviving \\(B_+/\\delta=11\\) square test has no ordinary rational point.** The genus-one quotient has rank exactly one. At \\(47\\), its rational points reduce into ten"
  },
  {
   "line": 5,
   "path": "analysis/h91-close-original-reciprocal-B-square-pullback/PROOF.md",
   "quote": "Nine give a nonsquare unit in the exact square test. In the tenth, the test has order four and leading coefficient \\(-25\\), again a nonsquare"
  }
 ]
}
```

## PR #3350: H91: exact all-depth two-prime density and finite-panel ancestor criterion
https://github.com/Samsen879/a303656/pull/3350 | head 3f58ad0bc5b8 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md`

```text
# H91: exact locked-clock coverage and a finite-cover criterion

Use the original \(V=W/Q\), \(Q=1621C^2\), and locked clock \(t=t_0+T_0u\), \(u\ge0\), of [#3348](https://github.com/Samsen879/a303656/pull/3348). At primes 5399 and 10531, respectively, the tame periods are 2699 and 2633, both primes are inert in \(\mathbb Q(\sqrt{11})\), and neither divides \(Q\). The replay finds all two labels at each prime and the actual unit slope at each first child.

**Exact density.** Each individual label has one Hensel center, by the primitive unit step at depth one. Conditional on that label, exact depth \(k\ge1\) occupies \(p-1\) residues modulo \(p^k\). Summing odd depths yields \(p/(p+1)\) conditionally. The moduli \(2699\cdot5399\) and \(2633\cdot10531\) are coprime, so the two finite-depth sections are exactly independent; this remains true after arbitrarily deep truncation, whose discarded mass tends to zero by the single-center tail. The individual densities are \(5399/7287300\) and \(10531/13865378\), the overlap is \(56856869/101041169099400\), and the union is
\[
151544875253/101041169099400.
\]
This is about 0.1499833% of the original locked clock, not a density of conjecture exceptions.

**Any finite inert panel.** Let \(d_p\) be the unit's tame order on the locked clock and \(h_p\) the first nonzero valuation of its unipotent step. Put \(D=\operatorname{lcm}d_p\), \(H_p=h_p+v_p(D)\), \(c_p=v_p(Q)\). On any address \(a\bmod D\), a depth less than \(H_p\) is fixed, and its
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "locked-clock finite-cover barrier",
 "headline": "Exact native lift counts give the two-prime veto density, and a finite panel can cover the original clock only if it reaches a genuinely frozen odd phase.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3208,
  3348
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "two-prime veto density",
   "value": "151544875253/101041169099400"
  },
  {
   "name": "inert factors of S",
   "value": "51"
  },
  {
   "name": "inert factors of T0",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The general cover criterion and ancestor reduction constrain the finite-prime route. The divisor checks rule out marks supported on the original stride.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "151544875253/101041169099400."
  },
  {
   "line": 11,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "Hence the panel covers the entire clock iff every address has a forced odd row."
  },
  {
   "line": 13,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "Keep all marked rows and all their ancestors. Given a surviving core progression fix only digits required by its tame addresses and chosen"
  },
  {
   "line": 15,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "Thus any finite cover requires a marked inert prime outside \\(ST_0\\) with \\(h_p>1\\), which implies the necessary Pell–Wieferich congruence \\(\\gamma^{p-(250/p)}=1\\bmod p^2\\) because the"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "locked clock odd-depth density and cover",
 "headline": "The true locked clock has an exact all-depth two-prime odd-valuation density, and any finite cover requires a reached odd Pell-Wieferich ancestor condition.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3348
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "exact locked-clock density",
   "value": "151544875253/101041169099400"
  },
  {
   "name": "first prime",
   "value": "5399"
  },
  {
   "name": "second prime",
   "value": "10531"
  },
  {
   "name": "inert support S",
   "value": "51"
  },
  {
   "name": "inert support T0",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The density is a scoped valuation statistic. The finite-cover criterion constrains the route; no covering panel is established.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "**Exact density.** Each individual label has one Hensel center, by the primitive unit step at depth one. Conditional on that label, exact depth \\(k\\ge1\\) occupies"
  },
  {
   "line": 7,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "151544875253/101041169099400."
  },
  {
   "line": 13,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "**Ancestor reduction.** Mark \\(p\\) when some reachable tame label forces odd cofactor depth below \\(h_p\\). Draw an edge \\(p\\to r\\) when \\(p\\mid d_r\\). For odd"
  },
  {
   "line": 15,
   "path": "analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md",
   "quote": "The exact integer factorization support of \\(ST_0\\) yields no marked inert row: for \\(\\mathbb Q(\\sqrt{11})\\) there are **51** inert primes dividing \\(S\\) and seven dividing"
  }
 ]
}
```

## PR #3355: Gap 24: shorten gaps between favorable original critical starts
https://github.com/Samsen879/a303656/pull/3355 | head b8267c91eb59 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md`

```text
# Shorter gaps between favorable critical Gap-24 starts

Use the original anchor-hit base pool in either phase \(73,181\bmod216\), with primitive high top \((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\) and \(Qw-uz=6\). Keep the residues \(r=0,1,3\bmod5\), the actual split anchors \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), and the original positive Brun weight \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\) on its true anchor hit. All interval atoms are
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\qquad
 a_{0,i}=A_i+36/A_i-12,\quad J=[U,V]\subset[X/3,X].
\]
Take \(H=CX^{2/3}\), \(L=1+\log X\), \(G=\log\log X\), \(B=H/G\). The window has width \(H\) throughout. Only the interval in which its real start may vary is shortened here.

**Gap bound.** Put \(\Delta_*=X^{5/6+b}L^{30}\). For every real \(J\subset[X/3,X]\) with \(\Delta=V-U\ge\Delta_*\), a fixed positive proportion of starts have
\[
 S_h(Z)-4S_m(Z)\gg H^2/L^4,
 \qquad
 \sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\bmod216}}
                b(m)b(m+24)\gg_\eta H/L^{1+2\log2+\eta}
 \quad(\eta>0\ \text{fixed}).
 \tag{1}
\]
Here \(\alpha\) is the chosen phase, \(b(n)\) is the Boolean indicator of representability by two integer squares, and \(S_h,S_m\) use the original middle band and the exact positive residue-zero profiles defined below. In particular no interval of length \(\Delta_*\) contained in the allowed start range is free of such starts. Uniformly for all the permitted \(b\), \(X^{169/200}\) is 
```

Claim-marker lines:
```text
analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md:19: Here \(\alpha\) is the chosen phase, \(b(n)\) is the Boolean indicator of representability by two integer squares, and \(S_h,S_m\) use the original middle band and the exact positive residue-zero profiles defined below. In particular no int
analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md:42: The sum is over actual tops; \(c_\alpha(\rho)\) counts the true phase marks modulo 216, and \(R_q(A)\) counts actual anchor roots with coincidences counted once. The fixed \(5\)-residue branches add precisely \(n_r\), as \(m=3+2x^2\bmod5\) 
analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md:91: [Fixed-resultant short count for the literal separation edges](../a303656-gap24-local-second-moment/PROOF.md) · [Actual residue-zero comparison and labels](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md)
analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md:120: - [Original residue-zero first densities](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md) · fa64607657200243a9c4629a994d85fed53aee8ca4faeb6f7813f91ae4569af5
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "critical Boolean favorable-start gaps",
 "headline": "Log-explicit anchor completion shortens the guaranteed gaps between real starts that simultaneously meet the original critical-width comparison and distinct Boolean lower bound.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3092,
  3106,
  3113,
  3132,
  3138,
  3145,
  3352
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "guaranteed interval length",
   "value": "X^(5/6+b)(1+log X)^30"
  },
  {
   "name": "common gap exponent",
   "value": "169/200"
  },
  {
   "name": "exponent margin",
   "value": "1/5800"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Shortest stated favorable-start gap in B22. The supporting proofs supply the marked completion and the distinct-value projection via the #3352 weight moment. Each phase is treated separately. The every-start bound remains open.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "\\(\\Delta_*=X^{5/6+b}L^{30}\\)"
  },
  {
   "line": 12,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "S_h(Z)-4S_m(Z)\\gg H^2/L^4,"
  },
  {
   "line": 15,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "b(m)b(m+24)\\gg_\\eta H/L^{1+2\\log2+\\eta}"
  },
  {
   "line": 19,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "\\(X^{169/200}\\) is also a valid gap bound for sufficiently large \\(X\\)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "critical-window favorable starts",
 "headline": "Every sufficiently long admissible interval of starts has a positive proportion of favorable original gap-24 windows in either phase, with width unchanged.",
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
   "name": "critical window exponent",
   "value": "2/3"
  },
  {
   "name": "eventual start-gap exponent",
   "value": "169/200"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem shortens gaps between good starts without proving an every-start critical-window entrance.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "Take \\(H=CX^{2/3}\\), \\(L=1+\\log X\\), \\(G=\\log\\log X\\), \\(B=H/G\\). The window has width \\(H\\) throughout. Only the interval in which its real start may vary is shortened"
  },
  {
   "line": 10,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "**Gap bound.** Put \\(\\Delta_*=X^{5/6+b}L^{30}\\). For every real \\(J\\subset[X/3,X]\\) with \\(\\Delta=V-U\\ge\\Delta_*\\), a fixed positive proportion of starts have"
  },
  {
   "line": 15,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "b(m)b(m+24)\\gg_\\eta H/L^{1+2\\log2+\\eta}"
  },
  {
   "line": 19,
   "path": "analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md",
   "quote": "Here \\(\\alpha\\) is the chosen phase, \\(b(n)\\) is the Boolean indicator of representability by two integer squares, and \\(S_h,S_m\\) use the original middle band and"
  }
 ]
}
```

## PR #3366: Gap 24: direct uniform longer-window Boolean bound and sharper good starts
https://github.com/Samsen879/a303656/pull/3366 | head 19dad4590770 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md`

```text
# Two logarithmic-scale transfers for the original Gap-24 chart

Fix \(C>0\), \(\beta/2<b<\beta<1/87\), and either phase \(\alpha=73,181\bmod216\). Put \(L=1+\log X\), \(W=1+\log L\), \(G=\log\log X\), \(H=CX^{2/3}\), and \(B=H/G\). The bounds below are for sufficiently large \(X\), uniformly over the literal real endpoints.

- **A. Both norms inside a longer interval.** If \(X/3\le U<V\le X\) and \(Y=V-U\ge C_A X^{5/6+b}L^{28/3}\) with a sufficiently large fixed \(C_A\), the interval \((U,V]\) contains both members of \(\gg_\eta Y/L^{1+2\log2+\eta}\) distinct pairs \((m,m+24)\) in phase \(\alpha\), for every fixed \(\eta>0\). Both norms are sums of two integer squares.
- **B. Favorable starts for the original width.** Let \(J=[U,V]\subset[X/3,X]\) have length \(\Delta\ge C_B X^{5/6+b}L^{46/3}\), with \(C_B>0\) fixed. A fixed positive fraction of real starts \(Z\in J\) satisfy the original middle-band comparison \(S_h-4S_m\ge\mu_J^2/16\), where \(\mu_J\asymp H/L^2\) is the actual drift below. At the same starts there are \(\gg_\eta H/L^{1+2\log2+\eta}\) distinct pairs with both norms in \((Z,Z+H]\).

A is a direct count on the longer physical interval. B gives a bound on gaps between favorable starts for the original physical width. An every-real-start bound at width \(H\), the critical Boolean order \(H/\log v\), and a numerical onset are outside these conclusions.

## The count used in both transfers

The actual primitive tops \((Q,u)\equiv(659,656)\bmod1080\) satisfy \(0<u
```

Claim-marker lines:
```text
analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md:97: The marked completion, Brun weights and short counts are inherited. The balancing, the positive square-envelope argument and the two transfers are verified above. The standard-library replay can be run as python3 -I -B verify.py from this d
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "real-window Boolean transfers",
 "headline": "An affine-strip estimate gives a uniform count of distinct norm pairs in longer intervals and a positive proportion of favorable starts at the original width, separately in each phase.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3355
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "long interval logarithmic exponent",
   "value": "28/3"
  },
  {
   "name": "favorable-start interval logarithmic exponent",
   "value": "46/3"
  },
  {
   "name": "comparison threshold",
   "value": "\\mu_J^2/16"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Later joint-start arguments use the phasewise thick counts. The two results concern different real-start quantifiers.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md",
   "quote": "Y=V-U\\ge C_A X^{5/6+b}L^{28/3}"
  },
  {
   "line": 6,
   "path": "analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md",
   "quote": "\\Delta\\ge C_B X^{5/6+b}L^{46/3}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "gap-24 logarithmic scale transfers",
 "headline": "Rebalanced affine completion gives a uniform longer-window Boolean lower bound and a positive fraction of favorable starts at the original critical width.",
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
   "name": "longer-window log exponent",
   "value": "28/3"
  },
  {
   "name": "good-start log exponent",
   "value": "46/3"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Both results hold separately in each phase. The original-width result quantifies favorable starts rather than guaranteeing every start.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md",
   "quote": "Both norms inside a longer interval."
  },
  {
   "line": 6,
   "path": "analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md",
   "quote": "Favorable starts for the original width."
  },
  {
   "line": 8,
   "path": "analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md",
   "quote": "B gives a bound on gaps between favorable starts"
  }
 ]
}
```

## PR #3381: Gap 24: exclude all submacroscopic origins from the mixed-mass scale
https://github.com/Samsen879/a303656/pull/3381 | head 346505f1d767 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/a303656-gap24-origin-radius-barrier/PROOF.md`

```text
# A radius barrier for the original Gap-24 mixed mass

Work in the unselected pool with \(H=CX^{2/3}\), \(\beta/2<b<\beta<1/87\), \(L=1+\log X\), and the original two phases \(\alpha=73,181\bmod216\). Real starts range over \(J=[U,V]\subset[X/3,X]\) of length
\[
 \Delta\ge C_B X^{5/6+b}L^{46/3},
 \qquad \mu=H/L^2 .
\]
For each native top \(\rho=(Q,u)\) define \(r_*(\rho)\) as the least Euclidean length of a primitive integer solution \(s\) to \(\det(\rho,s)=3\). This is the least primitive origin radius compatible with any even bottom in that top, across all translates and phase marks.

**Barrier.** For any \(1\le R\le\sqrt X\) and fixed integer \(k\ge2\), the absolute contribution to the normalized start mean of any original mixed phase product from pairs with \(\min(r_*(\rho_i),r_*(\rho_j))\le R\) is
\[
 \ll_k \mu^2\left(R/\sqrt X+\varepsilon_k(X)\right)^{1-1/k},
 \qquad \varepsilon_k(X)\ll_k L^{-12}(\log(2L))^{O_k(1)} .
 \tag{1}
\]
This holds for any additional pair mask, including separated pivots and unequal anchors, and for coefficients bounded by a fixed multiple of the original hit weights. Thus all \(o(\sqrt X)\) primitive origins together supply \(o(\mu^2)\) at the stated start scale. The bound uses a thick-interval upper estimate followed by the exact start integral. No pointwise \(H\)-width estimate for reduced origins is used.

## 1. Exact primitive origin multiplicity

Write \(A=Q^2+u^2\), with \(Q,u\equiv659,656\bmod1080\), \(0<u<Q\), primitive top and \(X/10^6
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "least primitive origin barrier",
 "headline": "Rows with a submacroscopic least primitive origin contribute a negligible fraction of the critical mixed mean, even with additional pair masks and the original signed weights.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  3366
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "moment exponent",
   "value": "1-1/k"
  },
  {
   "name": "logarithmic error scale",
   "value": "L^{-12}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The upper bound is a thick-start mean and controls the aggregate of all small origins.",
 "evidence": [
  {
   "line": 12,
   "path": "analysis/a303656-gap24-origin-radius-barrier/PROOF.md",
   "quote": "\\ll_k \\mu^2\\left(R/\\sqrt X+\\varepsilon_k(X)\\right)^{1-1/k},"
  },
  {
   "line": 16,
   "path": "analysis/a303656-gap24-origin-radius-barrier/PROOF.md",
   "quote": "Thus all \\(o(\\sqrt X)\\) primitive origins together supply \\(o(\\mu^2)\\) at the stated start scale."
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "mixed-mass origin radius barrier",
 "headline": "All native mixed pairs with at least one submacroscopic primitive origin contribute too little to reach the target mixed-mass scale on the original start intervals.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3377
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The primitive-origin multiplicity and positive moment estimate prove a radius limitation. The remaining core needs a genuinely macroscopic joint estimate.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/a303656-gap24-origin-radius-barrier/PROOF.md",
   "quote": "**Barrier.** For any \\(1\\le R\\le\\sqrt X\\) and fixed integer \\(k\\ge2\\), the absolute contribution to the normalized start mean of any original mixed phase product from"
  },
  {
   "line": 86,
   "path": "analysis/a303656-gap24-origin-radius-barrier/PROOF.md",
   "quote": "## 3. From the thick upper bound to the mixed radius barrier"
  },
  {
   "line": 102,
   "path": "analysis/a303656-gap24-origin-radius-barrier/PROOF.md",
   "quote": "The exact checks use the sibling native rational Brun fixture pinned at SHA-256 0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d and cover both phases, the primitive hole in (2), a genuinely"
  }
 ]
}
```

## PR #3395: A303656: complete true-conductor Gaussian endpoint transport
https://github.com/Samsen879/a303656/pull/3395 | head 85326a30f118 | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md`

```text
# R7-06: completed quadratic Gauss sums transport the full Gaussian profile

## Scope

The following gives a full-conductor endpoint tool for the actual finite Gaussian rectangle. It changes no reference modulus and removes no conductor. Every prime power, mixed conductor, nonunit frequency, original label occurrence, and both physical annulus endpoints are retained. It supplies new general inequalities, not by itself a new exception cap. In particular, the clipped signed test in the present best certificate needs an additional argument before this can replace every old endpoint guard.

The untruncated test discussed in #2193 is inherited, not new here. The conductor-cut method of #2625 is also inherited; the present estimate instead sums **all** conductors using a square-root conductor loss for each disk, without a cutoff or a discarded Fourier tail.

**Assembly status.** This note is the general analytic layer. Its
initially open signed/head assembly requirements are closed in the
companion `02_full_unclipped_endpoint.md`, with the historical
supremum guard replaced explicitly. The adversarial review is recorded
in `03_endpoint_adversarial_audit.md`. The separate new numerical receipts
are not claims made by the general theorem alone.

## 1. Elementary disk lemma, valid for all conductors

Write e(t)=exp(2 pi i t). For coprime integers a,d with d>=1, let

\[
G(a,d)=\sum_{x\bmod d}e(ax^2/d),\qquad \mu=G(a,d)/d.
\]

At d=1 use a=0 and G=1. For every real Y>=1,

\[
\left|\sum_
```

Claim-marker lines:
```text
analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md:5: The following gives a full-conductor endpoint tool for the actual finite Gaussian rectangle. It changes no reference modulus and removes no conductor. Every prime power, mixed conductor, nonunit frequency, original label occurrence, and bot
analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md:124: ### Theorem 3: complete raw mixed transport
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete Gaussian endpoint transport",
 "headline": "Completed quadratic Gauss sums bound the literal annulus error at every reduced conductor and transfer the raw mixed product without discarding any profile frequencies.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Reusable general transfer. The companion closes the unclipped assembly, while the separate clipped signed budget is outside the theorem.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "Every prime power, mixed conductor, nonunit frequency, original label occurrence, and both physical annulus endpoints are retained."
  },
  {
   "line": 124,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "complete raw mixed transport"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "complete Gaussian endpoint transport",
 "headline": "A quadratic Gauss disk estimate and exact conductor block masses give a raw mixed-profile transfer with every conductor, actual label multiplicity and both shifted endpoints.",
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
   "name": "disk bound coefficient",
   "value": "16"
  },
  {
   "name": "conductor block mass upper bound",
   "value": "2"
  },
  {
   "name": "raw mixed transport coefficient",
   "value": "32"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The head contains the general raw theorem. Its prose mentions companion signed assembly and numerical work, which is outside this artifact and not used to credit a cap.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "The following gives a full-conductor endpoint tool for the actual finite Gaussian rectangle. It changes no reference modulus and removes no conductor. Every prime power,"
  },
  {
   "line": 29,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "\\le16\\sqrt{dY}(1+\\log d). \\tag{D}"
  },
  {
   "line": 132,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "\\sum_{d\\mid Q}\\sqrt d.\\tag{R}"
  },
  {
   "line": 143,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "At a primitive frequency a/d, d|Q, the exact Gaussian coefficient is G(a,d)^2/d^2. Its magnitude is at most 2/d. Multiplication by the actual label transform cannot"
  },
  {
   "line": 158,
   "path": "analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md",
   "quote": "The scope of this draft stops at raw mixed transport. It does not claim the signed tail budgets or the finite numerical frontier. Run python3"
  }
 ]
}
```

## PR #3398: Gap 24: original signed Brun weights are negative at true witnesses in every critical window
https://github.com/Samsen879/a303656/pull/3398 | head 29a1ab1f97da | created 2026-12-03 | disputed fields: status | SPINE DISAGREEMENT

Main document: `analysis/r7-04-negative-brun-every-true-window/PROOF.md`

```text
# Negative original Brun weights in every true critical window

This is a **negative control for an illegitimate positivity assumption**,
not a counterexample to the Boolean target.  The constructed integers are
actual positive Boolean witnesses.  Their original signed Brun weights are
strictly negative.

## Provenance

The frozen project defines the exact Brun polynomial and already supplies
fixed-`v=137` actual negative-weight examples in PR #2341, Section 6.2.
The same PR gives an every-window CRT construction for a different
convolution-power minorant obstruction.  The argument here combines those
inherited elementary mechanisms to prove the following **new quantifier
strengthening in this session**: negativity of the original `w_v` itself,
with the prescribed growing power cutoff, in every true original window.
No global literature novelty is claimed.

## 1. Exact statement

Let the original project weights be

\[
 y_p=\frac{p+1}{2p-1},\qquad
 w_v(N)=\sum_{d\mid N}\rho_v(d)y(d),
\]

with the unchanged integer coefficients `rho_v` and boxes

\[
 \mathcal P_j=(v^{2^{-j-1}},v^{2^{-j}}]\cap\{p:p\equiv1\pmod4\},
 \quad m_j=13+2j,
\]

\[
 U_j=\sum_{r=0}^{m_j-1}(-1)^r e_r,\quad V_j=e_{m_j},\quad
 L=\prod_j U_j-\sum_jV_j\prod_{i\ne j}U_i.
 \tag{1}
\]

At an integer N, each variable in these elementary symmetric polynomials
is the literal rational number `y_p 1_{p|N}`.  Thus `w_v(N)=L` exactly.

**Theorem.** For every fixed `C>0` and every fixed `0<beta<1/84`, there
is `X_0(C,bet
```

Claim-marker lines:
```text
analysis/r7-04-negative-brun-every-true-window/PROOF.md:4: not a counterexample to the Boolean target.  The constructed integers are
analysis/r7-04-negative-brun-every-true-window/PROOF.md:13: convolution-power minorant obstruction.  The argument here combines those
analysis/r7-04-negative-brun-every-true-window/PROOF.md:44: **Theorem.** For every fixed `C>0` and every fixed `0<beta<1/84`, there
analysis/r7-04-negative-brun-every-true-window/PROOF.md:243: [#2341 at the pinned commit](https://github.com/Samsen879/a303656/blob/02375213fdf29c98b6a377e68ec123abc017d367/analysis/r5-p4-actual-brun-critical-window-obstruction/P4_round5_report.md), Sections 1, 5 and 6.2.
```

**pass1**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "negative native Brun weights",
 "headline": "Every sufficiently large critical window contains actual norm pairs in each phase with negative original signed Brun weight at the prescribed growing cutoff.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [
  2341
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "cutoff exponent ceiling",
   "value": "1/84"
  },
  {
   "name": "witness-count lower bound",
   "value": "\\frac C{864}X^{1/6-14\\beta}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The failure is pointwise positivity of the exact weight on genuine witnesses; Boolean existence itself remains compatible with the result.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "actual positive Boolean witnesses.  Their original signed Brun weights are"
  },
  {
   "line": 6,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "strictly negative."
  },
  {
   "line": 44,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "**Theorem.** For every fixed `C>0` and every fixed `0<beta<1/84`, there"
  },
  {
   "line": 55,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "\\frac C{864}X^{1/6-14\\beta}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "negative Brun weights at true witnesses",
 "headline": "Every sufficiently large physical critical window contains actual paired two-square witnesses in both phases whose unchanged growing-cutoff Brun weight is strictly negative.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2341
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "fixed cutoff exponent range",
   "value": "0<beta<1/84"
  },
  {
   "name": "witness lower bound",
   "value": "\\frac C{864}X^{1/6-14\\beta}"
  },
  {
   "name": "first phase",
   "value": "73"
  },
  {
   "name": "second phase",
   "value": "181"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Strengthens negativity itself to every window. #2341's distinct convolution-power minorant obstruction is an input and is not replaced.",
 "evidence": [
  {
   "line": 44,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "**Theorem.** For every fixed `C>0` and every fixed `0<beta<1/84`, there"
  },
  {
   "line": 55,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "\\frac C{864}X^{1/6-14\\beta}"
  },
  {
   "line": 67,
   "path": "analysis/r7-04-negative-brun-every-true-window/PROOF.md",
   "quote": "b(m)b(m+24)=1,\\qquad w_v(m(m+24))<0.\\tag{2}"
  }
 ]
}
```

## PR #3536: Prove fresh LR34 on every Pell progression and reduce JR4 to JR3
https://github.com/Samsen879/a303656/pull/3536 | head 836925fcd701 | created 2026-12-03 | disputed fields: status, polarity | SPINE DISAGREEMENT

Main document: `analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md`

```text
# R10-05 · LR34 独立审计

## 原轨道和因子

令 \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\)，
\((u_j,v_j)^t=T^j(1,1)^t\)。直接代入得到 \(\det T=1\) 和
\(5u_j^2-3v_j^2=2\)。这也是全部正整数解的轨道。
两坐标同奇偶且不能同偶。若 \(u\ge3\)，则
\(5/4<v/u<4/3\)，所以 \(T^{-1}(u,v)^t=(4u-3v,4v-5u)^t\)
仍为正解，第一坐标严格变小。最终到达 \((1,1)\)。

故 \(n_j=70u_j^2+4=42v_j^2+32\)，并随 \(j\ge0\) 严格递增。
由 \(u_{j+2}=8u_{j+1}-u_j\)、初值 \(1,7\)，写
\(u_j=A\lambda^j+B\lambda^{-j}\)，其中 \(\lambda=4+\sqrt{15}\)。
\(AB=(8\cdot1\cdot7-7^2-1)/60=1/10\)，故 \(n_j-18\)
的特征根为 \(\lambda^{\pm2}\)，其和为 62。由此
\(n_0=74,\ n_1=3434,\ n_{j+2}=62n_{j+1}-n_j-1080\)。

设 \(C_j=(3v_j-u_j)/2,\ D_j=(3v_j+u_j)/2\)。
\(20 C_jD_j=5(9v_j^2-u_j^2)=n_j-34\)。
公因子整除 \(u_j\) 和 \(3v_j\)，不含 2（和 \(3v_j\) 为奇数）
也不含 3（原方程模 3）。其余素数若公有则整除 2，故
\(\gcd(C_j,D_j)=1\)。代入原矩阵得
\(S=\left(\begin{smallmatrix}-4&7\\-7&12\end{smallmatrix}\right)\)
作用在 \((C_j,D_j)^t\)，且 \(\det S=1\)。
以 \(J=\operatorname{diag}(1,-1)\)，有 \(JTJ=T^{-1}\) 且
\(T^{-1}(1,1)^t=J(1,1)^t\)。这给出
\((C_{-j-1},D_{-j-1})=(-D_j,-C_j)\)。
非负指标上 \(0<C_j<D_j\)，且 \(C_{j+1}>C_j\)。

## 完整矩阵周期

迹偶且行列式为一的矩阵模 2 的特征多项式为 \((x-1)^2\)，
故模 \(2^\alpha\) 的阶整除 \(2^\alpha\)。
奇素数模 \(p\) 下，两个不同根的阶整除 \(p-1\)（分裂）
或 \(p+1\)（不分裂，Frobenius 交换互逆根）。
重根为 \(\pm1\)，其幂零部分平方为零，阶整除 \(p\) 或 \(2p\)。
对任何素数，若一个幂在模 \(p^s\) 为单位矩阵，再取 \(p\) 次幂
即在模 \(p^{s+1}\) 为单位矩阵。因此模 \(p^b\) 的界可取
\(p^{b-1}(p\pm1),p^b,2p^b\) 中相应的一个。
从偶倍数 \(2^\alpha\) 开始合并这些上界的最小公倍数。
每个奇素数幂的偶上界至少与已有倍数共享 2，所增倍率至多 \(p^b\)；
奇上界 \(p^b\) 也至多贡献 \(p^b\)。CRT 给
\(\operatorname{ord}_Q(A)\le Q\)（偶 \(Q\)）。
\(S\bmod 2\) 是交换矩阵
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "fresh shift-34 reduction",
 "headline": "Fresh odd inert support for shift 34 on every actual progression makes JR4 equivalent to JR3 for each modulus and removes one fixed finite menu label.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SPINE_CANDIDATE",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "redundant shift",
   "value": "34"
  },
  {
   "name": "remaining hard shifts",
   "value": "2, 6, 10"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Load-bearing all-modulus reduction used by #3541, #3543 and #3544. The three remaining shifts and infinite menus are not settled.",
 "evidence": [
  {
   "line": 58,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "\\(W\\equiv-1\\bmod 4dP\\)。故 \\(W\\) 含某个奇次赋值的 \\(3\\bmod4\\)"
  },
  {
   "line": 85,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "对每个固定 \\(m\\)，JR4 蕴含 JR3。反向先取 JR3 的同一个证据"
  },
  {
   "line": 89,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "都保持。应用 fresh LR34（可取 \\(P=\\prod_s p_s\\)），"
  }
 ]
}
```

**pass2**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "fresh LR34 and JR4-to-JR3 reduction",
 "headline": "Every original Pell progression has a fresh shift-34 odd inert valuation outside prescribed support, making JR4 equivalent to JR3 at each fixed modulus.",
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
   "name": "shift-34 index bound",
   "value": "e+k\\bigl(\\min(4d^2P,8dP)-1\\bigr)"
  },
  {
   "name": "removable literal label",
   "value": "(2,2)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The same full return and exact previous odd valuations are preserved in the reduction. A fixed finite full-layer menu can discard 34, while universal JR3 stays open.",
 "evidence": [
  {
   "line": 60,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "精确赋值转回 \\(n_j-34\\)。这已覆盖所有指定进程及禁止支持。"
  },
  {
   "line": 77,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "j\\le e+k\\bigl(\\min(4d^2P,8dP)-1\\bigr)."
  },
  {
   "line": 85,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "对每个固定 \\(m\\)，JR4 蕴含 JR3。反向先取 JR3 的同一个证据"
  },
  {
   "line": 104,
   "path": "analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md",
   "quote": "仍各自保留。这一证明只删固定有限全层菜单中的 34。"
  }
 ]
}
```

