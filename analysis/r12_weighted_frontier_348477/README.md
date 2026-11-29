# Anchor-weighted re-selection certifies 48 previously frozen congruence rows

The initial 46-row certificate is retained below as a baseline; the final 48-row certificate uses the exact domain refinements in the final section. This is a distinct low-parent selector on top of [#239](https://github.com/Samsen879/a303656/pull/239), not a larger search on its own. For any fixed phase and any independently assigned row targets, it reselects **one common parent** to avoid the previous infinite family of finite qualified requests, together with the 46 explicit additional rows. The finite prefix through 5,000,000 now has 348,477 jointly admissible rows; 34 remain outside this certificate. The statement gives no exponent height, no simultaneous infinite witness and no pointwise theorem.

### Why the weighted certificate is valid

Let \(D\) be an admissible domain whose only restriction is on \(x\bmod9\). The remaining odd CRT axes factor conditioned on \(D\); the \(3\)-component simply uses its restricted distribution. The four anchor events \(A_q\) for \(q=3,5,11,17\) read disjoint CRT components, and have conditional survival at least \(\beta_q\). Any bad event \(B\) depending on anchor components only in \(S_B\) and having conditional mass at most \(\alpha_B\), has joint mass with all four anchors at most \(\alpha_B\prod_{q\notin S_B}\beta_q^{\rm actual}\). Dividing by the exact joint anchor success probability cancels the unused factors and shows \(\Pr(B\mid D,\cap A_q)\le\alpha_B/\prod_{q\in S_B}\beta_q\). Consequently \(\prod_q\beta_q-\sum_B\alpha_B\prod_{q\notin S_B}\beta_q>0\) is a sufficient test. This uses no independence of bad events. Row 61 and the 5/29 sign event have an exact intersection five times the product of the two marginal masses, as the verifier demonstrates.

For the six physical split candidates, the condition charged is a hit at any binary lift of the odd point. That charge may overcount but makes the required row independent of which binary lift the inherited selector later chooses. Counting targets modulo the physical square uses stamp deduplication, not a sum that would double-count the same coordinate hitting the same target under two lifts. For 5/29 charge simultaneous failure of the two opposite sign choices as one event. Given the target at 5, at most one \(x\)-class modulo 5 and one sign are blocked by it. The other sign then has to hit the target at 29, a true \((203,203)\) odd grid modulo 841. This charges the appropriate event without forbidding an individual sign unnecessarily.

### Exact domains and rounding

There are **28 direct branches** with no \(x\bmod9\) restriction. These are all \(c=0\) phases and the ten \(c=1\) phases with \(d\notin\{0,6,8,9,12,14,15,16\}\).

For each of the other eight phases, take \(r\in\{0,1,2\}\) and \(j\in\{-1,0,\ldots,8\}\), and form
\[
E=\{i\in\{0,\ldots,8\}:i\not\equiv r\bmod3,\quad
i\ne(4+2d)\bmod9,\quad i\ne j\}.
\]
Here \(r\) is the class excluded by row 7, with \(r=0\) used if its target is outside the image. The class \(j\) is excluded by row 19, with \(j=-1\) used if its target is outside the image. For \((c,d,r)=(1,6,0)\), replace the sets for \(j=2,5,8\) by \(\{1,5,8\},\{1,2,7,8\},\{1,2,5\}\), respectively. Deduplication gives 19 domains per phase, hence \(28+8\cdot19=180\). Every branch uses the exact-histogram cutoff 12,000.

With \(T=10^{12}\), a branch starts with \(\lfloor T\prod_q\beta_q\rfloor\). For each bad event \(B\), it subtracts
\[
\left\lceil T\alpha_B\prod_{q\notin S_B}\beta_q\right\rceil
\]
separately. Here \(\alpha_B\) is the conditional atom upper bound and \(S_B\) is the set of anchor coordinates read by that event. This applies to the 5/29 double-sign failure as a single event, with read support \(\{5,7,29\}\). The split-row histograms count each target at most once per odd point over **all** its parity lifts. A strictly positive integer balance certifies survival on one common odd parent, after which the original parity lifts and \(P/Q\)-preserving recovery apply.

### Why the fixed ledger stops at 45, and the refinement reaches 46

Keeping the original six rows, a 46-row set must select forty others. In \((1,6),E=\{1,2,7,8\}\), the forty cheapest choices leave **50,360,805** units of margin. The cheapest replacement costs **141,473,200** additional units. Thus that branch forces a unique 46-row set, exactly the original 45 plus \(1063\). In the original ledger it fails three branches, all at phase \((1,6)\).

I split those three domains on the shared condition \(x\bmod9=4\) and used the complement. Each replacement is a subset of its original domain, so it still avoids the same row-7 and row-19 targets. Neither of the exceptional phases \((1,0),(1,9)\) changes.

| Original domain | Replacement | Old margin | New margin |
|---|---|---:|---:|
| \(\{0,1,3,4\}\) | \(\{0,1,3\}\) | −69,731,153 | 36,376,695,835 |
| \(\{0,1,4,6\}\) | \(\{0,1,6\}\) | −125,683,339 | 34,476,671,605 |
| \(\{1,3,4,6\}\) | \(\{1,3,6\}\) | −56,408,299 | 34,308,415,626 |

The minimum over the **full refined selector** is **50,360,805**. The unchanged \(\{1,2,7,8\}\) branch also excludes 47 within this revised additive ledger when the original six are mandatory. That is a bound on this certificate, while the joint theorem certifies 46. For every fixed phase and any finite set of requests from the existing \(W_2\) scope plus these 46 rows, arbitrary row targets admit one common selected parent and a simultaneous extension. Exponent height remains unbounded by this proof.


### Reproducible replay

Use Python 3.9+ and a C++17 compiler. Start in a writable copy of the [exact #239 directory](https://github.com/Samsen879/a303656/tree/c89bbda84d9a7e1b7b16e2dff4fc7e80ec05e21a/analysis/r12_joint_frontier_348437); run its replay.py once to build base.tsv and catalogue.tsv. Copy weighted.py, split.cpp, refine46.py from this directory beside those files, then run `python3 -B weighted.py` and `python3 -B refine46.py`. This does not download anything. Source and input hashes and root logs are listed in replay_log.txt. Code uses only preexisting numerical proof inputs and raw period/histogram checks, with no optimization solver in the proof.

## Final strengthening: 48 rows and 32 gaps

**An exact \(x\bmod9\) partition certifies 48 rows on one common parent.** Keep the previous 46 and add \(1279\) and \(1747\), whose true axis periods are \((639,71)\) and \((873,97)\). The five-million prefix now has **348,479 jointly certified rows** and **32 gaps**.

### The original tight target branch survives

At phase \((1,6)\), the actual targets \((\nu_7,\nu_{19})=(4,17)\) produce the original domain \(E=\{1,2,7,8\}\). The 48-row ledger on all of \(E\) has margin **−4,276,036,627**. Split on the actual coordinate \(x\bmod9=7\). The other cell, \(D=\{1,2,8\}\), still avoids the **same** row-7 and row-19 targets, and its recomputed margin is **+3,769,878,711**. At \(x\bmod9=1,2,8\), the corresponding label pairs are \((0,15),(6,3),(6,1)\).

This retains the original target branch. It selects a smaller cell inside it. The partition reads the 3-primary coordinate, so the 5/29 double-sign failure count on its odd coordinates is unchanged. Its anchor-weighted charge is recomputed on \(D\), along with every other charge. A positive margin on \(D\) gives positive mass on the original \(E\) after multiplication by \(|D|/|E|=3/4\).

The original full-domain additive ledger cannot certify even 47 here **even if the original six rows are optional**. Its available budget is 21,706,624,879 units, and the 47 cheapest costs among all 80 candidates total 22,915,375,553. The partition overcomes that budget obstruction.

### Full same-parent check

Only five domains change. Margins are integer units with denominator \(10^{12}\).

| Phase | Original \(E\) | Selected subdomain | Old margin | New margin |
|---|---|---|---:|---:|
| \((1,0)\) | \(0,1,3,7\) | \(0,1,3\) | −693,579,680 | 1,090,919,361 |
| \((1,6)\) | \(0,1,3,4\) | \(0,1,3\) | −1,317,511,234 | 34,907,341,458 |
| \((1,6)\) | \(0,1,4,6\) | \(0,1,6\) | −1,432,528,959 | 33,029,094,747 |
| \((1,6)\) | \(1,2,7,8\) | \(1,2,8\) | −4,276,036,627 | 3,769,878,711 |
| \((1,6)\) | \(1,3,4,6\) | \(1,3,6\) | −1,444,919,618 | 32,676,552,491 |

I reran the full 180-branch ledger with those replacements alone. The other 175 rows of the ledger were unchanged. The minimum margin was **627,193,871**, at \((1,0),E=\{1,5,7,8\}\).

For every fixed phase, every finite request in the previously certified \(W_2\) scope plus these 48 rows, and every assignment of row targets, the refined selector produces one parent on which the old binary lifts and \(P/Q\)-preserving recovery apply. The proof supplies no exponent height bound. I have not established that 48 is optimal under further partitions.


Run `python3 -B frontier48.py` after the same weighted inputs are prepared. The source and root replay hashes are in `replay_log.txt`.
