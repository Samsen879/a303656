The frozen input gives two exclusions with no prime cutoff. On the original odd-anchor chart, **no nonsplit row can have \(\nu_2(r+1)\ge7\)**. At depths \(3\) through \(6\), **at most one reciprocal branch can meet the frozen dyadic coset**. At depth two the square signs agree, so this sign argument gives no universal two-branch veto.

### Exact dyadic coset

Let \(T_r\) be the norm-one group of order \(r-\chi\), where \(\chi=(250/r)\), and take good Gaussian-inert primes \(r\notin\{2,3,5,11,23\}\). Write \(v=\nu_2(r-\chi)\). For \(t=b+Bj\), the target values are \(CG^j\) with
\[
C=\gamma^{2(E+Sb)},\qquad G=\gamma^{2SB}.
\]

In the nonsplit case, \(\theta=3+\sqrt{10}\) has norm \(-1\), so \(\theta^{r+1}=-1\). Since \(\gamma=\theta^{10}\), its 2-primary order is exactly \(2^v\). The literal frozen integers satisfy \(\nu_2(E)=\nu_2(S)=6\). Thus
\[
\nu_2(\operatorname{ord}(\gamma^S))=\max(0,v-6),\qquad
\nu_2(\operatorname{ord}(G))=\max(0,v-7-\nu_2(B)).
\]
Put \(h=\min(v,7+\nu_2(B))\) and \(M=(r-\chi)/2^h\). For a reciprocal pair \(\alpha,\alpha^{-1}\) in \(T_r\), the exact dyadic test is
\[
\alpha^M=C^M\quad\text{or}\quad\alpha^{-M}=C^M.
\]
For an odd anchor \(B\), the right-hand side is one. In the split case \(v=1\) and \(\gamma\) is a square, so the test is simply membership in the square subgroup.

The original order chart requires \(\operatorname{ord}(\gamma^S)=gD\) with \(g\mid B\) and \(B,D\) odd. Hence \(v\le6\) for nonsplit rows, excluding every cofactor divisible by \(128\). Requiring only \(\operatorname{ord}(G)\) to be odd would allow \(v=7\). The explicit prime \(127\) distinguishes the two thresholds: \(\gamma^S=-1\) and \(\gamma^{2S}=1\bmod127\).

### Joint branch test

Write \(d=\sqrt{-11}\), \(A_\pm=(-9\pm2d)/50\), \(B_\pm=-44\pm10d\). The two traces are \(a_\pm=2B_\pm-1\). A torus root \(\alpha\) is square exactly when its \(B\) is square, since a torus square root is \((\alpha+1)/(2\sqrt B)\). Also \(a_\pm^2-1=1000A_\pm B_\pm\), so \(A\) and \(B\) have the same quadratic character on a torus branch. The product of the two branch signs is \((5/r)\), by \(A_+A_-=1/20\).

For nonsplit \(v\ge3\), \(r\equiv7\pmod8\) forces \((5/r)=-1\). If both branches lie in the torus, their square signs are opposite. Every frozen target is square, so only one branch can pass. This rules out an infinite chart requiring **both** branches at these depths. It leaves single-branch charts open.

For nonsplit \(v=2\), the square signs agree. On a square branch the exact odd-order test is
\[
\left(\frac{(1+\sqrt B)/2}{r}\right)=1.
\]
The sign of \(\sqrt B\) is immaterial because the two torus square roots differ by \(-1\), itself square at this depth.


### Independent finite checks

`python3 -B verify.py` checks E and S exactly, prime 127 distinguishing the two actual order thresholds, and prime 487 separating the necessary dyadic gate from the original frozen hit. It also retains the e=73 control at 4259². The same orientation must pass any odd-part test; there is no sparse-phase density assertion and no tenth integer. The supplemental proposed fixed-field density is not part of this draft pending separate algebraic verification.
