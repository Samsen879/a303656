# Three additional offset-independent valuation gates on the A303656 exponent grid

For each nonnegative integer address $(j,n)$ and each rational offset $w$, take the native source ordinate $F_w$ defined below. The seven local tests at $11,23,47,199,223,331,367$ exclude every rational offset at every address they mark. Their union has limiting frequency
\[
\frac{9867084317489899}{26067872019087360}=37.851514\%\quad\text{(rounded)}
\]
on rectangles of native addresses as both side lengths tend to infinity, uniformly in the position of the rectangle. The four prefixes of interest are as follows.

| Last prime included | Excluded fraction | Rounded percentage |
|---:|---:|---:|
| 199 | $8030773/22809600$ | 35.207864% |
| 223 | $2589858893/7153090560$ | 36.206153% |
| 331 | $8307354578891/22398927667200$ | 37.088180% |
| 367 | $9867084317489899/26067872019087360$ | 37.851514% |

The denominator in each frequency is the full rectangle of native exponent addresses. The event being counted is the union of the specified local obstructions.

## Native formulas and local norm obstruction

Write $s=\sqrt{10}$, $\epsilon=3+s$, $\gamma=((11+3s)\epsilon)^2=7969+2520s$, and $\beta=\epsilon^{10}=39480499+12484830s$. Indeed $(11+3s)\epsilon=63+20s$ has norm $-31$, and $\epsilon$ has norm $-1$. Define
\[
a+5bs=\gamma^j\beta^n,\qquad d=a^2-250b^2=31^{2j},
\qquad u=ab+wd,\qquad H=100b^2+18d.
\]
The imaginary coefficient is divisible by $5$ in each factor and therefore in the product. The original ordinate is
\[
F_w=11u^2+2Hu-16d^2.
\]
For example, expanding in descending monomials $a^4,a^3b,a^2b^2,ab^3,b^4$ gives coefficients
\[
11w^2+36w-16,\quad 22w+36,\quad 8011-17800w-5500w^2,\quad
-8800-5500w,\quad 687500w^2+2200000w-1000000.
\]
Completing the square gives
\[
(11u+H)^2-11F_w=H^2+176d^2=100V,\qquad
V=100b^4+36db^2+5d^2=5a^4-2464a^2b^2+303600b^4.
\]
With $A=\gamma/31$, $B=\beta$, and $x+ys=A^jB^n$, let $z=(y/5)^2=b^2/d$. Then
\[
Q:=V/d^2=\Phi(z),\qquad \Phi(z)=100z^2+36z+5.
\]
Both $V$ and $Q$ are positive at every ordinary address since $d>0$ and $z\ge0$. All seven primes are units on the normalization factor $d^2=31^{4j}$. Thus the valuations of $V$ and $Q$ agree.

If $F_w=f^2$ for $f\in\mathbb Q$, the left side is a norm $r^2-11f^2$ with $r=11u+H$. For an odd prime $p\ne 11$ with $11$ nonsquare modulo $p$, write $m=\min(v_p(r),v_p(f))$, allowing $+\infty$ for a zero coordinate. Scaling the norm by $p^{-2m}$ gives a unit, since the scaled coordinates are integral and at least one is a unit, and cancellation would force a square root of $11$ modulo $p$. The six primes $23,47,199,223,331,367$ satisfy Euler's criterion $11^{(p-1)/2}\equiv-1\pmod p$. They are coprime to $100$, so odd $v_p(V)$ rules out a square at every rational $w$.

At $11$, the quartic reduces to $5a^4$. When $11\mid a$, the norm $d$ shows that $b$ is a unit, and $100V/11\equiv b^4\pmod{11}$. In particular $v_{11}(100V)=1$. In any putative norm representation $r^2-11f^2$, the finite term valuations have opposite parity. The norm valuation is the smaller term valuation, with a zero coordinate contributing $+\infty$. Thus valuation $1$ forces $v_{11}(f)=0$ and $v_{11}(r)\ge1$. This would give $100V/11\equiv-f^2\pmod{11}$, a nonsquare unit since $-1$ is a nonsquare at $11$. At $23$, the quartic reduces to $a^2(5a^2-3b^2)$. The ratio $3/5$ is a nonsquare at $23$, so a root forces $23\mid a$, hence $b$ is a unit. The constant coefficient $303600$ has valuation $1$ at $23$, and both other terms have valuation at least $2$, making this gate rigid as well.

## Complete clocks and unit slopes

The verifier multiplies pairs by $(x,y)(u,v)=(xu+10yv,xv+yu)$, visits the whole $B$ orbit, checks the returning power and all prime-divisor order tests, finds the label $\alpha_p$ of $A$, and evaluates $Q$ at each state. Thus the root test at any address is $\alpha_p j+n\in R_p\pmod{o_p}$ with the following complete labels. For the two rigid primes the root indicators reduce to $(j-n)\bmod6=3$ and $(j+n)\bmod12=6$, respectively.

| $p$ | Order $o_p$ | $\alpha_p$ | $R_p$ in full orbit order | $[s]B^{o_p}/p\bmod p$ | Slopes for stride $L$ |
|---:|---:|---:|---|---:|---|
| 11 | 12 | 11 | 3, 9 | | rigid |
| 23 | 24 | 1 | 6, 18 | | rigid |
| 47 | 48 | 38 | 7, 17, 31, 41 | 11 | 34, 13, 34, 13 |
| 199 | 99 | 45 | 16, 41, 58, 83 | 16 | 188, 149, 50, 11 |
| 223 | 224 | 123 | 31, 81, 143, 193 | 75 | 70, 153, 70, 153 |
| 331 | 332 | 201 | 14, 152, 180, 318 | 71 | 244, 87, 244, 87 |
| 367 | 368 | 243 | 62, 122, 246, 306 | 38 | 149, 218, 149, 218 |

Here $M=\operatorname{lcm}(6,12,48,99)=1584$ and $L=\operatorname{lcm}(1584,224,332,368)=42333984$. For each lifting prime, the real coefficient of $B^{o_p}$ is $1$ modulo $p^2$. If $B^L\equiv1+pc_ps\pmod{p^2}$, then $c_p$ is the fifth column times $L/o_p$ modulo $p$. The first difference formula at a root state $(x,y)$ is
\[
\frac{Q(j,n+L)-Q(j,n)}{p}\equiv
D_p(x,y):=(200z+36)\frac{2xyc_p}{25}\pmod p.
\]
This follows by multiplying the native state by $1+pc_ps$ and expanding $y$ and $\Phi(z)$ to first order. The right side uses only the state modulo $p$, so it gives the same unit slope at every actual address in the root class, even though the intercept can change with the address. Replacing $L$ by $o_p$ gives unit slopes as well, since $p$ is coprime to $L$.

For each $e\ge1$, the binomial expansion gives inductively
\[
B^{L p^{e-1}}\equiv 1+p^e c_ps\pmod{p^{e+1}}.
\]
Indeed taking the $p$th power of a step $1+p^eC$ gives $1+p^{e+1}C$ modulo $p^{e+2}$, since $p$ is odd. Hence in any class with $p^e\mid Q$, moving $n$ by $tL p^{e-1}$ adds $tD_p(x,y)$ to $Q/p^e$ modulo $p$. This gives one and only one next digit out of $p$ at each depth, for each fixed actual $j$ and each base root cell. With $n=n_0+Lt$, conditional on that cell the proportion of $v_p(Q)=e$ is $(1-1/p)p^{-(e-1)}$. Summing over positive odd $e$ gives $p/(p+1)$, leaving $1/(p+1)$ for even valuations. The same induction applies with $o_p$ as the stride.

## Independence and rectangle limits

For fixed $j$ and a specified $n\bmod L$, the conditions at different lifting primes to any fixed finite depth are residue tests on $t=(n-n_0)/L$ modulo powers of distinct primes. The Chinese remainder theorem gives their joint conditional products. The choices of higher-digit residues can depend on $j$ and on $n_0$ without affecting these proportions. To average over $j$, fix a depth $E\ge1$ and use the common period
\[
P_E=L\prod_{p\in\{47,199,223,331,367\}}p^{E-1}.
\]
Both $A^{P_E}$ and $B^{P_E}$ equal $1$ modulo $p^E$ for every lifting prime by $A^L\equiv B^L\equiv1\pmod p$ and the same binomial step. The rigid tests are already periodic in both coordinates with period $L$. Thus the test that records odd valuations less than $E$ is periodic in both coordinates. A rectangle of $J$ by $N$ addresses can be tiled by full period blocks with an uncovered boundary fraction $O(P_E/J+P_E/N)$ for fixed $E$, uniformly in its lower corner.

For a fixed $j$, each label in $R_p$ yields one class modulo $o_p p^{E-1}$ with $v_p(Q)\ge E$ by the lift with stride $o_p$. In a row of length $N$ the fraction in this tail is at most $|R_p|/(o_p p^{E-1})+|R_p|/N$. A union bound over the five lifting primes controls the difference between the full and truncated result. Taking both rectangle side lengths to infinity at fixed $E$ and then $E$ to infinity proves the claimed limit. An ordinary address has $Q>0$, so exact zero cannot occur. The nested classes define one zero per root fibre in the continuous $p$-adic extension to the digit variable, but its proportion is bounded by $p^{-(E-1)}$ for every $E$. It contributes zero to the limit.

## Two exact joint counts

**Base-cell count.** Count all $(j,n)\bmod M$. Give a cell integer weight $W=0$ on either rigid event, and otherwise take $W$ to be the product of the old lifting factors. The factors are $1$ on roots and $48$ or $200$ off roots, respectively, so the four-gate survival conditional on the old cell is $W/9600$. For each added prime put $g_p=\gcd(M,o_p)$, $q_p=o_p/g_p$, and
\[
h_p=\#\{r\in R_p:r\equiv \alpha_p j+n\pmod{g_p}\}.
\]
The $(g_p,q_p)$ pairs are $(16,14),(4,83),(16,23)$. For fixed actual $j$ and a base class $n_0\bmod M$, the labels of $n=n_0+Mt$ range uniformly over the $q_p$ possibilities. The three quotient orders are pairwise coprime, so these root-label choices are independent by CRT. Their root multiplicities depend only on the base cell. After those choices, the higher digits multiply as proved above. A prefix that adds a set $S$ of new gates has survival
\[
\frac{1}{9600 M^2}\sum_{(j,n)\bmod M} W
\prod_{p\in S}\left(1-\frac{h_p p}{q_p(p+1)}\right).
\]
The exhaustive weighted totals, grouped by $(h_{223},h_{331},h_{367})$, are as follows.

| Multiplicities | Total $W$ |
|---|---:|
| $(0,0,0)$ | 5072243616 |
| $(2,0,0)$ | 1690747872 |
| $(0,2,0)$ | 4498679328 |
| $(0,2,1)$ | 4344770496 |

For the complete joint distribution the verifier groups by the four old root flags together with these multiplicities, then multiplies the conditional gate and survival factors for each outcome. As a simple overlap check, a $223$ root requires $j+n$ odd, whereas either a $331$ root or a $367$ root requires $j+n$ even.

**Intersection count.** For every subset of the seven tests, use the reduced periods and labels at the rigid primes and the full periods at all others. Choose one label $r_i$ per test in the subset; write $m_i$ for its period. The congruences $n\equiv r_i-\alpha_i j\pmod{m_i}$ are simultaneously soluble precisely when every pair obeys
\[
(\alpha_i-\alpha_k)j\equiv r_i-r_k\pmod{\gcd(m_i,m_k)}.
\]
Reduce each linear congruence by its coefficient gcd, and merge the remaining restrictions on $j$ by generalized CRT. An inconsistent tuple contributes zero. Otherwise there is one $j$ class modulo some $J_0$, and for each such $j$ there is one $n$ class modulo $\operatorname{lcm}_i(m_i)$. Its frequency is $1/(J_0\operatorname{lcm}_i(m_i))$. Different tuples for this subset are disjoint. Sum those contributions and then multiply by the odd-valuation fractions of the selected lifting primes. Subset Möbius inversion gives the exact frequency of each outcome. This second computation solves the clock overlaps directly, with no quotient-order coprimality requirement. It shares the proven higher-digit CRT hypotheses with the first computation.

The two methods agree for all $128$ outcome masks, of which $36$ have positive frequency. In the fixture, bit $i$ represents the gate at prime number $i$ in the zero-indexed ordered list $[11,23,47,199,223,331,367]$. A missing mask has frequency zero.

## Native controls

The positive controls below trigger the named gate and pass every earlier gate. The paired negative controls start in the same root class and have exact valuation two. They preserve the displayed unit residues at every earlier prime. All rows use $j=99$ and both forms $Q$ and $V$ were evaluated directly at the actual addresses.

| Prime | $n$ with valuation 1 | $Q\bmod p^2$ | $n$ with valuation 2 | $Q\bmod p^3$ | Earlier unit residues of $Q$ |
|---:|---:|---:|---:|---:|---|
| 223 | 62 | $79\cdot223$ | 4402734398 | $106\cdot223^2$ | 9, 2, 34, 12 |
| 331 | 7 | $14\cdot331$ | 5630419879 | $221\cdot331^2$ | 1, 17, 16, 179, 186 |
| 367 | 169 | $355\cdot367$ | 5418750121 | $212\cdot367^2$ | 1, 3, 1, 75, 31, 284 |

The first lift digits for the three controls are $104,133,128$, in order. Each valuation-two address uses second digit zero. The digits continuing to valuation at least three are $196,279,63$, respectively. The verifier checks each first- and second-digit row by exhaustive enumeration.

## Replay and provenance

From this directory, with Python 3.9 or later, run

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS

The verifier uses the standard library and computes the result before reading the fixture. The option `--derive-json` prints the computed data for inspection. With a local copy of the pinned upstream directory, the following additionally verifies the public manifest, all nine listed files, and exact upstream replay output.

    python3 -B verify.py --pinned-replay /path/to/h91-coupled-inert-residue-cover

The pinned upstream commit is 66e3d3e65c8cc1379437f2ceebaf74aff706c432. Its public manifest has Git blob ID a637d21c5c19e4df08c483fbde8adcfc5a12febc and SHA-256 58a43912133dfff2a29b9848275dd1a3027ae4c845b24208a953e4db56bc3725. The local comparison replayed the full pinned entry point with byte-identical recorded output. The four-prime prefix independently reproduces the published grid fraction. [Public PR #2616](https://github.com/Samsen879/a303656/pull/2616) · [Pinned source formulas](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/offset_check.py) · [Pinned manifest](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/SHA256SUMS) · [Pinned replay](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/ROOT_REPLAY.txt) · [Four-prime result in PR #2613](https://github.com/Samsen879/a303656/pull/2613)
