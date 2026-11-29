# Exact fifth lifts: fixed-parent quadratic gates and moving-coordinate carries

Fix an odd prime $p$, a polynomial map integral at $p$, and an explicit parent $x$ satisfying $F(x)=0\bmod p^2$. Let $J=DF(x)\bmod p$, $K$ and $W$ be right and left null bases, and $k=\dim\ker J$. If the third layer is compatible, pick $y=x+p^2a$ solving it. The fourth layer is the affine constraint
$$
M u=-WF(y)/p^3\bmod p,\qquad M=W\,DF(x)K/p\bmod p.
$$
The numerator of $M$ is divisible by $p$ because $JK=0$. If compatible, let $u=u_0+Tv$, $T$ a basis of $\ker M$, $r=\operatorname{rank}M$.

With $Y(v)=y+p^2K(u_0+Tv)$, the value $F(Y(v))/p^3\bmod p$ is affine and lies in the image of $J$. Choose an integer affine lift $w(v)$ from a constant right inverse on image $J$, giving $Z(v)=Y(v)+p^3w(v)$ modulo $p^4$. Expansion of $Z(v)+p^3Kz+p^4h$ gives, after applying $W$, the same matrix:
$$
M z=-WF(Z(v))/p^4\bmod p.
$$
As a polynomial in $v$, $F(Z(v))$ is divisible coefficientwise by $p^4$, and the degree-three-and-higher terms are zero modulo $p^5$ since each variable part of $Z$ contains $p^2$. Thus if $E$ is the left null basis of $M$, the exact remaining gate is the quadratic $EWF(Z(v))/p^4\bmod p$. Changing $w$ among valid lifts changes the obstruction only by image $M$. Each passing $v$ has $p^{k-r}$ choices of $z$ and $p^k$ choices of $h$, hence contributes exactly $p^{2k-r}$ roots. This uses finite precision, not an infinite lifting argument.

## Moving $x$ along a third-layer coset

On a fixed coset $t=t_0+D_0s$ with the quadratic third gate identically zero, the matrix $M$ modulo $p$ is constant. Choose the third correction from a linear solve, and the fourth correction from its fixed pivot equations and fixed $M$. Use the degree-at-most-three polynomial lift for the particular $u_0(s)$; leave the kernel variable $v$ free. Write $\mathcal A=F(Z(s,v))/p^3$. Its coefficients are integral at $p$ before requiring the fourth gate. Modulo $p$, $\mathcal A$ has a representative $S(s)$ of degree at most three independent of $v$: the right and left affine solves cancel the image directions, leaving the fourth gate. Modulo $p^2$, $\mathcal A$ has degree at most six: the initial third remainder has degree at most four, the term $DF(y)Ku/p$ has degree at most five, and the quadratic Taylor term in the $p^2K u$ correction has degree at most six. Multiplying by the complementary regular solve matrix keeps this degree bound because modulo $p^2$ the Jacobian is constant plus $p$ times an affine function of $s$, and the preceding residual modulo $p$ has degree at most four. The degree in $v$ is at most two.

On the fourth-zero locus, the divided remainder agrees modulo $p$ with
$$
(\mathcal A-S(s)^p)/p = (\mathcal A-S)/p+(S-S^p)/p
$$
componentwise. The first summand has a coefficientwise integral representative of total degree at most six; the second is integer-valued by Fermat and has total degree at most $3p$. Its multivariate Newton expansion has total order at most $3p$, and on the canonical finite-field box terms outside the coordinate range may be discarded. This is a scoped bound for the fifth gate on that locus, not a claimed uniformly low-degree polynomial after canonical digit truncation.

A canonical carry obstruction is explicit: $F(z,w)=p^2z-pw^2$ gives fourth-zero-locus representatives $z=p[s^2]_p,w=ps$, with residual $R(s)=([s^2]_p-s^2)/p\bmod p$. For $p\equiv1\bmod4$, the least quadratic residues pair under negation. Thus the sum of $R(s)$ modulo $p$ is $-1/2-1/6=-2/3$, and the reduced polynomial has degree exactly $p-1$. This obstruction depends on canonical representatives: choosing $z=ps^2$ removes it.

## Reproduction

* `python3 replay.py` compares each fixed-parent gate against literal digit trees. The nonseparable test has 486 roots at $p=3$ and 12,500 at $p=5$; freezing the fourth correction gives the wrong quadratic. A high-degree term at a nonzero base is also tested with three coefficients and genuinely different exact counts.
* `python3 carry.py` verifies the canonical degree and noncanonical cancellation.
* `python3 native.py PATH` uses the hash-pinned two files from [#176](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient). In frozen sextic index 7, the specified parent $t=(3,0,1,0,1)$ passes level four but produces a nonzero constant fifth constraint. The paired $t=(0,0,7,0,0)$ fails at level four. This is a test of two parents, not a census of the stratum or a new infinite lifting claim.
