# Original coprime line Jacobi gates with independent native clocks

Extends #2593 and #2590. This is a conditional density only within the selected original D fibre; it is not a bound on every H91 phase.

On the actual $D$ fibre, the two coprime forms $a-b$ and $a+b$ give two further necessary Jacobi conditions. **Fewer than 3.32623% of the addresses passing the original five gates survive the full conjunction** of the $K$ pair, the third character at $q$, and these two new conditions. Conditional on passing the $K$ pair and the third character, **24.49630% to 25.50838%** survive the two new conditions. These are relative natural densities of sieve survivors on the specified fibre. The isolated rational $w_1$ question remains open.

The three cubic factors cannot be required to be squares individually. At the actual $k=0$, all three have Legendre symbol $-1$ modulo $q=3476550929$, yet $F(a,b)\equiv1188898098\pmod q$ is a square unit. The leading coefficient of the cubic also has symbol $-1$, and $a$ has symbol $+1$. Integer primitivity constrains common divisors of the linear lifts, but the factorization of $F$ into those lifts is an identity modulo $q$.

### The two forced conditions

Keep the original $w,F$ and $t=t_0+Dk$. For $s=\pm1$, put $d_s=a-sb$ and $C_s=F(s,1)$. If $p\mid d_s$ is an odd prime with $p\nmid C_s$, primitivity gives $p\nmid b$. The congruence $F(a,b)\equiv b^4C_s\pmod p$ then forces $(C_s/p)=1$ whenever $F(a,b)$ is a square.

The primes and clocks below are certified by trial division and exact modular powering in the replay. Write $N_s=C_s/\ell_s$ and let $g_s$ be the full part of $d_s$ supported on $N_s$. Both selected primes satisfy $(-249/\ell_s)=-1$, so neither can divide its $d_s$, since $a^2-250b^2=31^{200}$. Thus every square $F(a,b)$ satisfies
$
\left(\frac{C_{-1}}{d_{-1}/g_{-1}}\right)=
\left(\frac{C_{+1}}{d_{+1}/g_{+1}}\right)=1.
$

| $s$ | $\ell_s$ | Order of $\epsilon^{2LD}$ modulo $\ell_s$ |
|---|---:|---:|
| $-1$ | 2593 | 1297 |
| $+1$ | 78434794601 | 392173973 |

The orders are mutually coprime and coprime to the previous gate period $T_0=\operatorname{lcm}(E,M,n_q)$. They are also coprime to $N_-N_+M_-M_+$, where $M_s$ is the explicitly checked cofactor period $\epsilon^{LDM_s}=1\bmod N_s$.

To see why stripping common factors preserves this independence, partition the addresses modulo
$
T_e=\operatorname{lcm}(T_0,M_-N_-^e,M_+N_+^e).
$
The binomial theorem freezes $a,b\bmod N_s^{e+1}$ on each cell. Outside cells with some $p^e\mid d_s$ for $p\mid N_s$, the integer $g_s=\gcd(d_s,N_s^e)$ is fixed, and $d_s/g_s\bmod 4N_s$ is fixed because $d_s\equiv1\bmod4$. Reciprocity therefore makes each new condition equivalent to one prescribed sign of $(d_s/\ell_s)$ on that cell. Both sign clocks still run independently by CRT.

The exceptional cells have density tending to zero. Primes dividing $249$ cannot divide $d_s$, and $N_s$ is coprime to $2\cdot5\cdot31$. At any other $p\mid N_s$, the condition $p^e\mid d_s$ implies
$
W^{10}=(s+\sqrt{250})/(s-\sqrt{250})\pmod{p^e},
\qquad W=\frac{(\gamma^{10}\epsilon^n)^2}{31^{20}}.
$
The left side advances by $\epsilon^{20LD}$ per address. This confines the exceptional addresses to at most one class modulo the order of that step modulo $p^e$. Its order tends to infinity, since a bounded order would give a positive power of the real unit $\epsilon>1$ equal to $1$. There are only finitely many supported primes. The resulting periodic approximants differ from the two-gate population by sets of vanishing upper density, which also proves existence of the relative density in the previously selected population.

### Sign counts and controls

The actual orbit at 2593 has 640 positive and 657 negative signs. At $\ell=78434794601$, write $\eta^2=250$ in the split field. The normalized $a-b$ is
$
f(W)=\tfrac12(1-\eta^{-1})W^5+\tfrac12(1+\eta^{-1})W^{-5}.
$
Pulling back an orbit by $W=W_0Y^{200}$ gives 2000 simple geometric zeros and even poles at $0,\infty$. There are no rational zeros on the orbit. The two boundary leading units have nonsquare product $249/1000$, so either quadratic twist has exactly two rational boundary points in total. The genus is $999$, hence each sign fraction lies within $\delta=279782937/78434794600$ of $1/2$. [Weil’s finite-field bound](https://doi.org/10.1090/S0002-9904-1949-09219-4)

The two-condition fraction is therefore between $(640/1297)(1/2-\delta)$ and $(657/1297)(1/2+\delta)$. Multiplying the latter by the previous upper fraction $1/8+37529953/6953101856$ gives the stated bound among addresses passing the original five gates.

With $T=\operatorname{lcm}(T_0,M_-,M_+)$, the actual pairs in order $s=+1,-1$ at $k=0,T,3T$ are $(-,-),(+,+),(-,+)$. In these controls both comparison denominators are coprime to their respective $C_s$. All three retain the same previous signs, the square unit at $q$, and the original values $F\bmod 41^3=31\cdot41^2$ and $F\bmod3803=898$. The $k=T$ control passes every stated gate. It does not furnish a rational ordinate. The nine positives, 47 negatives, and $e=73$ safeguard replayed successfully.



Replay: `python3 -I -B check.py`. The pinned #2593 source is included byte-for-byte. The new driver verifies the two original clocks, their actual native signs and the directed upper bound. It leaves a true all-gates-positive control, so no rational ordinate claim is drawn.
