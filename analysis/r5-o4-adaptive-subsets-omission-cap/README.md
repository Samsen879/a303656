I proved a deterministic bound for **moving widths and prime subsets with a bounded omission cost**. In each fixed phase, the resulting good start works for every right endpoint up to \(2X\). I also verified two physical runs showing why the omission condition matters. Every start in those runs has a violating prime subset, while every fixed subset fails somewhere in the run.

### One start for all widths

Fix \(v\ge5\), one phase \(\alpha=73\) or \(181\bmod216\), and a set \(\mathcal Q\) of split primes in \((v,P]\), where \(P\le X^{1/6}(\log X)^{1/8}\). On a literal interval \(I=(z,t]\), write \(S_\alpha(I)\) for its actual \(h_v(m)h_v(m+24)\) mass and
\[
C_{\alpha,\mathcal A}(I)
=\sum_{p\in\mathcal A}\left(I^{(1)}_{p,0}(I)+I^{(1)}_{p,24}(I)
                          -\frac{2S_\alpha(I)}{p+1}\right).
\]
Allow any tested subset \(\mathcal A\subseteq\mathcal Q\) satisfying
\[
\sum_{p\in\mathcal Q\setminus\mathcal A}\frac{2}{p+1}\le d<\tau.
\]
If a start interval \([a,a+L)\subset[X/3,X]\) has
\[
L>C_v X^{2/3}
   \left(1+\frac{\sum_{p\in\mathcal Q}p^{-1/3}}{\tau-d}\right),
\tag{1}
\]
it contains a start \(z_*\) with
\[
C_{\alpha,\mathcal A}((z_*,t])\le\tau S_\alpha((z_*,t])
\qquad
\text{for every }z_*\le t\le2X
\text{ and every allowed }\mathcal A .
\tag{2}
\]
The start can depend on the phase. The subset can depend on the endpoint.

For the full envelope through \(P=X^{1/6}(\log X)^{1/8}\) and \(\tau=(\log X)^{-1/8}\), the length in (1) is \(O_v(X^{7/9}(\log X)^{-19/24})\) when \(d\le\tau/2\). Membership can vary freely in \(\gg\tau\log P\) consecutive top dyadic prime blocks, provided all primes below those blocks remain in the subset. Each such block costs \(O(1/\log P)\) in the omission sum.

**Proof.** The uniform endpoint estimates used here are
\[
S_\alpha((a,t])=c_{\alpha,v}(t-a)+O_v(X^{2/3}),\qquad
|C_{\alpha,\{p\}}((a,t])|\ll_v X^{2/3}p^{-1/3},
\tag{3}
\]
for \(X/3\le a\le t\le2X\), with \(c_{\alpha,v}>0\). For the second estimate, smooth each disk endpoint at hyperbolic radius \(\delta_p=p^{2/3}X^{-1/3}\). The uniform spectral cluster bound on the neighbor cover gives a real-spectrum cost \(O_v(\sqrt X\,\delta_p^{-1/2})\). The constant term cancels against the actual-mass subtraction. The nonconstant exceptional cost \(O_v(X^{39/64}\log X)\) is absorbed uniformly through the stated \(P\), with power margin \(1/576\). The physical boundary strip has length \(O(X\delta_p)\). Substitution \(m+\sigma=pa\) in the positive first insertion gives boundary cost \(O_v(X\delta_p/p)\) by the short-sum theorem. The centered base strip has the same cost after multiplication by \(2/(p+1)\). These costs give the second estimate in (3); the fixed base cover uses \(\delta=X^{-1/3}\). [Petridis–Risager, disk transforms](https://arxiv.org/pdf/1408.5743), [Nair–Tenenbaum, Theorem 1](https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf)

Set \(\kappa=\tau-d\) and maximize the cumulative function
\[
F(t)=C_{\alpha,\mathcal Q}((a,t])-\kappa S_\alpha((a,t])
\]
on \([a,2X]\). The maximum is attained because this is a finite step function. We have \(F(a)=0\); (3) and (1) give \(F(t)<0\) for every \(t\ge a+L\). A maximizer \(z_*\) therefore lies in the start interval. Additivity on the exact half-open intervals gives \(C_{\alpha,\mathcal Q}((z_*,t])\le\kappa S_\alpha((z_*,t])\) for every later endpoint. Finally, each omitted prime removes a nonnegative insertion and returns at most its centering charge \(2S_\alpha/(p+1)\). This proves (2).

If the full envelope through \(P=X^{1/6}(\log X)^{1/8}\) is used and the critical width band has a sufficiently large lower length factor for fixed \(v\), (3) also gives \(S_\alpha\gg_v H\) at this start for every width in that band. The first-insertion identity and [#2295’s entropy inequality](https://github.com/Samsen879/a303656/pull/2295/files) then give the actual distinct-integer Boolean bound \(B_\alpha(z_*,H)\gg_v H/(\log X)^{2\log2}\) for all those widths.

### Physical switching controls

At \(X=10^8\), \(H=215444\), \(v=5\), and threshold \(\tau=1/300\), every real start in each interval below has some nonempty \(\mathcal A\subseteq\{13,17\}\) with \(C_{\alpha,\mathcal A}/S_\alpha>\tau\). Every fixed nonempty subset fails at a start in the same interval, including the full two-prime subset.

| Phase | Start interval | Length | Minimum over starts of the best subset ratio | Minimum Boolean count |
|---|---|---:|---:|---:|
| 73 | \([97342109,97894853)\) | 552,744 | \(11/2814\) | 182 |
| 181 | \([94755185,94974301)\) | 219,116 | \(53/14103\) | 185 |

These finite runs establish a switching obstruction to replacing unrestricted adaptive subsets by a fixed test. They leave the asymptotic every-start question open. The `verify.py` uses both literal endpoints and direct stripped weights.


### Independent replay and scope

Run `python3 -B verify.py`. The exact finite controls were independently checked. The result retains the stated phase, scope and native tests and makes no pointwise conjecture claim.
