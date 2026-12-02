# A sharper weighted AP error on the original L20 support

The weighted AP replacement moves the whole-window onset to **$X\ge 2^{837\,533\,784}$** with the same two-reservoir modulus and weighted test. Both strict scalers passed.

| Scaler | Strict A303656 exception ceiling in $(X,2X]$ |
|---|---:|
| Physical moment | **9.1992319437238274%** |
| Safe moment | 9.2029142686391517% |

The denominator is $\lfloor2X\rfloor-\lfloor X\rfloor$ for every real $X$ in the half-line. This lowers $\log_2 X_0$ by $11{,}812{,}778$. The tighter $9.1042531058236638\%$ physical ceiling still applies from the later onset.

### Weighted AP error on the original support

Keep $M=680m_0$, $N=2M$, and the original $M$-periodic weight $0\le W\le B$. The revised estimate, after subtracting both physical endpoints and dividing by the integer window size, is
$
\boxed{10^{39}(2M)^3 B X^{-1/1600}.}
$
The arithmetic main coefficient and the actual weight retain their original definitions.

There are at most $N^3$ congruence classes in the pre-trace sum. The first column of a determinant-one matrix modulo $N$ must be primitive. For each such column $(a,c)$, the map $(b,d)\mapsto ad-bc$ is onto $\mathbb Z/N\mathbb Z$ and has fibers of size $N$. Hence there are at most $N^2N$ matrices, which also bounds the number of classes after quotienting by sign. The constant-term smoothing error already has its congruence index canceled by the volume in the original proof. [Weighted AP pre-trace proof]

The audited Epstein height bound at $s=1001/1000$ gives the pre-log spectral error
$
10^{27}N^3B\,h^{1003/4004}Y^{3/4}\delta^{-2}\log^2(2Y),
$
and the boundary error is at most $288BY\delta\log(2Y)$. Set $\delta=Y^{-1/1536}$ and use $\log(2Y)<2^{18}Y^{1/2^{17}}$. At the literal shift range $h\le Y^{99/100}$, the spectral and boundary exponents are below $1599/1600$ by $28247/447283200$ and $181/9830400$, respectively. The factor of eight for $Y=2X$, two endpoints, and the exact integer denominator is covered by
$
8(10^{27}2^{36}+288\cdot2^{18})<10^{39}.
$
The original distinct-label pairs stay in this shift range. Equal labels receive their separate diagonal payment. [Independent Epstein audit]

The original period still has $\operatorname{bitlength}(2M)=25820$. With $B=t^{-2}$ and $t^{-1}<2^{11}$, the new sufficient AP guard is $\ell/1600>3\cdot25820+400$, where $\ell=\log_2 X_0$. At the new onset the reserve is $89119723/200$; the old AP guard fails there by $1476597/1024$. The lattice guard now controls the onset. For this same $Q'$, its 230-bit reserve requires $\ell>837533778$, within six of the certified point.

### The $2^{29}$ cutoff

I checked the diagonal and the transient separately. For two distinct labels with the same value, orient their exponents so $u>u'$, $v<v'$. Writing $r=u-u'$, $s=v'-v$, their equality implies
$
u'=v_3(5^s-1),\qquad v=v_5(3^r-1).
$
The first valuation is zero or $1+v_3(s)$, and the second is zero or $1+v_5(r)$. Both axis lengths are at most $c$ and the larger is at least $0.9c$. For each fixed $u',v$, either varying coordinate determines the other, so there are at most the smaller axis length many pairs. Counting both orientations gives the frozen diagonal ratio bound $1+20(\log c+2)^2/(9c)$. Its correction decreases with $c$, as does $32+240/c$. At $c=2^{29}$, the exact rational upper bound
$
\left(1+\frac{20\cdot37^2}{9\cdot2^{29}}\right)
\left(32+\frac{240}{2^{29}}\right)
\frac{50}{27(157/50)^2}<\frac{61}{10}
$
leaves the charged coefficient $7$ valid. This bound uses the literal labels and is independent of the reservoir. [Frozen diagonal normalization]

For a smooth omitted conductor $d$ in the high part, $3\nmid d$ and $L_3(25800)\mid Q'$ imply $\operatorname{ord}_d3\ge25801$. Thus the actual base-3 prefix law has squared norm at most $1/25801+1/A_3$. On the base-5 axis the transient length is $\min(v_5(d),L_5)$, so Young’s inequality pays it with the same $4v_5(d)^2/L_5^2$ factor even if the transient exhausts the prefix. The retained subtraction uses $q_Z\mid Q'$ and the unchanged valuation $v_5(Q')=11$. At the new onset the directed $c$ lower bound is $7184108618505819/12500000>2^{29}$, and $(621/1000)c>2^{28}$. Both scalers use the shortened-reservoir reciprocal $1/25801$. [Finite-prefix transient proof]

The complete tail stays at `374263035073463325` in units of $10^{-24}$. The signed scan recomputes its low payments as `64808659171515` and `41780397289062`. The full $Q_I'$, both endpoints $X-\sigma,2X-\sigma$, and all label multiplicities carry through.



### Reproduce

Use the exact two-reservoir draft #2606 at head 244af2fae57375acdca1f14cd390a8af69e0ded8 and all its pinned transitive sources. From the frozen root, run `python3 -I -B a303656-stage-L20-ranked/replay_L20_weighted_ap.py . full hex`. Append `--verify-modulus` to regenerate the complete exact modulus receipt with GMP. This earlier point coexists with tighter later bounds.
