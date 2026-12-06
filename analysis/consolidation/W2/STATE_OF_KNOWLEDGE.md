# A303656 — State of knowledge

## 1. Sun’s conjecture and exact finite verification

**OPEN.** Zhi-Wei Sun’s OEIS A303656 asks whether every integer $n>1$ admits the representation below. All four variables are nonnegative integers. The frozen record contains finite verification and upper bounds for the proportion of exceptions. Unconditional density one and the assertion for every integer remain open. [#165][p165] · [#3736][p3736] · [#3734][p3734]

$$n=a^2+b^2+3^c+5^d,\qquad a,b,c,d\in\mathbb Z_{\ge0}.$$

Write $\mathcal E$ for the unrepresented integers $n>1$. At a fixed $n$, the active labels are the exponent pairs $(c,d)$ with $3^c+5^d\le n$. The residual $n-3^c-5^d$ must be a sum of two squares. Zero residual is allowed, and two labels can yield the same numerical shift. [#165][p165] · [#3449][p3449]

| ID | Exact finite result | Frozen source and grade |
| --- | --- | --- |
| F01 | The census covers $3\le n\le21{,}000{,}000{,}000$ inclusively. The source’s first test (P1) leaves $2387+13+83=2483$ targets, all with a strict two-axis partner. Raw G1 gcd cap 894, F cap 7858. The separate case $n=2$ has zero residual. | [#165][p165] `FINITE / SELF_CHECK` |
| F02 | On those same 2,483 frozen targets, use positive residuals $r,R$ for the same target, change both axes, and require $1<h<\min(r,R)$. The strict norm-gcd G1 and F minima coincide target by target. Their common sharp cap is 7858. Exactly 19 targets differ from raw capture. | [#175][p175] `FINITE / SELF_CHECK` |

**Evidence base.** The nine packets contain 29 hash-checked files. They cover K04’s report and table, K03c’s gate and statistics, five group READMEs, the detailed summaries of 17 active routes, and the #3736, #3737 and supplementary W3a records. The main snapshot is `21ca85cc4eb2058ea165ceedabeb60425532a54d`, C4 integration is `9e742b82d312027290d4824b9e798146c7418af7`, and the group summaries used `0d2986aa7aeba37d9f40a87f31aae860998838cc`. K03c reports the sole final ledger SHA-256 as `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`. The raw ledger is absent from the packets. [K03c][gate] · [K04][spine] · [#3736][p3736] · [#3737][p3737]

## 2. Established unconditional results

Count each of U01–U22 and C01–C06 once across both editions. A result retains a single ID across cell bounds, onset choices and later appearances in the route table or register. F01–F02 are separate finite records. The grades following each source are its frozen ledger fields. A review card with claim type `NONE` can document a verdict on another source. [K03c][gate] · [K04][spine]

### From the local model to actual integers

| ID | Result and proof input | Source and verification |
| --- | --- | --- |
| U01 | In the shared-exponent squarefree model, each of 36 fixed phases has terminal-zero probability $\le664.964$ ppm, hence $<665$ ppm. The inverse-moment bound is $10769/9040$. | [#166][p166] `PROVED / INDEPENDENT_REPLAY` |
| U02 | The actual shifted Gaussian second moment satisfies $D(X)/(XM^2)\to L=4\sum_{q\ {\rm odd}}\rho(q)/q+24\sum_{4\mid q}\rho(q)/q$. Here $\rho(q)$ is the label-collision probability modulo the full modulus $q$. Both series converge. The limit also holds with the full equal-label diagonal or with distinct numerical labels only. The analytic input is Chamizo (2022), Theorem 1.1. | [#197][p197] `PROVED / REFEREED` |
| U03 | For the weighted count $V_X$, $\mathbb E\lvert V_X-\pi H_{Q(X)}\rvert^2\to0$. The Fourier energy is $L/\pi^2$. Uniform control for $q\le(\log X)^{1/8}$ allows $Q(X)=\operatorname{lcm}(1,\ldots,\max(1,\lfloor\sqrt{\log\log X}\rfloor))$. Indicator approximation would require a further result. | [#208][p208] `PROVED / REFEREED` |
| U04 | Theorem V uses the measure of the model zero set to bound the upper limiting actual exception proportion on its integer closed window. The internal review accepted V with written repairs. The approved packets omit that window’s literal endpoints and denominator. | [#3730][p3730] `INFRA / NONE / SELF_CHECK` |

For the real dyadic window $(X,2X]$, let $N_X=\lfloor2X\rfloor-\lfloor X\rfloor$ and $e(X)=\#(\mathcal E\cap(X,2X])/N_X$ when the denominator is positive. For a fixed $r\bmod216$, restrict the numerator to that class and divide by $N_r$ below to obtain $e_r(X)$ when $N_r>0$. At finite $X$ the weight of that cell is $N_r/N_X$. Each cell has 3,220,063 model addresses. In the tables, 1 ppm is a proportion of $10^{-6}$. [#212][p212] · [#1529][p1529] · [#2091][p2091]

$$N_r=\left\lfloor\frac{2X-r}{216}\right\rfloor-\left\lfloor\frac{X-r}{216}\right\rfloor.$$

### Upper limsups for actual exceptions (ppm)

| ID | Whole window | Each fixed even cell | Each fixed odd cell | Source and grade |
| --- | --- | --- | --- | --- |
| U05 | `≤664.964` | `≤664.964` | `≤664.964` | [#212][p212] `PROVED / REFEREED` |
| U06 | `≤227.803047565269` | `≤230.534015944024` | `≤230.534015944024` | [#238][p238] `PROVED / INDEPENDENT_REPLAY` |
| U07 | `≤226.436847965759` | `≤229.147939726336` | `≤229.147939726336` | [#327][p327] `PROVED / INDEPENDENT_REPLAY` |
| U08 | `<224.201827084073` | `<225.001625411569` | `<226.886806759915` | [#2056][p2056] `PROVED / INDEPENDENT_REPLAY` |
| U09 | `<224.201585006408` | `<225.001345387602` | `<226.886602299471` | [#2059][p2059] `PROVED / SELF_CHECK` |
| U10 | `<224.201493278458` | `<225.001243810654` | `<226.886520398753` | [#2060][p2060] `PROVED / SELF_CHECK` |

U05 gives $\le664964/10^9$ as a proportion. In U05, U02 and U03 combine with residue equidistribution and the Haar mean-square limit to give weak convergence on the same $Q(X)$. Eventually $216\mid Q(X)$. The closed-zero-set inequality gives the upper direction, and U01 supplies the number. U06 uses phase selection with Rosser–Schoenfeld product estimates and Montgomery–Vaughan Brun–Titchmarsh. U07 replaces a linear tail estimate on fully fresh rows by their conditional second moment. U08 applies the all-43 correction once. Its worst even cell is 118 and worst odd cells are 71 and 179. The parity of the winning exponent phase $c+d$ controls the correction. The parity of the integer cell controls which published cap applies. U09 profiles the mod-43 correction by address. U10 retains the joint 43/127 dependence. [#212][p212] · [#238][p238] · [#327][p327] · [#2056][p2056] · [#2059][p2059] · [#2060][p2060]

### Effective bounds for every real $X\ge2^{2^s}$ (ppm)

| ID | Domain or parameter choice | Sufficient $s$ | Strict cap | Source and grade |
| --- | --- | --- | --- | --- |
| U11 | Each fixed even cell | 196 | `<225.001963952546` | [#2057][p2057] `PROVED` |
| ↳ | Each fixed odd cell | 192 | `<226.887155599480` | [#2057][p2057] `PROVED` |
| U12 | Whole window, joint 43/127 | 117 | `<224.202311948323` | [#2091][p2091] `PROVED / SELF_CHECK` |
| ↳ | Whole window, all-43 | 118 | `<224.202356135645` | [#2091][p2091] `PROVED / SELF_CHECK` |
| U13 | Whole window, first choice | 68 | `<224.202340770387` | [#2219][p2219] `PROVED / SELF_CHECK` |
| ↳ | Whole window, second choice | 69 | `<224.202035273588` | [#2219][p2219] `PROVED / SELF_CHECK` |
| U14 | Whole window, enhanced | 64 | `<224.202331699700` | [#2401][p2401] `PROVED / INDEPENDENT_REPLAY` |
| ↳ | Whole window, enhanced | 65 | `<224.202112441697` | [#2401][p2401] `PROVED / INDEPENDENT_REPLAY` |

W3a accepted U07, U08 and both U12 branches with corrections. Each U12 branch pays for both real prefixes on its own reference modulus. U11 has a `PROVED` dependency-graph entry and no spine verification row. The Wave 262 audit belongs to U13. Its $s=68$ cap is wider than the $s=117$ cap and tighter than the $s=118$ cap. Its $s=69$ cap is tighter than both. Both U13 onsets are earlier. In that source $s=67$ is diagnostic. U14 has a separate exact archive replay. These are sufficient onsets for the bounds displayed. [#2057][p2057] · [#2091][p2091] · [#2219][p2219] · [#2401][p2401] · [K03c][gate]

### Local positivity and pointwise scope

| ID | Result in its stated domain | Source and grade |
| --- | --- | --- |
| U15 | A2. The limiting zero set and the union of finite-zero cylinders differ by a Haar-null set. Thus limiting positivity Haar-almost everywhere (POS) is equivalent to $f_q(A)>0$ for every admissible finite modulus and target $(q,A)$ in the native profile (LP). | [#3729][p3729] · [#3737][p3737] `INFRA / NONE / SELF_CHECK` |
| U16 | Theorem A. Every ordinary cover in its domain needs a prime whose half-period satisfies $H_p\ge16384$. | [#50][p50] `PROVED / REFEREED` |
| U17 | Pure $R(146)$, $Q=\varnothing$. In each fixed parity class, any choice of at most 146 inert primes and one target per prime leaves positive Haar measure uncovered. Regular inert primes are allowed in this count. | [#50][p50] `PROVED / REFEREED` · [#3731][p3731] · [#3737][p3737] |
| U18 | P1. A genuine finite zero implies an ordinary cover in at least one parity class. Consequently the ordinary noncovering assertion (N) implies LP. In the pretend model, coverage of both sibling classes of one $\alpha$-parity by the same target vector suffices for a finite zero there. | [#50][p50] `PROVED / REFEREED` · [#3729][p3729] · [#3732][p3732] |
| U19 | Proposition H. For normalized measure $\mu$, $\sum_p\max_z\mu(F_p(z))\ge\sum_p1/p$. The 19,789 inert primes from 7 through 473899 already give a reciprocal sum at least one. Uniform residue weights give a fractional covering. | [#50][p50] `PROVED / REFEREED` · [#3734, Prop. H][propH] |
| U20 | In the native even-exponent profile, for each fixed zero-bit sequence, a zero limit agrees almost everywhere with finite extinction. The survival criterion uses summable first-digit collision variance, and the complete collision-tail estimate supplies summability. | [#1674][p1674] · [#1684][p1684] `PROVED / NONE` |
| U21 | In the two native even-exponent slices, a finite panel with arbitrary ordinary gates and at most 151 active simultaneous-Wieferich gates has positive surviving mass. Extinction would require at least 152 active gates. Sufficiency at 152 is open. | [#1694][p1694] `PROVED / SELF_CHECK` |
| U22 | For every original $n>1$ and each palette of at most two inert primes, some active pair escapes Q4 and those primes. The proof uses 3,124 exact representations for $2\le n\le3125$ and 864 CRT classes from $n=3126$. A third inert prime can still obstruct the survivor. | [#3521][p3521] `PROVED / SELF_CHECK` |

## 3. Conditional results and their hypotheses

| ID | Required hypothesis | Conclusion and evidence |
| --- | --- | --- |
| C01 | At most 22 primes $p\equiv3\bmod4$ satisfy both $3^{p-1}\equiv1\bmod p^2$ and $5^{p-1}\equiv1\bmod p^2$. | C22 finite extinction needs at least 23 such primes. Its maximum replayed budget is $4238011529/4390848000$. A2 and V then give $\#\{n\le X:R(n)=0\}=o(X)$ for the original representation count $R$. The global ceiling is open. [#49][p49] `CONDITIONAL / SELF_CHECK` |
| C02 | Genuine $R(146)$ uses H1 (regular-prime elimination, A2 §8), H2 (regular averaging, C21 Proof §§1–2), typed restoration and the finite computation. The packets omit the full quantified restoration lemma. | A genuine zero $f_q(A)=0$ requires at least 147 distinct native joint-nonregular inert primes $p>3$, each with $p^2\mid q$ for the same $q$. Internal review accepted H1/H2 and restoration. Claude accepted the genuine implication given H1/H2. Sufficiency of the count for extinction remains open. [#50][p50] `PROVED / REFEREED` · [#3731][p3731] · [#3737][p3737] |
| C03 | Let $\mathcal W$ be the set of all native joint-nonregular inert primes $p>3$, $p\equiv3\bmod4$, for bases $3,5$. Assume $\#\mathcal W<147$ globally, using C02. | LP follows, hence POS. V and dyadic halving give natural density zero for $\mathcal E$. The global premise is unproved. This conditional theorem appears in a manuscript whose ledger claim type is NONE. [#3734][p3734] `INFRA / NONE / SELF_CHECK` |
| C04 | Dickson’s prime-tuple conjecture gives simultaneous split-prime values of the 16 admissible deflated linear forms on the progression where 47 negative forms have valuation-one inert-prime obstructions. | Infinitely many of the specified H91 configurations $(16,43)$ at $H=91$. Unconditional occurrence is open. The necessary conditions in #184 alone leave this question open. [#189][p189] `CONDITIONAL / SELF_CHECK` · [#184][p184] |
| C05 | For fixed-$U$ receiver tag `1694572635`, assume original source entry into the positive-trace, negative-lower-root, high-$t$ mixed qp3 chart at phase $j=9$. Retain the original witness-to-exact-quotient conversion, signed tags, authentic-stock $\gcd(e,C)=1$, and archived residual-prime floor `B=296728550909`. | The specified D13 chart contains no candidate under these premises. Its 33 packets cover 74 low-$s$ keys and 12 high-$s$ sectors with 5,000 signed lanes. Source entry remains a premise. #3156 replays the #3153 terminal audit and individual stock gcds within their scope. [#3230][p3230] `CONDITIONAL / SELF_CHECK` · [#3153][p3153] · [#3156][p3156] |
| C06 | Genuine joint-nonregular primes admit one compatible choice of fixed lifts such that every original nonnegative exponent pair has the required valuation-one obstruction. | CRT then gives an arithmetic class of original counterexamples. The implication is recorded and the full-domain witness remains open. [#3732][p3732] `INFRA / NONE / SELF_CHECK` |

## 4. Unresolved implications

**Global positivity.** A genuine finite zero would refute LP and therefore POS. Establishing LP directly would activate A2 and V without a global prime count. Establishing the ceiling in C03 would give LP via C02. A list of 147 qualifying primes would invalidate that sufficient ceiling and leave the existence of a single compatible finite zero undecided. [#3729][p3729] · [#3731][p3731] · [#3734][p3734]

**Covering.** Ordinary ACP fixes one target per inert prime in an exponent class. The native one-class converse to U18 is `UNJUSTIFIED`. It lacks common sibling lifts, fixed odd-prime outputs and a shared 3-primary phase. Proposition H obstructs a measure certificate that would require the sum of separate per-prime maxima to be less than one. Integral compatibility, (N), Y-finite and Y-infinite remain undecided. The N2a classification assumes $t=M$, a lower survivor and coverage by the top primes. The vertical/horizontal classification and 123-row replay retain candidate scope at #3735 (`PROVED / SELF_CHECK`). Independent review, arbitrary lower-family escape and $t>M$ remain open. [#50][p50] · [#3729][p3729] · [#3732][p3732] · [#3735][p3735]

**Reverse transfer and the original integers.** Positive Haar measure of the model zero set supplies no lower bound through the one-way transfer in U04/U05. A reverse integer density theorem remains open. A direct CRT counterexample class would require C06. A density-one theorem would still allow individual exceptions. Neither a proof for every integer nor a certified original counterexample appears in the frozen record. [#212][p212] · [#3732][p3732] · [#3733][p3733] · [#3521][p3521]

## 5. Nineteen frozen research routes

The five groups contain 3,734 ledger rows. Counts below are ledger rows / spine candidates. The group totals are 608/43, 779/7, 923/17, 786/9 and 638/3. Status describes the frozen route. The last column states how far the representative result reaches. All 17 ACTIVE routes have detailed summaries. The two UNCLEAR routes have group-README evidence in this intake. [K03c][stats] · [G1][g1] · [G2][g2] · [G3][g3] · [G4][g4] · [G5][g5]

| Group · route | Status | Rows / spine | Scoped result or evidence limit | Disposition |
| --- | --- | --- | --- | --- |
| G1 · [`TRANSFER_DENSITY`][s-transfer_density] | `ACTIVE` | 402/38 | Reviewed strict actual limsup, U08. [#2056][p2056] `PROVED / INDEPENDENT_REPLAY` | Effective bounds use their own onsets. |
| G1 · [`LOCAL_POSITIVITY`][s-local_positivity] | `ACTIVE` | 93/4 | Pure fixed-parity 146-prime noncovering, U17. [#50][p50] `PROVED / REFEREED` | Genuine restoration and global LP retain C02/G1 scopes. |
| G1 · `EARLY_PHASES` | `UNCLEAR` | 46/0 | Group README gives a seven-root threshold and frozen I7 closure. [G1][g1] | Terminal realization and unrestricted AJT5 remain open. |
| G1 · [`POINTWISE`][s-pointwise] | `ACTIVE` | 67/1 | Exact finite coverage, F01. [#165][p165] `FINITE / SELF_CHECK` | The sole spine entry, #45, bounds the specified recursion’s reach by a density-zero set. |
| G2 · [`PELL_JR`][s-pell_jr] | `ACTIVE` | 178/3 | For $s=3^a+5^b>32$, $15(s-4)(s-32)$ is square exactly at $s=34,52,754$. [#3563][p3563] `PROVED / SELF_CHECK` | Every-modulus JR3 remains open. |
| G2 · [`H91`][s-h91] | `ACTIVE` | 561/4 | For integer $x\ge34$, $33\le H\le90$, $U\ge\lceil35B_{\rm in}/13\rceil$. Failure at $H=91$ requires $(16,43)$, holes $41,44,45$ and $28224\mid t$. [#184][p184] `PROVED / SELF_CHECK` | Infinitude at that height uses C04. |
| G2 · [`N_SERIES`][s-n_series] | `ACTIVE` | 40/0 | All six split-prime pairs excluded for the balanced-opposite N3 assignment, period 7560. [#2158][p2158] `FINITE / INDEPENDENT_REPLAY` | N1 allocation, N3 literal C, N4 signs and N6 seventh remain open. |
| G3 · [`D13`][s-d13] | `ACTIVE` | 387/5 | Two positive original witnesses, tags 1694572635 and 337744603 modulo $2^{32}$, each meeting 49 valuation cells and 42 inert tests. [#2339][p2339] `FINITE / INDEPENDENT_REPLAY` | C05 has separate source-entry conditions. |
| G3 · [`GAP24`][s-gap24] | `ACTIVE` | 174/10 | For fixed $2/3<\theta\le1$, sufficiently large $X$, every $Z\in[X/3,X]$ and $X^\theta\le H\le X$, both determinant-24 phases have lower bound $\gg_\theta H/\log X$. [#2276][p2276] `PROVED / SELF_CHECK` | At critical width only favorable starts are covered. |
| G3 · [`CLASS8_Q4`][s-class8_q4] | `ACTIVE` | 99/2 | For every real $X\ge2^{4096}$, class-8 support exceeds 86.89629375% in both $(0,\lfloor X\rfloor]$ and $(\lfloor X\rfloor,\lfloor2X\rfloor]$. The weighted quotient exceeds the unweighted quotient. [#2981][p2981] `PROVED / INDEPENDENT_REPLAY` | Q4 double-high signed remainder remains open. |
| G3 · [`RANK7`][s-rank7] | `ACTIVE` | 263/0 | The 832-bit auxiliary $M=C-2370^2$ is prime. [#1178][p1178] `PROVED / INDEPENDENT_REPLAY` | Two-square status of literal $C$ is UNKNOWN. |
| G4 · [`PADIC_LIFTS`][s-padic_lifts] | `ACTIVE` | 240/0 | For index 7, twist 1 and $x_1=1$, the 231 fourth-layer parents yield no root modulo $11^{11}$. [#439][p439] `FINITE / SELF_CHECK` | Fixed seed only. |
| G4 · [`BOOLEAN_SIEVE`][s-boolean_sieve] | `ACTIVE` | 295/8 | On slice $4\bmod216$ with common mod-16 support, projection lower bound $\mathcal H/16$ and Selberg upper bound $\pi\mathcal H/32$ differ by factor $\pi/2$. [#553][p553] `PROVED / SELF_CHECK` | Retain the support restriction. |
| G4 · [`ALGEBRAIC`][s-algebraic] | `ACTIVE` | 251/1 | The genus-16 Picard condition is equivalent to realization of one specified rational Kummer class. [#1944][p1944] `PROVED / SELF_CHECK` | Realization remains open. |
| G5 · [`NATIVE_MISC`][s-native_misc] | `ACTIVE` | 294/0 | Counting $0\le u\le v$, $c,d\ge0$ and both shift-28 labels gives $\limsup_{N\to\infty}\log(\max(1,a(N)))\log\log N/\log N=\log2$. [#2710][p2710] `PROVED / SELF_CHECK` | Maximal order of the literal witness count. |
| G5 · `OTHER` | `UNCLEAR` | 18/0 | Group README covers five separate topics, including query optima, information barriers and synthetic results. [G5][g5] | Topic-specific evidence only. |
| G5 · [`LEAN`][s-lean] | `ACTIVE` | 194/3 | Full-matrix returns modulo $y_m$ for $m\ge2$ occur at multiples of $2m$. The fixed native example has least order 23782. [#3678][p3678] `PROVED / SELF_CHECK` | Formal scope is the stated matrix problem. |
| G5 · [`META`][s-meta] | `ACTIVE` | 124/0 | Wave 3 triage records STOP. [#3733][p3733] `INFRA / NONE / NONE` | This is an action decision for that wave. |
| G5 · [`TOOLING`][s-tooling] | `ACTIVE` | 8/0 | The full-label checker accepts 8 examples and rejects 14 adverse variants. [#3449][p3449] `INFRA / NONE / SELF_CHECK` | No full original counterexample is documented. |

### Discrepancies in the route record

G1 preserves #51’s fixed-domain replay of 2 versus reference 47. At #3723, CP-SAT returns UNKNOWN on alpha-line $N=3465$ and on base-2 $N=630,6930$. K04 gives #327 the X5 ref, while the shorter G1 recap names #166, #238, #1529 and #2056. #2056 and #2059 remain spine candidates, although their supersession fields exclude them from the separate frontier. [G1][g1] · [K04][spine] · [#3723][p3723]

G2 records #702’s replay of #213’s nine identities and 47 negative gates, and #2192’s correction of two roots printed in #2172. In D13, #3230 cites an earlier #3209 revision. Receipt equality is reported. Two prose heads in #3236 are only 39 hex digits. #3366 corrects a #3355 fixture exponent. Both proof hashes printed by #3386 disagree with the frozen #3366/#3381 bytes. #2652’s high-tail evidence is in `HIGH-MASK.md`, and #2654 lacks the expected sibling checker. #2430’s corrected radius $X^{-13/6000}$ still misses the stated target. #2373 reports a C++ replay and retains `SELF_CHECK`. [G2][g2] · [G3][g3] · [#3236][p3236]

G4 leaves #346/#598 unresolved. On the same index-1, twist-1, $x_2=1$ rank-zero plane, their fifth-layer counts per parent on two lines are $(p^{13},p^{14})$ and $(p^{14},p^{14})$. #439’s seventh-layer link points to sixth-layer #410. #415 supplies the seventh-layer statement. #2063 has a corrected square-root cutoff. #1944’s supplementary Frobenius counts have producer-environment evidence only. In G5, #2120’s notes omit the #2140 replay named in its refs (52 classes, 276 targets, zero hits). #10/#25 have PR_BODY ledger quotations and separate frozen workflow/test evidence. The three Lean spine entries have nine cross-status edges and retain their ledger grades. [G4][g4] · [G5][g5]

## 6. Verification register for the 79 spine entries

The producer head links to the cited file at that revision. All 79 rows retain `SPINE_CANDIDATE` status. The claim types total 73 `PROVED`, 4 `FINITE` and 2 `CONDITIONAL`. The verification kinds total 61 `SELF_CHECK`, 10 `INDEPENDENT_REPLAY`, 4 `REFEREED` and 4 `NONE`. 14 reference fields contain entries and 65 are empty (—). The two conditional spine rows are #49 and #3230. K03c’s final 88 scoped dependency exceptions, the earlier 85 and the digest-only 687 warnings (599 + 88) belong to distinct validation runs. [K04][spine] · [spine_table][register] · [K03c][gate]

**Review columns.** `ND` means no review of that kind is documented in the approved inputs. `R146` means Claude accepted and reproduced the pure branch and accepted the genuine implication conditional on H1/H2. `ACCEPT` records Claude’s acceptance of #197 or #208. `GIVEN-166` is acceptance of the #212 reduction with #166 as input. `INPUT` indicates use of #166 without a line review. The human flag is ND in every row. W3a’s AI verdict and a numerical replay carry their separately stated scopes. [#3736][p3736] · [#3737][p3737] · [K03c][gate]

| K04 ID | PR · producer head | Route | Claim type | Verification kind | Verification refs | Outside-GPT | Human |
| --- | --- | --- | --- | --- | --- | --- | --- |
|1| [#45 · cae74bb74b3fe4d9af6ba3415e50492b78812b5b][p45] | `POINTWISE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|2| [#49 · 59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82][p49] | `TRANSFER_DENSITY` | `CONDITIONAL` | `SELF_CHECK` | — | ND | ND |
|3| [#50 · 4548059e32dbbec29cc6bf597bea3591698a380c][p50] | `LOCAL_POSITIVITY` | `PROVED` | `REFEREED` | `#3731 wave3 R3`, `#3732 wave3 R4`, `#3737` | R146 | ND |
|4| [#166 · e758a42be8f61cc3ee5091f3ee6e2b04a195aefe][p166] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | INPUT | ND |
|5| [#197 · 9fdecea0dffc32192dba31318407beedea1d32eb][p197] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | ACCEPT | ND |
|6| [#208 · 44bbb5b97bad5ff75649cb48895be9ed92d0f390][p208] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | ACCEPT | ND |
|7| [#212 · 6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60][p212] | `TRANSFER_DENSITY` | `PROVED` | `REFEREED` | `#3730 wave3 R1`, `#3737` | GIVEN-166 | ND |
|8| [#238 · 2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a][p238] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|9| [#326 · d500629173b741501781f839e681b50d8471c9e7][p326] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|10| [#327 · 1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b][p327] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|11| [#553 · d0fe6d7d58254808cf6b1e792a6a8f70dfb93614][p553] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|12| [#661 · f307bfd85f6d8f97173e1b71c0a49a83a0c9c834][p661] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|13| [#769 · 92c2a50c4eb015331ab439a556666e93cc0238c9][p769] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|14| [#1484 · 07fae0785f49e42c7834d71d8e4ace1ab4853c81][p1484] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|15| [#1491 · 8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c][p1491] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|16| [#1529 · dde725a74d7c85258f0a086ea28888298dd135af][p1529] | `TRANSFER_DENSITY` | `FINITE` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|17| [#1548 · 635fd6d6e473fec8aa9da730e89c61599eefafb4][p1548] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|18| [#1629 · f1834f55f37f11fee90d809ce113af5555fb6618][p1629] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#787 Wave 131` | ND | ND |
|19| [#1664 · ac355b91da74bad52030bc287cc7196a08e19565][p1664] | `BOOLEAN_SIEVE` | `PROVED` | `NONE` | — | ND | ND |
|20| [#1674 · d424a6f1c64204019ff4058943373ab21f732656][p1674] | `LOCAL_POSITIVITY` | `PROVED` | `NONE` | — | ND | ND |
|21| [#1684 · 0e4be2b37fc484d6853b79b950c81901f709e3b6][p1684] | `LOCAL_POSITIVITY` | `PROVED` | `NONE` | — | ND | ND |
|22| [#1694 · 78c71d3165aeb4541abe9ff929a88aa732919f1a][p1694] | `LOCAL_POSITIVITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|23| [#1765 · 5b6f9b99106657f50c83059e9fb926ccbf3451c6][p1765] | `TRANSFER_DENSITY` | `PROVED` | `NONE` | — | ND | ND |
|24| [#1771 · da57c8c8020685941bb7dcae6ac63dfabe7453a2][p1771] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|25| [#1819 · 8c3b4a873d7412de90402928f78a08020724ebb0][p1819] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|26| [#1897 · fa852fcda120256ec473d1c5f6ace7622f155da1][p1897] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|27| [#1944 · 6a56d019fded8439dfdb6e48a10f8e3856c00417][p1944] | `ALGEBRAIC` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|28| [#2056 · adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc][p2056] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#3725 wave3 X5` | ND | ND |
|29| [#2059 · 60f7891f82f381e59958a003c8b7a4dad67c67da][p2059] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|30| [#2060 · 33075aeebf44e6392d59cb35d9ada86ae17f3936][p2060] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|31| [#2063 · ade80b3df00823b1f638c37b96dda91706498397][p2063] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|32| [#2091 · 997ba505b28b4379bc48152b0cb01557d4a26d4d][p2091] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|33| [#2111 · aeeab7e11c4711ee9c19a75d4ed8ed5ef94f727a][p2111] | `BOOLEAN_SIEVE` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|34| [#2213 · 279becedc20f4b8b3c21aa1f5827177aedee8070][p2213] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|35| [#2214 · 538f323a0cb45a67421905ebdae3b4b61383e5e6][p2214] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|36| [#2219 · 829974319f71a3ece53c681ed93c103d74a78942][p2219] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|37| [#2276 · e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb][p2276] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|38| [#2284 · 2652960b5d2ea8c730a7632e836ae50dcace2c75][p2284] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|39| [#2339 · 541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24][p2339] | `D13` | `FINITE` | `INDEPENDENT_REPLAY` | `#2416`, `#2427` | ND | ND |
|40| [#2341 · 02375213fdf29c98b6a377e68ec123abc017d367][p2341] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|41| [#2349 · e0e5c24c3a2103f5664ce9d66754c6b117b4c60b][p2349] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|42| [#2401 · 68329d6782048a6c3bcc5ae673f1425a5381cce5][p2401] | `TRANSFER_DENSITY` | `PROVED` | `INDEPENDENT_REPLAY` | `#787 Wave 291 independent exact archive and whole-window replay` | ND | ND |
|43| [#2487 · 714e8cba2162736845f222e4658fcf2a62877618][p2487] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|44| [#2529 · 3954415a46f0db6fdbf4cb9a6152d603aecb6073][p2529] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|45| [#2556 · cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c][p2556] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|46| [#2560 · f325c17cc9fb90c74a129c3ffc346245afd73f85][p2560] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|47| [#2605 · 9424aa427fd11efaf9a12e03e1082d667c40597c][p2605] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|48| [#2646 · 58090ac5fdd5f11a5966d34c7b6c2cc4fc031f1e][p2646] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|49| [#2704 · 9742e40495cdebf8fd8c3569e4ed6daa804570b5][p2704] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|50| [#2748 · 67cb0a88fd9d52148ff432d9dcbb0df08e3117b0][p2748] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|51| [#2752 · 58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac][p2752] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|52| [#2773 · a4e56267fb257f807531df2977ebb01d36592f57][p2773] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|53| [#2784 · 22fa31a1606c3303b36bd6314a504888d1668b92][p2784] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|54| [#2790 · 910235b00ee22e5b9322266679ee0b4531e167ae][p2790] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|55| [#2792 · 26832d368733bf1a9aab811764879591a6e2efd5][p2792] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|56| [#2885 · d6e3bd2c6de7cfe1dd281085f32576d045dcea3d][p2885] | `CLASS8_Q4` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|57| [#2981 · b382c96b921f955832888b1ab9630adcca05c14e][p2981] | `CLASS8_Q4` | `PROVED` | `INDEPENDENT_REPLAY` | `#2985` | ND | ND |
|58| [#3066 · 6d807438f67e87e01c70657f0e652c2429ac0e2e][p3066] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|59| [#3153 · 9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43][p3153] | `D13` | `FINITE` | `INDEPENDENT_REPLAY` | `#3156 (pinned terminal audit and individual stock gcds)` | ND | ND |
|60| [#3164 · 37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6][p3164] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|61| [#3230 · ed8eef6311fb0dd96d3756247f3ff97250f2c59c][p3230] | `D13` | `CONDITIONAL` | `SELF_CHECK` | — | ND | ND |
|62| [#3251 · aaac3249ae5f394900181f35cc8973f78ef464f0][p3251] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|63| [#3285 · d92dd047874722ffc07c0d06e0152343e672473d][p3285] | `D13` | `FINITE` | `SELF_CHECK` | — | ND | ND |
|64| [#3286 · 0589bedbea4f136589ead325322b30aaa39a92a6][p3286] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|65| [#3350 · 3f58ad0bc5b88163a4cce666756dba7e56a90d5a][p3350] | `H91` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|66| [#3355 · b8267c91eb5973d27beb1aac70e60b908d6a74db][p3355] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|67| [#3366 · 19dad4590770741f1e084c2637477cedd0a15218][p3366] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|68| [#3381 · 346505f1d767f72c5d56e10c124d87f16957285b][p3381] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|69| [#3398 · 29a1ab1f97daf05f8bcf342268887bc92ef4c5ab][p3398] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|70| [#3457 · 337cbdaaecc50d16d571f14977f977f8d46f3803][p3457] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|71| [#3536 · 836925fcd701228b11ccfadc9731c90cf5fc2ea4][p3536] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|72| [#3540 · 9a78e5f3399be5d05f06c37ad9ba36d08a96295c][p3540] | `TRANSFER_DENSITY` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|73| [#3563 · 4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60][p3563] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|74| [#3569 · d60451eee997c05a936afb636c46af5f9a0eefb5][p3569] | `PELL_JR` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|75| [#3570 · 10735c66c4be74b6ab104a4b3ae01f8bc9554864][p3570] | `D13` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|76| [#3599 · f11183a12389ff8662b000f7310f55f533f279a4][p3599] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|77| [#3622 · c8d3c85d4701985c003dc958411d345ad4f88966][p3622] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|78| [#3661 · dfb83b9b3512e77bf84b1c21252cd0271922e328][p3661] | `GAP24` | `PROVED` | `SELF_CHECK` | — | ND | ND |
|79| [#3678 · 7e56ff680539c5a088e8c1aba18a5912c332e295][p3678] | `LEAN` | `PROVED` | `SELF_CHECK` | — | ND | ND |

### Recorded reviews, corrections and outstanding provenance

The status at #3736 predates the outside-GPT Claude card at #3737 (2026-12-05). On A2, the report pin is printed only as `ba7f028`. Claude accepted Lemma 8, Theorems 9–12 and Proposition 13 given PS02 Theorem 3, with corrections for the shell indicator and bounded $u$. On pure $R(146)$, Claude reconstructed 5,709 catalogue factors, 4,161 inert orders and $4\times2301=9204$ budgets, and checked 525 prime masses and 805 large class/prime pairs. The worst $K=146$ value was 0.998929394815141 in class 11. At $K=147$, 1.000564596242226 means that this budget failed. The Haar-only budget passed at 29 and failed at 30. These calculations concern model budgets. On #208 and #212 the card also records reproduction of controls and phase/kernel counts. [#3729][p3729] · [#3736][p3736] · [#3737][p3737]

The supplementary W3a card (SHA-256 `ba4e6b69efc0f8413e67e33c76ec607e59061784721f6efc574b4dc0248a162f`) gives `ACCEPT WITH CORRECTIONS` for the #327/#2056 asymptotics and the two #2091 effective whole-window rows. `W3/card.md` was absent. The reported W3a replay checked finite inputs and rational assembly. #166’s inert analytic tail beyond $10^7$ accounts for 97.918385879233% of its **local** 664.964 ppm bound. X5 replayed numerical stages. The infinite tails, spectral estimates and passage from Haar measure to integers depend on the source arguments. [#166][p166] · [#327][p327] · [#2056][p2056] · [#2091][p2091] · [#3725][p3725] · [K03c][gate]

W3a corrects Chamizo (1999), Proposition 2.3, to the denominator $4\pi\sinh^2(\Delta/2)$, and the heat comparison in Chamizo (2022), Lemma 3.1, to $e^{-4}$. With $D_{32}=2^{20\cdot2^{32}}$, the smoothing exponent is exactly $31/32$. The Rosser–Schoenfeld reciprocal uses $1/(1-v)$ for $v=1/(2\log^2 x)$ in Theorem 7. The effective argument uses the explicit Grigor’yan–Noguchi heat kernel, charges the two real prefixes separately, and compares terms on one reference modulus $Q$ in #1548→#2057. Both #2091 branches use coefficient 24 and the #2077 Hermite gap. The whole-window formula has no extra divisor 216. These corrections preserve the published caps and onsets. [#1548][p1548] · [#2057][p2057] · [#2077][p2077] · [#2091][p2091] · [W3a scope][w3ascope]

**Unverified provenance.** W3a lacked the 2020-05-25 LMFDB snapshot and the same-edition Müller (1992), Theorem 6.2. The identities of #2056’s historical program and 68 staged hashes, some #2057 routines and #1548’s separate 896-shift program remain unverified. The recorded R9 Markdown receipt covers 71,398 bytes. A matching prior digest for the 71,927-byte final version is missing. Those figures concern the historical W3a files. [#2056 audit][old2056] · [#1548][p1548] · [#2057][p2057] · [W3a scope][w3ascope]

## 7. Conditions that would change the conclusions

| Gate | Observable condition | Consequence and current status |
| --- | --- | --- |
| G1 | Prove native LP for every admissible finite $(q,A)$, or exhibit one genuine zero. | LP implies POS and then density-one representability via V and dyadic halving. One genuine zero refutes LP and POS. LP is open. [#3729][p3729] · [#3730][p3730] · [#3734][p3734] |
| G2 | Prove $\#\mathcal W<147$ for the full prime set and apply C02 with H1/H2 and typed restoration. | C03 then gives the original exceptions natural density zero. Finding 147 members would refute the ceiling alone. The ceiling is open. [#3731][p3731] · [#3734][p3734] |
| G3 | Establish the global one-target-per-prime noncovering assertion (N). | The forward ACP reduction implies LP. One ordinary cover certifies only its stated covered domain. Global ACP is undecided. [#50][p50] · [#3732][p3732] |
| G4 | Verify common native lifts, fixed odd-prime outputs and shared 3-primary phase at a single admissible target, and certify its finite zero. | This would refute LP. The one-class native converse is unjustified. Same-target sibling sufficiency has pretend-model scope. [#3729][p3729] · [#3732][p3732] |
| G5 | Establish a reverse theorem taking positive Haar measure of the zero set to a specified positive actual integer density, with its window and denominator. | Positive measure of that zero set would then give the stated lower bound on integer density. Reverse transfer is open. [#212][p212] · [#3730][p3730] |
| G6 | Produce the compatible fixed lifts of C06 covering every original exponent pair with a valuation-one obstruction. | An arithmetic class of original counterexamples would follow directly by CRT. The witness is open. [#3732][p3732] |
| G7 | Prove representation for every $n>1$, or certify full active-label exclusion for one original $n>1$. | Either outcome decides the conjecture. A longer verified census extends the finite interval. The pointwise decision is open. [#165][p165] · [#3449][p3449] · [#3521][p3521] |
| G8 | Supply an effective inequality with its own onset, window or cell, integer denominator and certified error terms. | It applies on its stated half-line. W3a reviewed the two whole-window U12 rows. The U08 limsup has no stated onset. [#2056][p2056] · [#2057][p2057] · [#2091][p2091] |
| G9 | Identify a reviewer, immutable source, exact object, premises examined and verdict, or match a missing historical receipt to its precise version. | Only the corresponding review or provenance field gains evidence. Human review is pending. A303656 remains open. [#3736][p3736] · [#3737][p3737] |

[p165]: https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md
[p3736]: https://github.com/Samsen879/a303656/commit/b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa
[p3734]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L119
[p3449]: https://github.com/Samsen879/a303656/blob/b76cb0296e58b87ae2611dd3bc35757bff3e321a/analysis/r8-05-original-menu-certificate-kernel/README.md#L3
[p175]: https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md
[gate]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K03c/GATE_G1.md
[spine]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04/SPINE_REPORT.md
[p3737]: https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md
[p166]: https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md#L3
[p197]: https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md#L7
[p208]: https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L11
[p3730]: https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md
[p212]: https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L3
[p1529]: https://github.com/Samsen879/a303656/blob/dde725a74d7c85258f0a086ea28888298dd135af/analysis/crt-three-row-all-physical-addresses/README.md#L5
[p2091]: https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L3
[p238]: https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md#L3
[p327]: https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L21
[p2056]: https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/README.md#L3
[p2059]: https://github.com/Samsen879/a303656/blob/60f7891f82f381e59958a003c8b7a4dad67c67da/analysis/profiled-mod43-global-224201585006408/README.md#L17
[p2060]: https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md#L7
[p2057]: https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L271-L297
[p2219]: https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md#L3
[p2401]: https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md#L8
[p3729]: https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md
[p50]: https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L41
[p3731]: https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md
[p3732]: https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md
[propH]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L431
[p1674]: https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md#L1
[p1684]: https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md#L3
[p1694]: https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md#L1
[p3521]: https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md
[p49]: https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md#L70
[p189]: https://github.com/Samsen879/a303656/blob/c09169e1401a8aded33403dc857175c9d7a0c657/analysis/r9_h91_negative_crt/README.md
[p184]: https://github.com/Samsen879/a303656/blob/16fede18a64cf24b70648555b2ab71d2f2929e51/analysis/r8_short_window_90_and_gate_91/README.md
[p3230]: https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5
[p3153]: https://github.com/Samsen879/a303656/blob/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys/README.md#L5
[p3156]: https://github.com/Samsen879/a303656/blob/f322c99910898fdacf286f45d6f5dee57e2db255/analysis/wave432-d13-independent-terminal-ledger/AUDIT.md#L5
[p3735]: https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md
[p3733]: https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md
[stats]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K03c/STATS.md
[g1]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/README.md
[g2]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/README.md
[g3]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/README.md
[g4]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/README.md
[g5]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/README.md
[s-transfer_density]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_TRANSFER_DENSITY.md
[s-local_positivity]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_LOCAL_POSITIVITY.md
[s-pointwise]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G1/ROUTE_SUMMARY_POINTWISE.md
[s-pell_jr]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_PELL_JR.md
[p3563]: https://github.com/Samsen879/a303656/blob/4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60/analysis/pell-split-label-full-classification/PROOF.md#L3
[s-h91]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_H91.md
[s-n_series]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G2/ROUTE_SUMMARY_N_SERIES.md
[p2158]: https://github.com/Samsen879/a303656/blob/076f8b201992910ffa1c3770bac71027b09fbcbe/analysis/n3-all-six-opposite-split-support-covers/README.md
[s-d13]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_D13.md
[p2339]: https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5
[s-gap24]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_GAP24.md
[p2276]: https://github.com/Samsen879/a303656/blob/e2909766b4ebc89e1dfbc4ea46c0225ff45d23eb/analysis/web4-o4-gap24-boolean-two-thirds/README.md#L3
[s-class8_q4]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_CLASS8_Q4.md
[p2981]: https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259
[s-rank7]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G3/ROUTE_SUMMARY_RANK7.md
[p1178]: https://github.com/Samsen879/a303656/blob/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/README.md#L3
[s-padic_lifts]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_PADIC_LIFTS.md
[p439]: https://github.com/Samsen879/a303656/blob/26c05f3a53d0671e1f62a639762d2c4968f71d4d/analysis/index7_cubic_jet_closure/README.md#L1
[s-boolean_sieve]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_BOOLEAN_SIEVE.md
[p553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md#L4
[s-algebraic]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G4/ROUTE_SUMMARY_ALGEBRAIC.md
[p1944]: https://github.com/Samsen879/a303656/blob/6a56d019fded8439dfdb6e48a10f8e3856c00417/analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md#L1
[s-native_misc]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_NATIVE_MISC.md
[p2710]: https://github.com/Samsen879/a303656/blob/1f7965b81a53d467d4b0ba72e9b7024e4fd08fed/analysis/ordinary-witness-maximal-order/PROOF.md#L17
[s-lean]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_LEAN.md
[p3678]: https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md#L20
[s-meta]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_META.md
[s-tooling]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04b-G5/ROUTE_SUMMARY_TOOLING.md
[p3723]: https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md
[p3236]: https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97
[register]: https://github.com/Samsen879/a303656/blob/9e742b82d312027290d4824b9e798146c7418af7/analysis/consolidation/K04/spine_table.md
[p45]: https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md#L20
[p326]: https://github.com/Samsen879/a303656/blob/d500629173b741501781f839e681b50d8471c9e7/analysis/research/r12_combined_tail_226779ppm/README.md#L3
[p661]: https://github.com/Samsen879/a303656/blob/f307bfd85f6d8f97173e1b71c0a49a83a0c9c834/analysis/r12-cross-label-absolute-boolean-barrier/proof.md#L1
[p769]: https://github.com/Samsen879/a303656/blob/92c2a50c4eb015331ab439a556666e93cc0238c9/analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md#L3
[p1484]: https://github.com/Samsen879/a303656/blob/07fae0785f49e42c7834d71d8e4ace1ab4853c81/analysis/a303656-zero-event-paid-seven-marker-capacity/README.md#L22
[p1491]: https://github.com/Samsen879/a303656/blob/8fc36471b3d8b48e5e61a4cb7991e8ab696d0a4c/analysis/a303656-zero-event-paid-seven-two-row-capacity/README.md#L3
[p1548]: https://github.com/Samsen879/a303656/blob/635fd6d6e473fec8aa9da730e89c61599eefafb4/analysis/actual-gaussian-shift-effective-raw-moment/README.md#L26
[p1629]: https://github.com/Samsen879/a303656/blob/f1834f55f37f11fee90d809ce113af5555fb6618/analysis/euler-weighted-physical-window-smaller-double-exponential-threshold/README.md#L9
[p1664]: https://github.com/Samsen879/a303656/blob/ac355b91da74bad52030bc287cc7196a08e19565/analysis/analysis/native-complete-local-l2-projection/README.md#L1
[p1765]: https://github.com/Samsen879/a303656/blob/5b6f9b99106657f50c83059e9fb926ccbf3451c6/analysis/analysis/native-all-inert-conductor-spectral-tail/README.md#L3
[p1771]: https://github.com/Samsen879/a303656/blob/da57c8c8020685941bb7dcae6ac63dfabe7453a2/analysis/analysis/moving_first_moment_all_fixed_log_powers/README.md#L1
[p1819]: https://github.com/Samsen879/a303656/blob/8c3b4a873d7412de90402928f78a08020724ebb0/analysis/analysis/native_kappa_one_direction_natural_order/README.md#L15
[p1897]: https://github.com/Samsen879/a303656/blob/fa852fcda120256ec473d1c5f6ace7622f155da1/analysis/analysis/native-sieve-sos-restriction-optimality/README.md#L19
[p2063]: https://github.com/Samsen879/a303656/blob/ade80b3df00823b1f638c37b96dda91706498397/analysis/native-boolean-split-smooth-moving-shift/README.md#L3
[p2111]: https://github.com/Samsen879/a303656/blob/aeeab7e11c4711ee9c19a75d4ed8ed5ef94f727a/analysis/native-pair-selberg-square-level-obstruction/README.md#L13
[p2213]: https://github.com/Samsen879/a303656/blob/279becedc20f4b8b3c21aa1f5827177aedee8070/analysis/native-gap24-boolean-long-window-entrance/README.md#L3
[p2214]: https://github.com/Samsen879/a303656/blob/538f323a0cb45a67421905ebdae3b4b61383e5e6/analysis/actual-weighted-raw-m1-effective-s70/README.md#L3
[p2284]: https://github.com/Samsen879/a303656/blob/2652960b5d2ea8c730a7632e836ae50dcace2c75/analysis/web4-o1-convolution-joint-tail/README.md#L3
[p2341]: https://github.com/Samsen879/a303656/blob/02375213fdf29c98b6a377e68ec123abc017d367/analysis/r5-p4-actual-brun-critical-window-obstruction/README.md#L3
[p2349]: https://github.com/Samsen879/a303656/blob/e0e5c24c3a2103f5664ce9d66754c6b117b4c60b/analysis/r5-p5-native-two-trace-thickening/README.md#L5
[p2487]: https://github.com/Samsen879/a303656/blob/714e8cba2162736845f222e4658fcf2a62877618/analysis/whole-window-deep-power-onset-1/README.md#L3
[p2529]: https://github.com/Samsen879/a303656/blob/3954415a46f0db6fdbf4cb9a6152d603aecb6073/analysis/whole-window-L20-uniform-factor-one/ONE_THEOREM.md#L5
[p2556]: https://github.com/Samsen879/a303656/blob/cf7ba210a0b9397fb3a311e0e6f4c9e3b0d9b95c/analysis/whole-window-L20-actual-lcm-gaps/ORDER_GAP_THEOREM.md#L3
[p2560]: https://github.com/Samsen879/a303656/blob/f325c17cc9fb90c74a129c3ffc346245afd73f85/analysis/l20-weighted-hexagon-joint-order/WEIGHTED_HEXAGON.md#L57
[p2605]: https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md#L5
[p2646]: https://github.com/Samsen879/a303656/blob/58090ac5fdd5f11a5966d34c7b6c2cc4fc031f1e/analysis/l20-adaptive-signed-bonferroni/SIGNED_BONFERRONI_CAP.md#L1
[p2704]: https://github.com/Samsen879/a303656/blob/9742e40495cdebf8fd8c3569e4ed6daa804570b5/analysis/q1-conditional-mod8-bulk-at-79m/README.md#L3
[p2748]: https://github.com/Samsen879/a303656/blob/67cb0a88fd9d52148ff432d9dcbb0df08e3117b0/analysis/ordinary-second-moment-leading-constant/MOMENT.md#L12
[p2752]: https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md#L5
[p2773]: https://github.com/Samsen879/a303656/blob/a4e56267fb257f807531df2977ebb01d36592f57/analysis/ordinary-mod3-even-half-gap-canonical-charts/PROOF.md#L12
[p2784]: https://github.com/Samsen879/a303656/blob/22fa31a1606c3303b36bd6314a504888d1668b92/analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md#L24
[p2790]: https://github.com/Samsen879/a303656/blob/910235b00ee22e5b9322266679ee0b4531e167ae/analysis/individual-ordinary-norm-mod60/PROOF.md#L13
[p2792]: https://github.com/Samsen879/a303656/blob/26832d368733bf1a9aab811764879591a6e2efd5/analysis/aggregate-mod60-ordinary-norm-moments/PROOF.md#L8
[p2885]: https://github.com/Samsen879/a303656/blob/d6e3bd2c6de7cfe1dd281085f32576d045dcea3d/analysis/class8-exact-bit-onset-1402086/PROOF.md#L203
[p3066]: https://github.com/Samsen879/a303656/blob/6d807438f67e87e01c70657f0e652c2429ac0e2e/analysis/gap24_all_nonzero_balanced_bulk/PROOF.md#L5
[p3164]: https://github.com/Samsen879/a303656/blob/37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6/analysis/h91-bounded-oriented-relative-norm/PROOF.md#L3
[p3251]: https://github.com/Samsen879/a303656/blob/aaac3249ae5f394900181f35cc8973f78ef464f0/analysis/gap24-macroscopic-absolute-barrier/PROOF.md#L25
[p3285]: https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md#L13
[p3286]: https://github.com/Samsen879/a303656/blob/0589bedbea4f136589ead325322b30aaa39a92a6/analysis/wave461-s77-joint-head-explicit-improvement/A303656_Wave461_joint_head.txt#L8
[p3350]: https://github.com/Samsen879/a303656/blob/3f58ad0bc5b88163a4cce666756dba7e56a90d5a/analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md#L7
[p3355]: https://github.com/Samsen879/a303656/blob/b8267c91eb5973d27beb1aac70e60b908d6a74db/analysis/a303656-gap24-shorter-good-start-gaps/PROOF.md#L12
[p3366]: https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md#L5
[p3381]: https://github.com/Samsen879/a303656/blob/346505f1d767f72c5d56e10c124d87f16957285b/analysis/a303656-gap24-origin-radius-barrier/PROOF.md#L12
[p3398]: https://github.com/Samsen879/a303656/blob/29a1ab1f97daf05f8bcf342268887bc92ef4c5ab/analysis/r7-04-negative-brun-every-true-window/PROOF.md#L44
[p3457]: https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md#L3
[p3536]: https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md#L85
[p3540]: https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md#L5
[p3569]: https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md#L21
[p3570]: https://github.com/Samsen879/a303656/blob/10735c66c4be74b6ab104a4b3ae01f8bc9554864/analysis/d13-zero-gaussian-descent/README.md#L11
[p3599]: https://github.com/Samsen879/a303656/blob/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification/README.md#L6
[p3622]: https://github.com/Samsen879/a303656/blob/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion/README.md#L7
[p3661]: https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md#L7
[p3725]: https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md
[p2077]: https://github.com/Samsen879/a303656/blob/5f185f872d60bcf0a21708edd9cb3858251b1278/analysis/quadratic-hermite-gap-effective-window-135/README.md#L46-L56
[w3ascope]: https://github.com/Samsen879/a303656/blob/ed00eaa716c576f4b834d33aba66968f378f70da/analysis/consolidation/K05/W3_packet.md#L3-L30
[old2056]: https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md#L17-L35
