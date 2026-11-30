# A complete symbolic sixfold block obstruction for Pell-250 +20

**Every whole-block transfer from the sixth-orbit factorization fails on the frozen Pell-250 progression.** This includes the transfers obtained by grouping the half- and third-orbit factors. Five allocations pass the square tests at 3, 5 and 7, but all five require a nonsquare modulo 283, the prime already assigned to \(t+41\). The replay verifies all 47 negative gates, including exact \(e=73\). [Frozen nine-positive progression](https://github.com/Samsen879/a303656/pull/213)

### The growing divisor family

Write \(R+Mk=6m\), which is integral for every frozen index. Set \(a+b\sqrt{250}=\beta^m\), and write \(y+w\sqrt{250}=\beta^{6m}\). The half- and triple-angle formulas give
\[
\begin{aligned}
y&=D_1D_2,\qquad D_1=2a^2-1,\quad D_2=16a^4-16a^2+1,\\
w&=2abLCJ,\qquad L=2a-1,\quad C=4a^2-3,\quad J=2a+1.
\end{aligned}
\]
Choose \(A\) as any product of a subset of the six displayed \(w\)-blocks and \(d\) as any product of a subset of the two \(y\)-blocks. Then \(U=Ay/d\) and \(V=dw/A\) are actual integers. With \(Z=2yw\), the common-coordinate construction for \(+20\) requires the integer square
\[
H=20U^2V^2+1-U^2-V^2,
\]
since the two factors \(5Z^2+1\pm Z\) would then be \(H+(U\pm V)^2\).

Swapping \(U,V\) lets us put the entire \(b\)-block in \(V\). Modulo 5 the root pair \((a,b)\) is \((1,4)\) on the entire frozen progression. The square test requires \(U^2=V^2=1\bmod5\), so \(A\) must take both \(2,J\) or neither. Taking both gives \(U\equiv6,\ V\equiv0\bmod49\), hence \(H\equiv14\bmod49\), which fails at 7. This leaves \(A\) drawn from \(a,L,C\).

### One coefficient determines both small-prime tests

View \(\rho=A/d\) as a rational function of \(a\) and put \(q=\rho'(1)\). The derivatives of the three numerator blocks at 1 are \(1,2,8\), and those of the two denominator blocks are \(4,32\), so \(q\) is a difference of subset sums.

At \(p=3,7\) the frozen half-and-third root has \(a\equiv1\) and \(v_p(b)\ge2\). The identity \(a-1=250b^2/(a+1)\), together with \(w/b\equiv6\bmod p^{2v_p(b)}\), gives
\[
\frac{H}{b^2}
=\frac{1-\rho^2}{b^2}
 +\left(\frac wb\right)^2(20y^2-250\rho^2-\rho^{-2})
\equiv -250q-8316 \pmod{p^{2v_p(b)}}.
\]
For the 32 remaining block allocations, the displayed coefficient has valuation below 4 at both primes. Its parity and leading unit therefore give an exact square test at 3 and 7. The five passes are:

| \(A\) | \(d\) | \(-250q-8316\) | \(H\bmod283\) |
|---|---|---:|---:|
| \(a\) | \(D_2\) | \(-566\) | 242 |
| \(L\) | \(1\) | \(-8816\) | 184 |
| \(L\) | \(D_1D_2\) | 184 | 8 |
| \(C\) | \(1\) | \(-10316\) | 239 |
| \(aLC\) | \(1\) | \(-11066\) | 184 |

Each final entry is a nonsquare. The values are constant on the literal progression because \(\beta^{R/6}\equiv(127,88)\bmod283\) and \(\beta^{M/6}\equiv(1,0)\bmod283\).

The moving allocation \(A=C,d=1\) is a strict local control. It gives actual integral \(U,V\) on the frozen progression, and its required square passes at 3, 5 and 7. At the literal index \(k=0\) it has \(H\equiv81\bmod243\) and \(H\equiv2401\bmod16807\). It fails at 283 while the original \(t+41\equiv48676\bmod283^2\) and \(2t+73\equiv17108403\bmod4259^2\) hold. The existing \(+17\) identity \((20Z^2+4)^2+(10Z^2+1)^2=t+17\) gives an integer positive control at the same index.

This is an integer obstruction at every frozen index for the whole-block family. It uses no polynomial degree bound from [#214](https://github.com/Samsen879/a303656/pull/214). Allocations splitting a displayed block, and the full two-square status of \(t+20\), remain open.

Run `python3 verify.py`. The replay independently checks the full frozen negative panel and all five small-prime survivors. The result allows moving but whole polynomial blocks only; it neither excludes partial factor allocations nor decides the unrestricted norm.
