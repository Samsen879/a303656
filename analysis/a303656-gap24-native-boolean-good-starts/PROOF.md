# Positive critical-window comparisons and a sign-blind obstruction on native Gap-24 subpools

Use the actual anchor-hit base pool of the residue-zero \(5\)-label regrouping in either phase \(73,181\bmod216\). Retain the primitive high tops
\((Q,u)\equiv(659,656)\bmod1080\), \(0<u<Q\), \(A=Q^2+u^2\in[X/10^6,X/1000]\), and determinant \(Qw-uz=6\). In this sector the norm residues are \(0,1,3\bmod5\) with geometric multiplicities \(2,2,1\). Each true split anchor \(q\in[X^b,2X^b)\), \(\beta/2<b<\beta<1/87\), is kept on its actual hit \(q\mid m(m+24)\). Use the complete positive anchor-hit coefficient \(w_q(A)=-y(q)P_q(A)(1-R_q(A)/q)\). Every native address keeps its actual interval
\[
 I_i=J\cap[m_i-H,m_i)\cap[a_{0,i}+H,\infty),\quad
 a_{0,i}=A_i+36/A_i-12,\quad
 J=[U,V]\subset[X/3,X].
\]
Take \(H=CX^{2/3}\), \(L=1+\log X\), \(W=1+\log L\), \(G=\log\log X\), \(B=H/G\), and \(\Delta=V-U\ge GX^{17/20}\). Normalize time averages with \(dZ/\Delta\).

**Results.** On a fixed positive proportion of the real starts in each such \(J\), the original residue-zero middle-band masses satisfy \(S_h(Z)-4S_m(Z)\ge c\mu^2\), for some fixed \(c>0\) (one may take \(c=1/16\) with the first-mass normalization below). On the same starts, for every fixed \(\eta>0\), the actual Boolean sum of norm pairs in the original phase is \(\gg_\eta H/L^{1+2\log 2+\eta}\). This is a critical-width positive-measure result and is weaker than the desired \(H/\log v\) bound at every start. On the other hand, there are sign-blind selections of genuine rows, with literally unchanged weights and supports, that preserve the same scaled per-anchor first profiles and the fixed signed estimates but put the averaged ratio on opposite sides of \(4\). A common block selection also leaves a positive proportion of starts with no retained witnesses. This supplies a limitation of the stated information for the full signed comparison or an every-start Boolean lower bound.

## 1. A positive comparison on actual real starts

For \(r=0,1,3\) write \(F_r(Z)=\sum_{i:m_i\equiv r(5)} w_i{\bf1}_{I_i}(Z)\). The original norm-resolved first counts give
\[
 \mathbb E_J F_0=2\mu+O(\mu/G),\quad
 \mathbb E_J F_1=2\mu+O(\mu/G),\quad
 \mathbb E_J F_3=\mu+O(\mu/G),\qquad \mu\asymp H/L^2.
\]
Here \(\mu\) is the common first-profile normalization before the multiplicities \(2,2,1\). The absolute positive local second-moment bound gives \(\mathbb E_J F_r^2\ll\mu^2\). In this base pool the latter also follows by Cauchy–Schwarz over the true anchor hits: their unweighted total at each start is \(O(H/L)\) by the one-anchor short count, and the summed \(w_q(A)^2\) over active hits has mean \(O(H/L^3)\). For the second estimate, integrate each true support of length at most \(H\) and use the thick positive weighted count on \(J+[0,H]\) with the square of the native top envelope; one may drop the norm-residue gate for this upper bound. [Original first ratios and edge bounds](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md) · [Positive second moment with square top envelope](../a303656-gap24-local-second-moment/PROOF.md)

At a real start \(Z\), let \(S_r(Z)\) sum \(w_iw_j{\bf1}_{I_i\cap I_j}(Z)\) over ordered distinct physical rows, different anchors, common residue \(r\) and the literal middle separation
\(B<|m_i-m_j|<H-B\). Write \(S_h=S_0+S_1,\ S_m=S_3\). Then \(E_r(Z)=F_r(Z)^2-S_r(Z)\ge0\), and the actual positive edge, same-row, and equal-anchor prunings give \(\mathbb E_J\sum_r E_r\ll\mu^2/G\). On the residue-zero cell the exact \(5\)-regrouping uses \(S_h-4S_m\) with coefficient \(-4/7\) in the coprime correction. [Exact original regrouping](../a303656-gap24-full-five-regrouping/PROOF.md)

Set \(D=F_0+F_1-3F_3\). Its mean is \(\mu+O(\mu/G)\) and \(\mathbb E D^2\ll\mu^2\). The set \(\mathcal A=\{D\ge\mu/2\}\) has normalized measure bounded below by an absolute positive constant of this pool: \(\mathbb E[D{\bf1}_{\mathcal A}]\ge (1/2-o(1))\mu\) and Cauchy–Schwarz applies. On \(\mathcal A\),
\[
 F_0^2+F_1^2-4F_3^2
 \ge \tfrac12(D+3F_3)^2-4F_3^2
 \ge D^2/2\ge\mu^2/8 .
\]
Remove the starts with \(E_0+E_1>\mu^2/16\), whose normalized measure is \(O(1/G)\). On the remaining fixed positive proportion,
\[
        S_h(Z)-4S_m(Z)\ge\mu^2/16,\qquad F_0(Z)+F_1(Z)\ge\mu/2.
 \tag{1}
\]
This uses the actual positive weight profiles and their literal supports. No determinant signs or dense-mask estimate enter the comparison. It controls the original middle-band correction on those starts, while its average over the entire \(J\) may still receive an adverse contribution from the other starts.

## 2. Distinct Boolean values at the same starts

Let \(b(n)\) be the Boolean indicator of representability by two integer squares. On every start in (1), the full original phased Boolean count
\[
 \sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\bmod216}} b(m)b(m+24)
\]
dominates the number of distinct witnessed norms supporting \(F_0+F_1\). To quantify this without conflating anchor labels with distinct values, put \(U_Z(m)=\sum_{i:m_i=m,\ r_i\in\{0,1\}}w_i{\bf1}_{I_i}(Z)\). For any fixed \(t>1\),
\[
     \sum_m U_Z(m)^t\ll_t H W^t L^{\,2^t-3-t}. \tag{2}
\]
Indeed the ordered pair of signed two-square vectors determines its determinant row. For one \(m\) its possible anchors are among \(O_b(1)\) primes dividing \(m(m+24)\). Therefore \(U_Z(m)\ll_b (W/L)r_2(m)r_2(m+24)\). To sum the \(t\)-power keep at least one true anchor by overcounting over \(q\). For either branch \(q\mid m+d\) put \(m+d=qn\), \(d\in\{0,24\}\), and use \(f(qn)\le2f(n)\) for \(f=r_2/4\) at a split prime. The actual real interval becomes one interval of length \(H/q\) in \(n\) at scale \(X/q\), and the two forms are \(n,qn\pm24\).

Apply the corrected short-interval upper-bound theorem of Henriot to \(f^t,f^t\). The forms are primitive distinct linears of height \(O(q)\) and resultant of magnitude \(24\), with no fixed prime divisor of their product. The interval and height satisfy the theorem with \(\alpha=\delta=1/2\) with a power margin. The fixed multiplicative weight is in the required class by \(f\le d\) and the divisor bound for fixed real powers. Away from \(2,3,q\), the two simple roots are disjoint, the sieve factor is \(1-2/\ell\), and the first weighted term is \(2f(\ell)^t/\ell\); the remaining local terms cost \(O_t(\ell^{-2})\). This gives first-order coefficients \(2^{t+1}-2\) at split primes and \(-2\) at inert primes. The logarithmic exponent is \(2^t-2\). At \(2,3,q\) the valuation vectors of largest exponent \(h\) have density at most \(\ell^{-h}\) by primitivity, so their weighted local factors are uniformly bounded. Each divided anchor therefore contributes \(O_t((H/q)L^{2^t-2})\) before the \( (W/L)^t\) factor. Sum over the original anchor dyad to get (2). [Uniform short-sum theorem](https://arxiv.org/pdf/1102.1643) · [Corrected Theorem 5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nair-tenenbaum-uniform-with-respect-to-the-discriminant-erratum.pdf) · [Native fixed-resultant application](../a303656-gap24-anchor-conditioned-directions/PROOF.md#2-the-mate-multiplicity-and-the-divided-anchor)

By Hölder and (1), the number of distinct \(m\)'s is at least
\[
 \left(\frac{(cH/L^2)^t}{C_t H W^t L^{2^t-3-t}}\right)^{1/(t-1)}
 \gg_t
 \frac{H}{W^{\,t/(t-1)}L^{\,1+(2^t-2)/(t-1)}} .
\]
For any \(\eta>0\) choose fixed \(t>1\) close enough to one, and absorb the fixed power of \(W\) into the remaining \(L^\eta\) margin. This proves the stated Boolean lower count on precisely the starts picked in Section 1. The sum is over distinct physical integers, not rows or anchored copies.

## 3. Sign-blind selections of genuine native profiles

The following distinction concerns what the available first counts and determinant-character estimates imply. All selected atoms in this argument are genuine rows of the above pool, with exactly their original coefficients and intervals. Selection depends on their norm, never on a determinant sign.

Fix a small constant \(0<\theta<1\). Partition the physical norm axis into half-open blocks \((tP,(t+1)P]\) with \(P=X^{11/16}\). There are two ways to select a norm in a given residue: use an independent Bernoulli-\(\theta\) variable at each integer norm (norm selection), or the same Bernoulli variable throughout each block (block selection). Keep all native rows and anchor labels of a selected norm. Either choice has the following properties simultaneously for both phases.

1. The selected first counts per anchor and per residue are \(\theta\) times the original first main terms, with the same original error budget on every real thick interval. In fact the discrepancy from \(\theta\) times the actual first count is
\[
       O\left(X^{17/20-1/320}/(qL)\right)
       \tag{3}
\]
with probability \(1-o(1)\), uniformly over the real interval, residue and anchor in the stated region. For a fixed interval combine all independent variables within a block into one bounded independent contribution. The original short positive bound, subdividing a block into \(O(P/H)\) critical windows, bounds each contribution by \(O(PW/(qL))\). There are \(O(X/P)\) blocks. Hoeffding at the threshold (3) gives \(\exp(-c X^{1/160}/W^2)\) up to a constant factor. As the norms are integers, there are only \(O(X^2)\) different interval memberships to test. The union bound gives the claim. The same exact end-strip treatment then applies to the start averages.

2. For the actual averaged middle-band mass \(S_r=\mathbb E_J S_r(Z)\), the selected mass is
\[
    S_r^{\rm norm}=\theta^2 S_r+o(\mu^2),\qquad
    S_r^{\rm block}=\theta S_r+o(\mu^2)
    \tag{4}
\]
with probability \(1-o(1)\). Norm selection uses \(\theta^2\) because middle-band norms are distinct. Within one block both norms are selected together. A nonzero overlap between different blocks requires the physical window to cross a block boundary. The union of those starts inside \(J\) has relative measure \(O(H/P+H/\Delta)\), so from the actual pointwise envelope \(\sup F_r\ll\mu W\) their positive overlap has cost \(o(\mu^2)\). This proves the expectation part of (4). For concentration, changing all choices in one norm block changes the integrated pair mass by at most \(O(\mu^2W^2(P+H)/\Delta)\): only starts whose window meets that block can contribute. The \(O(1+\Delta/P)\) block bundles are independent even for norm selection. The bounded-difference variance bound gives \(O(\mu^4W^4P/\Delta)=o(\mu^4)\), as required. This step uses the literal two atoms and does not randomize the time starts.

3. The proved fixed Legendre estimates remain valid after these selections. A retained label merely multiplies its actual row weight by a fixed vertex selector. It multiplies its entire profile, including its exact centered profile, by the same selector. The source-first bound permits separate source and partner selectors. Its proof applies to these norm residues by retaining each residue as a vertex restriction: the marked-vector annulus, companion multiplicity and private local means do not use the specified residue at \(5\). All the original weight envelopes are preserved. No deterministic sign is used to make the selection.

By the uncut square and the averaged edge bounds, \(S_h=S_0+S_1\asymp\mu^2\) and \(S_m=S_3\asymp\mu^2\) on the full base pool. Choose \(\theta\) small enough in terms of the constants in these two comparisons. Apply block selection to residues \(0,1\) and norm selection to residue \(3\); by (4) the resulting ratio is \(>4\) for large \(X\). Reverse the selections to get ratio \(<4\). A common \(\theta\) works. The uniform first-profile event (3) and the two concentrated pair comparisons have simultaneous probability \(1-o(1)\), so the corresponding deterministic native subpools exist. Both have the same \(\theta\)-scaled first profiles and both obey the fixed signed estimates. Their different averages arise from sign-blind clustering of actual labelled witnesses at the critical window width.

For the pointwise limitation, use a common block selector across all three norm residues. The same concentration of first profiles holds and the same signed estimates remain valid. On every interior unselected block there is a real interval of start length \(P-H\) with \((Z,Z+H]\) entirely inside that block. These starts have no retained witnesses, even though all the scaled native first profiles agree at the stated precision. The proportion of such starts in \(J\) tends to \(1-\theta\) with probability \(1-o(1)\) by concentration of the block choices. This is an obstruction for inference from data stable under the selection, not a claim of missing witnesses in the unthinned pool. The positive measure lower bound (1) and the Boolean lower bound of Section 2 use the actual unthinned pool.

## Replay and pins

Run `python3 -I -B verify.py` for a finite native control in each phase. It constructs both true anchors in each of the three norm residues with genuine two-square legs, keeps original Brun weights, checks the exact quadratic comparison and positive middle-band masses, and verifies both endpoint atoms. It compares the exact equal-first-mass expectations of block and norm selections on those same rows and checks an empty real window for a particular sign-blind block selection. Finite controls verify the arithmetic and selection identities; the positive-proportion statements and limiting selection bounds follow from the proof.

Local source pins

- [Original residue-zero first counts and complete comparison target](../a303656-gap24-residue-zero-ratio-obstruction/PROOF.md)
- [True split anchor multiplicity and short companion moments](../a303656-gap24-anchor-conditioned-directions/PROOF.md)
- [Full private fixed Legendre three-start theorem](../a303656-gap24-full-pivot-audit/PROOF.md) · 78f8fca7ca3cb02a4cd85da7c6a2fe14d0725c70e8bd8367d4c90a0ac781025a
