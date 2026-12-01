# Native mod-216 fixed-gap Boolean lower bound in every sufficiently long window

Status: PROVED using the two identified published inputs below. The full chain was independently audited by the root researcher and a separate arithmetic auditor; the latter's record is `../audits/long_window_arithmetic_audit.md`. The body is frozen after acceptance of the improved `theta>5/6` range. This is a positive-order entrance. It does **not** supply the sharp constant required for nonnegative centered covariance, and it does not prove inert Möbius cancellation.

## 1. Statement and exact quantifiers

Write `b(m)=1` if the positive integer `m` is a sum of two integer squares, and write
`r(m)=#{(u,v) in Z^2:u^2+v^2=m}`. Fix either `alpha=73` or `alpha=181` modulo 216.

**Theorem.** For every real `theta` with

\[
             5/6<\theta\le1,
\]

there are constants `c_theta>0` and `X_theta` such that, for every real `X>=X_theta`, every real `Z` with `X/3<=Z<=X`, and every real `H` with `X^theta<=H<=X`,

\[
 \#\{Z<m\le Z+H:\ m\equiv\alpha\pmod {216},\ b(m)b(m+24)=1\}
       \ge c_\theta H/\log X.                                      \tag{T}
\]

The constants work for both alpha simultaneously. Every counted pair has actual `gcd(m,m+24)=1`.

Consequently, for all sufficiently large `X`, every even `c>=4` with
`2 sqrt(X)<=3^c<=X/2`, `s=3^c+1`, `t=3^c+25`, every `a in {71,179}`, and every
`X^theta<=H<=X`,

\[
 \#\{X<n\le X+H:\ n\equiv a\pmod {216},\ b(n-s)b(n-t)=1\}
      \ge c_\theta H/\log X.                                      \tag{T-native}
\]

Indeed `m=n-t`, `t=106 mod 216`, so alpha is 181 for a=71 and 73 for a=179, and
`Z=X-t` belongs to `[X/3,X]` for `X>=150`. Actual norm pairs automatically survive every finite inert-prime filter `F_W`; no condition on W enters this lower bound.

## 2. Precisely identified published inputs

Only two analytic inputs are used.

**Circle in an arbitrary progression (Tolev).** Put
`eta(q,a)=#{(u,v) mod q:u^2+v^2=a mod q}`. Then

\[
 \sum_{n\le y,\ n\equiv a(q)}r(n)
   ={\pi\eta(q,a)\over q^2}y
    +O\big((q^{1/2}+y^{1/3})(a,q)^{1/2}\tau(q)^4\log^4y\big).       \tag{C}
\]

Source: D. I. Tolev, *On the remainder term in the circle problem in an arithmetic progression*, Proc. Steklov Inst. Math. 276 (2012), 261–274, Theorem (10). DOI `10.1134/S0081543812010233`. The identical statement is reproduced as Lemma A.1 of O. McGrath, Math. Ann. 384 (2022), 1343–1407, DOI `10.1007/s00208-021-02321-4`. Tolev's published paper is indexed at `https://www.mathnet.ru/eng/tm3367`; the author's manuscript `https://arxiv.org/pdf/1106.3474` was checked, including Theorem (10) on its page 3. Our moduli are below `y^(2/3)` in every application, so the proof does not depend on interpreting the theorem beyond that range.

**A weak lower Brun sieve (Hooley).** There are absolute constants `0<a_2<1`, `C_0,C_3>0` such that, for all sufficiently large `D`, with `v=D^(a_2)`, there is a function `rho(d)` supported on squarefree `d<=D` with all prime divisors `p<=v`, `p=1 mod4`, satisfying

\[
 |\rho(d)|\le C_0,\qquad
 \sum_{d\mid M}\rho(d)\le 1_{(M,\prod_{p\le v,p\equiv1(4)}p)=1}
       \quad(M\ge1),                                             \tag{B1}
\]

\[
 \sum_d {\rho(d)2^{\omega(d)}\over d}\ge {C_3\over\log v}.         \tag{B2}
\]

Source: C. Hooley, *On the intervals between numbers that are sums of two squares. III*, J. reine angew. Math. 267 (1974), 207–218, Lemma 1(ii), printed p.212, together with (2),(3), p.210. DOI `10.1515/crll.1974.267.207`. These pages were visually read from the original GDZ scan. No optimization of `a_2` is needed. This is a published sieve lemma, not an assumption about Boolean correlations.

## 3. Actual weighted joint distribution in the original phases

All primes in `A,B` below are `1 mod4`; A,B need not be squarefree. Assume `(A,B)=1`. Define

\[
 \psi(p^e)=e+1-e/p,\quad
 F(p^e)={\psi(p^e)\over p^e(1+1/p)},\quad F(1)=1,
\]

and extend both multiplicatively on split-supported integers. For either native alpha put

\[
 S_{A,B}(Y)=\sum_{\substack{m\le Y,\ m\equiv\alpha(216)\\A\mid m,\ B\mid m+24}}
                                      r(m)r(m+24).
\]

**Lemma 1.** For every epsilon>0, uniformly for `AB<=Y^(1/8)` and large Y,

\[
 S_{A,B}(Y)={8\over27}YF(A)F(B)
              +O_\epsilon(ABY^{5/6+\epsilon}).                    \tag{1}
\]

**Proof.** Write `chi=chi_4`, `T=sqrt(Y)`, and `g(p)=1-chi(p)/p`. Since `m=1 mod4`, the exact divisor identity is

\[
 {r(m)\over4}
   =2\sum_{d\mid m,d\le T}\chi(d)
       -\sum_{d\mid m,m/T\le d\le T}\chi(d).                      \tag{2}
\]

The congruences in each inner circle sum have a solution precisely when `(d,6B)=1`; even d already have chi(d)=0. With `L=[A,d]`, that inner sum concerns `u=m+24` in one progression modulo `Q=216BL`, with

\[
 u\equiv\alpha+24\pmod {216},\quad u\equiv24\pmod L,\quad
 u\equiv0\pmod B.                                                \tag{3}
\]

Here `(u,Q)=B` for the specified residue, because all primes of `BL` are coprime to 6, and `(B,L)=1`. The lower bound `m>=1` introduces no unwanted terms into the circle sum: the least positive member of the residue `alpha+24 mod216` is 97 or 205, both exceeding 24.

The local circle density in (3) can be calculated exactly. At 8 the two possible unit residues 1 and 5 each have 16 ordered solutions, and at 27 every unit has 36 solutions. Their combined density is `1/81`. At an odd prime power `p^e` with unit residue, the density is `(1-chi(p)/p)/p^e`. At `p^e||B`, the density is `psi(p^e)/p^e`: use `(x+iy)(x-iy)=0 mod p^e`, since `p=1 mod4`, to count `p^e(1+e(1-1/p))` ordered pairs. Therefore the main coefficient of each inner circle sum is

\[
       {\pi\over81}{\psi(B)\over B}
            {g(\operatorname{rad}(Ad))\over[A,d]}.                \tag{4}
\]

This is a density computation inside (C); the errors from all actual circle counts will now be summed. Put

\[
 f_A(d)={g(\operatorname{rad}(Ad))\over[A,d]},\qquad
 G(d)=d\chi(d)f_A(d)1_{(d,6B)=1}.
\]

We need the elementary uniform bound

\[
       \left|\sum_{d\le U}G(d)\right|\le2B(1+\log U).            \tag{5}
\]

For completeness, let `c_A=g(rad A)/A`. The Dirichlet convolution for G is
`G=c_A (chi * h * w)`, where `h(n)=mu(n)/n` if `(n,6AB)=1`, and is 0 otherwise. The finite multiplicative coefficient w has local polynomials

\[
 w_3(z)=1+z;\quad w_p(z)=1-z\ (p\mid B);\quad
 w_p(z)=1+\sum_{j=1}^e(p^j-p^{j-1})z^j\ (p^e\Vert A).
\]

These identities follow by comparing local generating series. Since the partial sums of chi are bounded by 1 and
`c_A sum_j |w(j)|=2 g(rad A) 2^omega(B)<=2B`, (5) follows from the harmonic-sum bound. Partial summation gives

\[
 \sum_{d\le T}\chi(d)f_A(d)1_{(d,6B)=1}
       =L_{A,B}+O(B\log(2T)/T),\quad
 \sum_{d\le T}d\chi(d)f_A(d)1_{(d,6B)=1}=O(B\log(2T)).            \tag{6}
\]

The convergent infinite sum has value

\[
 L_{A,B}={3\over\pi}F(A)\prod_{p\mid B}(1+1/p)^{-1}.             \tag{7}
\]

Indeed the baseline product is
`prod_{p>=5}(1+chi(p)/p)=3/pi`; this follows from `L(1,chi)=pi/4` and `zeta(2)=pi^2/6`, with the same convergent convolution that established (5). At `p^e||A` the local series is `psi(p^e)/p^e`, replacing `1+1/p`; at `p|B` the local series is 1.

Inserting (C) and (4) into (2), the main term is

\[
 {4\pi\over81}{\psi(B)\over B}
       \sum_{d\le T,(d,6B)=1}\chi(d)f_A(d)(2Y-dT+24).
\]

By (6),(7) this equals `(8/27)YF(A)F(B)+O(B sqrt(Y) log(2Y))`. For each d, `(Delta,Q)=B`, and `Q<=216ABd`. Summing the errors in (C) over `d<=sqrt(Y)` contributes at most

\[
 O_\epsilon\big((A^{1/2}B Y^{3/4}+B^{1/2}Y^{5/6})(ABY)^\epsilon\big),
\]

which has the asserted weaker form. For both circle endpoints `Y+24` and `d sqrt(Y)+24`, our bound `AB<=Y^(1/8)` gives `Q<< endpoint^(2/3)`, with an absolute power saving for large Y. This proves (1). ∎

Let N(m)=m(m+24). On either native phase `(m,m+24)=1` because m is odd and coprime to 3. For a split-supported integer lambda, distributing its prime powers between the two coprime factors gives, from (1),

\[
 \sum_{\substack{m\in(Z,Z+H],\ m\equiv\alpha(216)\\\lambda\mid N(m)}}r(m)r(m+24)
       ={8\over27}H\,G_0(\lambda)
             +O_\epsilon(\lambda X^{5/6+\epsilon}),              \tag{8}
\]

uniformly when `X/3<=Z<=X`, `H<=X`, and `lambda<=(X/3)^(1/8)`, where

\[
               G_0(p^e)=2F(p^e).
\]

The factor `2^omega(lambda)` from the assignments is absorbed in `X^epsilon`. Equation (8) is obtained by subtracting two **weighted asymptotic formulas with errors**. No subtraction of cumulative Boolean lower bounds is used.

## 4. Squarefree split factors, with a uniform truncation error

Let `Q_sf(m)` be the indicator that no prime `p=1 mod4` has `p^2|N(m)`. For squarefree split-supported d put

\[
 A_d=\sum_{\substack{m\in(Z,Z+H],\ m\equiv\alpha(216)\\d\mid N(m)}}
           Q_{\rm sf}(m)r(m)r(m+24).
\]

Set `R=X^eta`. Provided `d R^2<=(X/3)^(1/8)`, Möbius inversion and (8) give

\[
 A_d={8\over27}H B_* g_*(d)
       +O_\epsilon\big(dR^3X^{5/6+\epsilon}
                         +H R^{-1/2}X^\epsilon+X^{1/2+\epsilon}\big), \tag{9}
\]

where

\[
 B_* =\prod_{p\equiv1(4)}(1-G_0(p^2))>0,\quad
 g_*(p)={G_0(p)-G_0(p^2)\over1-G_0(p^2)}
           ={4(p-1)\over p^2+2p-4}.                             \tag{10}
\]

Here are the details of both discarded tails. Write
`Q_sf(m)=sum_{Delta^2|N(m), Delta split-squarefree} mu(Delta)`.
For `Delta<=R`, apply (8) with `lambda=[d,Delta^2]<=d Delta^2`; summing the error is `O(dR^3X^(5/6+epsilon))`.

For `Delta>R`, coprimality of m and m+24 yields `Delta=Delta_1 Delta_2`, `Delta_1^2|m`, `Delta_2^2|m+24`, and either `Delta_1>sqrt(R)` or `Delta_2>sqrt(R)`. The divisor bounds for `r(m)r(m+24)` and for the number of the other factor give

\[
 \sum_m r(m)r(m+24)\sum_{\Delta>R,\Delta^2\mid N(m)}1
   \ll_\epsilon X^\epsilon
       \sum_{q>\sqrt R}^{O(\sqrt X)}(H/q^2+1)
   \ll_\epsilon H R^{-1/2}X^\epsilon+X^{1/2+\epsilon}.            \tag{11}
\]

The use of H here is essential: in either interval of length H, the number of multiples of `q^2` is at most `H/q^2+1`. This holds after dropping `d|N(m)`, so it is uniform in d. Finally,

\[
 \sum_{\Delta>R}G_0([d,\Delta^2])
       \ll_\epsilon d^\epsilon R^{-1+\epsilon}.                 \tag{12}
\]

For example `G_0([d,Delta^2])<=4^omega(d) 6^omega(Delta)/Delta^2`; apply the elementary divisor bound. This tail, multiplied by H, is absorbed in (9), after adjusting epsilon. The absolutely convergent full Euler product is exactly `B_* g_*(d)`. This proves (9). Every factor of B_* is positive, and `G_0(p^2)=O(p^-2)`, proving `B_*>0`.

## 5. A pointwise Boolean minorant and completion

Define

\[
 Y(p)={p^2+2p-4\over2p(p-1)},\qquad Y(d)=\prod_{p\mid d}Y(p).
\]

For split primes `1/2<Y(p)<1`, and the exact local cancellation is

\[
                        Y(p)g_*(p)=2/p.                          \tag{13}
\]

The sieve property (B1) implies the pointwise inequality

\[
           \sum_{d\mid N}\rho(d)Y(d)\le2^{-\omega_v(N)},         \tag{14}
\]

where omega_v counts split prime divisors at most v. One elementary proof is to choose, from the finite set of such prime divisors of N, each prime independently with probability Y(p), and average (B1) over the resulting subset. The left side becomes the displayed divisor sum; the right side becomes `prod(1-Y(p))<=2^(-omega_v(N))`. This is only a proof of a pointwise algebraic inequality; no probabilistic model for the integer values m is being introduced.

If `Q_sf(m)=1` and `b(m)b(m+24)=1`, the exact representation formula and coprimality give

\[
          r(m)r(m+24)=16\,2^{\omega_*(N(m))},                    \tag{15}
\]

where omega_* counts all split prime divisors. With `v=X^beta`, `m,m+24<=3X`, the number of split prime divisors exceeding v is at most `3/beta` for large X. If the Boolean product is 0, the representation product is 0. Thus, for every m in the native phase,

\[
 b(m)b(m+24)\ge {2^{-3/\beta}\over16}\,
      Q_{\rm sf}(m)r(m)r(m+24)\sum_{d\mid N(m)}\rho(d)Y(d).      \tag{16}
\]

This is the step that converts representation multiplicity to actual Boolean joint mass; it is a pointwise inequality, not a marginal or CRT substitute.

To finish, let

\[
 e=\theta-5/6>0,\quad \delta=e/16,\quad \eta=e/4,\quad
 D=X^\delta,\quad R=X^\eta,\quad \beta=a_2\delta.
\]

Since `theta<=1`, `delta+2eta<1/8`, so (9) applies for every d in the sieve support. Summing (16), then using (9), (13), (B2), and `Y(d)<=1`, gives

\[
 \begin{split}
 \sum_{\substack{m\in(Z,Z+H]\\m\equiv\alpha(216)}}b(m)b(m+24)
 &\ge {2^{-3/\beta}\over16}\left[
       {8\over27}H B_*{C_3\over\log v}
       +O_\epsilon\left(D^2R^3X^{5/6+\epsilon}
                         +D H R^{-1/2}X^\epsilon
                         +D X^{1/2+\epsilon}\right)\right].
 \end{split}                                                     \tag{17}
\]

The three errors, before the harmless factor `X^epsilon`, have sizes

\[
       X^{5/6+7e/8},\qquad H X^{-e/16},\qquad X^{1/2+e/16}.
\]

Choose the free epsilon smaller than `e/64`. Since `H>=X^theta`, all three errors are `o_theta(H/log X)`, uniformly in Z,H and alpha. This proves (T). For instance one may take, after increasing `X_theta`,

\[
           c_\theta={2^{-3/\beta}\over16}
                   {4 B_* C_3\over27\beta}>0.                   \tag{18}
\]

No numerical value for the sieve constants `a_2,C_3` is asserted. Formula (18) specifies precisely how the existential lower constant depends on the published weak sieve lemma.

## 6. What this does and does not settle

This fills a positive-order fixed-gap entrance, on the actual two native phases, for every window exponent strictly exceeding 5/6. The theorem is uniform in the permitted growing native label parameter c and requires no finite-W approximation. In particular every dyadic native interval has at least `c X/log X` actual joint hits.

It does not show nonnegative centered covariance. N4's required native centered lower threshold is `4/prod_{p>W,p=3 mod4}(1-p^-2)>4` after its specified normalization. The constant in (18) is small and is not compared favorably with that threshold. It also says nothing about cancellation in a prescribed long and unbalanced inert Möbius panel: the proof changes to a split-prime representation minorant and proves a Boolean lower bound only.

The interval exponents between the existing logarithmic bad-window constructions and 5/6 remain unclassified by these arguments. The exponent 5/6 comes from summing Tolev's individual circle errors in Lemma 1; no optimality claim is made. The earlier provisional 41/42 range came from replacing H by X in (11); retaining the actual window length gives the stated improvement.
