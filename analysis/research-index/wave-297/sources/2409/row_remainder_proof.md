# Q4 independent arithmetic row decomposition

Research start: 2026-12-01 17:33 UTC. This is a mathematical subtask of Q4,
not a claim that the critical Boolean density has been proved.

## 1. Objects and exact primitive-row parametrization

Let `r(n)` count all ordered, signed two-square representations and let
`b(n)=1_{r(n)>0}`. The target remains

\[
B_\alpha(Z,H)=\sum_{Z<m\le Z+H,\ m\equiv\alpha\ (216)}b(m)b(m+24),
\qquad\alpha\in\{73,181\}.
\]

For each actual pair of representations use

\[
M=\begin{pmatrix}x+u&y+v\\v-y&x-u\end{pmatrix}.
\]

Then `det M=24`, `||M||²=4m+48`, and the necessary and sufficient inverse
integrality conditions are `M11=M22 (mod 2)`, `M12=M21 (mod 2)`.
Thus the matrix set is in bijection with the ordered, signed pairs; its
cardinality is `r(m)r(m+24)`, not the Boolean count.

Write the first row uniquely as `g(a,b)` with `g>0`, `gcd(a,b)=1`.
Necessarily `g|24`. Put

\[
q=a^2+b^2,\quad k=24/g,
\quad ad_0-bc_0=k,\quad r=ac_0+bd_0.
\]

Every second row with this determinant is uniquely
`(c0,d0)+t(a,b)`, `t∈Z`. The choice of one particular `(c0,d0)` only
translates `t`. The exact height identity is

\[
\|M\|^2=g^2q+\frac{(qt+r)^2+k^2}{q},\qquad
r^2+k^2\equiv0\pmod q.                                      \tag{1}
\]

In particular the true row discriminant at a real height `Y` is

\[
\Delta_Y=q(4Y+48-g^2q)-k^2.                                  \tag{2}
\]

If `ΔY<0` there are no row points. If `ΔY≥0`, the admissible integer
parameter interval is

\[
\left\lceil\frac{-\sqrt{\Delta_Y}-r}{q}\right\rceil
\le t\le
\left\lfloor\frac{\sqrt{\Delta_Y}-r}{q}\right\rfloor.          \tag{3}
\]

For integral `Y`, replace `√ΔY` by `isqrt(ΔY)` in (3); this is exact
because `qt+r` is an integer. All contents `g|24`, including content-two
matrices, occur. There is no primitivity assumption on the original
representations.

## 2. The actual phase period is 216d on the original parity sublattice

Let `d` be squarefree and supported on split primes `p=1 (mod 4)`, and
put `P=216d`. For one fixed row define `A_{g,a,b}(d,α)` as the residue
classes `t0 (mod P)` for which the inverse coordinates are integral,
`m(t0)=α (mod 216)`, and `d|m(t0)(m(t0)+24)`.

The original parity constraints imply

\[
qt+r=a(c_0+at)+b(d_0+bt)
\equiv a\,gb+b\,ga=0\pmod2.                                \tag{4}
\]

Direct subtraction of the height polynomial gives

\[
m(t+P)-m(t)
=108d(qt+r)+11664d^2q\equiv0\pmod{216d}.                    \tag{5}
\]

The shift `P` is even, so it also preserves the parity constraints.
Thus `216d` is a valid simultaneous period. `432d` would be a safe
period even without exploiting (4), but is not required on the genuine
parity sublattice. No assertion that this is the least period is needed.

For any interval of integer parameters `[lo,hi]`, the exact residue count is

\[
\sum_{t_0\in A_{g,a,b}(d,\alpha)}
\left(
\left\lfloor\frac{hi-t_0}{P}\right\rfloor
-\left\lfloor\frac{lo-1-t_0}{P}\right\rfloor
\right).                                                   \tag{6}
\]

The phase denominator has not become fixed: the centered row phase below
has actual denominator `216dq`.

## 3. An exact signed double-endpoint sawtooth sum

Use the sawtooth `ψ(x)={x}−1/2`, with `ψ(n)=−1/2` at integers. For each
row and residue define

\[
\eta_Y=\mathbf1_{\{\Delta_Y\ge0\}},\qquad
u_Y=\frac{\sqrt{\max(\Delta_Y,0)}}{Pq},\qquad
\vartheta=\frac{r+qt_0}{Pq}.                                \tag{7}
\]

The exact cumulative count on that residue is

\[
N_Y=\eta_Y\bigl(2u_Y-\psi(u_Y-\vartheta)
                            -\psi(u_Y+\vartheta)\bigr).    \tag{8}
\]

This convention also counts a row point at the tangency `ΔY=0`
correctly. It retains the upper endpoint and excludes the lower endpoint
when `N_{Z+H}−N_Z` is taken.

Sum (8) over `g|24`, primitive `(a,b)`, and all selected `t0`. The row sum
is finite: use `g²q≤4(Z+H)+48`. Let `G_{d,α}(Y)` be the sum of `2uY`
(the indicator is redundant there), and let `E_{d,α}(Z,H)` be the exact sum

\[
\begin{split}
\sum_{g,(a,b),t_0}\bigl[&
-\eta_{Z+H}\psi(u_{Z+H}-\vartheta)
-\eta_{Z+H}\psi(u_{Z+H}+\vartheta)\\
&+\eta_Z\psi(u_Z-\vartheta)
+\eta_Z\psi(u_Z+\vartheta)\bigr].                           \tag{9}
\end{split}
\]

Then the actual determinant count satisfies the exact identity

\[
W_{d,\alpha}(Z,H)
=G_{d,\alpha}(Z+H)-G_{d,\alpha}(Z)+E_{d,\alpha}(Z,H).       \tag{10}
\]

In particular (9) is an actual, signed, sharp double-endpoint remainder;
it is not an absolute proof budget or a probabilistic model. A Fourier
expansion must retain the jumps, or explicitly add endpoint atoms. Away
from its jumps, `ψ(x)=−Σ_{h≥1} sin(2πhx)/(πh)`, so a paired row has the
real root phase `cos(2πh(r+qt0)/(216dq))`. The exact floor form (8)-(9)
is preferable for certification because it also handles every endpoint.

### 3.1 Exact Fourier form and the two physical endpoint atoms

Let `ψ0` agree with `ψ` off the integers and equal zero at integers.
Its Abel-convergent Fourier series is

\[
\psi_0(x)=-\frac1\pi\lim_{\varrho\uparrow1}
                 \sum_{h\ge1}\frac{\varrho^h}{h}\sin(2\pi h x).
\]

Since `ψ=ψ0−(1/2)1_Z`, the exact oscillatory part of (9) is

\[
\frac2\pi\lim_{\varrho\uparrow1}\sum_{h\ge1}\frac{\varrho^h}{h}
\sum_{g,(a,b),t_0}
\bigl[\sin(2\pi h u_{Z+H})-\sin(2\pi h u_Z)\bigr]
\cos(2\pi h\vartheta),                                    \tag{10a}
\]

plus the upper endpoint atom minus the lower endpoint atom. The finite
outer row sum allows its interchange with this Abel limit. The
indicators `ηY` are redundant in (10a) because `uY=0` whenever `ΔY<0`.

For `Y≥300`, no actual matrix occurs at a row tangency `s=qt+r=0`:
then `q|k²`, whence `g²q≤g²k²=576` and `k²/q≤576`, which would imply
`Y≤276`. Thus every actual point at height `Y` contributes exactly a
half atom, and the whole endpoint atom is

\[
A_{d,\alpha}(Y)=\frac12\mathbf1_{\{Y\in\mathbb Z_{>0},\ Y\equiv\alpha(216)\}}
r(Y)r(Y+24)\mathbf1_{\{d\mid Y(Y+24)\}}.                  \tag{10b}
\]

After multiplying by the actual Brun coefficients, the two atoms are
exactly the difference of the two physical values
`r(Y)r(Y+24)w_v(Y(Y+24))/2`. They are not assumed positive.
Nevertheless `|w_v(N)|≤τ(N)` uniformly in `v,D`; in either native
phase `gcd(Y,Y+24)=1`. Therefore the combined atom difference is
`O_ε(X^ε)` for every fixed `ε>0`, uniformly for all original windows
and sieve cutoffs. This follows from
`r(Y)r(Y+24)|w_v|≤16τ(Y)²τ(Y+24)²` and the elementary divisor bound.
It is negligible compared with `H/log v` at the critical scale.

This pays the literal endpoint atoms. It does not pay the nonzero
Fourier modes or the error from truncating them at a finite frequency.

## 4. The row-continuous term has its own elementary uniform asymptotic

**Proposition.** Uniformly for squarefree split `d`, both native phases,
and real `Y≥300`,

\[
G_{d,\alpha}(Y)=\frac8{27}Y G_0(d)
                  +O\bigl(4^{\omega(d)}\sqrt Y\log^2(2Y)\bigr). \tag{11}
\]

where `G0(p)=2(2p−1)/(p(p+1))`. The implied constant is absolute;
there is no averaging in `Y`, no level-dependent hidden constant,
and no spectral theorem is used in this proposition.

### 4.1 Periodic primitive-lattice estimate

For fixed `g,d,α`, let `A(v)` be the number of residues selected in §2.
It is a function of `v=(a,b) mod P`, independent of the choice of
particular second row; it vanishes unless `gcd(a,b,P)=1`.
Indeed the `P` second-row residues satisfying `det(v,w)=k (mod P)` form
one affine line, parametrized bijectively by `t mod P`, whenever `v` is
primitive modulo `P`.

For clarity, the norm class on this finite affine line is defined with
the inverse coordinates `(ga−w2)/2`, `(gb+w1)/2`, after imposing parity.
Changing a matrix representative modulo `P` changes either inverse
coordinate by a multiple of `P/2`; its square changes by a multiple of
`P`, because `4|P`. This proves that the norm class is well defined.
One must not justify this step by dividing an arbitrary norm congruence
by 4.

Write `M=216·4^ω(d)`. Then `0≤A≤M`: the native component contributes
at most 216 residues. At a split `p|d`, `m(t)` is a nonconstant quadratic
when `q≠0 (mod p)`, so `m(t)(m(t)+24)` has at most four roots. If `q=0`,
the identity `r²+k²=q|w0|²` gives `r²=−k²≠0 (mod p)`, and `m(t)` is a
nonconstant linear polynomial, giving exactly two roots. CRT multiplies
these bounds. The exact local counts are four generically, three when
`q≠0` and `gq=±k (mod p)`, and two when `q=0`; the latter cases must not
be omitted.

Put `S=Σ_{v mod P}A(v)` and

\[
c_A=\frac{S}{P^2\zeta(2)}\prod_{p\mid P}(1-p^{-2})^{-1}.
\]

For every `R≥1`, elementary square tiling and Möbius inversion give

\[
\sum_{\substack{v\in\mathbb Z^2\setminus\{0\}\\(a,b)=1\\|v|\le R}} A(v)
=c_A\pi R^2+O\bigl(MPR\log(2R)\bigr).                     \tag{12}
\]

Here are uniform details. For any dilation `ℓ` coprime to `P`, the mean
of the periodic function `A(ℓv)` is still `S/P²`. On disks of radius
`T≥P`, complete `P×P` cells leave a boundary with `O(PT+P²)` lattice
points, each weighted by at most `M`, so the discrepancy is `O(MPT)`.
Insert `Σ_{ℓ|(a,b)}μ(ℓ)`. For `ℓ≤R/P`, summing these discrepancies gives
`O(MPR log(2R))`. The tail `ℓ>R/P` contributes at most
`O(M Σ R²/ℓ²)=O(MPR)`; the truncated density series has the same bound.
Terms with `(ℓ,P)>1` vanish. When `R<P`, the trivial bound `O(MR²)` for
both the count and its proposed main term is already `O(MPR)`.

### 4.2 The radial integral is exactly linear

Set `T=4Y+48` and

\[
U_Y(s)=\left(T/s^2-g^2-k^2/s^4\right)_+^{1/2},
\]

with the meaning zero outside the positive interval. The row-continuous
sum is `(2/P)Σ_{primitive v}A(v)U_Y(|v|)`.

Let `q±` be the roots of `g²q²−Tq+k²=0`. The elementary integral

\[
\int_a^b\frac{\sqrt{(b-q)(q-a)}}q\,dq
=\pi\left(\frac{a+b}{2}-\sqrt{ab}\right)
\]

gives, using `gk=24`,

\[
\int_{\mathbb R^2}U_Y(|v|)\,dv
=\pi^2\left(\frac{T}{2g}-k\right)=\frac{2\pi^2Y}{g}.       \tag{13}
\]

There is no unaccounted constant-height correction.

For `Y≥300`, `T≥2k²`, so `U` is decreasing on `s≥1`. Also
`U(s)≤√T/s` and its support ends before `√T`. Partial summation in (12)
therefore bounds its discrepancy by

\[
\ll MP\int_1^{\sqrt T}s\log(2s)(-U'(s))\,ds+M\sqrt T
\ll MP\sqrt T\log^2(2T).
\]

The omitted continuous part `s<1` costs only `O(M√T)` since `cA≤M`.
For example, integration by parts gives
`∫s log(2s)(−U')=log(2)U(1)+∫(log(2s)+1)U(s)ds`, which is
`O(√T log²(2T))` by `U(s)≤√T/s`.
Multiplication by `2/P` proves an error `O(M√Y log²(2Y))`, uniform
also through the outer tangency where `U'` is integrably singular.

### 4.3 Exact local coefficient, separately in the two phases

The coefficient furnished by (12)-(13), summed over contents, is

\[
\frac{24}{P^3}\prod_{p\mid P}(1-p^{-2})^{-1}
\sum_{g\mid24}\frac{S_g(P)}g.                              \tag{14}
\]

For `P=216=8·27`, the finite local counts are

| g | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Sg(8)`, phase `1 mod 8` | 32 | 32 | 32 | 64 | 32 | 0 | 64 | 0 |
| `Sg(8)`, phase `5 mod 8` | 32 | 32 | 32 | 64 | 32 | 0 | 64 | 0 |
| `Sg(27)`, phase `19 mod 27` | 972 | 972 | 972 | 972 | 972 | 972 | 972 | 972 |

Thus `Σ Sg(216)/g=82944` in each native phase, and (14) is
`36·82944/216³=8/27`.

One elementary proof of the table is as follows. Modulo 3, when `3∤g`,
`w` is a scalar multiple of the primitive `v`; the norm condition gives
4 choices on the coordinate axes and 8 off the axes, hence 12. When
`3|g`, `k` is a unit and the norm condition says that `w` lies on a unit
axis; its 4 choices each allow 3 choices of `v`, again 12. The two
equations have independent gradients modulo 3, so each solution has
`3^4=81` lifts modulo 27, giving 972.

Modulo 8, for odd `g`, parity forces both coordinates of `v` and `w`
odd; `w=t v` and `t` is odd. There are 64 candidates in total, and
`t→t+4` exchanges norm classes 1 and 5. If `v2(g)=1`, parity and odd
norm force `v` to have opposite-parity coordinates and `w=4z`; each
of the 32 possible `v` has one admissible `z` in each norm class.
If `v2(g)=2`, write `w=2z`; `z` has opposite-parity coordinates and
`det(v,z)` is prescribed odd modulo 4. There are 128 candidates;
`z→z+2v` preserves the determinant and exchanges the norm classes.
If `v2(g)=3`, `k` is odd but parity makes `w` even, a contradiction.

At any split `p|d`, both `g` and `k` are units. The CRT factor for
`Sg(P)` is the number of determinant-24 matrices with
`m(m+24)=0 (mod p)`, namely

\[
G_0(p)|\mathrm{SL}_2(\mathbb F_p)|
=2(2p-1)(p-1).
\]

This follows from the two disjoint zero-norm branches; there are `2p−1`
zero-norm vectors and `p−1` vectors of each prescribed nonzero norm.
The denominator in (14) contributes exactly `|SL2(Fp)|`, leaving
`G0(p)`. This proves (11).

## 5. Exact reduction of the real signed Brun remainder

Let `ρ(d)y0(d)` be the actual Brun coefficients of #2276, with
`d≤D`, `|ρ(d)y0(d)|≤1`, and `y0(d)G0(d)=2^ω(d)/d`. Uniformly for
`X/3≤Z≤X`, `0<H≤X`, and sufficiently large `X`, (10)-(11) give

\[
\begin{split}
\sum_{d\le D}\rho(d)y_0(d)W_{d,\alpha}(Z,H)
={}&\frac8{27}H\sum_d\rho(d)\frac{2^{\omega(d)}}d\\
&+\underbrace{\sum_d\rho(d)y_0(d)E_{d,\alpha}(Z,H)}_{
\text{the exact signed high-row endpoint sum (9)}}
+O\bigl(D\sqrt X\log^2(2X)(1+\log D)^3\bigr).             \tag{15}
\end{split}
\]

Here `Σ_{d≤D, squarefree}4^ω(d)≤Σ_{d≤D}τ4(d)
≤D(1+log D)^3`, by writing the fourfold divisor sum as a count of
quadruples. No sparsity of the actual Brun support is needed.

The termwise absolute audit (15) is payable when `29η<1/6`, i.e.
`η<1/174`. The coarser amplitude bound `A≤P` independently gives
`D²√X log²X` and the safe range `η<1/348`. These restrictions on `η`
are artifacts of that absolute continuum audit. The next lemma removes
them for the lower bound actually needed.

### 5.1 Uniform positivity of the exact conditional row continuum

Let `N_p(q,g)` be the exact number of allowed `t mod p` for
`p|m(m+24)`. It is 2, 3, or 4 as described in §4.1. CRT gives the exact
identity, row by row and in every real window,

\[
\Gamma_d^{\rm row}(Z,H)
=\Gamma_1^{\rm row}(Z,H)\prod_{p\mid d}\frac{N_p(q,g)}p,
\qquad \Gamma_1^{\rm row}(Z,H)\ge0.                         \tag{15a}
\]

Here `Γ_d(Z,H)=G_{d,α}(Z+H)−G_{d,α}(Z)`; the phase is suppressed
only in this notation.

Consequently the actual signed Brun combination of the continuum is

\[
\sum_d\rho(d)y_0(d)\Gamma_d(Z,H)
=\sum_{\rm rows}\Gamma_1^{\rm row}(Z,H)\,
       \mathcal L\bigl(x_p(q,g)\bigr),
\quad x_p=y_0(p)N_p(q,g)/p.                                 \tag{15b}
\]

Here `L` is the exact polynomial of #2276, not a new sieve:
`L=∏U_j−ΣV_j∏_{i≠j}U_i`, where the bin consists of split primes
`v^(2^(-j-1))<p≤v^(2^(-j))`, `k_j=6+j`,
`U_j=Σ_{r≤2k_j}(−1)^r e_r`, and `V_j=e_{2k_j+1}`.
Its monomial coefficients are precisely the original `ρ(d)`.

**Uniform finite-polynomial lemma.** For all sufficiently large `v`,
and every real vector of variables satisfying

\[
0\le x_p\le a_p:=\frac{4(p+1)}{p(2p-1)},
\]

one has

\[
\mathcal L(x)\ge\frac1{4\log v}.                            \tag{15c}
\]

This uses the two established inputs of #2276: each bin has
`Σ 2/p<3`, and
`V(v)=∏_{p≤v, split}(1−2/p)` satisfies
`V(v) log v→C_W>1`. The rest of the proof is finite and uniform.

By the even Bonferroni inequality, `U_j(x)≥∏_{p in bin}(1−x_p)>0`.
If `V_j(x)>0`, the bin has at least 13 primes. Such a bin cannot contain
5: a bin containing 5 has upper endpoint less than 25 and therefore
has at most the three split primes 5, 13, 17. Thus its primes satisfy
`p≥13`, giving `a_p≤1/5` and

\[
\sum_{p\text{ in bin}}x_p
\le\sum 2/p+\sum_{p\ge13}\frac6{p(2p-1)}
<3+\frac{13}{50}<\frac72.
\]

The correction bound uses
`Σ_{p≥13}6/[p(2p−1)]≤(78/25)Σ_{n≥13}n^(−2)<13/50`.

It follows that `U_j≥exp(−(5/4)(7/2))>e^(−5)` for every bin with
nonzero `V_j`. Hence

\[
\sum_j\frac{V_j}{U_j}
\le e^5\sum_{j\ge0}\frac{(7/2)^{13+2j}}{(13+2j)!}
<\frac{243(7/2)^{13}}{13!\,(1-49/840)}<\frac12.             \tag{15d}
\]

Using the elementary bound `e<3`, `e^5<3^5=243` gives the rational bound
`41523861603/84719697920<1/2`. Thus no decimal approximation to an
exponential is needed. It proves
`L(x)≥(1/2)∏(1−x_p)≥(1/2)∏(1−a_p)`.

The last Euler product differs from the old one by

\[
\frac{1-a_p}{1-2/p}=1-\frac6{(2p-1)(p-2)}.
\]

At 5 the ratio is `7/9`. For all other split primes, `p≥13` and
`6/((2p−1)(p−2))≤3/(p−2)²`. Thus their sum is at most
`3Σ_{n≥11}n^(−2)≤36/121`; their product is at least `85/121`.
The complete ratio is therefore at least
`595/1089>1/2`. Since `V(v)≥1/log v` eventually, (15c) follows.

This is a conditional average along the complete actual row residue
cycle. It is not a positivity assertion about the signed Brun weight
at every actual integer in the short window.

Now (15a)-(15c), and only the `d=1` instance of (11), give uniformly
for every critical window with any fixed `C>0`,

\[
\sum_d\rho(d)y_0(d)\Gamma_d(Z,H)
\ge\frac{\Gamma_1(Z,H)}{4\log v}
\ge\frac{H}{18\log v}                                     \tag{15e}
\]

once `X` is sufficiently large. Indeed
`Γ1=(8/27)H+O(√X log²X)≥(2/9)H` at
`H=C X^(2/3)`. There is no restriction involving `D` in (15e).

### 5.2 Conditional implication to actual Boolean counts

Fix `C>0` and any `0<η≤1/4`, put `v=X^η`, and retain the real
Brun support `D=v^29`. Assume that for all sufficiently large `X`, every
`X/3≤Z≤X`, `H=C X^(2/3)`, and both phases,

\[
\sum_d\rho(d)y_0(d)E_{d,\alpha}(Z,H)\ge-\frac{H}{27\log v}.
                                                               \tag{SG-row}
\]

Then (15e) and the exact identity (10) imply that the signed weighted
count is at least `H/(18 log v)−H/(27 log v)=H/(54 log v)`. The original
pointwise comparison with `16 h_v(m)h_v(m+24)` gives a positive first
moment `≥H/(864 log v)`. The established `q=2` positive-moment bound
`M2≤C_m H(log X)²/(log v)³`, on the exact Boolean support, then gives

\[
B_\alpha(Z,H)\ge\frac{\eta}{864^2C_m}\frac{H}{\log X}.     \tag{16a}
\]

This preserves both native phases, every start, the fixed critical
length, and the actual Boolean object. It states a sufficient missing
single-sided arithmetic gate, not its fulfillment.
Neither absolute values, zero-frequency agreement, nor averaged-start
estimates establish this gate. The allowed `η≤1/4` is precisely the
original positive-moment range; no new large-level spectral estimate
has been assumed or proved.

### 5.3 A uniform payment for the genuinely small row norms

The exact arithmetic remainder can be localized further without a
large-level estimate. For `1≤Q≤X/1152`, split the actual row sum
into `q≤Q` and `q>Q`. Uniformly in the original windows,

\[
E_{\rho,\alpha}^{q\le Q}(Z,H)
\ll_\varepsilon X^\varepsilon
       \bigl(Q+H\sqrt{Q/X}\bigr)
       +(\log v)H\sqrt{Q/X}.                              \tag{16b}
\]

This holds for both phases, all original starts, `0<H≤X`, and
all `v0≤v≤X^(1/4)`, once `X` is sufficiently large. There is no `D`
factor. In particular, for every fixed `C>0`, every fixed
`0<δ≤1/3`, and every `ε>0`, the critical choice
`Q=X^(2/3−δ)`, `H=C X^(2/3)` gives

\[
E_{\rho,\alpha}^{q\le Q}(Z,H)
\ll_{C,\varepsilon,\delta}X^{2/3-\delta+\varepsilon}.       \tag{16c}
\]

Taking `ε<δ` makes it `o(H/log v)`. Thus `q≤√X`, for example,
is entirely payable by the absolute bound `O(X^(1/2+ε))`.

For these rows, once `X` is large, the two real parameter components
have total width `O(H/(√X√q))`. Their raw integer count is at most
this width plus two. Summing over all primitive vectors and all eight
contents gives

\[
\#\{\text{actual matrices in the window with }q\le Q\}
\ll Q+H\sqrt Q/\sqrt X.
\]

At any such actual integer, the complete signed Brun weight satisfies
`|w_v(m(m+24))|≤τ(m(m+24))≪_ε X^ε`. This bounds its actual weighted
small-row sum by the first term of (16b), with no deletion of signs.

For the continuous part, (15c) is positive and
`L(x)≤∏U_j≤∏(1+x_p)≤∏(1+a_p)≪log v`.
The last estimate follows from `a_p=2/p+O(p^(−2))` and the same
fixed-progression Mertens estimate. Thus its small-row continuous
sum is `O((log v) H√Q/√X)`. Subtracting the two
exact quantities proves (16b).

Consequently, the same Boolean conclusion (16a) follows from the
strictly large-row gate, for any one fixed `0<δ≤1/3`,

\[
E_{\rho,\alpha}^{q>X^{2/3-\delta}}(Z,H)
\ge-\frac{H}{27\log v}                                   \tag{SG-large-q}
\]

with the same quantifiers and any fixed `0<η≤1/4`. To retain the
displayed constant, use `Γ1≥(7/27)H`, so the weighted continuum is
at least `7H/(108 log v)`, and pay (16c) by `H/(108 log v)`.
Subtracting the gate's `4H/(108 log v)` leaves `H/(54 log v)`.

This is a split by the actual primitive-row norm `q`. It must not be
called a decomposition by the Laplace spectral parameter. What remains
is a literal large-`q` root/Kloosterman remainder with the original
denominators, not an already-established high-spectral estimate.

### 5.4 Simultaneous large row norm and large effective root conductor

There is a second, independent payment. It applies to the literal
Fourier modes after the exact Gaussian-root compression in §7, and
does not replace the phase or the actual Brun coefficients. The full
prime-power identity is proved in the companion note
`full_salie_phase_interface.md`; the following records
the resulting sufficient gate and its complete error budget.

Write `q=2^e Q`, where `e∈{0,1}` and `Q` is odd, put
`k0=k/2^e`, and omit parity-impossible cases. For each actual Brun
divisor `d` and each `τ mod d` with `τ²=1 mod d`, set

\[
 A_\tau=k_0+gQ\tau,\qquad
 D_\tau=\gcd(A_\tau,dQ),\qquad n_\tau=dQ/D_\tau.
\]

At `d=1` the single branch is `τ=0`. Here `Dτ` is squarefree,
divides `d`, and is coprime to `Q nτ`. The branch's exact odd root
factor is `R(γτ h;nτ)`, where
`R(a;n)=Σ_{z²=−1 (n)}exp(2πiaz/n)` and
`γτ=216^(−1)Aτ/Dτ` is a unit modulo `nτ`. Its effective conductor at
the original nonzero Fourier frequency `h` is

\[
c_\tau(h)=n_\tau/\gcd(h,n_\tau).                           \tag{16d}
\]

All inverses are at their actual moduli. In particular, a prime shared
by `d` and `Q` remains at its full exponent in `nτ`. The native
factor is separately the exact sum on the original modulus 216.

For every `B≥1`, uniformly for `v0≤v≤X^(1/4)`, all original starts,
both phases, and `0<H≤X`, the signed Fourier contribution from
`cτ(h)≤B` satisfies

\[
E_{\mathrm{eff}\le B}=O_\varepsilon(BX^\varepsilon).       \tag{16e}
\]

The same bound holds after restricting to any subset of the row norms
`q`. Here is the convergence and payment argument. Write
`h=(n/c)ℓ`, `(ℓ,c)=1`, within one branch. Exact frequency deflation
gives `R(γh;n)=2^(ω(n)−ω(c))R(γℓ;c)`. With
`ψ0(t)={t}−1/2` off integers and `ψ0(t)=0` at integers, the unit
frequency sine series is the finite expression

\[
 \lim_{K\to\infty}\sum_{\substack{1\le\ell\le K\\(\ell,c)=1}}
        \frac{\sin(2\pi\ell x)}\ell
 =-\pi\sum_{a\mid c}\frac{\mu(a)}a\psi_0(ax),
 \qquad
 |\cdot|\le\frac\pi2\sum_{a\mid c}\frac1a.                 \tag{16f}
\]

Both the native residue set and the root set are invariant under
negation. Thus their product is real, and product-to-sum applies before
the sine-series bound. Including the true four-unit multiplicity,
the `8/π` coefficient, and both endpoints, one branch at one effective
conductor contributes at most

\[
8|\mathcal N|\frac{2^{\omega(n)}}n\sigma(c),
\qquad |\mathcal N|\le216.
\]

Summing over the allowed conductors uses the stronger divisor bound

\[
\sum_{\substack{c\mid n\\c\le B}}\sigma(c)
 \le B\tau(n)^2.
\]

On the original Brun support, `n≤dQ≤(8X+48)v^29=O(X^(33/4))`.
Consequently the last divisor factor is `Oε(X^ε)` with any chosen
positive exponent, before the remaining `d` sum is enlarged.
For completeness the remaining exact local sum is

\[
\sum_{\tau^2=1\ (d)}\frac{2^{\omega(n_\tau)}}{n_\tau}
 =\frac{2^{\omega(Q)}}Q\prod_{p\mid d}c_p,
\quad
c_p=\begin{cases}
 2/p,&p\mid Q,\\
 1+2/p,&p\nmid Q,\ p\mid(gQ)^2-k_0^2,\\
 4/p,&\text{otherwise}.
\end{cases}
\]

The nonzero integer `(gQ)²−k0²` is `O(X²)`. Enlarging the remaining
Brun sum with `|ρ(d)|≤1` bounds it by
`τ(|(gQ)²−k0²|) log v`; this follows from
`(1+a_p)(1−2/p)<1` and the same Mertens lower bound used above.
Finally `Σ_{Q≤8X+48}2^ω(Q)/Q≤(1+log(8X+48))²`. Absorbing these
divisor and logarithmic factors with smaller initial exponents proves
(16e).

There is no unproved rearrangement of a conditionally convergent
series here. For each fixed `X`, the original `d,q,τ` sets and the
divisors `c|nτ` are finite. A common cutoff `h≤T` becomes precisely
`ℓ≤Tc/nτ` in each conductor class. Every limit in (16f) exists,
including its zero value at integer arguments; finite regrouping is
therefore legitimate. This statement does not bound an infinite
absolute Fourier sum.

In fact an elementary divisor-moment argument strengthens (16e) to

\[
 E_{\mathrm{eff}\le B}\ll B(\log(2X))^{19}.                \tag{16g}
\]

Use `Σ_{c|n,c≤B}σ(c)≤Bτ(n)σ_{−1}(n)` instead. After pulling out
`2^ω(Q)τ(Q)σ_{−1}(Q)/Q`, the exact local factors are

\[
\widetilde c_p=\begin{cases}
 \dfrac2p\dfrac{a+2}{a+1}
    \dfrac{\sigma_{-1}(p^{a+1})}{\sigma_{-1}(p^a)},
       &p^a\Vert Q,\ p\mid d,\\
 1+4(p+1)/p^2,&p\nmid Q,\ p\mid(gQ)^2-k_0^2,\\
 8(p+1)/p^2,&\text{otherwise}.
\end{cases}
\]

The shared-prime factor is at most the generic factor. If
`b_p=8(p+1)²/[p²(2p−1)]`, the generic Euler bound is certified by

\[
(1+b_p)(1-2/p)^2
 =1-\frac{4(p^3+7p^2-8p-8)}{p^4(2p-1)}<1.
\]

Each exceptional Euler factor is less than 2 for `p≥13`; its value
at `p=5` is `173/75`. Therefore the `d,τ` sum is at most

\[
\frac{173}{150}(\log v)^2
 \frac{2^{\omega(Q)}\tau(Q)\sigma_{-1}(Q)}Q
 \tau\bigl(|(gQ)^2-k_0^2|\bigr).
\]

Now `2^ω(Q)≤τ(Q)`, `σ_{−1}(Q)≤1+log Q`, and
`τ(|(gQ)²−k0²|)≤τ(|gQ−k0|)τ(gQ+k0)`. The nonzero linear factors
have fixed integer coefficients. Hölder with exponents `(2,4,4)`
bounds their remaining harmonic sum by fourth divisor moments. The
elementary inequality `τ(n)^4≤d16(n)` gives
`Σ_{n≤T}τ(n)^4/n≤(1+log T)^16`, by expanding `d16` as an ordered
16-fold divisor convolution. The same bound holds on either fixed
linear progression after the change `n=|gQ±k0|`: outside finitely
many small `Q`, `1/Q≤2g/n`, and the exceptional nonzero terms are
bounded individually. Thus Hölder costs `O(log^16(2X))`, the
`σ_{−1}` bound costs one logarithm, and the Euler product costs two.
This proves (16g), still uniformly on any selected set of row norms.

Fix now arbitrary constants

\[
C>0,\quad0<\eta\le1/4,\quad0<\delta_1\le1/3,
\quad v=X^\eta,\quad H=CX^{2/3},
\quad Q_*=X^{2/3-\delta_1},\quad
B_*=H/(\log X)^{21}.
\]

Define `E_hi` by the actual signed Fourier formula, retaining exactly
the row norms `q>Q*` and, within each original branch, exactly the
frequencies `cτ(h)>B*`. Keep the two endpoint sine terms together and
retain the original `ρ(d)y0(d)` and native phase. All literal endpoint
atoms are kept outside `E_hi`.

The following is a sufficient **unproved** gate with the original
quantifiers: there exists `X1` such that for every real `X≥X1`, every
real `Z∈[X/3,X]`, and each `α∈{73,181}`,

\[
\boxed{
E_{\rm hi}(Z,CX^{2/3};X^\eta)
 \ge-\frac{CX^{2/3}}{27\log(X^\eta)}.}
                                                               \tag{SG-high-q-c}
\]

To see the implication with explicit constants, first remove the
exact small-`q` remainder of (16b), then the small-effective-conductor
Fourier block only within `q>Q*`, and then the literal atoms only in
those remaining rows. These three disjoint paid pieces have total
absolute size `o(H/log v)`, hence at most `H/(108 log v)` eventually.
In particular (16g) pays the conductor block by `O(H/log² X)`.
The atoms are `Oε(X^ε)` by their actual representation counts and
`|w_v|≤τ`; restricting rows cannot increase that absolute payment.
The true signed continuum is at least `7H/(108 log v)` eventually.
Subtracting the three paid pieces and the gate's `4H/(108 log v)`
leaves `H/(54 log v)` for the original signed weighted count. The
original positive first and second moments therefore give precisely

\[
B_\alpha(Z,CX^{2/3})
 \ge \frac{\eta}{864^2C_m}\frac{CX^{2/3}}{\log X}
\]

for every such start and each phase, once `X` is sufficiently large.
The proof pays only the pieces explicitly identified above. The
large-row, large-effective-conductor one-sided estimate itself remains
unknown. An arithmetic conductor is not a Laplace spectral parameter.

The earlier symmetric power-cut version is also valid: for any fixed
`0<δ2≤1/3`, one can instead set `B*=X^(2/3−δ2)` and use (16e).
All quantifiers and the displayed Boolean constant are unchanged.

## 6. Actual sparse rows force a large negative part in every window

The positive continuous row average does not make most individual row
errors nonnegative. There is a stronger obstruction than a single-row
counterexample: at the critical scale, almost all continuous mass lies
on rows with **no actual selected integer point**. This statement holds
for every original start and separately for each original phase.

Let `Oα(Z,H)` be the set of actual primitive rows `(g,a,b)` having at
least one integer matrix in the original window and phase. It refers
to the original native condition, before imposing any Brun divisor.
The exact matrix bijection and the elementary divisor bound give,
for every `ε>0`,

\[
|O_\alpha(Z,H)|
 \le\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\ (216)}}
       r(m)r(m+24)
 \ll_\varepsilon H X^\varepsilon.                         \tag{16h}
\]

This estimate uses no averaged start. On any actual row the unweighted
continuous increment is
`Γ1row=(2A_native/216)(U_{Z+H}−U_Z)≥0`, where `A_native≤216`.
The square-root inequality gives uniformly, including the tangency
layer,

\[
0\le\Gamma_1^{\rm row}(Z,H)\le4\sqrt{H/q}.               \tag{16i}
\]

Put `Q0=(HX)^(1/2)`. For fixed `C>0` and `H=CX^(2/3)`, this cutoff
is at most `X/1152` for all sufficiently large `X`. The same elementary
small-row integral used in §5.3 gives

\[
 \sum_{q\le Q_0}\Gamma_1^{\rm row}
       \ll H\sqrt{Q_0/X}=H(H/X)^{1/4}.
\]

For the occupied rows with `q>Q0`, combine (16h) and (16i). Therefore

\[
\begin{split}
 \sum_{\mathrm{row}\in O_\alpha}\Gamma_1^{\rm row}
 &\ll_\varepsilon H\sqrt{Q_0/X}
          +HX^\varepsilon\sqrt{H/Q_0}\\
 &\ll_{C,\varepsilon}HX^{-1/12+\varepsilon}=o_C(H)
       \qquad(\varepsilon<1/12).                          \tag{16j}
\end{split}
\]

Since the full continuum is `(8/27)H+O(√X log²X)`, its empty rows
with `q>Q0` carry

\[
 \sum_{\substack{\mathrm{row}\notin O_\alpha\\q>Q_0}}
       \Gamma_1^{\rm row}
       =(8/27+o_C(1))H.                                   \tag{16k}
\]

Now retain the **actual signed Brun weight** and write
`Eρrow=Sρrow−Γρrow`. On every empty row `Sρrow=0` exactly, whereas
the proved conditional continuum lemma gives
`Γρrow≥Γ1row/(4 log v)`. Consequently

\[
\boxed{
 \sum_{\substack{\mathrm{actual\ primitive\ rows}\\q>Q_0}}
        \max\{-E_\rho^{\rm row},0\}
 \ge(2/27-o_C(1))\frac H{\log v}.}                        \tag{16l}
\]

Its precise quantifiers are: for every fixed `C>0`, every fixed
`0<η≤1/4`, and every `ν>0`, there exists `X0(C,η,ν)` such that
for every `X≥X0`, every `Z∈[X/3,X]`, and each `α∈{73,181}`,
the left side is at least `(2/27−ν)H/log v`, with
`H=CX^(2/3)`, `v=X^η`. No artificial row, relaxed determinant, changed
phase, average start, or averaged divisor model appears in this claim.

The coefficient `2/27` exceeds the sufficient signed gate's allowed
negative budget `1/27`. Thus a proof that discards all positive row
remainders and tries to pay the negative parts individually cannot
establish that gate, even if it uses the true arithmetic row phases.
Absolute row-error estimates have the same obstruction. Positive
spikes on a sparse set of occupied rows must be retained and combined
with the negative contributions of empty rows.

This is a limitation of a specified proof mechanism, not a Boolean
empty-window example and not a lower bound for the negative part after
the effective-conductor regrouping. That regrouping already combines
different Gaussian roots; (16l) concerns the literal actual primitive
rows before such combination. It leaves the signed high-conductor
gate (SG-high-q-c) unresolved.

There is a useful stronger form. The same conditional polynomial
satisfies `0<L(x)≤∏(1+a_p)≤log v` eventually. Hence the complete
signed continuous mass of occupied rows together with all `q≤Q0`
rows is at most `Oε(H log v X^(−1/12+ε))=o(H/log v)`. Thus the
left side of (16l) is in fact at least

\[
\Gamma_\rho(Z,H)-o_C(H/\log v),
\]

where `Γρ` is the full true signed Brun continuous term. Almost all
of that actual positive main contribution must be compensated by the
sparse occupied-row spikes. The displayed assertion remains a bound
on the negative variation of the literal row decomposition.

## 6.1 The negative variation persists in the actual remaining q blocks

The preceding literal-row argument does not automatically survive a
change of decomposition. It does survive after a separate proof that
aggregates all Gaussian roots and all contents at each fixed `q`, then
removes the exact low-effective-conductor block and endpoint atoms.
This yields an obstruction directly on the remaining sum in
(SG-high-q-c).

For a fixed original window and phase, let `Sρq`, `Γρq`, and `Eρq`
be the actual count, continuous term, and their difference after
summing all original rows with primitive norm `q`, including every
`g|24`, every Gaussian root, and the four units. Call `q` occupied
if any such row has an actual selected integer point. The number of
occupied `q` is at most the number of actual representation pairs,
hence `Oε(HX^ε)`. Write `r_−1(q)` for the number of roots of `−1`
modulo `q`, with `r_−1(1)=1`. The proved global Gaussian
parametrization gives `r_−1(q)≤τ(q)` and at most `4r_−1(q)` actual
primitive vectors at each `q`. Consequently

\[
0\le\Gamma_{1,q}(Z,H)
 \le128\,r_{-1}(q)\sqrt{H/q}
 \ll_\varepsilon X^\varepsilon\sqrt{H/q}.                 \tag{16m}
\]

The factor 128 allows all eight contents. No independence of roots or
model substitute is involved. With `Q0=√(HX)`, the same split as in
(16j), using sufficiently small divisor-bound exponents in the two
places they occur, proves

\[
 \Gamma_1(\{q\le Q_0\}\cup\{q\text{ occupied}\})=o(H).
\]

It even has a fixed negative power of `X` as a relative error.
Since `0≤Γρq≤(log v)Γ1q`, it follows that

\[
 \sum_{\substack{q>Q_0\\q\text{ empty}}}\Gamma_{\rho,q}
 =\Gamma_\rho(Z,H)-o(H/\log v).                          \tag{16n}
\]

On every empty `q`, the actual original Brun count `Sρq` is zero,
so `Eρq=−Γρq` exactly.

Now let `Fq,≤B` and `Fq,>B` be the two Fourier limits defined by the
actual branch-dependent condition `cτ(h)≤B` or `>B`, after all `g,d`
and all Gaussian roots have been summed inside this one `q`. Let
`Aq` be its exact half-endpoint atom difference. Thus

\[
 E_{\rho,q}=F_{q,>B}+F_{q,\le B}+A_q.                    \tag{16o}
\]

The proof of (16g) takes absolute values at every individual
`g,q,d,τ,c` block before its finite outer sums. It therefore proves
the stronger assertion

\[
 \sum_q|F_{q,\le B}|\ll B(\log(2X))^{19},
\]

not just a bound for the absolute value of their total. The identical
argument is uniform in a common finite Fourier cutoff. Furthermore

\[
 \sum_q|A_q|\ll_\varepsilon X^\varepsilon.
\]

Indeed each actual endpoint matrix has exactly one primitive norm
`q`, while its Brun weight is the same `w_v(Y(Y+24))` for all
matrices at that endpoint. The sum of absolute block weights is
therefore bounded by the two actual endpoint representation counts
times `|w_v|≤τ`, with no level factor.

Take `B=H/(log X)^21` as in (SG-high-q-c). The two preceding
`L1` bounds are `o(H/log v)`. The negative-part map is
1-Lipschitz, so (16o) implies

\[
 \sum_{q>Q_0}(-F_{q,>B})_+
 \ge \sum_{q>Q_0}(-E_{\rho,q})_+
      -\sum_q|F_{q,\le B}|-\sum_q|A_q|.
\]

Combining this with (16n), and noting that `Q0>Q*` eventually, gives
the strengthened theorem

\[
\boxed{
 \sum_{q>Q_*}(-F_{q,>B})_+
 \ge\Gamma_\rho(Z,H)-o(H/\log v)
 \ge(2/27-o(1))\frac H{\log v}.}                         \tag{16p}
\]

Precisely, for each fixed `C>0`, `0<η≤1/4`, `0<δ≤1/3`, and
`ν>0`, there is an `X0(C,η,δ,ν)` such that for every `X≥X0`,
every `Z∈[X/3,X]`, and either native phase, the left side is at
least `(2/27−ν)H/log v`, where `H=CX^(2/3)`, `v=X^η`,
`Q*=X^(2/3−δ)`, and `B=H/(log X)^21`.

This concerns the **actual remaining Fourier blocks**, after each
block has already combined all roots, all contents, the actual signed
Brun coefficients, both endpoints, and all its retained frequencies.
It excludes estimating the final signed sum by discarding its positive
`q` blocks and paying the negative `q` blocks separately. Its negative
budget already exceeds `H/(27 log v)` in every original window.
Any successful proof of that gate must keep cancellation between
different `q` blocks or use an equivalent transformation that retains
it. The theorem does not refute the signed gate: a larger positive
variation can compensate the negative variation. Nor does an arithmetic
modulus `q` become a Laplace spectral parameter by this argument.

## 6.2 The obstruction survives short disjoint groups of moduli

The same proof permits an arbitrary disjoint grouping of a growing
number of `q` values. Fix the parameters of (SG-high-q-c), and fix
`0<δb≤1/6`. For each sufficiently large `X`, let
`1≤L≤X^(1/6−δb)`, and let `P` be any partition of the finite set

\[
 \{q\in\mathbf N:Q_*<q\le8X+48\}
\]

into disjoint sets `J` with `|J|≤L`. The partition may depend on the
window and phase. Write `FJ=Σ_{q∈J}Fq,>B`, where `B=H/(log X)^21`
and each Fourier limit is the actual one above. Uniformly over every
such partition,

\[
\boxed{
 \sum_{J\in\mathcal P}(-F_J)_+
 \ge\Gamma_\rho(Z,H)-o(H/\log v)
 \ge(2/27-o(1))\frac H{\log v}.}                         \tag{16q}
\]

All original quantifiers are retained: for each fixed `C,η,δ,δb`
in their displayed ranges and each `ν>0`, one `X0` works for every
`X≥X0`, every original `Z`, either phase, every allowed `L`, and
every such disjoint partition, with the last `o(1)` replaced by `ν`.

To prove this, call a group occupied when **at least one actual
selected integer point** has its primitive norm in that group. This
definition does not mean that its signed Brun count is nonzero: signed
cancellation must not be confused with an empty group. Disjointness
gives at most `Oε(HX^ε)` occupied groups. Set

\[
 Q_L=L\sqrt{HX}\le\sqrt C\,X^{1-\delta_b}.
\]

For all sufficiently large `X`, `Q*<QL≤X/1152`. All `q≤QL`
continuous mass is at most

\[
 H\sqrt{Q_L/X}=H\sqrt L\,(H/X)^{1/4}.
\]

For the high-`q` part of each group, (16m) gives a bound
`Oε(LX^ε√(H/QL))`. Multiplying by the number of occupied groups,
and allocating the two divisor exponents so their sum is `ε`, gives

\[
 \Gamma_1(\text{occupied groups},q>Q_L)
 \ll_\varepsilon HX^\varepsilon L\sqrt{H/Q_L}
 =HX^\varepsilon\sqrt L\,(H/X)^{1/4}
 \ll_C H X^{\varepsilon-\delta_b/2}=o(H),
\]

after choosing `ε<δb/2`. The fixed power saving survives multiplication
by `log v`; hence empty groups carry
`Γρ−o(H/log v)` of the true continuous term. On an empty group,
the actual original count is exactly zero. Finally the sum of absolute
low-conductor and atom changes after grouping is no larger than their
already proved sum before grouping. The negative-part Lipschitz
argument proves (16q).

Thus discarding positive grouped blocks and paying their negative
blocks separately still cannot meet the `1/27` budget, even after
combining any `X^(1/6−δb)` moduli at a time. This statement concerns
that specified disjoint-grouping mechanism; it places no bound on the
signed total of all the groups.

## 6.3 A rigorous rowwise phase-blind payment barrier

Define the rowwise phase-blind certificate as the sum of the guaranteed
integer counts `floor(length)` on each connected real interval of
allowed `t`, before imposing parity or any native/congruence filters.
This is the most favorable unfiltered version of the usual per-row
`length−1` payment. The filtered version cannot exceed this raw guarantee
if it only uses lengths independently on its residue intervals.
Indeed, for any original component of length `ℓ`, its residue components
each have scaled length `ℓ/P`, and
`|A| floor(ℓ/P)≤P floor(ℓ/P)≤floor(ℓ)`. This scope does not exclude
methods which exploit the arithmetic dependence between the two arms
or between distinct rows.

**Proposition.** For all sufficiently large real `X`, every
`X/3≤Z≤X`, and every `1≤H≤X/20000`, this certificate is at most

\[
1024\,H^2/X.                                               \tag{16}
\]

In particular, for every fixed `C>0`, at `H=C X^(2/3)` its size is
`O_C(X^(1/3))`, for every permitted start, hence `o(H/log X)`.
This is a theorem about a proof mechanism; it is not an upper bound
on the actual matrix count or Boolean count.

**Proof.** Fix `g|24` and let `A=4Z+48−g²q−k²/q`. If
`q≤X/(2g²)` and `X≥2000`, then `A≥X/2`. The allowed parameters form
two intervals, each of length

\[
\ell=\frac{\sqrt{A+4H}-\sqrt A}{\sqrt q}
\le\frac{2\sqrt2H}{\sqrt X\sqrt q}.                        \tag{17}
\]

Hence a positive `floor(ℓ)` can occur only for `q≤8H²/X`.
For `q≥X/(2g²)`, the total width is at most
`4√(H/q)≤4√(2g²H/X)<1` under `H≤X/20000`, since `g≤24`.
This also covers the outer tangency `A<0` and all content values;
there is no positive raw length guarantee in this region.

For the small rows, use the elementary lattice bound

\[
\sum_{0<|v|\le R}|v|^{-1}\le8R
\]

(group points by `max(|a|,|b|)`). Summing the two interval lengths in
(17) over `q≤8H²/X` gives at most `128H²/X` for each content.
There are eight divisors of 24. This proves (16).

The raw certificate already counts matrices with all their representation
multiplicities. A Boolean deduction by division by multiplicity or by a
moment inequality cannot turn this `O(H²/X)` guaranteed matrix count
into an `H/log X` lower bound. Additional arithmetic information about
the fractional phases is required.

### 6.1 Two stronger, explicitly scoped versions

The same exponent barrier holds even if the two arms of one row are
handled jointly, provided the proposed lower bound is required to hold
for every common real translation of that row's parameter set. Its
integer count, averaged over one translation period, is the total real
length. An integer lower bound valid for every translation is therefore
at most the floor of that total length. It vanishes when the total
width is less than one. Repeating the preceding argument with
`q≤32H²/X` gives a total guarantee at most `2048H²/X`.
This permits a joint two-arm argument but still excludes use of the
actual arithmetic phase `r/q`; it does not exclude cross-row methods.

There is also a direct frequency obstruction for a phase-uniform
trigonometric minorant. Let `F(φ)` be the nonnegative periodic count
obtained from an actual row's shell and its selected residue classes
by applying a common translation `φ`. If a real trigonometric
polynomial `T` of degree at most `K` satisfies `T≤F` for every `φ`,
and

\[
(K+1)\,\operatorname{meas}(\operatorname{supp}F)<1,
\]

then its constant coefficient is nonpositive. Indeed a translate of
the `K+1` equally spaced points can avoid the support entirely: the
measure of forbidden translations is at most `(K+1)meas(supp F)<1`.
At all those points `T≤0`, and their average equals the constant
coefficient exactly, because the degree is at most `K`.

For the actual high-row families in §8, the periodic count's mean is
`(1+o(1))H/(27X)`, and its support measure is no larger. Thus a
phase-uniform pointwise minorant with positive constant coefficient
requires

\[
K+1\ge(27/C+o(1))X^{1/3}
\quad\text{at }H=CX^{2/3}.
\]

This excludes a rowwise positive minorant using only `K=o(X^(1/3))`
frequencies. It concerns a specified proof mechanism for actual row
functions, not a counterexample to the full Boolean count or a bound
on the true combined signed Fourier sum.

## 7. Gaussian root compression with exact multiplicity four

The primitive-row sum admits a complete root-of-minus-one reformulation.
For every `q≥1`, the primitive integer pairs `a²+b²=q`, modulo the four
unit rotations, are in bijection with

\[
\mathcal Z(q)=\{z\bmod q:z^2+1\equiv0\pmod q\}.            \tag{17a}
\]

For `q>1`, the map is `z=−a b^{-1} mod q`: primitivity implies
`gcd(b,q)=1`. For surjectivity, consider
`I_z=(q,i−z)⊂Z[i]`, the kernel of the surjection `i↦z` onto `Z/qZ`.
Its index is `q`. Since the Gaussian integers are Euclidean, this ideal
has a generator `a+bi` of norm `q`. This generator is primitive: if an
ordinary integer `ℓ>1` divided both coordinates, its principal ideal
would be contained in `ℓZ[i]`, contrary to the imaginary coefficient
1 in `i−z`. The four generators are exactly its unit rotations. At
`q=1` take the unique residue `z=0`; the ideal `(1)` gives the same
four norm-one vectors, so the formula includes this edge case.

Fix the canonical `r=kz mod q` in `[0,q)`, and use `r=0` for `q=1`.
For any generator `(a,b)` the particular second row

\[
w_0=\left(\frac{ra-kb}{q},\frac{rb+ka}{q}\right)
\]

is integral, has determinant `k`, and has dot product `r` with `(a,b)`.
Thus all remaining data can be written without choosing a generator:

\[
m_t=\frac{g^2q+(r^2+k^2)/q+2rt+qt^2-48}{4}.                \tag{18}
\]

In the determinant-24 matrix set, `m_t∈Z` is equivalent to the original
inverse parity conditions. Indeed `||M||²≡0 (mod 4)` forces either
all four matrix entries odd or all even; conversely the inverse parity
conditions together with even determinant force these same two patterns.
Native membership is therefore specified exactly by

\[
t_0\in\mathbb Z/P\mathbb Z,\quad m_{t_0}\in\mathbb Z,
\quad m_{t_0}\equiv\alpha\pmod{216},
\quad d\mid m_{t_0}(m_{t_0}+24).                            \tag{19}
\]

Right multiplication of `M` by a Gaussian unit rotation preserves
determinant, the original norm, the two inverse parities, the native
phase, and the full `t` count. Consequently every `(g,q,z)` term
has multiplicity exactly four. In (9), one may replace the primitive
`(a,b)` sum by `4Σ_{q≥1}Σ_{z∈Z(q)}`, with (18)-(19) and

\[
\vartheta=\frac{(kz\bmod q)+qt_0}{216dq}.                   \tag{20}
\]

This is a genuine original-denominator root sum. Primes shared by `q`
and `d`, and the factor 2 when `q` is even, are retained. The congruence
`z²=−1 mod q` is being used in a proved global integer parametrization;
it is not substituted for actual determinant solutions.

## 8. Actual infinite high-row controls

Take `a=17+432j` for phase 73, or `a=61+432j` for phase 181, and

\[
M_a=\begin{pmatrix}a&1\\a-24&1\end{pmatrix},\qquad
m_a=\frac{a^2-24a+265}{2}.
\]

These are actual determinant-24 matrices with `g=1`, `q=a²+1`, and
the two displayed norm identities

\[
m_a=((a-1)/2)^2+((a-23)/2)^2,\quad
m_a+24=((a+1)/2)^2+((25-a)/2)^2.
\]

For every fixed `C>0`, put `X=m_a`, `H=C X^(2/3)`. For all sufficiently
large `j`, both intervals `(X−H,X]` and `(X,X+H]` have allowed starts
in `[X/3,X]`. In this **one actual primitive row**, the first interval
contains exactly one selected point and the second contains none.
To verify this, the parity-admissible parameters are odd `t`, with

\[
m(t)=\frac{(1+t^2)a^2-48at+t^2+529}{4}.
\]

For large `a`, its smallest value on odd `t` is `m(1)=X`; the next
value is `m(-1)=X+24a`, which is in neither native phase because
`9∤a`. All other odd `t` have `m(t)≥m(3)=5X+24a−528`, outside both
critical intervals. Their individual continuous widths tend to zero,
so an independent floor-of-length payment is zero in both intervals.

In fact the row remainders have rigorously opposite signs. The selected
`t mod 216` sets are respectively
`{1,55,137,191}` and `{1,23,55,185}`; changing `a` by 432 preserves
these sets. Hence its unweighted continuous term is `U_Y/27`. Since
`q∼2X`, `U_X→1`, and `dU_Y/dY=2/(qU_Y)`, the two adjacent critical
windows satisfy

\[
E^{\mathrm{row}}_\alpha(X-H,H)
 =1-(1+o(1))\frac{H}{27X}>\frac12,
\qquad
E^{\mathrm{row}}_\alpha(X,H)
 =-(1+o(1))\frac{H}{27X}<0.                                \tag{21}
\]

The quantified statement is: for every fixed `C>0` and each native
phase there are arbitrarily large `X` with both of these actual
row controls at the same `H=C X^(2/3)`. Thus a pointwise claim that
every original high-row endpoint remainder is nonnegative is false,
already for `d=1`. Cancellation between different rows remains possible.

This is an infinite actual-row control of endpoint signs and of the
scope of (16), not a claim that either whole Boolean window is empty.

## 9. Scope and verification

The independent script `row_verify.py` enumerates the determinant rows
and, through a completely separate pair-of-squares enumeration, checks
every coefficient for `0≤m≤5000`. It also checks the exact progression
formula on `d=1,5,13,65`. Both native phases have real positive and
negative Boolean controls. Those finite checks validate the algebra and
conventions, not a new asymptotic bound.

`local_density_check.py` uses direct finite matrix enumeration modulo 8
and 27, without the Bezout parser, and independently checks split
densities through representation-coordinate enumeration at
`p=5,13,17,29`. `root_verify.py` is a third independent implementation:
it enumerates roots `z²=−1 mod q`, computes Gaussian gcd generators,
checks all inverse parities, and reconstructs every coefficient for
`0≤m≤1500` from root orbits with multiplicity four. It imports neither
of the earlier programs. All three finite replays passed.

`conductor_sawtooth_check.py` independently checks the new effective
conductor payment algebra with rational arithmetic only. It enumerates
the original `216d` residue set on one side, and uses independently
constructed CRT residues and the finite Möbius identity (16f) on the
other. All 1760 exact endpoint comparisons passed, including 224
deliberately chosen integer endpoints and shared prime powers in `q,d`.
The effective-conductor components include 1440 negative and 1370
positive values. No sign assumption and no truncated numerical Fourier
series was used. These finite controls verify the decomposition, not
the unknown estimate (SG-high-q-c).

`sparse_rows_check.py` checks the empty-row mechanism independently.
Actual occupied rows come from signed square representations; total
continuous row multiplicities come from a prime-factor sieve for roots
of minus one and the proved four-unit multiplicity. At the exact
critical window `X=Z=10^6`, `H=10^4`, `C=1`, with the actual
`v=X^(1/4)` split primes `{5,13,17,29}`, it gives:

| Quantity | α=73 | α=181 |
|---|---:|---:|
| Actual Boolean count | 12 | 6 |
| Actual signed representation-pair count | 2048 | 1024 |
| Fraction of unweighted continuum on occupied rows | 0.0037276084 | 0.0010698499 |
| Fraction of true Brun continuum on empty rows | 0.9959594786 | 0.9988858589 |
| Actual Brun weighted count | 1300.79030303 | 586.28491228 |
| True Brun continuous term | 1235.86522651 | 1235.86522651 |
| Actual signed endpoint remainder | +64.92507652 | −649.58031423 |

All actual matrices, determinant and phase checks, prime flags, and
Boolean support are integral checks, and the Brun sums are rational.
The sign controls also have an exact integer certificate: bounding each
square root by its integer floor and ceiling, then rounding the
positive rational summands outward on a `10^(-9)` grid, gives

\[
\frac{1235095324099}{10^9}\le\Gamma_\rho\le
\frac{1236662969877}{10^9},
\qquad 1235<\Gamma_\rho<1237.
\]

Thus the same actual window has rigorously `Eρ,73>63` and
`Eρ,181<−648`, without using a floating-point approximation to decide
either sign. The more detailed decimal values above are for display.
Every bin in these finite
examples has fewer than 13 primes, so the original Brun polynomial is
exactly its full finite product; no altered weight is substituted.
The two remainder signs are actual full-window controls, but they do
not prove or refute an eventual asymptotic gate. There are twelve
reported cases in total, with `X=10^4,10^5,10^6`, admissible starts
`ceil(X/3)` and `X`, and both original phases.

The proposition (11), the exact signed sum (9)/(15), and the scoped
rowwise barrier (16) are proved here. A lower bound for (9) with the
actual Brun signs and polynomial sieve level remains unproved. The
critical every-window Boolean `H/log X` claim remains UNKNOWN.
