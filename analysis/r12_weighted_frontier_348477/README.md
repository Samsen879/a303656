# Anchor-weighted re-selection certifies 46 previously frozen congruence rows

This is a distinct low-parent selector on top of [#239](https://github.com/Samsen879/a303656/pull/239), not a larger search on its own. For any fixed phase and any independently assigned row targets, it reselects **one common parent** to avoid the previous infinite family of finite qualified requests, together with the 46 explicit additional rows. The finite prefix through 5,000,000 now has 348,477 jointly admissible rows; 34 remain outside this certificate. The statement gives no exponent height, no simultaneous infinite witness and no pointwise theorem.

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
