# Whole-prime thinning of both original order reservoirs

Thinning both order reservoirs moves the whole-window onset to **$X\ge 2^{849\,346\,562}$**. The exact modulus construction and both strict scalers passed.

| Scaler | Strict A303656 exception ceiling in $(X,2X]$ |
|---|---:|
| Physical moment | **9.1042531058236638%** |
| Safe moment | 9.1079074594042704% |

The bound holds for every real $X$ in the stated half-line, with denominator $\lfloor2X\rfloor-\lfloor X\rfloor$. It lowers $\log_2 X_0$ by $171{,}852{,}806$. The preceding $7.5531578997952331\%$ physical ceiling still applies from its later onset $2^{1\,021\,199\,368}$.

### Whole-prime cut and payment

Keep the full lower reservoirs $L_3(25800)$ and $L_5(1500)$. Put
$
D_3=\frac{L_3(27225)}{L_3(25800)},\qquad
D_5=\frac{L_5(10000)}{L_5(1500)},\qquad
D=\operatorname{lcm}(D_3,D_5).
$
Strip from $D$ every prime tower supported on the two lower reservoirs or on $q_{2^{29}}$, and call the resulting integer $R$. The new modulus is $Q'=Q/R$. For each $p\mid R$, its valuation in $D$ is exactly its valuation in $Q$, since $p$ is absent from both lower reservoirs and $q_Z$. Thus the cut removes whole towers.

The exact computation gives $\operatorname{bitlength}(R)=105{,}228{,}126$, so
$
418{,}766{,}659<\log_2 Q'<418{,}766{,}661.
$
Native inert controls exercise both sides of the selection:

| $p$ | $\operatorname{ord}_p3$ | $\operatorname{ord}_p5$ | Outcome |
|---:|---:|---:|---|
| 560232823 | 25878 | 560232822 | Removed by the base-3 band |
| 538421251 | 179473750 | 3625 | Removed by the base-5 band |
| 92993431 | 25810 | 15498905 | Retained by the prime cutoff |

For every removed $p$, write $a=\operatorname{ord}_p3>25800$, $b=\operatorname{ord}_p5>1500$, $m=\max(a,b)$, and $h=[a,b]$. The uniform bound used in the payment is
$
\rho(p)\le \frac1{1501a}+\frac{91}{200a^{7/6}}+\frac3p .
$
For $h\le40\cdot25800$, the adaptive polynomial applies because $h<1501^2$, its active parameter $z$ exceeds 250, and $A/h\le4/(5\cdot29)+40\cdot25800/2^{29}<9/200$. The integrated profile coefficient is at most $(259/50)/(57/5)<91/200$, using $(57/5)^3<1501$. In the larger-$h$ range, the single-coset polynomial on the larger subgroup and the complementary Jacobi estimate give $487/(200(mh)^{2/3})+3/p$ for the nonzero-displacement part. The inequality $(487/200)^6<(91/200)^6(40\cdot25800)$, together with $h\ge m\ge a$, gives the displayed bound. [Adaptive coset proof]

The new conductor set is exactly $d\mid Q,\ d\nmid Q'$. Assign each such conductor to its smallest prime in $R$, and then enlarge each positive charge to all powers and coprime cofactors. The original shared-clock argument bounds each prime’s charge by $C(a)\rho(p)/(p-1)$. Its simpler cofactor envelope
$
C(a)<\frac{891}{3700}(\log a+3)
$
extends to $a>25800$. The enclosing modulus at cofactor layer $j$ has logarithm greater than $a$ and less than $2aj^2$, since $1.099+21056/25800<2$. The same totient bound and layer weights $1/[j(j+1)]$ then give the claimed constant. [Frozen cofactor construction]

For $H=25800$, $T=2^{29}$, and $B_D=36{,}406{,}578+68{,}992{,}162$, a directed bound on the supplement is
$
\frac{B_D}{29(T-1)}\frac{891}{3700}
\left[
13.2\left(\frac1{1501H}+\frac{91}{200\cdot873\cdot160}\right)
+\frac3T\left(29\frac{693148}{10^6}+3\right)
\right].
$
Here $B_D/29$ bounds the number of removed primes, $873^3<H^2$, and $160^2<H$. The first two cofactor terms decrease with $a$; for the third, use $a<p$ and the decrease of $(\log p+3)/p$. Rounding upward adds **70862336433948874** units of $10^{-24}$ to the frozen tail, for a total of **374263035073463325**.

### Physical transfer and the next guard

The full $Q_I'$ is $216\prod_{p\mid Q',\ p\ge7,\ p\equiv3(4)}p$. The signed scan through $Z$, the marked depths at 5 and 17, and the augmented low AP support are retained because all removed primes exceed $2^{29}$. The terminal signed and retained Euler upper sums remain valid for the smaller support. The smooth-prefix bound still subtracts the $q_Z$ contribution, and its base-3 transient uses $L_3(25800)\mid Q'$, changing the reciprocal order bound from $1/27226$ to $1/25801$ in both scalers. The signed scan recomputed its two low payments as `64292381092760` and `41447562212307`. Both physical endpoints remain $X-\sigma,2X-\sigma$, with the original label multiplicities. [Finite-prefix transfer]

The next limiting condition is the **frozen AP guard** $\ell/8192>4\cdot25820+400$, where $\ell=\log_2 X_0$. It requires $\ell>849346560$, and the stated onset leaves $1/4096$ of reserve. The lattice guard for this same $Q'$ already clears $\ell=837533784$. At $\ell=840000000$, for example, the lattice guard passes, but the AP guard misses by $1140.9375$ in its exponent. Under the same AP formula and reserve, that point would require a period bound of at most **25,534 bits**, 286 below the current 25,820. Further modulus thinning alone cannot change this AP guard.



### Reproduce

Use exact #2591 head 4b9b3c246f5b4b3e413cc25006a74cd57d37baf7, and all original transitive pins. Execute `python3 -I -B a303656-stage-L20-ranked/replay_L20_two_reservoirs.py . full hex`. The exact q cutoff calculation uses system GMP. Earlier looser bound; all existing later, tighter bounds remain valid.

The physical coefficient cutoff c>=2^29 is already used by the prior frozen L20 baseline. The changed proof input is only the smooth omitted-conductor order test: if (d,3)=1 and ord_d(3)<=25800, then d divides the protected L3(25800), so a genuinely omitted such d must have ord_d(3)>=25801. The frozen directed smooth-transient estimate therefore takes 1/25801 plus the same finite length term; it does not rely on retention of the upper base-3 tower.
