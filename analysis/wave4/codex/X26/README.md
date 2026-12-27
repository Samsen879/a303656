# CORE-X26 · Independent inert signatures on macroscopic shift families

Public base `7ea0bae8525f603dd5c70a12a83c3bc7918376f8`. The one-family construction in [#3847](https://github.com/Samsen879/a303656/pull/3847) supplies the starting point.

## Theorem

Fix any finite nonempty list of types $(e_i,r_i)$, where $r_i\in\{1,5\}$. Either all $e_i=0$, or all $e_i\ge1$. Repetitions are allowed. There are infinitely many explicitly represented targets $n$ and pairwise disjoint families $S_i(n)$ of distinct legal shifts $s<n$ with the following properties.

- Every residual in family $i$ is $2^{e_i}w$ with $w\equiv r_i\pmod8$.
- There are two fixed inert primes per family, all distinct. Each has valuation exactly one in every residual of its own family and zero in every residual of every other family.
- For every fixed $0<\alpha<\beta<1$, each family contains $\Omega((\log n)^2)$ distinct shifts in $[n^\alpha,n^\beta]$ as $n$ tends to infinity through the constructed targets. There is also a fixed `delta > 0` such that every family has $\Omega(\log n)$ distinct shifts in `[delta*n, 3*n/4]`. Constants may depend on the fixed parameters.

For any product or ratio of these positive residuals with integer exponents, odd total multiplicity in any family precludes a rational Gaussian norm. This still holds after stripping powers of two or multiplying by any nonzero rational Gaussian norm. In particular the quotient of residuals from distinct families cannot be a rational Gaussian norm. Even multiplicity in every family leaves other inert primes to check.

## Proof

Write $m=3$ in the odd case and $m=2$ in the even case. For each family choose a seed $s_i=3^{c_i}+5^{d_i}\equiv m-2^{e_i}r_i\pmod8$. The four parity choices of $c_i,d_i$ give all four even classes modulo 8. Fix $c_i=0$ or 1 accordingly and take $d_i$ of the required parity sufficiently large that the seeds are distinct and differ from 10.

Choose distinct primes $p_i,q_i\equiv3\pmod4$, larger than 5 and all the nonzero differences between seeds and between seeds and 10 in absolute value. There are infinitely many inert primes: for a finite list their product $P$ gives $4P-1$, which has an inert prime factor outside the list. For every prime $p\in\{p_i,q_i\}$, impose $n\equiv s_i+p\pmod{p^2}$. Also impose $n\equiv m\pmod8$.

These constraints can be met by $n=(x_0+Mt)^2+y_0^2+10$ for every integer $t$, with fixed integers $x_0,y_0$ and modulus $M$ equal to eight times the product of the prime squares. Modulo 8 use coordinate residues $1,0$ for $m=3$, and $0,0$ for $m=2$. Modulo each $p$ the required norm is the unit $s_i-10$. The sets of squares and of that unit minus squares each have size $(p+1)/2$, so they intersect. At least one coordinate is nonzero. Varying it by a multiple of $p$ lifts to the prescribed norm modulo $p^2$. Apply CRT to each coordinate. The anchor shift $10=3^2+5^0$ represents these targets, taking absolute values of coordinates.

Let $L=\operatorname{lcm}_{p}p(p-1)$ over all selected primes. It has $v_2(L)=1$. For family $i$, use $c=c_i+La$ and $d=d_i+Lb$ with $a,b\ge0$. Euler's theorem preserves the seed modulo every selected prime square. Thus at the assigned primes the residual is $p\pmod{p^2}$, and at the others it is a unit. This also makes the families disjoint as sets of shifts at any fixed target.

At fixed $c$, the residue $n-3^c-2^{e_i}r_i$ agrees with $5^{d_i}\pmod8$. As $b$ ranges modulo $2^{e_i}$, the powers $5^{Lb}$ enumerate the residues $1\pmod8$ modulo $2^{e_i+3}$. Indeed $v_2(5^{L2^j}-1)=3+j$ by the odd factor of $L/2$ and repeated squaring. For $e_i=0$ the group is trivial. Therefore one class of $b\pmod{2^{e_i}}$ gives the specified dyadic type. Retain exactly the resulting shifts with positive residual.

For the power interval take $3^c\in[n^\alpha,n^\beta/2]$ and $5^d\le n^\alpha/2$. For sufficiently large $n$, there are order `log n` choices of $c$ and, uniformly in each allowed class, order `log n` choices of $d$. For different $c$ the possible shift intervals are disjoint, since consecutive allowed powers of 3 have ratio $3^L$ and every added power of 5 is at most $n^\alpha/2$. For the macroscopic interval take the largest allowed $3^c\le n/2$, so $3^c>n/(2\cdot3^L)$, and count allowed $5^d\le n/4$. This gives the assertion with `delta = 1/(2*3**L)`.

The valuation of a product or ratio at an assigned prime is the sum of the multiplicities within its family. A rational Gaussian norm has even valuation at inert primes. For integers this follows because divisibility of a sum of two squares by an inert prime forces divisibility of both coordinates, and for rational coordinates one clears square denominators. This proves the norm obstruction.

## Consequence for signed divisor pairing

The odd parts in the theorem are all $1\pmod4$. Thus ordinary complement pairing preserves signs within each of these rows. If $w=p^j u$ with $p$ inert and $p\nmid u$, the divisor sum factors as
$$
\sum_{h\mid w}\chi_4(h)=\left(\sum_{k=0}^j(-1)^k\right)\sum_{h\mid u}\chi_4(h).
$$
Here $j=1$ at the assigned primes. Each row has exact zero signed mass even though its dyadic type is admissible. Any cross-family proof that requires equality of the remaining cofactors after extracting only norm factors would give a norm quotient and is ruled out for these rows. Arbitrary additive cancellations and full-menu positivity remain open. The targets have the given anchor, so this is an obstruction to a class of multiplicative transfers at a single target, with no implication of a counterexample.

Run the two deterministic controls with `python3 -I check.py`. They verify the valuation signatures and unique dyadic lift in odd and even cases. The asymptotic counts above follow from the exponent intervals.
