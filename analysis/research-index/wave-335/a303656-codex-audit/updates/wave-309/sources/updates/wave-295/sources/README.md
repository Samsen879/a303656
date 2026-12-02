# Actual shared inert posterior target averaging for s62/s63

The new signed charge retains the original phase, chooser and target law and pays the same collision on common clocks. Exact root replays of both order-group budgets, literal s62 tail and both marked window scalar allocations give:

| Onset | Safe K42<2/3 | Independently certified literal K42<.277 |
|---:|---:|---:|
| s62 | 224.202763260644 ppm | **224.202660650116 ppm** |
| s63 | 224.202340482210 ppm | **224.202269980891 ppm** |

Each cap is strict above its own real onset X≥2^(2^s) and retains the exact floor denominator and both physical shifted endpoints. s62 is still looser than s63 on this method. This is a sharper comparison at existing onsets; it does not supersede the distinct s57 earlier tradeoff or establish the pointwise conjecture.

### Averaging the actual posterior

Fix the old history through \(Y=35801\), including the actual selected phase. Let
\[
U_0=\prod_{\substack{7\le q\le Y\\q\equiv3\ (4)}}\frac q{q-1},
\qquad V_p=\prod_{\substack{Y<q<p\\q\mid Q_I}}\frac q{q-1}.
\]
For two exponent addresses \(e,e'\) in that phase, average their joint survival over the intervening target coordinates. For \(q\), the survival probability is \((q-1)/q\) if their labels agree and \((q-2)/q\) otherwise. With the posterior normalization included, the exact factor for all these coordinates is
\[
U_0^2V_p\prod_{Y<q<p}
\left[\frac{q-2}{q-1}
\left(1+\frac{1_{\{L_q(e)=L_q(e')\}}}{q-2}\right)\right],
\]
where the product uses the actual inert target set. The two old survival masks are still present. Bounding them by one and dropping the product gives \(U_0^2V_p\,\rho_\phi(p)\) for the averaged squared posterior mass at \(p\). The original clipping weight is measurable in the fixed old history. Thus the inequality can be applied before integrating the correlated \(\kappa,S_Y\) moments. The exponent addresses retain the same shared clocks throughout. [Q1 posterior variance and moment input](https://github.com/Samsen879/a303656/pull/2401)

Since \(U_0V_p\le\sqrt{(3/5)\log p}\), each old Q1 cap \(C_j\) can first be replaced by
\[
A_j=C_j\min\left(1,\frac{U_0}{\sqrt{(3/5)j\log2}}\right).
\]
The actual product has 1,913 factors and \(2.484485958<U_0<2.484485959\).

### A further saving from shared orders

The product above can be retained on a genuine prime set. For \(Y<q\le2^b\), \(q\equiv3\bmod4\), choose the largest prime factor \(r\) of \(\operatorname{ord}_q9\) and group the primes by \(r\). Write \(D_r=\prod_{q\text{ in group }r}(q-2)/(q-1)\). For any anchor \(2^b<p\le2^{50}\), conditioning on its real collision and then fixing the other three exponent addresses leaves one base-9 read. If \(r\nmid p-1\), the residual order for any selected cofactor containing a prime from that group is divisible by \(r\). Distinct such \(r\) multiply in this residual order. Expanding the positive product and applying this conditional bound gives a factor at most
\[
\prod_{r\nmid p-1}\left[D_r+\frac{1-D_r}{r}\right].
\]
A group with \(r\mid p-1\) costs at most one. This is a clock bound on the joint collision. It uses no independence among its labels.

Put \(s_r=(1-1/r)(1-D_r)\). The shared groups use a budget \(\sum_{r\mid p-1}\lfloor\log_2r\rfloor\le49\). Exact integer knapsack with outward rounding bounds their total \(s_r\). The resulting positive lower bound \(v\) on the unavailable mass gives the upper factor \((1+v+v^2/2)^{-1}\).

| Last possible \(q\) | Genuine primes used | Order groups | Upper factor |
|---:|---:|---:|---:|
| \(2^{20}\) | 39158 | 10932 | \(877845847/10^9\) |
| \(2^{24}\) | 537193 | 122724 | \(803457356/10^9\) |

For the signed bands use \(g_j\) from the first row for \(20\le j<24\), and from the second row thereafter. Replace the posterior cap by
\[
g_jA_j+(1-g_j)A_{50}.
\]
This pays the improvement through the **actual** \(2^{50}\) boundary and keeps the remainder beyond it. The old cap minimum, split-5/17 factors, and both transient payments then apply as before.

### Exact window receipts and the obstruction

For \(s=62\) I used the existing feasible family point \(Z=2^{60}, H_3=32768^2,H_5=17947^2\). The directed hybrid tail has component ceilings \((91863,1376811663,30011302,46763647,5257810)\) at scale \(10^{24}\) and complete ceiling **1458936283**. This is the earlier hybrid evaluator at that tuple with \(L_Z=60L_2\). The diagonal coefficient remains 7.

| Onset | Moment input | Signed ticks | Total payment ticks | Strict cap in ppm |
|---:|---|---:|---:|---:|
| \(s=62\) | \(K_{42}<2/3\) | 780271135 | 1178254234 | **224.202763260644** |
| \(s=63\) | \(K_{42}<2/3\) | 527853015 | 755475800 | **224.202340482210** |
| \(s=62\) | \(K_{42}<.277\) | 677660607 | 1075643706 | 224.202660650116 |
| \(s=63\) | \(K_{42}<.277\) | 457351696 | 684974481 | 224.202269980891 |

The tighter rows use the separate Q1 physical moment. With \(B_Q=0\) at the same \(s=62\) point, the payments are still **976697880** and **874087352** for the safe and tighter moments. Both exceed even the previous safe \(s=63\) payment of \(790277924\). Thus improving just the raw tail cannot match that cap on this ledger. This restriction concerns these fixed parameters and payments.

The scalers keep the genuine \(Q,Q_I\), the frozen phase and physical chooser, both shifted evaluations \(X-\sigma,2X-\sigma\), and the final \(\lfloor2X\rfloor-\lfloor X\rfloor\). They agree on all seven outward row ceilings. [Wave 290 physical transfer](https://github.com/Samsen879/a303656/pull/2396) · [Pinned posterior cap table](https://github.com/Samsen879/a303656/pull/2401)



## Reproduce
Run `python3 -B group.py`, `python3 -B s62_tail.py`, and `python3 -B window.py wave290/window.py posterior.json`. Group arithmetic uses exact rational overlap discounts and a directed integer knapsack; lower and upper rounding are separated. Verified source Q1's literal moment is the same exact physical instance certified in Wave 291 and linked [#2401](https://github.com/Samsen879/a303656/pull/2401).