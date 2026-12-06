**Five of the nine candidate shifts are impossible on the entire literal progression:** \(7,14,19,23,35\). For two of the remaining four, fixed primes give sharp local pruning. Shift \(2\) can survive its prime test on only \(1/824\) of the indices, and shift \(10\) on only \(1/2132\). These are densities in the progression index \(k\), not claims of actual representations.

### Whole-progression exclusions

Write \(Y+W\sqrt5=(9+4\sqrt5)^{R+Mk}\), \(Z=W/5\), and \(t_k=500Z^4+180Z^2\). Both \(\beta^R\) and \(\beta^M\) are \((1,0)\bmod100\), so \(4\mid Z\) and \(64\mid t_k\) for every \(k\ge0\).

The previous literal list applied the dyadic test only to the required negative shifts. Applying it to the full window gives
\[
t_k+7,\ t_k+19,\ t_k+23,\ t_k+35\equiv3\pmod4,
\qquad t_k+14\equiv6\pmod8.
\]
Those residues are impossible for two squares. The four residual candidates \(2,9,10,25\) all pass the dyadic test at every depth. In \(\mathbb Z_2\), \(t_k+9\) and \(t_k+25\) are squares, \(t_k+10=1+(t_k+9)\), and \(t_k+2=2(1+t_k/2)\) is twice a square.

### Exact lifting at \(823\) and \(2131\)

Both primes come from small tame exponents dividing the fixed \(M\): \(823+1=8\cdot103\) and \(2131-1=2\cdot3\cdot5\cdot71\). The replay uses modular powers at the fixed seed \(R\), followed by first-order lifting.

| Shift \(o\) | Prime \(p\) | \((t_k+o)/p\bmod p\) | First exceptional class | Exact valuation-two control |
|---:|---:|---|---|---|
| 2 | 823 | \(196+174k\) | \(k\equiv557\bmod823\) | \(t_{557}+2\equiv241\cdot823^2\bmod823^3\) |
| 10 | 2131 | \(2126+196k\) | \(k\equiv1707\bmod2131\) | \(t_{1707}+10\equiv1190\cdot2131^2\bmod2131^3\) |

In both cases \(\beta^M\equiv(1,pb)\bmod p^2\) with \(b\ne0\bmod p\). For \(r\ge0\),
\[
\beta^{Mp^r}\equiv(1,p^{r+1}b)\pmod{p^{r+2}}.
\]
Substituting \(k+p^rj\) in the recurrence gives
\[
t_{k+p^rj}+o\equiv t_k+o+c\,p^{r+1}j\pmod{p^{r+2}},
\]
with the nonzero slope \(c\) from the table. Thus each level has a unique exceptional class lifting to the next. The valuation has the distribution of \(1+v_p(k-\alpha)\) for one \(\alpha\in\mathbb Z_p\). Its even-valuation classes have natural density \(1/(p+1)\). The CRT gives exact **joint local** survival density \(1/1{,}756{,}768\) for shifts \(2\) and \(10\). The two valuation-two controls show explicitly where the individual prime vetoes stop.

There is also a restriction on any **single-prime veto for the full progression** for one of \(2,9,10,25\). Such a prime \(p\equiv3\bmod4\) must satisfy
\[
p\nmid M,\qquad
\beta^{\,p-(5/p)}\equiv1\pmod{p^2}.
\]
The replay excludes primes dividing \(M\) already at \(k=0\), with \(v_3(t_0+9)=2\). At a collision outside \(M\), a zero slope could occur only at a prime dividing \(o(125o-176)(5o-81)\), and the replay excludes those collisions. For an ordinary lift, restrict to \(k=(p-(5/p))j\). The same nonzero-slope argument then produces an index with valuation exactly two. This restriction concerns a single uniform prime witness, and leaves open obstructions using several primes or a different argument.

The existing eight positives, all 47 original negatives, and \(2t_k+73\equiv17108403\bmod4259^2\) are unchanged. No extra integer norm is certified for the four residual shifts.


### Replay

Run `python -B eight_family_scalar_pruning.py`. All survival densities are local tests on the index k, not true representation densities.
