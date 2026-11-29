# Phase-uniform linear lower bound for inert-prime interval coverings

Let $\mathcal P=\{p>3:p\equiv3\pmod4\}$ over primes. For any finite choice of distinct primes from $\mathcal P$, assign each a single residue class modulo that prime. If the classes cover $J$ consecutive integer positions, then for all sufficiently large $J$ the logarithm of the product of chosen primes is at least $(25/72)J$. The cutoff is not quantified for small-scale use. This applies also to covers by positive odd valuations and is about free phases, not an independently fixed integer representation.

## Lower weights with a signed calibration

For $d=p_1\cdots p_r$ squarefree with $z>p_1>\cdots>p_r$ in $\mathcal P$, use lower weight $(-1)^r$ if each even prefix $i$ satisfies $(p_1\cdots p_i)p_i<D$; use zero otherwise, and weight 1 at $d=1$. The divisor sum is bounded above by the indicator of avoiding the small primes: pair each divisor not using the least participating prime $q$ with its extension by $q$. Omitted extensions can only leave negative unmatched terms. On $n<D$, $n\equiv7,11\bmod12$, no such term survives. Indeed it would have an odd-length divisor $d$ with $dq^2\ge D$, while $dq\equiv1\bmod4$ and the cofactor of $dq$ in $n$ must contain an inert prime $r\ge q$, since $3\nmid n$. Then $n\ge dqr\ge D$.

Write $N=\sum_d|\lambda_d|$ and $V=\sum_d\lambda_d/d$. In the calibrated set let $T$ be the count avoiding the small primes. Counts of positive multiples come from the two classes $7,11\bmod12$ with error at most $1/6$ in the needed direction; negative multiples come from $1,5\bmod12$ with error at least $-1/6$. These follow by inspecting one period with strict upper endpoints. Thus $DV\ge6T-N$. On any interval of $J=D$ integer positions, or arbitrary free phases after CRT translation, the number $U$ not hit by small primes is $\ge DV-N+1\ge6T-2N+1$; the $+1$ accounts for zero error at $d=1$.

## Convergent support count

For a nonempty descending squarefree product $m$, let $R$ be its largest prime, $A$ the largest value $(q_1\cdots q_i)q_i$ over its odd prefixes, and $H=A/m$. Appending two larger primes $R<p<q$ in descending product order gives $H(mpq)=\max(H(m),q/(mp))$. On $H(m)\le y$ use
$$
w_y(m)=\frac{\log(ym/R)}{m\log R}\ge\frac1m.
$$
The certified kernel inequality, uniform for eligible prime $p$ and $Y\ge2p$, is
$$
\sum_{p<q\le Y,\ q\in\mathcal P}\frac1{q\log q}
\le\frac35(1/\log p-1/\log Y).
$$
Summing the child weights first over $q$ and next over $p$ gives at most $(3/5)^2\log(ym)/(m\log R)\le(18/25)w_y(m)$. Here $ym\ge R^2$. Every product is uniquely rooted at a one- or two-prime seed. Integration against $dy/y^2$ on $[H,\infty)$ gives each product weight $(\log(A/R)+1)/(A\log R)$. The same expression on a one- or two-prime seed of largest prime $q$ is $(1+1/\log q)/q^2$. Thus the integrated seed sum is $\sum_q\pi_{\mathcal P}(q)(1+1/\log q)/q^2 < 7/40$; the contraction proves both $\sigma=\sum_{m>1}1/A(m)<5/8$ and summability with one extra factor $1+\log A/\log R$.

For fixed $C\ge2,z=D/C$, a supported weight with at least two primes is uniquely $d=pm$ with $R<p<D/\max(C,A)$. The fixed-modulus PNT plus dominated convergence gives
$$
\frac{N(D,D/C)\log D}{D}\longrightarrow
\frac1{2C}+\frac12\sum_{m>1}\frac1{\max(C,A(m))}.
$$
For domination use $\pi(X)\ll X/\log X$ with $X=D/A$, and $\log D/\log X\le1+\log A/\log R$ whenever $X>R$; otherwise the term is zero.

Take $C=3$, so all $A\ge49$ and the limit is $1/6+\sigma/2$. Primes in $[D/3,D)$ in the calibrated classes already give $T\ge(1/3+o(1))D/\log D$. Therefore $\liminf U\log D/D\ge5/3-\sigma>25/24$. Add arbitrary phases for unused small primes before counting $U$. Every survivor must be covered by an original prime $\ge J/3$, which covers at most three positions and costs at least $\log(J/3)$. This proves the claimed eventual $25/72$ lower bound.

## Exact kernel and seed certificate

Use [Bennett, Martin, O'Bryant and Rechnitzer, Corollaries 1.6 and 1.7](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf). For $x\ge10^6$, the $\theta$ error is bounded by $(3/125)x/\log x$ at modulus 4. Partial summation on $x<q\le Y$ gives, with $a=1/\log x,b=1/\log Y$, upper error $(3/125)(a^3+b^3+(a^2-b^2)/2+2(a^3-b^3)/3)$. For $Y\ge2x$ its ratio to $a-b$ is at most $(3/125)(4a+4a^2)<1/100$. Hence the kernel constant can be $51/100$ on this tail. The seed tail above $X=10^6$ uses $\pi_{\mathcal P}(q)\le q(1+5/(2\log q))/(2\log q)$ followed by the same kernel at $x=X,Y\to\infty$.

Run `python3 certify.py` for the finite starts and the seed sum. For a finite start $p<X$, success requires that $F(Y)+(3/5)/\log Y$ stay below $F(p)+(3/5)/\log p$, where $F(t)=\sum_{q\le t}1/(q\log q)$. Between jumps this decreases, so the program checks the boundary $2p$ and all prime jumps up through $2X$. For larger $Y$ the $51/100$ tail gives an explicit upper bound at $2X$, also checked. The code encloses logarithms using integer arithmetic and the convergent atanh series, checks the seed tail analytically, and never infers a universal inequality from the output of a floating-point sample.
