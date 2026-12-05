# Adjudication packet 09 (25 disputes)

## PR #2220: Certify minimum refinement cost on the frozen seven-row chart
https://github.com/Samsen879/a303656/pull/2220 | head fe013cb1cc97 | created 2026-12-01 | disputed fields: route, polarity

Main document: `analysis/exact-minimum-split-cost-frozen-d1-chart/README.md`

```text
# Exact split-cost certificate on a frozen cyclotomic factor chart

All three independently refinable old parents at orders 272, 2448 and 139536 are necessary on the fixed #2208 chart. Minus coordinates, plus phase and all outside choices are pinned. The only two budget-two height-and-head survivors fail physical row 73; the budget-three witness tag 2228068315 passes every original check. This is chart-specific, not a global minimal split result or a D=13 result.

The generic minimum-cost method performs min-plus product convolution and keeps the cheapest occurrence of an **equal integer product** only. A residue alone does not suffice. The two half menus are paired with exact quadratic height intervals and nonunit-aware congruence reduction, then replayable rank brackets. The independent small S=210 example gives minimum two with (d,U)=(14,217),(15,217); a cheaper product in the same residue class lies outside the height interval. Replay with `python3 -I -B split_cost.py`. The checker uses explicit exceptions rather than Python asserts for its normal contracts. See README.txt for the generic chart interface.

Original portable tar.gz SHA-256 fc652f5039a94f926efa4a3de4c908c449a1d8496d4258c4240f72aaef3e0b14; byte manifest and full exact reproduction checked from a clean extraction.
```

**pass1**
```json
{
 "route": "ALGEBRAIC",
 "route_proposal": null,
 "subroute": "D=1 frozen Fano split cost",
 "headline": "An exact min-plus and rank-bracket replay shows all three parent refinements are needed on the frozen seven-row chart, with an attaining budget-three witness.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2208
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "minimum parent refinements",
   "value": "three"
  },
  {
   "name": "attaining witness tag",
   "value": "2228068315"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Only the pinned chart is optimized. The authenticated bundle was independently replayed, but the digest supplies no separate replay PR.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/exact-minimum-split-cost-frozen-d1-chart/README.md",
   "quote": "All three independently refinable old parents at orders 272, 2448 and 139536 are necessary on the fixed #2208 chart. Minus coordinates, plus phase and all"
  },
  {
   "line": 5,
   "path": "analysis/exact-minimum-split-cost-frozen-d1-chart/README.md",
   "quote": "The generic minimum-cost method performs min-plus product convolution and keeps the cheapest occurrence of an **equal integer product** only. A residue alone does not suffice."
  }
 ]
}
```

**pass2**
```json
{
 "route": "NATIVE_MISC",
 "route_proposal": null,
 "subroute": "frozen D1 split-cost minimum",
 "headline": "All three old parents must be refined to retain seven rows in the fixed D1 chart, and a cost-three witness passes the original checks.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2208
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "old parent orders",
   "value": "272, 2448 and 139536"
  },
  {
   "name": "cost-three witness tag",
   "value": "2228068315"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A reusable min-plus arithmetic method accompanies the exact minimum. The fixed chart pins minus coordinates, plus phase and outside choices.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/exact-minimum-split-cost-frozen-d1-chart/README.md",
   "quote": "All three independently refinable old parents at orders 272, 2448 and 139536 are necessary on the fixed #2208 chart. Minus coordinates, plus phase and all"
  },
  {
   "line": 3,
   "path": "analysis/exact-minimum-split-cost-frozen-d1-chart/README.md",
   "quote": "The only two budget-two height-and-head survivors fail physical row 73; the budget-three witness tag 2228068315 passes every original check. This is chart-specific, not a global"
  }
 ]
}
```

## PR #2229: Separate arbitrary-depth smaller Pell reads from the 1523 veto
https://github.com/Samsen879/a303656/pull/2229 | head a57c6f8068ed | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/h91-arbitrary-depth-smaller-read-independence/README.md`

```text
# Arbitrarily deep smaller Pell reads do not block the 1523 H91 veto

Keep original frozen E,S and any exact 1621 unitary ladder class. Any finite collection of realized full Pell reads at inert primes r<1523, at arbitrary finite depths, has a simultaneous refinement through its realizing parameter that still reaches an infinite exact 1523-valuation-one subprogression. This is not a statement that all points are vetoed.

A prime r read at depth k is preserved by a step dividing d_r r^(k−1), where d_r is the order of the exact original frozen step in the norm-one group modulo r. Its support lies in r(r−1)(r+1). Neither 761 nor 1523 divides that support at inert r<1523: the only possible positive even multiple of 761 below 1524 is 1522, corresponding to r=1521 or 1523, neither an allowed r. The exact original ladder step 811·1621^j is coprime to 761·1523 as well. Taking the lcm leaves the whole 1523 witness modulus independently accessible by CRT. The exact 1523 phases are 92 and 341 mod761 with nonzero first slopes, previously checked in #2225. Hensel gives within each such refinement exact positive valuation k on the fraction 2·(1523−1)/(761·1523^k) and unit fraction 1−2/761.

An arbitrary finite panel of ordinary inert rows can conversely be repaired on each ladder progression. If the leading step is nonzero exactly at depth one, the frozen derivative W'(Z)X is a unit on a root unless r divides 2·3·5·11·23. The relevant exceptional inert rows 3,11,23 are frozen unit rows in 
```

Claim-marker lines:
```text
analysis/h91-arbitrary-depth-smaller-read-independence/README.md:7: An arbitrary finite panel of ordinary inert rows can conversely be repaired on each ladder progression. If the leading step is nonzero exactly at depth one, the frozen derivative W'(Z)X is a unit on a root unless r divides 2·3·5·11·23. The 
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "1523 veto after smaller reads",
 "headline": "On a fixed 1621 ladder class, every realized finite collection of deeper smaller inert reads admits an infinite common refinement with exact valuation one at 1523.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2225
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "inert veto prime",
   "value": "1523"
  },
  {
   "name": "ladder prime",
   "value": "1621"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The existence of a reachable veto on each refinement leaves global simultaneous repair open.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-arbitrary-depth-smaller-read-independence/README.md",
   "quote": "Any finite collection of realized full Pell reads at inert primes r<1523, at arbitrary finite depths, has a simultaneous refinement through its realizing parameter that"
  },
  {
   "line": 9,
   "path": "analysis/h91-arbitrary-depth-smaller-read-independence/README.md",
   "quote": "The short exact standard-library replay checks the finite order-support premises and the independent matched 1439 exact valuations 1 and 2 while retaining the same 1523"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "protected Pell smaller reads and 1523",
 "headline": "On a fixed ladder class, any finite collection of realized smaller inert reads at arbitrary depth can be preserved while enforcing the 1523 veto.",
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
   "name": "veto prime",
   "value": "1523"
  },
  {
   "name": "ladder prime",
   "value": "1621"
  },
  {
   "name": "depth control prime",
   "value": "1439"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The result is a constructive refinement on the frozen progression. The retained veto does not imply a new integer norm.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-arbitrary-depth-smaller-read-independence/README.md",
   "quote": "Keep original frozen E,S and any exact 1621 unitary ladder class. Any finite collection of realized full Pell reads at"
  },
  {
   "line": 9,
   "path": "analysis/h91-arbitrary-depth-smaller-read-independence/README.md",
   "quote": "independent matched 1439 exact valuations 1 and 2"
  }
 ]
}
```

## PR #2258: Force the 402-bit block in the literal quartic descent
https://github.com/Samsen879/a303656/pull/2258 | head d455c2e4c65d | created 2026-12-01 | disputed fields: status, polarity

Main document: `analysis/rank7-c-402bit-local-class-force/README.md`

```text
The frozen progression has a stronger restriction than the previous joint character test. **Every solution must take a nontrivial proper squareclass contribution from the 402-bit block \(A\) itself.** A prime divisor \(p\mid A\) with both \((39929C/p)=-1\) and \((-6/p)=-1\) would close the entire progression, regardless of its exponent in \(A\). I did not identify such a prime. The 1135-bit block \(B\) does admit an explicit conjugate-ideal splitting. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Exact split and character identities

Write \(T_{\rm P}=39929C\), \(M=mn\), where \(m>0\) and \(-n<0\) are the two frozen anchor norms, and \(G=\gcd(m,n)\). The replay verifies that the two blocks from the finite-root resultant support are exactly
\[
d=\frac m2+\frac n3=GA,\qquad
\left(\frac d w\right)^2-4T_{\rm P}=10665B,\qquad
w=41428058655.
\]
In particular,
\[
\rho=\frac{d/w}{2}\pmod B,\qquad \rho^2\equiv T_{\rm P}\pmod B.
\]
Since \(2\rho\) is a unit modulo \(B\), the two ideals
\((B,\sqrt{T_{\rm P}}-\rho)\) and \((B,\sqrt{T_{\rm P}}+\rho)\) in \(\mathbb Z[\sqrt{T_{\rm P}}]\) are comaximal, have index \(B\), and multiply to \((B)\). Thus every prime power in \(B\) has a specified real-quadratic orientation, without first factoring \(B\).

At every prime of \(A\), the identity \(3m+2n=6GA\) instead gives
\[
M\equiv -6(m/2)^2\pmod A.
\]
This substitutes the fixed character \((-6/p)\) for \((M/p)\) at **every** prime of \(A\).

### Complete local selection rule at 
```

Claim-marker lines:
```text
analysis/rank7-c-402bit-local-class-force/README.md:1: The frozen progression has a stronger restriction than the previous joint character test. **Every solution must take a nontrivial proper squareclass contribution from the 402-bit block \(A\) itself.** A prime divisor \(p\mid A\) with both \
analysis/rank7-c-402bit-local-class-force/README.md:51: A root of \(-6T_{\rm P}\) modulo \(A\) would be a shorter obstruction certificate. It would make the two characters equal at every prime of \(A\), forcing a simultaneous-negative prime from the verified Jacobi value. The natural Euler-root 
analysis/rank7-c-402bit-local-class-force/README.md:54: `python3 -I -B check.py` independently reproduces the literal support and local controls. No simultaneous-negative prime at 402 bits was found; C remains UNKNOWN.
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "mixed slope factor support",
 "headline": "A sharper local character law forces a nontrivial proper choice from the 402-bit block and gives a prime-character condition that would close the frozen progression.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  2250
 ],
 "supersedes": [],
 "superseded_by": [
  2266
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "forced auxiliary block length",
   "unit": "bits",
   "value": "402"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The main progression restriction is overtaken by the complete obstruction in #2266. It uses full support characters, without needing the proposed single-prime witness.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-c-402bit-local-class-force/README.md",
   "quote": "Every solution must take a nontrivial proper squareclass contribution from the 402-bit block"
  },
  {
   "line": 1,
   "path": "analysis/rank7-c-402bit-local-class-force/README.md",
   "quote": "I did not identify such a prime."
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "literal quartic descent 402-bit block",
 "headline": "Every witness to the frozen quartic descent must use a proper nontrivial squareclass portion of the 402-bit block under finer local prime selection rules.",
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
   "name": "required block bit length",
   "value": "402"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "This is a restriction of the witness support rather than a no-go for the descent or a verdict on C.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/rank7-c-402bit-local-class-force/README.md",
   "quote": "Every solution must take a nontrivial proper squareclass contribution"
  },
  {
   "line": 7,
   "path": "analysis/rank7-c-402bit-local-class-force/README.md",
   "quote": "d=\\frac m2+\\frac n3=GA,\\qquad"
  },
  {
   "line": 8,
   "path": "analysis/rank7-c-402bit-local-class-force/README.md",
   "quote": "\\left(\\frac d w\\right)^2-4T_{\\rm P}=10665B,\\qquad"
  }
 ]
}
```

## PR #2269: Exclude bounded oriented repairs and certify a rational seven-row control
https://github.com/Samsen879/a303656/pull/2269 | head b5241a685e92 | created 2026-12-01 | disputed fields: polarity

Main document: `analysis/o6-d13-919-bounded-oriented-repairs/README.md`

```text
**No correction in the verified family repairs ordinary height while retaining both large rows.** I started from the three actual Aurifeuillean divisor pairs and allowed up to six transfers in each direction, using the frozen cyclotomic factor slices on the two sides of each pair. The search found 85 labelled corrections that pass both large rows modulo \(P^2,Q^2\). Every one is outside the exact height interval.

A separate rational correction of the middle pair reaches ordinary height, satisfies the original Gaussian identities over \(\mathbb Q\), repairs the orientation and both head residues, passes all seven exact rows and all 42 inert tests, and **retains the two original \(P^2,Q^2\) readings**. Its divisor coordinates are nonintegral. Thus the congruences and height interval are compatible; the remaining requirement is an integer divisor exchange.

### Exact quotient test

Write \(a'=a u/v,\ b'=b v/u\). In lowest terms, a genuine exchange requires \(u\mid b,\ v\mid a\). Its exact height and orientation conditions are
\[
Lv\le au\le Hv,\qquad u/v\equiv b/(8e)\pmod {13}.
\]
For a correction \(\lambda=u/v\) that preserves the placement of \(p\in\{P,Q\}\),
\[
26(U'-U)=(\lambda^2-1)\bigl(169a^2-b^2/\lambda^2\bigr).
\]
The second factor is a unit at \(p\), since \(v_p(A)=1\). **Preserving the literal reading modulo \(p^k\) is therefore equivalent to \(\lambda\equiv\pm1\bmod p^k\).** If only the exact row must survive, there are four allowed base multipliers at each prime, ob
```

Claim-marker lines:
```text
analysis/o6-d13-919-bounded-oriented-repairs/README.md:27: This is an obstruction for the specified whole-slice family with the marker placements fixed. Larger exchanges and internal splits of a slice remain open.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Bounded repairs of Phi306 hits",
 "headline": "All 85 dual-large corrections with at most six whole-slice transfers in each direction fail ordinary height; a rational seven-row control still fails divisor integrality.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2264
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "labelled dual-large corrections",
   "value": "85"
  },
  {
   "name": "maximum transfers each direction",
   "value": "6"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Labelled transfer counts may include duplicate underlying divisors.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/o6-d13-919-bounded-oriented-repairs/README.md",
   "quote": "**No correction in the verified family repairs ordinary height while retaining both large rows.** I started from the three actual Aurifeuillean divisor pairs and"
  },
  {
   "line": 3,
   "path": "analysis/o6-d13-919-bounded-oriented-repairs/README.md",
   "quote": "A separate rational correction of the middle pair reaches ordinary height, satisfies the original Gaussian identities over \\(\\mathbb Q\\), repairs the orientation and both"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "bounded oriented large-row repairs",
 "headline": "All bounded oriented divisor exchanges retaining both exact large rows fail ordinary height; a separate seven-row rational point fails integer realization.",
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
   "name": "two-large-row corrections",
   "value": "85"
  },
  {
   "name": "max transfers per direction",
   "value": "six"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The search is exhaustive only for the frozen factor slices and at most six transfers each way.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/o6-d13-919-bounded-oriented-repairs/README.md",
   "quote": "**No correction in the verified family repairs ordinary height while retaining both large rows.** I started from the three actual Aurifeuillean divisor pairs and allowed"
  },
  {
   "line": 3,
   "path": "analysis/o6-d13-919-bounded-oriented-repairs/README.md",
   "quote": "A separate rational correction of the middle pair reaches ordinary height, satisfies the original Gaussian identities over \\(\\mathbb Q\\), repairs the orientation and both head"
  },
  {
   "line": 30,
   "path": "analysis/o6-d13-919-bounded-oriented-repairs/README.md",
   "quote": "Run `python3 -I -B correct306.py stock13.py`. All three complete declared joins and exact controls independently reproduced. Rational seven-row control is not an integral witness; no"
  }
 ]
}
```

## PR #2297: Prove the forced-68477 D13 two-row sparse address obstruction
https://github.com/Samsen879/a303656/pull/2297 | head aa6ff97cfbcd | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/r5-d13-forced-68477-sparse-rows/README.md`

```text
**Transferring \(68477\) excludes the two large rows together on the entire specified support.** The scope is the fixed-\(d\) middle \(D=13\) pair, with the previously selected 46 primes through \(65536\), and with the single native factor \(68477\) moved from \(b\) to \(a\). The replay verifies \(v_{68477}(b)=1\), \(68477\nmid a\), and \(\operatorname{ord}_{68477}(3)=1292\). It keeps the other marker valuations fixed.

The obstruction uses four multiplicative residue addresses and a height-imposed bound on the number of prime factors. It also gives an exact \(P^2,Q^2\) test for each address, without imposing cubic digits. Other additional primes of order \(1292\) remain outside the exhaustive count.

### The sparse product invariant

Write \(q=68477\), let \(C_b\) be the largest divisor of the source \(b\) on the 46-prime support, and put
\[
T=aqC_b,\qquad J=b/(qC_b),\qquad a'=T/D,\qquad b'=JD.
\]
Every genuine allocation in the forced-\(q\) branch corresponds to one divisor \(D\) of the product of the available old prime powers. In particular \(q\nmid D\). Exact ordinary height gives
\[
258373953504203332219950229\le D\le681935595391837320926441720.
\]
The product of the 15 smallest available prime occurrences exceeds the upper endpoint, so \(\Omega(D)\le14\), counting multiplicity.

For this branch the original orientation and dyadic head are \(D\equiv3\bmod13\) and \(D^2\equiv9\bmod32\). The mod-3 head holds throughout. At the two large primes, write \(s=D^2\). The base r
```

Claim-marker lines:
```text
analysis/r5-d13-forced-68477-sparse-rows/README.md:3: The obstruction uses four multiplicative residue addresses and a height-imposed bound on the number of prime factors. It also gives an exact \(P^2,Q^2\) test for each address, without imposing cubic digits. Other additional primes of order 
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Forced 68477 native support",
 "headline": "Forcing 68477 onto the minus axis leaves four sparse joint addresses, none attained by a height-compatible allocation of the old 46-prime stock.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2293
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "accepted sparse addresses",
   "value": "0"
  },
  {
   "name": "allowed addresses",
   "value": "4"
  },
  {
   "name": "maximum prime occurrences",
   "value": "14"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The scope covers this additional prime only and the obstruction is joint.",
 "evidence": [
  {
   "line": 29,
   "path": "analysis/r5-d13-forced-68477-sparse-rows/README.md",
   "quote": "has just **four** permitted addresses. Squaring removes the row signs and the dyadic sign choices together."
  },
  {
   "line": 53,
   "path": "analysis/r5-d13-forced-68477-sparse-rows/README.md",
   "quote": "For the two remaining weights, consecutive smallest products bound every continuation. This leaves exactly **78,809** height-feasible products at weight 13 and **85** at weight"
  },
  {
   "line": 60,
   "path": "analysis/r5-d13-forced-68477-sparse-rows/README.md",
   "quote": "The forced-q branch excludes the two large rows jointly, not either row singly"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "forced 68477 sparse row exclusion",
 "headline": "Four exact multiplicative addresses and square-level quotient checks exclude the two large rows together on a prescribed forced D13 transfer branch.",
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
   "name": "forced transfer prime",
   "value": "68477"
  },
  {
   "name": "support-prime count",
   "value": "46"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem excludes only the named two-row configuration, leaving other additive branches and the two-small-row positive control.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r5-d13-forced-68477-sparse-rows/README.md",
   "quote": "excludes the two large rows together on the entire specified support"
  },
  {
   "line": 3,
   "path": "analysis/r5-d13-forced-68477-sparse-rows/README.md",
   "quote": "an exact"
  }
 ]
}
```

## PR #2311: Reduce finite H91 reciprocal orientation and private lifts to 2-SAT
https://github.com/Samsen879/a303656/pull/2311 | head c12e14765d48 | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/r5-h91-orientation-graph-2sat/README.md`

```text
The finite three-row problem is exactly **2-SAT** under a useful hypothesis: each row has two advertised orientations, and each physical prime has at most one row imposing a free valuation condition. On the original H91 ladder, I verified a three-row path whose unpinned truth table is \(\{+++ , ---\}\). Pinning the two ends to opposite signs makes the triple impossible even though every pair remains feasible.

### Exact graph rule

An orientation selects a hard residue \(j\equiv a_i^\pm\pmod{m_i}\). The modulus can include prescribed lift digits. Once the phase is selected, a remaining valuation condition at physical prime \(r_i\) depends only on the \(r_i\)-adic coordinate.

For each prime \(\ell\), select a reader with maximal \(\nu_\ell(m_i)\). Compare its chosen residue with each shallower reader at the shallower depth. If \(\ell\) has a valuation condition, also check whether the deepest prescribed prefix extends to an allowed valuation on the owner’s chosen orientation. At a simple Hensel zero, the first differing digit fixes the valuation; a matching prefix leaves the deeper digits free. A valuation already locked below the step depth is tested directly.

Every comparison forbids a set of sign pairs, so it gives 2-CNF clauses. A satisfying assignment leaves one consistent deepest prefix at each prime. Extend each prefix through any required valuation digits and apply CRT to obtain an infinite integer progression. Each row uses **one sign across all its primary coordina
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "finite orientation and lift 2-SAT",
 "headline": "Matching maximal prime-power prefixes converts reciprocal signs and private lift restrictions into a 2-SAT instance whose solutions lift to integer progressions.",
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
 "notes": "Local valuations must have a finite accepting cylinder. An exact p-adic zero alone is outside the criterion.",
 "evidence": [
  {
   "line": 7,
   "path": "analysis/r5-h91-orientation-graph-2sat/README.md",
   "quote": "For each prime \\(\\ell\\), select a reader with maximal \\(\\nu_\\ell(m_i)\\). Compare its chosen residue with each shallower reader at the shallower depth. If \\(\\ell\\) has"
  },
  {
   "line": 9,
   "path": "analysis/r5-h91-orientation-graph-2sat/README.md",
   "quote": "Every comparison forbids a set of sign pairs, so it gives 2-CNF clauses. A satisfying assignment leaves one consistent deepest prefix at each prime. Extend"
  },
  {
   "line": 30,
   "path": "analysis/r5-h91-orientation-graph-2sat/README.md",
   "quote": "`python3 -B verify.py` checks all three native branches, both repaired controls, exact full periods and the separate composite-cycle fixture. One finite witness of every reachable"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "H91 reciprocal orientation 2-SAT",
 "headline": "The finite orientation and lifting problem reduces exactly to 2-SAT when each row has two choices and free valuations have unique physical readers.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "Each row has two advertised orientations",
  "Each physical prime has at most one row imposing a free valuation condition"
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
 "confidence": "HIGH",
 "notes": "The conditions are explicit for the 2-SAT reduction. The pinned examples distinguish graph consistency from an actual norm veto.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r5-h91-orientation-graph-2sat/README.md",
   "quote": "each physical prime has at most one row imposing a free valuation condition"
  },
  {
   "line": 9,
   "path": "analysis/r5-h91-orientation-graph-2sat/README.md",
   "quote": "so it gives 2-CNF clauses"
  }
 ]
}
```

## PR #2336: Assemble the s67 candidate for every real whole window
https://github.com/Samsen879/a303656/pull/2336 | head ab50c1b3cf5e | created 2026-12-01 | disputed fields: status

Main document: `analysis/r5-s67-actual-whole-window-complete/README.md`

```text
The assembled \(s=67\) candidate certificate gives **strictly below \(224.202344484609\) ppm** for every real \(X\ge 2^{2^{67}}\). The denominator is
\[
N(X)=\lfloor2X\rfloor-\lfloor X\rfloor,
\]
and the numerator counts integers in \((X,2X]\) that lack a representation \(a^2+b^2+3^c+5^d\) with nonnegative integer exponents and coordinates.

I reproduced the **239,018,328** non-high payment from the frozen scalar source at the actual \(s=67\) parameters. An independent packing replay, using a different logarithm expansion, root algorithm, and integration grid, gives **38,372,620** ticks. I kept the conservative **39,745,037** payment in the final ledger. I found one selector argument that the combined source left implicit and supply it below.

### Payment and normalization

| Payment | Ticks | Pinned source |
|---|---:|---|
| Adaptive head increment, low marked powers, equal-label diagonal, full prefix, signed bands, and AP/lattice remainder | 239,018,328 | [#2219](https://github.com/Samsen879/a303656/tree/829974319f71a3ece53c681ed93c103d74a78942), [#2233 scalar source](https://github.com/Samsen879/a303656/blob/f363fece565bd07130228401b0fe71b05705cacf/analysis/s67-conditional-whole-5adic-tower-invoice/gates_68_69_67_corrected.py) |
| Uniform-phase high base | 354,472,232 | [#2291](https://github.com/Samsen879/a303656/tree/d6a9c12989e23cffc1e636340abc0a30ade41c33), [#2284 finite convolution bound](https://github.com/Samsen879/a303656/tree/2652960b5d2ea8c730a7632e836ae50dcace2c
```

Claim-marker lines:
```text
analysis/r5-s67-actual-whole-window-complete/README.md:1: The assembled \(s=67\) candidate certificate gives **strictly below \(224.202344484609\) ppm** for every real \(X\ge 2^{2^{67}}\). The denominator is
analysis/r5-s67-actual-whole-window-complete/README.md:41: Dividing by \(10^{18}\) gives the probability bound. Multiplying by \(10^6\) gives the ppm bound. The payment is **14,208,065 ticks below** the frozen comparison envelope of 773,686,264. [#2059 head](https://github.com/Samsen879/a303656/blo
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "assembled s=67 window certificate",
 "headline": "The assembled primitive and non-high payments give a candidate physical s=67 cap with a corrected small-order input and explicit selector.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [
  2059,
  2214,
  2219,
  2233,
  2255,
  2267,
  2274,
  2281,
  2284,
  2288,
  2291,
  2299
 ],
 "supersedes": [],
 "superseded_by": [
  2342
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict candidate cap",
   "unit": "ppm",
   "value": "224.202344484609"
  },
  {
   "name": "new payment",
   "unit": "ticks",
   "value": "759,478,199"
  },
  {
   "name": "primitive sum",
   "unit": "ticks",
   "value": "140,086,283"
  },
  {
   "name": "centered physical high charge",
   "unit": "ticks",
   "value": "162,183,137"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The main document supplies the selector and pinned analytic bridge; #787 tracks the full-input audit. #2342 gives a tighter cap at s=67 and earlier coverage with a separate tail.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r5-s67-actual-whole-window-complete/README.md",
   "quote": "strictly below \\(224.202344484609\\) ppm"
  },
  {
   "line": 17,
   "path": "analysis/r5-s67-actual-whole-window-complete/README.md",
   "quote": "759,478,199"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "effective whole-window s67 certificate",
 "headline": "An assembled physical certificate bounds exceptions in every real whole window above the s67 onset using exact payment ticks and the floor denominator.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2059,
  2138,
  2214,
  2219,
  2233,
  2255,
  2267,
  2274,
  2281,
  2288,
  2291,
  2299
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "strict ppm cap",
   "value": "224.202344484609"
  },
  {
   "name": "onset",
   "value": "2^{2^{67}}"
  },
  {
   "name": "new payment ticks",
   "value": "759,478,199"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The full pinned candidate and exact replay are supplied. Its dedicated all-input audit was still pending at the head.",
 "evidence": [
  {
   "line": 1,
   "path": "analysis/r5-s67-actual-whole-window-complete/README.md",
   "quote": "224.202344484609"
  },
  {
   "line": 3,
   "path": "analysis/r5-s67-actual-whole-window-complete/README.md",
   "quote": "N(X)=\\lfloor2X\\rfloor-\\lfloor X\\rfloor,"
  },
  {
   "line": 39,
   "path": "analysis/r5-s67-actual-whole-window-complete/README.md",
   "quote": "224201585006408+759478199+2=224202344484609."
  }
 ]
}
```

## PR #2354: Construct all four cover-pair outcomes at the same literal auxiliary M
https://github.com/Samsen879/a303656/pull/2354 | head 007d44aa4b60 | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md`

```text
# Same-M integer controls show the limit of rank-7 quadratic data

**The tested data admit all four outcomes for the two full-\(h=[C]\) cover pairs, even with the exact auxiliary \(M\) held fixed.** I constructed integer comparison controls with the same floor-square identity, coprimality, and quadratic square classes at every tested place. Two controls also have opposite two-square verdicts. This gives a precise limit to the local strategy. **Literal \(C\) remains UNKNOWN.**

For each control below, \(n=pq\) is a certified squarefree core. The replay constructs integers \(x,y\) and checks
\[
N=ny^2,\qquad PN=x^2+M,\qquad x=\lfloor\sqrt{PN}\rfloor,\qquad
\gcd(N,2PM)=1.
\]
Every \(N\) has the same square class as literal \(C\) at \(2,3,P,u,v,\ell,F,G\). Thus the exact \(M\)-allocation matrix and the whole-integer Jacobi data used in the previous argument agree. The individual prime tests give:

| Comparison core \(n\) | \(3P\) pair | \(uP\) pair | Two-square verdict for \(N\) |
|---|---|---|---|
| \(953\cdot1321\) | Pass | Pass | Yes |
| \(89\cdot8641\) | Fail | Pass | Yes |
| \(593\cdot1009\) | Pass | Fail | Yes |
| \(193\cdot2441\) | Fail | Fail | Yes |
| \(23\cdot151\) | Fail | Fail | No, \(v_{23}(N)\) is odd |

The positive verdicts have integer coordinates obtained by multiplying the displayed core coordinates in the replay by \(y\). The negative verdict uses the genuine inert prime 23 of that comparison integer. In particular, **failure of both cover pairs can coexist wi
```

Claim-marker lines:
```text
analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md:3: **The tested data admit all four outcomes for the two full-\(h=[C]\) cover pairs, even with the exact auxiliary \(M\) held fixed.** I constructed integer comparison controls with the same floor-square identity, coprimality, and quadratic sq
analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md:25: Run `python3 -I -B verify.py` to reconstruct the five positive literal integers N and check the exact common M floor-square identity and tested quadratic square classes. The two-square conclusions concern only these comparison integers, not
```

**pass1**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed-M quadratic countercontrols",
 "headline": "Integer controls with the exact auxiliary floor-square identity realize all four cover-pair patterns and opposite two-square verdicts under the same tested local data.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2340
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "comparison integers",
   "value": "five"
  },
  {
   "name": "cover-pair outcomes",
   "value": "four"
  },
  {
   "name": "inert witness",
   "value": "23"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The finite witnesses refute sufficiency of the tested data. Original sparse exponent form and literal height are outside the construction; literal C stays UNKNOWN.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "They realize both two-square outcomes and all four pair-patterns."
  },
  {
   "line": 22,
   "path": "analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md",
   "quote": "The comparison integers have different heights from"
  }
 ]
}
```

**pass2**
```json
{
 "route": "RANK7",
 "route_proposal": null,
 "subroute": "fixed-M cover-pair countermodels",
 "headline": "Exact comparison integers with the same literal auxiliary M and tested local square classes realize all four cover-pair patterns and opposite two-square verdicts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2340
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "cover-pair outcomes",
   "value": "four"
  },
  {
   "name": "negative control inert prime",
   "value": "23"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Constructed countermodels disprove implications from the fixed-M data alone. They do not preserve the literal sparse exponent formula or ordinary height.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md",
   "quote": "**The tested data admit all four outcomes for the two full-\\(h=[C]\\) cover pairs, even with the exact auxiliary \\(M\\) held fixed.** I constructed integer comparison"
  },
  {
   "line": 20,
   "path": "analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md",
   "quote": "The positive verdicts have integer coordinates obtained by multiplying the displayed core coordinates in the replay by \\(y\\). The negative verdict uses the genuine inert"
  },
  {
   "line": 22,
   "path": "analysis/r6-rank7-fixed-M-four-cover-outcomes/README.md",
   "quote": "The comparison integers have different heights from \\(C\\), and they do not satisfy its sparse exponent formula. The result rules out an implication using only"
  }
 ]
}
```

## PR #2414: A303656: native even-mode phase exchange and grouped negative variation
https://github.com/Samsen879/a303656/pull/2414 | head 9472f8db740d | created 2026-12-01 | disputed fields: route

Main document: `analysis/r6_q4_common_even_grouped_negative_variation/README.md`

```text
# Original gap-24 Q4: shared even modes and grouped negative variation

**The negative variation persists in the common even-frequency part of the post-smooth remainder.** It also persists after grouping up to
\[
J=\left\lfloor\frac{X/H}{(\log X)^{\log 2+\varepsilon}}\right\rfloor
\]
different \(q\)-values into each block, for any fixed \(\varepsilon>0\). The grouping can depend on the window. This improves the earlier \(X^{1/6-\delta_b}\) grouping range and gives an obstruction on a fixed dyadic interval as well as on the full range.

### Exact phase exchange

With Q4’s variables \(q=2^eQ\), \(k_0=24/(g2^e)\), \(L=dQ\), the phase gate is
\[
2^e(r'^2+k_0^2+g^2Q^2)\equiv(4\alpha+48)Q\pmod{864}.
\]
On a live gate with \(e=0\), \(r'\equiv0\bmod4\). This follows by reducing modulo \(16\), since exactly one of \(g,k_0\) is twice an odd integer and the other is divisible by four. On a live gate with \(e=1\), \(r'\) is odd. For odd \(g\) this follows from parity. For even \(g\), the cases \(g=2,6\) fail modulo \(16\) and \(g=4,12\) force odd \(r'\).

It follows that \(r'\mapsto r'+108\) swaps the two gates modulo \(216\). Translating by \(108L\) also preserves all residues modulo \(L\), including the full shared prime-power lifts. The Fourier multiplier of that translation is \((-1)^h\). Thus, on **every** native \((g,q,d)\)-block,
\[
\mathcal C_{181}(h)=(-1)^h\mathcal C_{73}(h).
\]
The effective-conductor mask and the previously removed smooth strip band are phase-independent, so t
```

Claim-marker lines:
```text
analysis/r6_q4_common_even_grouped_negative_variation/README.md:7: different \(q\)-values into each block, for any fixed \(\varepsilon>0\). The grouping can depend on the window. This improves the earlier \(X^{1/6-\delta_b}\) grouping range and gives an obstruction on a fixed dyadic interval as well as on 
analysis/r6_q4_common_even_grouped_negative_variation/README.md:33: Call a group occupied if a literal representation pair in either phase has a \(q\) in that group. The total number of occupied \(q\)’s is \(O_C(H)\). Apply Nair–Tenenbaum Corollary 3 to the fixed coprime forms \(m,m+24\) and the nonnegative
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "Q4 grouped negative variation",
 "headline": "Exchanging the two phase gates keeps the even modes and leaves a uniform negative-variation lower bound even after grouping nearly X/H q-values.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2409
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "grouped lower-bound constant",
   "value": "\\frac2{27}"
  },
  {
   "name": "phase translation",
   "value": "108"
  }
 ],
 "verification": "NONE",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Blocks empty in both phases obstruct blockwise control of negative variation. This lower bound does not apply to the signed interval sum.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "**The negative variation persists in the common even-frequency part of the post-smooth remainder.** It also persists after grouping up to"
  },
  {
   "line": 19,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "\\mathcal C_{181}(h)=(-1)^h\\mathcal C_{73}(h)."
  },
  {
   "line": 29,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "\\ge \\left(\\frac2{27}-o(1)\\right)\\frac H{\\log v}.}"
  }
 ]
}
```

**pass2**
```json
{
 "route": "GAP24",
 "route_proposal": null,
 "subroute": "Q4 gap-24 common even variation",
 "headline": "Negative variation persists in the gap-24 common even-frequency remainder at the near-critical window scale even after grouping nearly X over H directions.",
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
   "name": "negative variation constant",
   "value": "2/27"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The route is the physical gap-24 analytic line despite the Q4 alias. The lower bound on negative variation is a barrier to sign-blind grouping.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "negative variation persists in the common even-frequency part"
  },
  {
   "line": 5,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "J=\\left\\lfloor\\frac{X/H}{(\\log X)^{\\log 2+\\varepsilon}}\\right\\rfloor"
  },
  {
   "line": 29,
   "path": "analysis/r6_q4_common_even_grouped_negative_variation/README.md",
   "quote": "\\ge \\left(\\frac2{27}-o(1)\\right)\\frac H{\\log v}.}"
  }
 ]
}
```

## PR #2472: Q4: cancel the full shared factor in the exact 5/8 character
https://github.com/Samsen879/a303656/pull/2472 | head ddf68e5b9bb6 | created 2026-12-01 | disputed fields: status

Main document: `analysis/q4-shared-58-character-exact/README.md`

```text
# Exact combined character for the shared 5/8 sector

Let \(8\mid L\), \(a=fu>0\), where \(f\) contains the complete powers of the primes of \(L\) in \(a\), and \((u,L)=1\). Let \(b,c,e\in\mathbb Z\), \((a,b)=1\), and \(ae-bc=4\). For \(t=8b-5a\ne0\) put \(M=|t|\) and \(\sigma=\operatorname{sgn}(t)\). Write \(e_d(x)=\exp(2\pi i x/d)\) and \(e(x)=\exp(2\pi i x)\).

Fix \(f,t\) and \(u\bmod 8L\). These determine \(a,b\bmod fL\), including \(b=(5fu+t)/8\). Thus the physical residue filter may still be applied at its complete modulus \(fL\). For each allowed \(c_f\bmod fL\) require \(f\mid4+bc_f\); the second lower coordinate is \(e\equiv ((4+bc_f)/f)\bar u\bmod L\), with integer division performed before reduction. Set
\[
  Q_c=(M c_f+32\sigma)/f.
\]
This is an integer because its numerator is \(\sigma(8(4+bc_f)-5ac_f)\). Replacing the representative \(c_f\) changes \(Q_c\) by a multiple of \(LM\). For every integer \(h'\),
\[
 e_{aL}(h'c)=e_{LM}(h'Q_c\bar u)\,
        e\!\left(-\frac{32\sigma h'}{aLM}\right).
\]
Indeed, on the \(u\)-factor of \(aL=fLu\) one has \(c=-4\bar b=-32\sigma\overline M\bmod u\), since \(8\mid L\). Consequently the two CRT factors are \(e_{fL}(h'c_f\bar u)\) and \(e_u(-32\sigma h'\overline{fLM})\). Standard inverse reciprocity converts the second to \(e_{fLM}(32\sigma h'\bar u)e(-32\sigma h'/(aLM))\), and the product cancels \(f\) from the denominator. The inverses exist because \((u,L)=1\) and \(M\equiv\pm8b\bmod u\). If \(t=0\), primitivity gives \((a
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "Q4 shared 5/8 character",
 "headline": "CRT and reciprocity eliminate the full shared factor from the combined character at the five-eighths angle while preserving the physical residue gate.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  2475
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "large shared-factor example",
   "value": "5^{25}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The local algebraic reduction is the five-eighths instance of #2475. This packet retains distinct finite stress controls.",
 "evidence": [
  {
   "line": 11,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "e_{aL}(h'c)=e_{LM}(h'Q_c\\bar u)\\,"
  },
  {
   "line": 12,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "e\\!\\left(-\\frac{32\\sigma h'}{aLM}\\right)."
  },
  {
   "line": 20,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "Run `python3 -B verify.py`. The theorem is only the exact character and progression reduction; this draft does not claim a"
  }
 ]
}
```

**pass2**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "exact 5/8 character cancellation",
 "headline": "CRT and reciprocity remove the full shared factor from the combined Q4 character modulus while preserving the physical filter at its original precision.",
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
   "name": "large shared-factor control",
   "value": "5^{25}"
  },
  {
   "name": "old shared-factor cutoff",
   "value": "X^{7/1000}"
  },
  {
   "name": "positive endpoint atom",
   "value": "+11/150"
  },
  {
   "name": "negative endpoint atom",
   "value": "-11/150"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Exact identity for the combined character and its progression, with both native phases. No general high-gcd or asymptotic estimate is proved.",
 "evidence": [
  {
   "line": 5,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "Fix \\(f,t\\) and \\(u\\bmod 8L\\). These determine \\(a,b\\bmod fL\\), including \\(b=(5fu+t)/8\\). Thus the physical residue filter may still be applied at its complete modulus \\(fL\\)."
  },
  {
   "line": 9,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "This is an integer because its numerator is \\(\\sigma(8(4+bc_f)-5ac_f)\\). Replacing the representative \\(c_f\\) changes \\(Q_c\\) by a multiple of \\(LM\\). For every integer \\(h'\\),"
  },
  {
   "line": 20,
   "path": "analysis/q4-shared-58-character-exact/README.md",
   "quote": "Run `python3 -B verify.py`. The theorem is only the exact character and progression reduction; this draft does not claim a full high-gcd bound, asymptotic cancellation,"
  }
 ]
}
```

## PR #2474: D13: fold hard-prime signs in a height-certified Gaussian join
https://github.com/Samsen879/a303656/pull/2474 | head 0cc54cdb7312 | created 2026-12-01 | disputed fields: claim_type

Main document: `analysis/d13-signed-square-join-factor29/README.md`

```text
Run `sha256sum -c SHA256SUMS` and `python3 -B verify_signed_join.py` from the extracted directory with Python 3.10+. `PROOF.md` gives the theorem, exact arithmetic proof, and scope. The standard-library replay runs both the folded join and a raw d-residue join on the split stock. Frozen inputs are copied from the two-factor baseline ZIP, SHA-256 fd704c1aa5e72ea81278a5d8e4bff6d0fc2900203632511200f000afb69132a7, and checked again by the verifier.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Signed-square hard-prime joins",
 "headline": "A signed-square key preserves Gaussian orientation and hard-row lift data while quartering the raw join, with zero matches in all 72 declared split cases.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2473
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "raw probes",
   "value": "894176"
  },
  {
   "name": "folded probes",
   "value": "223544"
  },
  {
   "name": "scoped cells",
   "value": "72"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The split opens proper factor 1326817 of plus atom 29; the minus branch changes one whole factor.",
 "evidence": [
  {
   "line": 42,
   "path": "analysis/d13-signed-square-join-factor29/PROOF.md",
   "quote": "Its kernel on units modulo 13 P Q has size four"
  },
  {
   "line": 65,
   "path": "analysis/d13-signed-square-join-factor29/PROOF.md",
   "quote": "Both return zero pairs in the height enclosures."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Gaussian signed-square folding",
 "headline": "A signed-square join preserves Gaussian orientation and hard-prime lift constraints, and the authenticated factor-29 split search returns no matches.",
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
   "name": "raw probes",
   "value": "894176"
  },
  {
   "name": "folded probes",
   "value": "223544"
  },
  {
   "name": "specified cases",
   "value": "72"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The reusable exact join rule is proved. Its zero-match replay excludes the specified split family only.",
 "evidence": [
  {
   "line": 42,
   "path": "analysis/d13-signed-square-join-factor29/PROOF.md",
   "quote": "Its kernel on units modulo 13 P Q has size four, with independent choices of the signs at P and Q and the value +1"
  },
  {
   "line": 65,
   "path": "analysis/d13-signed-square-join-factor29/PROOF.md",
   "quote": "Both return zero pairs in the height enclosures. The replay reconstructs the two known ordinary-height seven-row witnesses, the original three-row control 42623835 and the hard-pair"
  }
 ]
}
```

## PR #2608: Bound the remaining true D=13 mixed-q factor allocations
https://github.com/Samsen879/a303656/pull/2608 | head ef1ebde81f20 | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/d13-fixed-u-mixed-q-order-caps/README.md`

```text
# Offline replay
Reconstruct the exact parent archive from pinned-parent.json. It contains the exact previous
proof ZIP, the byte-pinned interpolation source, and the new verifier.

```sh
python3 -I -B unpack_parent.py
sha256sum -c SHA256SUMS
c++ -O3 fast_progression.cpp -lgmpxx -lgmp -o fast_progression
python3 verify_mixed_q_order_caps.py D13_fixed_U_mixed_p2p3_low_complete.zip ./fast_progression
```

Python 3.8+, a C++ compiler and GMP C++ headers/libraries suffice.
The new entry executes no full j=48/49 or p2*p3 predecessor scan. Old
closures have standalone replay instructions inside the nested ZIPs.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Mixed q order and phase caps",
 "headline": "Six exact order checks raise the residual prime lower bound, then quotient products close the high-phase qp2 and qp3 classes in the specified signed bridge.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2594
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "residual prime floor",
   "value": "296,728,550,909"
  },
  {
   "name": "qp2 closure from phase",
   "value": "11"
  },
  {
   "name": "qp3 closure from phase",
   "value": "20"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "No phase-47 result is assumed in this proof.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "exact quotient lanes close qp2 for j>=11 and qp3 for j>=20 in the specified remaining range."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "fixed-U mixed-q allocation exclusions",
 "headline": "Exact progression products raise the residual prime floor and exclude the named q*p2 and q*p3 inclusions in the remaining high phases of the signed fixed-U bridge.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2594
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "residual prime floor",
   "value": "296,728,550,909"
  },
  {
   "name": "q*p2 quotient addresses",
   "value": "6,419,328"
  },
  {
   "name": "q*p3 quotient addresses",
   "value": "5,676,200"
  },
  {
   "name": "q*p2 last open phase",
   "value": "j<=10"
  },
  {
   "name": "q*p3 last open phase",
   "value": "j<=19"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "README is replay-only. The pinned proof closes the named branches and bounds other mixed-q allocations, without a broader fixed-U closure.",
 "evidence": [
  {
   "line": 49,
   "path": "analysis/d13-fixed-u-mixed-q-order-caps/PROOF.md",
   "quote": "B=296,728,550,909."
  },
  {
   "line": 100,
   "path": "analysis/d13-fixed-u-mixed-q-order-caps/PROOF.md",
   "quote": "For F=q*p2, compute the product of all complement quotients e/F having"
  },
  {
   "line": 105,
   "path": "analysis/d13-fixed-u-mixed-q-order-caps/PROOF.md",
   "quote": "class was already excluded, so these close both declared ranges."
  }
 ]
}
```

## PR #2627: Formalize arbitrary odd inert valuations and the first H91 lift at 199
https://github.com/Samsen879/a303656/pull/2627 | head f3fd00fff029 | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/h91-lean-odd-valuation/README.md`

```text
# Odd-valuation obstruction for quadratic norms

Lean 4 source increment for Samsen879/a303656 frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. It vendors the four core Lean modules
from the previously verified moving-offset bundle, whose ZIP SHA-256 is
6b4b8973f920dec53a13f864ce552428cf68c8ea87bf94e8c68676d2d69cb4dc.
The case study is the first clock at p=199 from
[draft PR #2613](https://github.com/Samsen879/a303656/pull/2613).

## Norm theorem and certificate

For an integer D, suppose p>1 is prime and no integer r satisfies
r² ≡ D (mod p). An exact finite valuation e of an integer N is the pair
of tests p^e ∣ N and p^(e+1) ∤ N. If e is odd, the equation
x² − D y² = N has no rational solutions, hence no integer solutions.
The exactness condition excludes N=0.

OddValuation.lean proves the reduction. Write N = p^(2m+1) k with p ∤ k.
Dividing both coordinates by p^m reduces the target to pk, of valuation
one. The inherited inert theorem clears the coordinate denominators and
proves descent. After clearing them, inertness forces divisibility of both
integer numerators by p. Exact valuation one then forces divisibility of the
common denominator by p. Cancelling p² yields a smaller positive denominator,
which contradicts well-founded descent.

For a rational target represented by n/d, with d nonzero, multiplying both
coordinates by d gives the integral target n*d. The exact exponent of n*d
is the sum of the supplied exact numerator and denominator exponents.
Its parity equ
```

Claim-marker lines:
```text
analysis/h91-lean-odd-valuation/README.md:1: # Odd-valuation obstruction for quadratic norms
analysis/h91-lean-odd-valuation/README.md:79: generic obstruction, denominator arguments, certificate rejection, and
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "H91 odd inert norm rejection",
 "headline": "Any exact odd inert-prime valuation bars rational quadratic-norm solutions, with Lean checking the affine first 199-adic lift on the named H91 clock.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2619
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "lift phase mod 199",
   "value": "165"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Primality and nonsquareness are explicit inputs to the generic rejection theorem. Both clock inputs and claimed exact scope are bounded.",
 "evidence": [
  {
   "line": 14,
   "path": "analysis/h91-lean-odd-valuation/README.md",
   "quote": "of tests p^e ∣ N and p^(e+1) ∤ N. If e is odd, the equation"
  },
  {
   "line": 59,
   "path": "analysis/h91-lean-odd-valuation/README.md",
   "quote": "Consequently the lift occurs exactly at t ≡ 165 (mod 199). Elsewhere on"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean inert parity and H91 lift",
 "headline": "Lean certifies that a rational quadratic norm cannot have arbitrary odd inert valuation and checks the first literal H91 lift at 199.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2613,
  2619
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal prime",
   "value": "199"
  },
  {
   "name": "even control valuation",
   "value": "two"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Kernel proofs cover generic denominator parity and the first literal affine digit. Higher native clock and full-grid density remain outside the bundle.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/h91-lean-odd-valuation/README.md",
   "quote": "## Norm theorem and certificate"
  },
  {
   "line": 62,
   "path": "analysis/h91-lean-odd-valuation/README.md",
   "quote": "199³ and the valuation is exactly two. This is a control for the local"
  },
  {
   "line": 66,
   "path": "analysis/h91-lean-odd-valuation/README.md",
   "quote": "## Clean replay"
  }
 ]
}
```

## PR #2682: Add an exact graph-width tool and rational bounds for overlapping clocks
https://github.com/Samsen879/a303656/pull/2682 | head a962fdba3037 | created 2026-12-02 | disputed fields: route, polarity

Main document: `analysis/overlapping-clock-width-certificate/PROOF.md`

```text
# Exact graph elimination and certified bounds for the A303656 offset grid

Weighted affine clocks with arbitrary overlapping periods can be evaluated by eliminating independent CRT variables. The cost is governed by the sizes of the elimination bags after private prime-power digits have been averaged out. When a bag exceeds the budget, weighted pair intersections and exhaustive conditioning partitions give exact rational lower and upper bounds.

The new evaluator reproduces the prior seven- and eight-gate native rectangular exclusion frequencies. On the 223/727 negative control it uses 49 shared states for rectangular averaging and seven for a fixed row. The A303656 sequence-density question remains separate.

## Weighted clock formulation

On the original grid use $A=(7969+2520\sqrt{10})/31$ and $B=(3+\sqrt{10})^{10}$. For $A^jB^n=x+y\sqrt{10}$ set $z=(y/5)^2$ and $Q(j,n)=100z^2+36z+5$. The native square-completion identity turns an odd valuation at each selected prime where $11$ is a nonsquare into an obstruction for all rational offsets. The earlier rigid gates and lifting rules supply the finite clock labels and their weights. On a simple root class the odd-valuation weight is $p/(p+1)$ under a unit stride. The already proved binomial lift and CRT for the remaining digits justify multiplying the survival weights conditional on the clock labels. Refined finite lift labels from the previous 727 toolkit fit the same formulation. [Public four-prime baseline](https://github.c
```

Claim-marker lines:
```text
analysis/overlapping-clock-width-certificate/PROOF.md:9: On the original grid use $A=(7969+2520\sqrt{10})/31$ and $B=(3+\sqrt{10})^{10}$. For $A^jB^n=x+y\sqrt{10}$ set $z=(y/5)^2$ and $Q(j,n)=100z^2+36z+5$. The native square-completion identity turns an odd valuation at each selected prime where 
```

**pass1**
```json
{
 "route": "PELL_JR",
 "route_proposal": null,
 "subroute": "overlapping Pell clock widths",
 "headline": "Exact elimination of overlapping Pell clocks yields rational bounds at limited graph width, and native fixed-row controls refute multiplying marginal probabilities.",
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
   "name": "rectangular shared states",
   "value": "49"
  },
  {
   "name": "fixed-row shared states",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The method counterexample is for dependent gates on fixed rows. Reproduced finite rectangular frequencies do not give sequence density.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "Weighted affine clocks with arbitrary overlapping periods can be evaluated by eliminating independent CRT variables. The cost is governed by the sizes of the elimination"
  },
  {
   "line": 5,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "The new evaluator reproduces the prior seven- and eight-gate native rectangular exclusion frequencies. On the 223/727 negative control it uses 49 shared states for rectangular"
  },
  {
   "line": 9,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "On the original grid use $A=(7969+2520\\sqrt{10})/31$ and $B=(3+\\sqrt{10})^{10}$. For $A^jB^n=x+y\\sqrt{10}$ set $z=(y/5)^2$ and $Q(j,n)=100z^2+36z+5$. The native square-completion identity turns an odd valuation at each selected"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "overlapping affine clock elimination",
 "headline": "Private prime-power digits can be eliminated exactly in overlapping clock grids, with rational certificates when a requested elimination bag exceeds its budget.",
 "claim_type": "PROVED",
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
   "name": "shared states on rectangular control",
   "value": "49"
  },
  {
   "name": "shared states on fixed row",
   "value": "seven"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The general elimination theorem supports an offset-grid checker. The replays verify exact grid frequencies and expose failure of a fixed-row independence assumption.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "Weighted affine clocks with arbitrary overlapping periods can be evaluated by eliminating independent CRT variables. The cost is governed by the sizes of the elimination"
  },
  {
   "line": 5,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "The new evaluator reproduces the prior seven- and eight-gate native rectangular exclusion frequencies. On the 223/727 negative control it uses 49 shared states for rectangular"
  },
  {
   "line": 105,
   "path": "analysis/overlapping-clock-width-certificate/PROOF.md",
   "quote": "python3 -B verify.py"
  }
 ]
}
```

## PR #2693: Exclude a common full-top ordinate label class in both H91 blocks
https://github.com/Samsen879/a303656/pull/2693 | head af6f1983e0a9 | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/h91-literal-common-b-label-exclusion/README.md`

```text
# A literal bounded-address exclusion for both H91 full-top blocks

### Full-top exclusion

Let \(h=221\), \(t_H=-D_{576}(38)\), and \(F(T)=T^2+356T+49284\). The shared controller is
\[
C=\left|\operatorname{Nm}_{\mathbb Z[T]/F}
  \bigl(D_{11h}(T)-D_h(t_H)\bigr)\right|.
\]
At any actual full-top \(p^k\), the stated class would give \(y^h=H^h\) on the assigned \(11\)-trace, hence \(p^k\mid C\). The controller has **1,335,826 bits**, and the exact modular gcd is \(\gcd(C,V)=1\). This excludes all 192 primitive \(b\)-labels in that class, for every \(a\), at all depths in both blocks.

The separate factor-free Fourier reader is outside this artifact's replay. The proof includes only the exact controller and its claimed common-address exclusion; the whole-stock rank remains unknown. Cold run: `c++ -O3 probe.cpp -lgmpxx -lgmp -o probe && python3 -B anchor.py | ./probe`; output `1`.
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "full-top common ordinate class",
 "headline": "One exact controller gcd excludes a named class of 192 primitive ordinate labels for every abscissa, phase and depth in both full-top blocks.",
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
   "name": "excluded labels",
   "value": "192"
  },
  {
   "name": "controller width",
   "unit": "bits",
   "value": "1,335,826"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Only the literal bounded-address controller is verified; general Fourier reading and whole-stock rank are open here.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/h91-literal-common-b-label-exclusion/README.md",
   "quote": "The controller has **1,335,826 bits**, and the exact modular gcd is \\(\\gcd(C,V)=1\\). This excludes all 192 primitive \\(b\\)-labels in that class, for every"
  },
  {
   "line": 10,
   "path": "analysis/h91-literal-common-b-label-exclusion/README.md",
   "quote": "This excludes all 192 primitive \\(b\\)-labels in that class, for every \\(a\\), at all depths in both blocks."
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "full-top common ordinate-label exclusion",
 "headline": "An exact unit gcd with the common controller rules out all 192 primitive ordinate labels in the named class, at every original depth in both blocks.",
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
   "name": "controller bit size",
   "value": "1,335,826"
  },
  {
   "name": "excluded primitive labels",
   "value": "192"
  },
  {
   "name": "controller gcd",
   "value": "1"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The shared literal controller certifies exclusion across both blocks. General Fourier reading and full-stock rank are outside the replay.",
 "evidence": [
  {
   "line": 10,
   "path": "analysis/h91-literal-common-b-label-exclusion/README.md",
   "quote": "At any actual full-top \\(p^k\\), the stated class would give \\(y^h=H^h\\) on the assigned \\(11\\)-trace, hence \\(p^k\\mid C\\). The controller has **1,335,826 bits**, and the"
  },
  {
   "line": 12,
   "path": "analysis/h91-literal-common-b-label-exclusion/README.md",
   "quote": "the whole-stock rank remains unknown. Cold run: `c++ -O3 probe.cpp -lgmpxx -lgmp -o probe && python3 -B anchor.py | ./probe`; output `1`."
  }
 ]
}
```

## PR #2709: Exclude one projected H91 stock fibre using four Fricke words
https://github.com/Samsen879/a303656/pull/2709 | head 629ec1ff59af | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/h91-four-signed-fricke-words/README.md`

```text
# Four signed Fricke words for one projected H91 stock fibre

Scope: the two literal assigned-trace blocks with \(m=5,25\), projected fibre \((4,10)\pmod{d/13}\). This certificate does not cover other stock fibres or certify a new global rank bound. It checks the four necessary words on the assigned trace; no additional swapped-trace or catalogue-wide claim is required to use the panel there.

Keep the assigned trace and the original \(x=\alpha^m=H^a,\ y=\beta^{11}=H^b\). In particular, the \(m=5\) calculation uses \(x=\alpha^5\). Each row tests \(ua+vb=c\bmod N/13\), where \(N=9d\).

| \((u,v,c)\) | Exact ninth signatures \((a_9,b_9)\) |
|---|---|
| \((3,-1,2)\) | \((1,1),(4,1),(7,1)\) |
| \((7,-3,-2)\) | \((4,1),(4,4),(4,7)\) |
| \((1,-1,-6)\) | \((1,7),(4,1),(7,4)\) |
| \((2,-1,-2)\) | \((1,4),(4,1),(7,7)\) |

Every row satisfies \(4u+10v=c\), so it holds on the pinned stock part. In the ninth coordinates \(\bigl((a_9-4)/3,(b_9-10)/3\bigr)\), the rows are the four lines through the origin of \(\mathbb F_3^2\). The first three cover the phases \(a+b=2,8\bmod9\), one signature apiece. The fourth covers all of phase \(5\). Removing any row leaves two signatures uncovered by the panel.

A hit forces \(H^{-13c}x^{13u}y^{13v}=1\) through the original cap. The pinned stock pair fixes the relative signs because \(\epsilon\,4u+\eta\,10v=c\) holds only for \(\epsilon=\eta=1\). All eight exact Fricke-norm gcds with the literal signed \(V\) are **1**. The four norm sizes are 314,312, 
```

**pass1**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "projected Fricke stock fibre",
 "headline": "Four necessary signed words cover all nine signatures on the named stock fibre and eight unit gcds remove it from both cap blocks.",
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
   "name": "first projected coordinate",
   "value": "4"
  },
  {
   "name": "second projected coordinate",
   "value": "10"
  },
  {
   "name": "formal completions per phase",
   "value": "432"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The recorded cover command is followed by the C++ norm-panel replay described in the same PR.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "Scope: the two literal assigned-trace blocks with \\(m=5,25\\), projected fibre \\((4,10)\\pmod{d/13}\\). This certificate does not cover other stock fibres or certify a new"
  },
  {
   "line": 14,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "Every row satisfies \\(4u+10v=c\\), so it holds on the pinned stock part. In the ninth coordinates \\(\\bigl((a_9-4)/3,(b_9-10)/3\\bigr)\\), the rows are the four lines"
  },
  {
   "line": 16,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "All eight exact Fricke-norm gcds with the literal signed \\(V\\) are **1**. The four norm sizes are 314,312, 314,312, 942,936, and 314,312 bits"
  }
 ]
}
```

**pass2**
```json
{
 "route": "H91",
 "route_proposal": null,
 "subroute": "H91 four-word Fricke panel",
 "headline": "Four necessary signed Fricke rows exclude one pinned projected stock fibre in both trace blocks at all original phases and lift depths.",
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
   "name": "signed words",
   "value": "four"
  },
  {
   "name": "Fricke norm gcds",
   "value": "eight"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The exact gcds apply to the original assigned trace only; they do not decide other stock fibres.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "Scope: the two literal assigned-trace blocks with \\(m=5,25\\), projected fibre \\((4,10)\\pmod{d/13}\\). This certificate does not cover other stock fibres or certify a new global rank"
  },
  {
   "line": 14,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "Every row satisfies \\(4u+10v=c\\), so it holds on the pinned stock part. In the ninth coordinates \\(\\bigl((a_9-4)/3,(b_9-10)/3\\bigr)\\), the rows are the four lines through the"
  },
  {
   "line": 16,
   "path": "analysis/h91-four-signed-fricke-words/README.md",
   "quote": "A hit forces \\(H^{-13c}x^{13u}y^{13v}=1\\) through the original cap. The pinned stock pair fixes the relative signs because \\(\\epsilon\\,4u+\\eta\\,10v=c\\) holds only for \\(\\epsilon=\\eta=1\\). All eight exact"
  }
 ]
}
```

## PR #2742: Close the full fixed-U signed qp3 j=14 phase with paired replay
https://github.com/Samsen879/a303656/pull/2742 | head 46c51083a61a | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/d13-complete-paired-qp3-j14/README.md`

```text
# Fully replay the original signed low-s qp3 j=14 phase

All 74 native windows match the two independent methods. There are five previously certified empty windows and 69 additional exact exclusions. At this frontier 897 intervals outside the low-s qp3 closed phases still remain. No broader closure is claimed.

Reconstruct the caps ZIP and the cross-phase receipt from [#2691](https://github.com/Samsen879/a303656/pull/2691) and [#2719](https://github.com/Samsen879/a303656/pull/2719). Put both files in the same directory named `parent` below. The two exact hashes are enforced. [#2723](https://github.com/Samsen879/a303656/pull/2723) describes the reference product interface; [#2731](https://github.com/Samsen879/a303656/pull/2731) pins the previous full closure at j=15.

    sha256sum -c SHA256SUMS
    c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 index_selector.cpp -o selector
    timeout 600 python3 -IB verify_qp3_j14_full.py parent ./legacy ./selector --expect qp3_j14_receipt.json

The cold root comparison measured 93.41 seconds for the reference products and 28.93 for the six-rule path, not including shared setup. A separate sealed receipt checks all 1,074,339 terminal addresses and both actual witness controls. Recorded timings are specific to this machine.
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "Low-s qp3 phase 14",
 "headline": "The reference and reduced rule sets agree across every native phase-14 window and exclude all 69 previously open intervals of the phase.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2691,
  2700,
  2719,
  2723
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "total windows",
   "value": "74"
  },
  {
   "name": "new closures",
   "value": "69"
  },
  {
   "name": "distinct terminal addresses",
   "value": "1,074,339"
  },
  {
   "name": "broader intervals remaining",
   "value": "897"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The timing comparison describes one archived machine; the two methods reproduce the exact receipt.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13-complete-paired-qp3-j14/README.md",
   "quote": "All 74 native windows match the two independent methods. There are five previously certified empty windows and 69 additional exact exclusions. At this frontier"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The reference 27-rule and six-rule paths agree on all 74 native windows and 1,074,339 distinct terminal addresses. Five windows were already empty; 69 additional"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "qp3 j=14 full phase closure",
 "headline": "Two exact stock-product traversals agree across all 74 native j=14 windows, closing 69 new windows in the fixed-U signed low-s qp3 phase.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2691,
  2719,
  2723
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "checked native windows",
   "value": "74"
  },
  {
   "name": "new exclusions",
   "value": "69"
  },
  {
   "name": "previously empty windows",
   "value": "five"
  },
  {
   "name": "outstanding other intervals",
   "value": "897"
  },
  {
   "name": "distinct terminal addresses",
   "value": "1,074,339"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Reference and faster rules replay the whole j=14 phase; the separate j=15 closure contextualizes the prior frontier.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13-complete-paired-qp3-j14/README.md",
   "quote": "All 74 native windows match the two independent methods. There are five previously certified empty windows and 69 additional exact exclusions. At this frontier 897"
  },
  {
   "line": 5,
   "path": "analysis/d13-complete-paired-qp3-j14/README.md",
   "quote": "The two exact hashes are enforced."
  },
  {
   "line": 10,
   "path": "analysis/d13-complete-paired-qp3-j14/README.md",
   "quote": "timeout 600 python3 -IB verify_qp3_j14_full.py parent ./legacy ./selector --expect qp3_j14_receipt.json"
  }
 ]
}
```

## PR #2763: Prove a mod-3 twisted ordinary two-square correlation at short gaps
https://github.com/Samsen879/a303656/pull/2763 | head 0460d18d1fe4 | created 2026-12-02 | disputed fields: status

Main document: `analysis/ordinary-mod3-canonical-determinant-twist/PROOF.md`

```text
# An elementary mod-3 twist for canonical two-square correlations

Let \(r(k)=\#\{(x,y)\in\mathbb Z^2:0\le x\le y,\ x^2+y^2=k\}\), with \(r(0)=1\) and \(r(k)=0\) for \(k<0\). Take integer shifts \(s<t=s+2H\) with \(0\le s\), \(H\) odd and \(3\nmid H\). Write \(Y=X-t\ge0\), and let \(j_*\) be the residue modulo \(3\) distinct from \(s,t\). Then
\[
 \sum_{\substack{t\le n\le X\\n\equiv j\bmod3}}r(n-s)r(n-t)
 =\sigma_{-1}(H)Y
 \begin{cases}
 1/24 & j=j_*,\\
 1/96 & j\ne j_*
 \end{cases}
 +O_\epsilon\big((1+Y)^{31/32+\epsilon}\big)
\]
uniformly for \(H\le(1+Y)^{1/8}\), where \(\sigma_{-1}(H)=\sum_{g\mid H}1/g\). For fixed \(H\le H_0\) the error is \(O_{\epsilon,H_0}((1+Y)^{15/16+\epsilon})\). With \(\omega=e^{2\pi i/3}\), the first nonconstant additive twist is consequently
\[
 \sum_{t\le n\le X}\omega^n r(n-s)r(n-t)
 =\frac{\sigma_{-1}(H)}{32}\omega^{j_*}Y
   +O_\epsilon\big((1+Y)^{31/32+\epsilon}\big)
\]
in the growing range. The residue \(j_*\) and phase use the original shifts. The sum over all three classes recovers the familiar unrestricted coefficient \(\sigma_{-1}(H)/16\). The proof below derives the twisted statement directly. [Unrestricted coefficient, Chamizo equation (1.2)](https://doi.org/10.1007/s00009-021-01959-3)

## Exact lattice and determinant reduction

Count signed ordered vectors \(U,V\in\mathbb Z^2\) of squared lengths \(n-s,n-t\). Their difference \(D=U-V\) and sum \(S=U+V\) satisfy \(D\cdot S=2H,\ D\equiv S\bmod2\). The components of \(D\) have the same p
```

**pass1**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "ordinary nonsingular mod-3 twist",
 "headline": "The canonical two-square correlation in a short odd half-gap not divisible by three has a distinguished represented residue with four times the leading mass of either other residue.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPERSEDED",
 "depends_on_prs": [],
 "supersedes": [],
 "superseded_by": [
  2765
 ],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "distinguished local multiplier",
   "value": "/24"
  },
  {
   "name": "other local multiplier",
   "value": "/96"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "#2765 states the same local main term for the entire original scope and proves a wider uniform range.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "The distinguished physical residue has coefficient sigma_{-1}(H)/24 and the other two have /96"
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "H <= (1+Y)^(1/8)"
  }
 ]
}
```

**pass2**
```json
{
 "route": "TRANSFER_DENSITY",
 "route_proposal": null,
 "subroute": "mod-3 canonical pair correlation",
 "headline": "Canonical two-square pair counts have a twisted mod-three main term with distinct coefficients on the distinguished and other residues for short odd half-gaps.",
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
   "name": "distinguished residue coefficient",
   "value": "sigma_{-1}(H)/24"
  },
  {
   "name": "other residue coefficient",
   "value": "/96"
  },
  {
   "name": "gap range",
   "value": "H <= (1+Y)^(1/8)"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The main term is a representation correlation on the canonical quadrant. The exact controls retain both endpoints and the shift-28 multiplicity.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/ordinary-mod3-canonical-determinant-twist/PROOF.md",
   "quote": "Let \\(r(k)=\\#\\{(x,y)\\in\\mathbb Z^2:0\\le x\\le y,\\ x^2+y^2=k\\}\\), with \\(r(0)=1\\) and \\(r(k)=0\\) for \\(k<0\\). Take integer shifts \\(s<t=s+2H\\) with \\(0\\le s\\), \\(H\\) odd and \\(3\\nmid H\\). Write"
  },
  {
   "line": 5,
   "path": "analysis/ordinary-mod3-canonical-determinant-twist/PROOF.md",
   "quote": "\\sum_{\\substack{t\\le n\\le X\\\\n\\equiv j\\bmod3}}r(n-s)r(n-t)"
  },
  {
   "line": 119,
   "path": "analysis/ordinary-mod3-canonical-determinant-twist/PROOF.md",
   "quote": "The controls are exact integer checks of the determinant and lifted congruence reductions, with independent enumeration of signed, canonical and local counts."
  }
 ]
}
```

## PR #2854: Replace the finite divisor-prefix loss by exact joint signed contraction
https://github.com/Samsen879/a303656/pull/2854 | head 9f2b50578a8b | created 2026-12-02 | disputed fields: claim_type

Main document: `analysis/exact-signed-finite-divisor-prefix/PROOF.md`

```text
# Finite signed divisor prefix for the frozen class 8 score

This calculation uses the original integer cuts \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\), with \(X=2^{2048}+3/4\).
Their widths are respectively \(2^{2048}\) and \(2^{2048}+1\).
Let \(\Lambda=\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d\le U\}\) and
\(N=|\Lambda|\), where \(U\) is the upper endpoint of the cut.
Use the original canonical \(r(k)\) with \(0\le a\le b\),
\(a^2+b^2=k\), \(r(0)=1\), and \(r(k)=0\) for \(k<0\).
The phase \(x(\lambda)\) is determined by \(c\bmod4,d\bmod2\)
in the pinned eight-tag order.

The score \(S_D\) is the published \(1-v_xv_y\) with the exact rational
positive weights \(v\) from the pinned certificate. The other contraction
uses \(S_Z=-1\) in every entry, the negative unweighted second moment.
The divisor cutoff \(R=4096\), all kernel numerators and the order
envelopes are the pinned ones. The square-drop lower margin before
finite perturbations is \(0.000031255556441\) to \(0.000031255556442\).
This proof gives a directed finite prefix on both cuts and an audit
of the separate costs used with it.

## Exact joint finite law

The finite convolution uses one of five groups for the base-\(3\)
coordinate (exponent zero or positive exponent classes modulo 4), and
one of three groups for the base-\(5\) coordinate (zero or positive
classes modulo 2). Each of the fifteen resulting endpoint groups
determines both the original phase and the actual residue \(s\bmod120\).
Fo
```

Claim-marker lines:
```text
analysis/exact-signed-finite-divisor-prefix/sources/FINITE_INPUT.md:47: For any distinct equal-shift labels order them by \(c<c'\), so \(d>d'\). The identity \(3^c(3^{c'-c}-1)=5^{d'}(5^{d-d'}-1)\) determines \(c=v_3(5^{d-d'}-1)\) from \(d,d'\). The remaining \(c'\) is unique if it exists. There are at most \(\b
```

**pass1**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "weighted phase exact divisor prefix",
 "headline": "Exact joint signed contraction sharply reduces the finite divisor-prefix loss on both original integer windows while retaining the original label multiplicities.",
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
   "name": "initial-cut prefix loss",
   "value": "<1.553\\cdot10^{-6}"
  },
  {
   "name": "dyadic-cut prefix loss",
   "value": "<3.704\\cdot10^{-7}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "A replacement for the prefix allowance alone. Equal-shift repeats and the signed tail still exceed the available margin; no finite support onset.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Same frozen score and physical integer cuts at X=2^2048+3/4. Prefix upper losses 1.553e-6 and 3.704e-7 versus prior approximately 0.1235. Explicit separate first moment, equal-shift repeat,"
  },
  {
   "line": 214,
   "path": "analysis/exact-signed-finite-divisor-prefix/PROOF.md",
   "quote": "| New directed prefix loss | \\(<1.553\\cdot10^{-6}\\) | \\(<3.704\\cdot10^{-7}\\) |"
  }
 ]
}
```

**pass2**
```json
{
 "route": "CLASS8_Q4",
 "route_proposal": null,
 "subroute": "finite signed divisor prefix",
 "headline": "A joint signed contraction sharply lowers the directed prefix losses on both literal class-8 cuts at the fixed large noninteger endpoint.",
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
   "name": "fixed real endpoint",
   "value": "X=2^2048+3/4"
  },
  {
   "name": "first-cut prefix loss",
   "value": "<1.553\\cdot10^{-6}"
  },
  {
   "name": "second-cut prefix loss",
   "value": "<3.704\\cdot10^{-7}"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The old blanket total-variation prefix allowance is replaced numerically. Equal-shift repeat and signed tail charges still prevent an onset.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/exact-signed-finite-divisor-prefix/PROOF.md",
   "quote": "This calculation uses the original integer cuts \\((0,\\lfloor X\\rfloor]\\) and"
  },
  {
   "line": 214,
   "path": "analysis/exact-signed-finite-divisor-prefix/PROOF.md",
   "quote": "New directed prefix loss | \\(<1.553\\cdot10^{-6}\\) | \\(<3.704\\cdot10^{-7}\\) |"
  }
 ]
}
```

## PR #2930: Lean D13: characterize the original complementary sector and reconstruct its signed row
https://github.com/Samsen879/a303656/pull/2930 | head b050d583c23c | created 2026-12-02 | disputed fields: claim_type

Main document: `analysis/d13-original-complementary-sector/README.md`

```text
# D13 original sign-1 candidate sector and split recovery

This increment isolates the complementary sector for the original fixed-U
D13 j=10 sign-1 row. The pinned mixed-phase proof has H = f[34] f[36] and
places both blocks outside the complementary quotient k. The precise
prime-support condition is `k.Coprime H` when the source writes `t = C*k),
where `C = 3^22610`.

## What Lean checks

The fixed identity is `S = H*(C*originalN)` with
`H.Coprime (C*originalN)`. For any original axis product `d*t = S`,
`native_axis_sector_iff` proves `H divides d` iff `t.Coprime H`.
`native_quotient_sector_iff` gives the equivalent test on k when
`t = C*k` is supplied.

Let `e = d/H`. Given the sector test on t, the mandatory factor
`F divides e`, the original closed physical endpoints, and the full
j=10 sign-1 residue, Lean recovers the row index and the exact split

```text
d = H*(F*rowU i)
t = C*(t/C)
(t/C)*(F*rowU i) = originalN.
```

The inverse-row proof cancels the scale modulo the native step, and
uses the out-of-cut predecessor to handle the lower endpoint. The
signature `e % 96 = 1` follows from the full signed residue and is enough
to invoke the established exact signed quotient lemma. A read-only
Python replay independently reconstructs H and N from the compact
stock, checks the original saved axis product, and recomputes the
j=10 residue 290568067681 and step 334731302496 by the archived simple
root formula. It reads only pinned literal data and source text.

The optional atta
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "D13 complementary sector inverse",
 "headline": "Coprimality with H characterizes the original sector and, with the actual signed residue, mandatory factor and cut, recovers the exact native index and quotient.",
 "claim_type": "CONDITIONAL",
 "conditions": [
  "exact product dt=S and original H coprime stock split",
  "t=C*k for the block interpretation",
  "complementary sector, mandatory factor, true signed residue and physical cut for row reconstruction"
 ],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2871,
  2926
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "signed row residue",
   "value": "290568067681"
  },
  {
   "name": "row step",
   "value": "334731302496"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "MEDIUM",
 "notes": "The sector is not automatic, and the required placement of the complementary top and known factors remains external.",
 "evidence": [
  {
   "line": 13,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "`native_axis_sector_iff` proves `H divides d` iff `t.Coprime H`."
  },
  {
   "line": 17,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "Let `e = d/H`. Given the sector test on t, the mandatory factor"
  },
  {
   "line": 42,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "The requirement `topBlock*knownP divides t/C` is still the complementary"
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean D13 complementary sector",
 "headline": "Lean proves the exact complementary coprimality criterion and recovers the signed native D13 row from the specified sector and physical cut.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2926
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "replayed declarations",
   "value": "13"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The theorem is an implication with exact sector inputs, leaving source allocation, eligibility and native receipts external.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "This increment isolates the complementary sector for the original fixed-U"
  },
  {
   "line": 5,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "places both blocks outside the complementary quotient k. The precise"
  },
  {
   "line": 9,
   "path": "analysis/d13-original-complementary-sector/README.md",
   "quote": "## What Lean checks"
  }
 ]
}
```

## PR #3007: A303656 D13: extend block-33 resumed lanes by 32 tiles
https://github.com/Samsen879/a303656/pull/3007 | head a3d5e0cc6a34 | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/d13_j9_factor33_after3001/README.md`

```text
# Block-33 continuation after #3001

This is a single serial batch capped at 32 degree-8192 tiles for
D13 j=9, key (1,17), block 33. It starts at lane 3, index 469762048,
rotation slot 6, and follows the unchanged order
3, 14, 2, 13, 12, 5, 4, 15. All lane-index intervals are half-open.
The arithmetic cap is 384 MiB per engine and the original outer lease
is 900 seconds. Every sealed primary must match the four exact
degree-4096 tiles formed by interleaving the four residue classes
of its index interval. The pinned engine and receipt checker also
check the literal scalar endpoint products. A nonunit stops the batch.

## Pinned dependencies

- [#2988](https://github.com/Samsen879/a303656/pull/2988) commit
  `23bdadf34e1cb363b71da8996e6250a1bf5afd5d` gives the original signed
  block-33 arithmetic and lane geometry.
- [#2991](https://github.com/Samsen879/a303656/pull/2991) commit
  `fd82b364060fc7088691f68b7b1c86ac1e089604` supplies the six-tile carry-in
  in `analysis/d13_j9_factor33_six_tiles`. Source package SHA-256
  `813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1`.
- The round24 carry-in uses manifest
  `a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb`
  and fold
  `cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571`.
- The immediate [#3001](https://github.com/Samsen879/a303656/pull/3001)
  checkpoint uses manifest
  `cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1`
  and fold
  `0b8d7c53ffbc025756c1ecde0c16
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=9 block-33 factor progression",
 "headline": "Another 32 tiles extend the resumable block-33 cover, with arithmetic retiles and exact omission, duplicate and lease controls.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2988,
  2991,
  2996,
  3001
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "new addresses",
   "value": "2,147,483,648"
  },
  {
   "name": "covered addresses",
   "value": "6,375,342,080"
  },
  {
   "name": "remaining addresses",
   "value": "4,336,486,983"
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
   "quote": "Adds 2,147,483,648 addresses. Exact cumulative fold 6,375,342,080 covered with gcd 1, 4,336,486,983 remain, whole-branch gcd null, next lane 3 index 738,197,504. Worker performed all 160"
  },
  {
   "line": 49,
   "path": "analysis/d13_j9_factor33_after3001/README.md",
   "quote": "python3 -B checkpoint.py fold \"${args[@]}\" --receipts tile-[0-9][0-9].json | cmp fold.json -"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "block-33 finite lane continuation",
 "headline": "Thirty-two more tiles extend exact block-33 coverage while the accumulated covered product remains coprime and the full branch stays open.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  2988,
  2991,
  2996,
  3001
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "new addresses",
   "value": "2,147,483,648"
  },
  {
   "name": "cumulative coverage",
   "value": "6,375,342,080"
  },
  {
   "name": "remaining addresses",
   "value": "4336486983"
  },
  {
   "name": "scheduled tiles",
   "value": "32"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "A reproducible finite coverage increment and checkpoint, with complete-branch gcd undefined while addresses remain.",
 "evidence": [
  {
   "line": 74,
   "path": "analysis/d13_j9_factor33_after3001/README.md",
   "quote": "All 32 scheduled tiles sealed with gcd 1. The 160 engine calls used"
  },
  {
   "line": 78,
   "path": "analysis/d13_j9_factor33_after3001/README.md",
   "quote": "is open, with 4336486983 addresses remaining and a null whole-branch gcd."
  }
 ]
}
```

## PR #3038: A303656 D13: close both (951473) signs with new mod-29 and mod-53 gates
https://github.com/Samsen879/a303656/pull/3038 | head cb142b18c2ef | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/d13_j9_951473_two_gates/README.md`

```text
# Original D13 j=9 signed keys (951473,1) and (951473,17)

Both keys are excluded under the original fixed-U low-s qp3 conditions.
The two new checks leave exactly 6,266 distinct candidates across the
two signs. Their gcds with the authenticated block-31 × block-33 stock
are all 1. The other 47 open signed keys are outside this result.

| Sign | Nine inherited wheel gates | All inherited gates | Also mod 29 | Also mod 53 | Nonunit stock gcds |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 25,121 | 19,960 | 6,812 | 3,091 | 0 |
| 17 | 25,296 | 20,016 | 6,927 | 3,175 | 0 |

## Input and replay

Use the ten compact files listed in [#3021 INPUTS.md](https://github.com/Samsen879/a303656/blob/afce35094cbf8d84491ebf1eda56d9ed6b516f84/analysis/d13_j9_low_s_exact_cover_transfer/INPUTS.md),
plus `scope-replay.py`, `singleton-replay.py`, `signed-route.json` and
`shortlist-replay.py` at the pins and names listed in
[#3035 INPUTS.md](https://github.com/Samsen879/a303656/blob/ede7da1bda819f97ee223f54491f6be134cbf4a0/analysis/d13_j9_next166753_sparse/INPUTS.md).
The `--prior` argument takes the [#3035 receipt](https://github.com/Samsen879/a303656/blob/ede7da1bda819f97ee223f54491f6be134cbf4a0/analysis/d13_j9_next166753_sparse/receipt.json).
All used files are SHA-256 checked. The receiver axes are read from
the already pinned `order-caps.zip` dependency. No new archive is needed.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/inputs --prior /path/to/3035/re
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=9 original low-s signed keys",
 "headline": "The new translated mod-29 and mod-53 gates reduce the two original 951473 sign projections to 6266 mixed-stock checks, all with unit gcd.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3021,
  3035
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "inherited candidates",
   "value": "39,976"
  },
  {
   "name": "stock tests",
   "value": "6,266"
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
   "quote": "Adds exact original quotient-derived necessary square gates at 29 and 53, reducing 39,976 inherited candidates to 6,266 across the two signs. All stock gcds are"
  },
  {
   "line": 27,
   "path": "analysis/d13_j9_951473_two_gates/README.md",
   "quote": "python3 -B replay.py --inputs /path/to/inputs --prior /path/to/3035/receipt.json | cmp receipt.json -"
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 j=9 two signed key exclusions",
 "headline": "Exact original mod-29 and mod-53 gates leave 6266 candidates across two j=9 keys, and unit stock gcds eliminate both signed keys in their native scope.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3021,
  3035
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "post-gate candidates",
   "value": "6,266"
  },
  {
   "name": "additional gate primes",
   "value": "29 and 53"
  },
  {
   "name": "other open signed keys",
   "value": "47"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The arithmetic screens only the last mixed-pair allocations for these signs in j=9. Deeper phase exclusions are separate.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13_j9_951473_two_gates/README.md",
   "quote": "Both keys are excluded under the original fixed-U low-s qp3 conditions."
  },
  {
   "line": 4,
   "path": "analysis/d13_j9_951473_two_gates/README.md",
   "quote": "The two new checks leave exactly 6,266 distinct candidates across the"
  },
  {
   "line": 5,
   "path": "analysis/d13_j9_951473_two_gates/README.md",
   "quote": "two signs. Their gcds with the authenticated block-31 × block-33 stock"
  },
  {
   "line": 6,
   "path": "analysis/d13_j9_951473_two_gates/README.md",
   "quote": "are all 1. The other 47 open signed keys are outside this result."
  }
 ]
}
```

## PR #3110: D13 j=9: retire two more original signed keys with block 31
https://github.com/Samsen879/a303656/pull/3110 | head 39c4e50761ba | created 2026-12-02 | disputed fields: polarity

Main document: `analysis/d13_j9_post3105_stock31/README.md`

```text
# D13 j=9 continuation after #3105

The original signed keys (1649,17) and (3281,1) are excluded.
This leaves 12 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 71 | Through mod 73 | Cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (1649,17) | 1 | 6 | 4 | 22,966 | 10,111 | {31} | 1 |
| (3281,1) | 1 | 19 | 4 | 36,111 | 15,664 | {31} | 1 |

All 25,775 scalar gcds were 1. The inherited bands cover
594,538,091,823 and 298,809,300,035 signed addresses. No new
prime was required.

## One-command product replay

Use the native inputs and prior packages from
[the published #3105 head](https://github.com/Samsen879/a303656/blob/cc79d13c3dc021b696dd9703aecadd17d654f6ac/analysis/d13_j9_original_mod73_stock/README.md).
`--prior-3105` supplies its byte-pinned replay, continuation,
combined receipt and projection digests. The local preflight
is a cross-check for this run and is not a replay dependency.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085 --prior-3091 /path/to/3091 --prior-3094 /
```

**pass1**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "j=9 original low-s signed keys",
 "headline": "Existing gates suffice to retire (1649,17) and (3281,1) after exact signed band reconstruction and verified block-31 unit products.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3105
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "stock tests",
   "value": "25,775"
  },
  {
   "name": "open keys",
   "value": "Twelve"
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
   "quote": "Original keys (1649,17) and (3281,1) require block 31 in their live bands. Independent modular product arithmetic and both signed projections match the exact scalar receipt"
  },
  {
   "line": 27,
   "path": "analysis/d13_j9_post3105_stock31/README.md",
   "quote": "python3 -B replay.py \"$@\" --product-only --verify-dir ."
  }
 ]
}
```

**pass2**
```json
{
 "route": "D13",
 "route_proposal": null,
 "subroute": "D13 j9 stock-31 exclusions",
 "headline": "Block 31 closes two original signed keys in the fixed j9 ledger after 25,775 admitted stock tests, leaving twelve keys open.",
 "claim_type": "FINITE",
 "conditions": [],
 "polarity": "NEGATIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3105
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "stock gcds",
   "value": "25,775"
  },
  {
   "name": "open fixed keys",
   "value": "12"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Extends the original stock test with no new congruence gate; other D13 phases remain outside scope.",
 "evidence": [
  {
   "line": 3,
   "path": "analysis/d13_j9_post3105_stock31/README.md",
   "quote": "The original signed keys (1649,17) and (3281,1) are excluded."
  },
  {
   "line": 4,
   "path": "analysis/d13_j9_post3105_stock31/README.md",
   "quote": "This leaves 12 open keys in the original 74-key scope."
  },
  {
   "line": 11,
   "path": "analysis/d13_j9_post3105_stock31/README.md",
   "quote": "All 25,775 scalar gcds were 1. The inherited bands cover"
  }
 ]
}
```

## PR #3125: Formalize signed closed-window endpoint strip updates in Lean
https://github.com/Samsen879/a303656/pull/3125 | head 53b17e5363dd | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/lean_h91_signed_endpoint_strips/README.md`

```text
# 有符号闭区间端条增量

Lean 4.28.0 Std 平面源码。端条公式固定于 [#3114 的 b2e43d4f7e3d90df5c93cd728c35ff74d59c93f1](https://github.com/Samsen879/a303656/tree/b2e43d4f7e3d90df5c93cd728c35ff74d59c93f1/analysis/h91_frozen_thin_strip_update)。`PROOF.md` SHA-256 为 `6155ad24a71c5d6022087a23918097866fea033655d9ab1b36a721b5b83c2e44`，`h91_thin_strip_update.py` 为 `32a5c323154b502c1fa2ad3adbf52972dd42beb4b7c615c494fca8e50431e4a4`。

## 证明接口

- `difference_mem` 与 `difference_points_nodup` 证明两个闭端条恰好覆盖 `A \ B`，每个地址出现一次。空端条保留为空槽，便于用固定四槽计算。被减窗是倒置区间时，整个被减端条来自原窗。这套公式覆盖不相交、负地址、跨零和共同端点。
- `count_update` 对同一个任意可判定点态谓词 `P : Int → Prop` 给出 `新计数 = 旧计数 + 新增计数 − 移除计数`，差值为有符号整数。`delta_reverse` 证明反向的差值取负。`update_from_counts` 接受一个已认证旧计数和四项独立条带计数。
- `gateAtom` 调用经过核验的商类 floor-count，空条直接给零。不相容的整除条件给零，有效模数为一时无需逆元。在非空、相容的条带上，检查会拒绝错误逆元。`gate_atom_for_predicate` 只要求谓词和同余在当前条带上等价。`gateDelta` 用至多四个原子计算一个同余门的增量，`gate_delta_sound` 和 `gate_delta_reverse` 证明其精确性和反向结果。
- `veto_union_exact` 将候选分成通过集和 veto 并集。重叠地址只在并集里出现一次。

`AffineCycle.lean` 与 `SignedGate.lean` 是上一个签名商类工具中的原样源码，文件哈希写入 `SHA256SUMS`。上一个平面补丁的 SHA-256 为 `fe68f6986b1ce385324a4059bf035918623f3962a6a4c2bda04bd49aa5df243e`。

## 原生有限控制

固定 #3114 的 `ROOT_REPLAY.txt` 记录了将窗口两端同时向右移一格。新增地址 `865571009591549` 命中 823 和 1439 的精确三层壳，两条各命中一次，并集大小为一。离开地址 `-1134428990408452` 在这两个壳之外。内核检查两个条带实际各只有一个地址，并核验两壳模型的差值为 `-1`。`native_endpoint_transfer` 在给定原始谓词对此两点的真值后，将这个差值推广到原始谓词。

原始 H91 面板在这两个端点的完整判定来自固定的重放记录。Pell 轨道、任意条带的原生谓词对应、旧窗总数和 C++ 实现均在此证书的外部。

## 冷复验

在空目录应用补丁后运行。

~~~sh
bash replay.sh
~~~

脚
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "H91 signed endpoint strip updates",
 "headline": "Disjoint add and remove strips give reversible exact count changes across signed closed windows, with four quotient counts sufficient for a single congruence gate.",
 "claim_type": "PROVED",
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
   "name": "quotient count atoms",
   "value": "Four"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "Uses the #3114 formula and a native two-shell guard. Raw orbit valuations and the whole C++ panel remain external.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "the disjoint add/remove strips prove exact reversible count changes."
  },
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "Four checked quotient floor-count atoms suffice for a congruence gate."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean signed closed endpoint strips",
 "headline": "Lean proves exact reversible closed-window count changes for any decidable predicate and reduces congruence updates to four checked quotient floor counts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3114
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "maximum congruence floor-count atoms",
   "value": "四"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The underlying native Pell valuation equivalence and original panel are external to the kernel theorem.",
 "evidence": [
  {
   "line": 8,
   "path": "analysis/lean_h91_signed_endpoint_strips/README.md",
   "quote": "新计数 = 旧计数 + 新增计数 − 移除计数"
  },
  {
   "line": 9,
   "path": "analysis/lean_h91_signed_endpoint_strips/README.md",
   "quote": "证明其精确性和反向结果。"
  }
 ]
}
```

## PR #3130: Prove tied boundary event prefix invariance and extrema attainment in Lean
https://github.com/Samsen879/a303656/pull/3130 | head beb9b7bf9acf | created 2026-12-03 | disputed fields: polarity

Main document: `analysis/lean_h91_batched_endpoint_events/README.md`

```text
# 批量端点事件的 Lean 证书

对应 [#3120 的固定版本 b86c8cc531b9cf5bf3362c2d3719ddb48690bcbc](https://github.com/Samsen879/a303656/tree/b86c8cc531b9cf5bf3362c2d3719ddb48690bcbc/analysis/h91_frozen_batch_boundary_events)。Lean 4.28.0 Std。源码原样复用 #3082 后的 BoundaryEvents.lean，SHA-256 为 408eaecd51ac622c799652044c19efefe7173fa786b49a81dbbd4ea71b350a03。

## 精确接口

- 窗口是闭整数区间 [L+s,R+s]，且 L≤R。事件键 s 对应从 s−1 到 s。若 B 是 0–1 veto 指示函数，通过数的改变量为 B(L+s−1)−B(R+s)。负号属于进入时的 veto，正号属于离开时的 veto。
- ExactMasks 要求每侧物理地址表单独无重复，并在所请求的步上与 B 完全相符。同一物理地址可以分别离开和进入，各保留自己的事件。
- net 对每个键将全部带符号出现求和。keys 恰好收集非零净额键，每键一次，升序排列。batch_scan_prefixes 证明每个记录值等于该键处的完整前缀。prefix_perm 和 batch_scan_perm 证明任意事件排列保留同一前缀及批量扫描。cancel_pair 证明同键的 +d 和 −d 可以同时删去，即使该键还有其他事件。
- window_scan_values 给出扫描值与每个合法整数位移上的值之间的充要对应。window_scan_extrema 给出确切上下界且两者都实际达到。给定内部锚点，left_value_from_anchor 只用锚点前的事件恢复左端值。位移范围写成 [a,a+n]，其中 n 为自然数，涵盖包括单点的所有非空有符号闭整数区间。

这是有限列表模型。它按出现列表检查事件支持，未给出原程序归并的复杂度保证。完整 H91 端点掩码与宽窗锚点仍是外部输入，Lean 不执行原始面板或 Python 扫描。

## 固定控制

原生事件键 −999906 的出去和进来地址分别为 −1000000000999907 和 999999999000094。按固定记录，两点均 veto，已知前值与后值均为 72。Lean 核验两个事件键相同、净额为零、交换顺序仍只记录 [72]。若逐条记录，原顺序虚增到 73，反顺序虚减到 71。另一个完全求值的小模型在 [−2,3] 得到极值 0 和 2，并拒绝遗漏进入地址的掩码。

原生输入 ROOT_REPLAY.txt SHA-256 为 a87be2703faf8cf8a271b3cf116fbb1c98dffaf4d39c54e1bf9b25e79323fee3。固定 PROOF.md 为 2d71c5848095c2170d7f0ea89521792204192b2ab1b831629448a0701fd0dc2d，h91_boundary_event_sweep.py 为 6e37d7e7066c50e607a72ae2a9067f9994a3f44805ecfce4aabce4772af4dd7c。

## 冷复验

在空目录应用补丁，然后运行。

~~~sh
bash replay.sh
~~~

可用 E
```

**pass1**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "H91 tied boundary event batches",
 "headline": "Batching all tied boundary events makes the recorded prefix invariant to inside-batch order and ensures reported extrema occur at legitimate integer shifts.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "NEUTRAL",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3090
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "native tie shift",
   "value": "−999906"
  },
  {
   "name": "spurious intermediates",
   "value": "71/73"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The fixed #3120 control demonstrates the sequential-recording flaw. Full masks and the anchor are external to the generic theorem.",
 "evidence": [
  {
   "line": 0,
   "path": "PR_BODY",
   "quote": "tied-event cancellation before recording, ordering invariance, and legitimate integer-shift extrema."
  }
 ]
}
```

**pass2**
```json
{
 "route": "LEAN",
 "route_proposal": null,
 "subroute": "Lean batched H91 endpoint events",
 "headline": "Lean proves exact tied-event batching, permutation-invariant prefix counts and attained integer-shift extrema for closed windows.",
 "claim_type": "PROVED",
 "conditions": [],
 "polarity": "POSITIVE",
 "status": "SUPPORTING",
 "depends_on_prs": [
  3082,
  3120
 ],
 "supersedes": [],
 "superseded_by": [],
 "duplicate_of": null,
 "drift_ref": null,
 "key_numbers": [
  {
   "name": "literal tied event",
   "value": "−999906"
  },
  {
   "name": "checked declarations",
   "value": "28"
  }
 ],
 "verification": "SELF_CHECK",
 "verification_refs": [],
 "confidence": "HIGH",
 "notes": "The reused event source is accompanied by a formal finite model and a native tied-event control, with full masks and anchors external.",
 "evidence": [
  {
   "line": 9,
   "path": "analysis/lean_h91_batched_endpoint_events/README.md",
   "quote": "- net 对每个键将全部带符号出现求和。keys 恰好收集非零净额键，每键一次，升序排列。batch_scan_prefixes 证明每个记录值等于该键处的完整前缀。prefix_perm 和 batch_scan_perm 证明任意事件排列保留同一前缀及批量扫描。cancel_pair 证明同键的 +d 和 −d 可以同时删去，即使该键还有其他事件。"
  },
  {
   "line": 10,
   "path": "analysis/lean_h91_batched_endpoint_events/README.md",
   "quote": "- window_scan_values 给出扫描值与每个合法整数位移上的值之间的充要对应。window_scan_extrema 给出确切上下界且两者都实际达到。给定内部锚点，left_value_from_anchor 只用锚点前的事件恢复左端值。位移范围写成 [a,a+n]，其中 n 为自然数，涵盖包括单点的所有非空有符号闭整数区间。"
  },
  {
   "line": 16,
   "path": "analysis/lean_h91_batched_endpoint_events/README.md",
   "quote": "若逐条记录，原顺序虚增到 73，反顺序虚减到 71。另一个完全求值的小模型在 [−2,3] 得到极值 0 和 2，并拒绝遗漏进入地址的掩码。"
  }
 ]
}
```

