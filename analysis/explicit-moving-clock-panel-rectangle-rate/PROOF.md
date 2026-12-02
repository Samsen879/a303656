# Explicit finite-to-rectangular error for growing A303656 clock panels

The eight known native gates can be held fixed while additional certified clocks enter through an increasing height cutoff. At height $Y$ retain enough odd-valuation bands that $p^{2k_p}\ge Y^4$ for each selected lifting prime. The schedule below ensures that, if $X$ is the shorter side of the rectangle, the empirical union of the selected full gates differs from that panel's limiting rectangular frequency by at most
\[
\frac{2}{\sqrt X}+\frac{Y+6}{Y^4}+\frac{8(Y+6)}{X}.
\]
Here $Y=\Theta(\log X/\log\log X)$ and the exact height is given by an integer inequality. The bound is uniform in the position of the rectangle and allows dependent clocks.

## Setting and admissibility

On the native nonnegative grid write
\[
A=(7969+2520\sqrt{10})/31,\quad B=(3+\sqrt{10})^{10},
\quad A^jB^n=x+y\sqrt{10},\quad z=(y/5)^2,\quad
Q(j,n)=100z^2+36z+5.
\]
The source identity $(11U+H)^2-11F_w=100V$ and $V=31^{4j}Q$ imply that an odd valuation at a prime where $11$ is a nonsquare excludes every rational offset. Indeed, with $m=\min(v_p(a),v_p(b))$, the nonzero norm $a^2-11b^2$ divided by $p^{2m}$ reduces to a nonzero unit. A zero coordinate has valuation $+\infty$ in this calculation. The rigid tests at $11$ and $23$ are the established finite clock conditions and together have common period $R=12$ in both native coordinates. [Public four-prime baseline](https://github.com/Samsen879/a303656/pull/2613) · [Pinned source identity](https://github.com/Samsen879/a303656/blob/66e3d3e65c8cc1379437f2ceebaf74aff706c432/analysis/h91-coupled-inert-residue-cover/offset_check.py)

Call a lifting prime admissible here if it is odd, avoids the normalization denominators, has $11$ nonsquare, and has the following native clock data.

- The order $o_p$ of $B$ modulo $p$ is known, and $A\equiv B^{a_p}\pmod p$.
- The complete root set for $Q$ on that orbit has $r_p$ labels.
- The intrinsic step satisfies $B^{o_p}\equiv1+p c_p\sqrt{10}\pmod{p^2}$, and the first difference of $Q$ divided by $p$ along that step is a unit at every root.

The norm-one group embeds into the split product of fields or is the kernel of the norm from the quadratic extension, giving $o_p\mid p-(10/p)$ and in particular $o_p\le p+1$ and $p\nmid o_p$. The quartic in $y$ has degree four over the field and each possible $y$ has at most two $x$ coordinates by $x^2-10y^2=1$, so $r_p\le8$. These two bounds allow the schedule to be specified before supplying any additional clock data. The original value $Q$ is strictly positive at every native address.

## Finite cutoff and the two tails

For each lifting prime $p$, retain valuations $1,3,\ldots,2k_p-1$, where $k_p\ge0$. If $k_p=0$ the finite gate is empty. Otherwise the finite gate is determined modulo $p^{2k_p}$ and has period
\[
d_p=o_p p^{2k_p-1}
\]
in both $j$ and $n$. Indeed both $A^{o_p}$ and $B^{o_p}$ reduce to the identity modulo $p$. The binomial congruence applied $2k_p-1$ times shows that their powers with exponent $d_p$ equal the identity modulo $p^{2k_p}$. Thus the union of the finite tests has common period
\[
D=\operatorname{lcm}\big(R,\{d_p:k_p>0\}\big).
\]
Taking an lcm includes all overlaps among base orders and higher powers. There is no pairwise-period independence hypothesis.

For each fixed actual $j$, at level $e=1$ the $r_p$ root classes are classes of $n\bmod o_p$. For the intrinsic coefficient $c_p$, the binomial lift gives $B^{o_pp^{e-1}}\equiv1+p^e c_p\sqrt{10}\pmod{p^{e+1}}$. Multiplying the native state by the $t$th power of this step changes $Q/p^e$ by $t$ times the original unit first difference modulo $p$. Thus one digit out of $p$ continues each root to the next level. Hence $v_p(Q)\ge e$ occupies exactly $r_p$ classes modulo $o_p p^{e-1}$ for that $j$. The first omitted odd valuation is $2k_p+1$. On any row segment of length $N$, all omitted addresses for that prime are contained in at most
\[
r_p\left\lceil\frac{N}{o_p p^{2k_p}}\right\rceil
\]
sites. This follows by counting each residue class separately. Set
\[
T_R=\min\left(1,\sum_p\frac{r_p}{N}
                \left\lceil\frac{N}{o_p p^{2k_p}}\right\rceil\right).
\]
It bounds the full union's excess over the finite union on every rectangle.

Each exact valuation has limiting rectangular frequency equal to the difference of successive divisibility frequencies $r_p/(o_p p^{e-1})$. The residual bound above justifies summing the geometric series over odd $e\ge2k_p+1$. It gives the sharper limiting contribution
\[
T_\infty=\min\left(1,\sum_p \frac{r_p}{o_p p^{2k_p}}\frac{p}{p+1}\right).
\]
This is a union bound, so overlaps can only reduce the omitted contribution. For a fixed finite panel the limits exist. Its finite-cutoff masses are a nondecreasing bounded sequence as all cutoffs increase. Their omitted empirical mass tends uniformly to zero as both sides increase and then the cutoffs increase, by the explicit row bound. Thus the panel's full rectangular limit is their limit. The same argument covers the limiting density of each omitted event, and no exact zero contributes.

## Exact discrepancy on a translated rectangle

Let the side lengths be $J,N$. Write $J=aD+r$ and $N=bD+s$. The visits to a residue of the first coordinate are either $a$ or $a+1$, occurring for $D-r$ and $r$ classes respectively. The second coordinate has the analogous $b,b+1$ counts. These multiplicities are independent of the starting corner. Therefore an exact bound for the deviation of every $[0,1]$-valued $D$-periodic mask from its uniform cell average is the total variation
\[
\Delta_D(J,N)=\frac12\sum_{\epsilon,\eta\in\{0,1\}}
m_{J,\epsilon}m_{N,\eta}
\left|\frac{(a+\epsilon)(b+\eta)}{JN}-\frac1{D^2}\right|,
\]
where $m_{J,0}=D-r$, $m_{J,1}=r$, $m_{N,0}=D-s$, and $m_{N,1}=s$. This is sharp over periodic masks. Taking the union of full $D$ by $D$ blocks from the corner gives the simpler estimate
\[
\Delta_D\le 1-\frac{(J-r)(N-s)}{JN}
       \le \frac{D}{J}+\frac{D}{N}.
\]
On one fixed periodic row use the one-coordinate variation $s(D-s)/(DN)$, which also equals $\Delta_D(D,N)$.

Write $d$ for the full panel's limiting rectangular frequency, $\hat d$ for its finite rectangular proportion, and $d_K$ for the exact average of the truncated mask. The growth of the union under restoring deeper events is one-sided. Thus
\[
-\Delta_D-T_\infty\le \hat d-d\le\Delta_D+T_R.
\]
No separate discrepancy assumption is needed for full translated rectangles. For another averaging scheme the same argument requires a bound on its residue-distribution discrepancy modulo $D$ and a bound on its own omitted tail mass.

## Transporting a rational clock certificate

The finite cutoff is a union of affine clock labels. At depth $p^{2k_p}$ the label of $A$ exists uniquely in the lifted $B$ orbit modulo $d_p$. To see this, the kernel of reduction of the norm-one group to depth one has at most $p^{2k_p-1}$ elements. The imaginary coordinate is divisible by $p$ and determines the real coordinate congruent to one modulo $p$. The binomial step gives $B^{o_p}$ exact order $p^{2k_p-1}$ in the kernel, so it generates it. Evaluate $Q(B^h)$ modulo $p^{2k_p}$ and retain exactly the labels in the finite valuation bands. The projected gate then has weights zero or one. It can be regrouped by exact private-digit averaging and shared CRT variable elimination, or bounded by the previous conditional rational certificate. This premise does not require independent old and new gate masks. In a grouped base-cell computation, any old lifting weight used in $d_K$ must reflect the same finite mask. An all-depth old weight belongs to a different target.

If the toolkit certifies $\ell\le d_K\le u$, the enclosing intervals are
\[
d\in[\ell,\min(1,u+T_\infty)],\qquad
\hat d\in[\max(0,\ell-\Delta_D),\min(1,u+\Delta_D+T_R)].
\]
A bound on certificate width is needed only to make these two enclosures narrow. The directed estimate for $\hat d-d$ holds even without a numerical estimate of $d_K$. The source tests both a sharp native certificate and a nondegenerate synthetic certificate on a translated rectangle. A separate arithmetic test covers a lifting prime that occurs in another clock's base period, so the actual lcm is smaller than the naive product.

## An explicit moving panel

Keep the six previously certified lifting primes
\[
P_0=\{47,199,223,331,367,727\},
\quad L_0=\operatorname{lcm}(R,\{o_p:p\in P_0\})=550341792.
\]
Take any nested stock of additional admissible primes, with the height-$Y$ panel using only those at most $Y$ and always including $P_0$. There is no assumption of a rate for how many extra primes are admitted. The cutoff height grows unconditionally with $X$. Growth in the number of admitted clocks is conditional on the stock. No new native primes are searched for in the tests.

For every selected $p$, choose the smallest positive integer $k_p$ with $p^{2k_p}\ge Y^4$, so $p^{2k_p-1}<pY^4$. Let
\[
C=L_0\prod_{p\in P_0}p=101371707061601529544992.
\]
Multiplying a deliberately conservative bound for the anchor depths and the periods of the at most $Y$ extra clocks gives
\[
D\le C Y^{24}\prod_{\substack{p\le Y\\p\text{ selected outside }P_0}}p(p+1)Y^4
\le C(Y+1)^{24+6Y}.
\]
Set $X=\min(J,N)$ and $b=\lfloor\log_2X\rfloor$. Choose the largest integer $Y\ge2$ with
\[
77+(6Y+24)\left\lceil\log_2(Y+1)\right\rceil\le\lfloor b/2\rfloor.
\]
The rule is used at sizes where such a height exists. In particular $D\le\sqrt X$. The height grows as $\Theta(\log X/\log\log X)$ by monotonicity of the left side and its order $Y\log Y$. Using $r_p/o_p\le1$, $r_p\le8$ and $N\ge X$ gives $T_\infty\le(Y+6)/Y^4$ and $T_R\le(Y+6)/Y^4+8(Y+6)/X$. Combining them with the tiling estimate gives the displayed explicit rate
\[
|\hat d-d|\le 2X^{-1/2}+(Y+6)Y^{-4}+8(Y+6)X^{-1}
=O\left((\log\log X/\log X)^3\right).
\]

This compares the empirical moving panel to the limit of that same finite panel. Nestedness also gives $d_Y\uparrow d_*=\sup_Y d_Y$ and hence convergence of the empirical moving panel to $d_*$. A numeric rate to $d_*$ would additionally need a bound on $d_*-d_Y$. For example, a summable series of limiting single-gate masses gives an upper bound by the corresponding out-of-panel sum. To compare against the empirical union of the entire infinite stock on each finite rectangle, one also needs a uniform bound on the empirical out-of-panel contribution. That is a different discrepancy requirement. The theorem concerns rectangular exponent addresses. Any statement about frequencies among A303656 terms would require a separate transfer from addresses to terms.

## Native 223/727 control

In the base cell $(j,n)=(1584u,31+1584v)$ the intrinsic quotient periods are $14,91$. The $223$ residues are $0,7\bmod14$, the $727$ residue is $0\bmod91$, and joint compatibility is $u\equiv0\pmod7$. Thus the joint-root frequency is $1/91$ on $u=7$, zero on $u=1$, and $1/637$ in a quotient rectangle. The product of the individual root marginals is $1/637$ on both fixed rows, so substituting it is an incorrect fixed-row count.

The one-band finite gate uses $p^2$ and projected periods $14\cdot223$ and $91\cdot727$. Its shared variable still has modulus seven after stripping private digits. The full finite quotient period is $D=29506022$. The band weights within root cells are $222/223$ and $726/727$. The exact certificate gives both valuation-one events on $322344$ of the $D$ sites on $u=7$ and zero sites on $u=1$. Direct residue checks through $p^3$ on native addresses confirm the finite labels and their deeper tails. In particular the residues at $(j,n)=(11088,77647)$ are $42370\bmod223^2$ and $291527\bmod727^2$, so both valuations equal one.

On the actual $u=7$ row with $19\le v<19+29506195$, the test counts $4197721$ sites in the truncated union. A full period is counted by the exact finite certificate and the 173-site remainder by direct modular evaluation. The deeper root classes contain at most 85 more sites, by exact arithmetic progression counts. This finite bracket sits inside both transported intervals. The rectangle test and this fixed-row test use separate discrepancies.

## Replay

The archive includes the proof, standard-library code and unchanged native arithmetic and graph-width source with pinned checksums. The graph certificate can be regenerated during replay. From the extracted directory run

    python3 -B verify.py
    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS

The schedule tests check exact maximal heights and period budgets at three increasing scales. No native address enumeration is needed at those scales. The finite native compiler in the replay takes an explicit label budget, while the mathematical interval remains valid whenever a larger finite calculation is replaced by a sound rational certificate.
