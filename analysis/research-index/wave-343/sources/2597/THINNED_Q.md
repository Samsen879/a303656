# Retain the protected L20 support and omit entire upper-base-five towers

Removing whole prime towers from the upper base-5 reservoir gives a new whole-window bound. For **every real $X\ge 2^{1\,021\,199\,368}$**, both strict scalers passed with denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.

| Scaler | Strict exception ceiling |
|---|---:|
| Physical moment | **7.5531578997952331%** |
| Safe moment | 7.5564593819597235% |

This lowers $\log_2 X_0$ by $26{,}790{,}666$ from the exact full-modulus onset and by $23{,}182{,}328$ below the requested $249\cdot2^{22}$ gate. The tighter $7.3500360690373099\%$ physical ceiling still applies from its later onset.

### The cut and its payment

Set $T=2^{28}$ and $D=L_5(10000)/L_5(9000)$. From $D$, strip every prime power whose prime divides $L_3(27225)$, $L_5(9000)$, or $q_T=\operatorname{lcm}(1,\ldots,T)$. Write $R$ for the remaining integer. The new modulus is literally $Q'=Q/R$, with $Q_I'$ formed from the inert primes of $Q'$ by the original rule. Each prime of $R$ loses its entire tower from $Q$. All other valuations stay intact.

The exact calculation gives $\operatorname{bitlength}(D)=13{,}411{,}390$ and $\operatorname{bitlength}(R)=13{,}395{,}334$. Combined with the old full-$Q$ bit length, this gives
$
\log_2 Q'<523994786-13395333=510599453.
$
The new onset uses twice this upper bound plus 462. Thus $Q'/\sqrt X<2^{-231}$ throughout the claimed half-line. The AP reserve is $21481601/1024>0$.

For $p\mid R$, the actual orders $a=\operatorname{ord}_p3$, $b=\operatorname{ord}_p5$ satisfy $a>27225$, $9001\le b\le10000$, and $p>T$. With $h=[a,b]$, the following bound holds throughout this band:
$
\rho(p)\le \frac1{9001a}+\frac1{4a^{7/6}}+\frac3p.
$
For $h\le40\cdot27225$, the adaptive coset argument applies with both subgroup sizes at least 9001. Its nonzero-displacement coefficient is bounded by $(259/50)/(104/5)<1/4$, since $(104/5)^3<9001$. For larger $h$, the single-coset polynomial on the larger subgroup gives coefficient $487/200$ in front of $(ah)^{-2/3}$. In the polynomial range $4(ah)^2\le p^3$, take $z=(ah)^{1/3}$, $A=\lfloor4z/5\rfloor$, $M=\lfloor8z/5\rfloor$, and $B=\lfloor h/A\rfloor$. The sparse degree is below $p$ since $(199/250)^3>1/4$, and the degree-per-root coefficient is at most
$
\frac1{(199/250)(399/250)}+\frac{8/5}{1-2/75}<\frac{487}{200}.
$
The complementary Jacobi bound costs $3/p$. The inequality $(487/200)^6<(1/4)^6(40\cdot27225)$ makes the same $1/4$ bound valid above the cutoff. Finally $h\ge a$. [Adaptive coset proof]

The old tail covers $d\nmid Q$. The only new terms have $d\mid Q$ and $d\nmid Q'$. Assign each to its smallest prime from $R$, then enlarge each resulting positive sum to all powers of that prime and all cofactor moduli coprime to it. Conditioning on the actual base-3 phase modulo $a$ gives the frozen cofactor factor
$
C(a)\le\frac{891}{3700}\bigl(\log(a+13625)+1.370\bigr).
$
The charge per removed prime is thus at most $C(a)\rho(p)/(p-1)$. This conditioning uses the shared exponent clock. The first two terms in $C(a)\rho(p)$ decrease with $a$; in the last term use $a<p$ and the decrease of $(\log(p+13625)+1.370)/p$. Since there are fewer than $13395334/28$ removed primes, this gives the directed supplement **9019253511962215** in units of $10^{-24}$. The old tail plus supplement is **312419952151476666** in the same units. [Frozen cofactor bound]

The signed scan through $Z$ keeps its literal support and recomputes its prefix lengths. Every $p\le T$ and the marked 5- and 17-adic depths are retained. The terminal signed support and retained Euler upper sums can only shrink. Newly omitted terms may enter the finite smooth-prefix bound, whose retained subtraction uses only $q_Z$ and whose transient order gate uses $L_3(27225)$. Both still divide $Q'$. The endpoints remain $X-\sigma,2X-\sigma$, with every original label multiplicity. [Finite-prefix and signed transfer]


### Reproduce

Use exact #2591 head 4b9b3c246f5b4b3e413cc25006a74cd57d37baf7 and its original pinned dependency paths. Run `python3 -I -B a303656-stage-L20-ranked/replay_L20_thinned_q.py . full hex`. The optional `--mobius` compares both reservoir constructions as complete integers. This earlier, looser ceiling does not supersede the better later bound or imply conjecture closure.
