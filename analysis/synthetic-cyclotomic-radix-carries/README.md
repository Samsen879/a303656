# Minimal-width carries for synthetic cyclotomic radices

This note concerns only arithmetic modulo the polynomial values Phi_5(c), Phi_8(c), Phi_10(c), and Phi_12(c) at synthetic integer radices. It does not treat any native lattice, search, conjecture or reconstruction.

### Exact carry theorem

Let \(Q(X)=X^4+\sum_{i=0}^3p_iX^i\). Polynomial multiplication uses convolution and the exact relation \(X^4=-\sum p_iX^i\) in \(\mathbb Z[X]/(Q)\). Radix carries act after imposing \(X=c\), in the quotient \(\mathbb Z[X]/(Q,X-c)\cong\mathbb Z/Q(c)\mathbb Z\).

Put \(C=c^3\), \(h=\lfloor c/2\rfloor\), and \(L=-h(1+c+c^2)\). After balancing the lower three digits, the represented integer is \(L+u+Cz\), with \(0\le u<C\) and top digit \(z\). Choose
\[
w=\left\lceil Q(c)/C\right\rceil
  =c+p_3+\left\lceil\frac{p_2c^2+p_1c+p_0}{C}\right\rceil.
\]
Accept the \(w\) consecutive top digits starting at \(-\lfloor w/2\rfloor\). Otherwise use \(t=\lfloor(z+\lfloor w/2\rfloor)/w\rfloor\). Subtract \(ct\) from the top coefficient and \(tp_i\) from coefficient \(i\). This subtracts exactly \(tQ(c)\) without expanding the modulus.

Writing \(\delta=Q(c)-wC\), the next lower sweep has exact top digit
\[
 z'=z-wt+\left\lfloor\frac{u-\delta t}{C}\right\rfloor.
\]
For \(Q(c)>C\), the choice of \(w\) gives \(w\ge2\) and \(-C<\delta\le0\). The next top carry has magnitude at most \(\lceil |t|/w\rceil\), which strictly decreases for \(|t|\ge2\). A unit carry can move the balanced remainder at most one step in the carry’s direction. If it crosses the endpoint, the next fold lands at the opposite endpoint and the following displacement stays inside. Thus termination takes at most \(\lceil\log_2|t_0|\rceil+2\) top folds. The width is minimal because each top value accounts for only \(C\) lower blocks.

| Polynomial | Tuned top width | Minimum symmetric slack if the top divisor stays \(c\) |
|---|---:|---:|
| \(\Phi_5\) | \(c+2\) | \(29\) at \(c=2\), otherwise \(1\) |
| \(\Phi_8\) | \(c+1\) | \(1\) |
| \(\Phi_{10}\) | \(c\) | \(0\) |
| \(\Phi_{12}\) | \(c\) | \(0\) |

### Minimal counterexample for the forced divisor

With \(w=c\), the natural slack \(\lceil |p(c)|/C\rceil\) absorbs unit carries. The stronger dominance condition \(|p(c)|\le c^4/2\) makes every larger carry shrink. Among the four quartics at \(c\ge2\), only \((c,\Phi)=(2,\Phi_5)\) violates it. There, \(p(c)=15<16\), but with slack two the raw input \((-2,-2,2,2)\) enters the cycle
\[
(-2,-3,-3,-3)\xrightarrow{-2}(2,2,1,1)\xrightarrow{2}(-2,-3,-3,-3).
\]
Magnitude two is the smallest possible failing top carry. The finite replay also verifies that all 81 raw inputs of infinity norm at most one terminate.

The sharp slack \(29\) follows from an exact scalar check. With shifted value \(x\), the forced carry is \(q=\lfloor(x+8)/16\rfloor\), and the fold sends \(x\) to \(x-31q\). Carry magnitudes cannot increase. Equal consecutive active magnitudes give a two-cycle because the signs alternate. A cycle with positive carry \(k\) occurs precisely for \(16k-8\le x\le15k+7\), hence \(1\le k\le15\). All such pairs have top digits in \([-30,29]\), and the extreme pair \((232,-233)\) attains both endpoints. The tuned rule instead uses four top digits and normalizes the norm-two counterexample in one top fold.


Run `python3 -IB verify.py | diff -u ROOT_REPLAY.txt -`. The checker expands the modulus solely for its independent scalar oracle.
