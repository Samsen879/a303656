**Jointly flat primes can be treated exactly at finite depth.** Under a convergent reciprocal-sum condition on those primes, the full Euler limit vanishes precisely on paths where a finite prime step has already killed the profile, up to null sets. Thus under that condition there is no additional extinction caused by accumulation of small positive factors. I do not have the reciprocal-sum condition or a full-fiber extinction address for the native chart.

### The exact exceptional step

Keep the native chart \(c=10+Lx,\ d=8+Ly\), \(L=2940465204810\), the fixed visible fiber, and the initial repairs at \(43,59,127\). Expose the other omitted inert primes in increasing order. For a fresh \(p\), define
\[
r_p=\min_{b=3,5}v_p\!\left(b^{L(p-1)}-1\right).
\]
The exceptional set is \(\mathcal E=\{p:r_p\ge2\}\). In this chart every fresh \(p\) is coprime to \(L\), so this is exactly joint flatness for the two Fermat quotients.

While \(H_{p-}>0\), let \(\nu_p\) be the posterior distribution of the shift modulo \(p^{r_p}\) after the preceding reads. The preceding clocks have no \(p\)-primary part. Fixing the tame reads, a private digit on an axis attaining \(r_p\) makes the shift uniform on its coset modulo \(p^{r_p}\), including all higher digits. This follows from the fact that a \(p\)-adic unit congruent to \(1\) at exact depth \(r_p\) generates \(1+p^{r_p}\mathbb Z_p\) under \(p\)-adic powering.

Consequently the multiplier \(H_p/H_{p-}\) is exactly the \(\nu_p\)-average of the following rule for each shift residue \(s\):

| Physical read relative to \(s\) | Multiplier |
|---|---:|
| Exact even valuation below \(r_p\) | \(1+1/p\) |
| Exact odd valuation below \(r_p\) | \(0\) |
| Match modulo \(p^{r_p}\), with \(r_p\) even | \(1\) |
| Match modulo \(p^{r_p}\), with \(r_p\) odd | \(1/p\) |

This characterizes extinction: every shift residue in the posterior support must give an odd valuation **strictly below** \(r_p\). A nonconstant shift read modulo \(p\) already prevents extinction at that step. A nontrivial tame exponent coordinate that remains free after the earlier reads suffices to give that variation.

At the first flat depth \(r_p=2\), the criterion is especially simple. If the posterior occupies more than one shift residue modulo \(p\), there is no extinction. If it occupies one residue modulo \(p\) and exactly \(b\) of its lifts modulo \(p^2\), the conditional extinction probability is exactly \((p-b)/p^2\). Higher private digits can repair a match at depth two. They cannot repair a mismatch of valuation one.

### Finite extinction versus a zero limit

Every fixed finite projection has an exact finite residue description, including any flat primes it contains. For the finite omitted prime set \(S\), take \(D\) divisible by the visible index clocks and both tame orders at every \(p\in S\). Within each exponent pair modulo \(D\), the remaining \(p\)-primary digits are independent across \(p\), and the shift is uniform on a coset modulo \(p^{r_p+v_p(D)}\). Thus the projected profile depends only on these bounded physical depths. On every address where it is positive, it is at least
\[
D^{-2}\prod_{p\in S}p^{-1}.
\]
One surviving cylinder suffices for this bound. In particular, finite extinction is an exact finite certificate, and a positive prefix has a strictly positive minimum over its addresses.

Suppose now that \(\sum_{p\in\mathcal E}1/p<\infty\). At any prime let \(m_p(t)\) be the posterior shift mass modulo \(p\). Even at a flat prime, the unmatched shifts give
\[
H_p/H_{p-}\ \ge\ (1+1/p)(1-m_p(n_p\bmod p)).
\]
Define a dangerous flat step by \(H_{p-}>0\) and \(m_p(n_p\bmod p)>1/2\). Its conditional probability is at most \(1/p\), since at most one residue can have that mass. Outside these steps, flat primes satisfy the same bounded mild-log-loss estimate used in the good-prime block proof.

Fix a cutoff \(B\). The chance of a dangerous flat step after \(B\) is at most \(\sum_{p>B,\ p\in\mathcal E}1/p\). On the complement, start the empty-block proof with the finite positive floor for \(H_B\). Count large steps only at good primes and treat the other steps as mild. The full-profile \(L^2\) tail still applies because its pair kernel includes flat primes. The resulting bound, for small \(u\), is
\[
\Pr(H_\infty\le u)
\le \Pr(H_B=0)
 +\sum_{\substack{p>B\\p\in\mathcal E}}\frac1p
 +O_B\!\left(
 \exp\!\left[-c\left(
 \frac{\log\log(1/u)}{\log\log\log(1/u)}
 \right)^{2/3}\right]\right).
\]
The same argument works if the actual dangerous-step probabilities are summable, which is weaker than reciprocal summability. Taking \(u\downarrow0\) and then \(B\to\infty\) proves the claimed equivalence of a zero limit and finite extinction under either condition.

### Exact native controls

At \(20771\), the \(5\)-axis really is flat to depth two, but the \(3\)-axis is not, so this is a positive control for using either axis. At \(23\), imposing an extra \(23\)-index restriction on both axes gives a native subfiber constant modulo \(23^2\) with nontrivial variation modulo \(23^3\). A target one \(23\)-digit away kills that whole subfiber, even though higher digits still vary. This is a countercontrol for the depth gate, scoped to the restricted subfiber.

Run `python3 verify.py` for the native finite controls.

The unresolved arithmetic input is now narrower: control the frequency of dangerous jointly flat steps, or exclude their exact finite extinction configurations using their tame orders and posterior supports. This concerns the Euler conditional-mean profile. The raw true-pair excess on physical intervals remains a separate problem.
