**At the fixed literal index \(k=1{,}316{,}534\), \(+25\) remains unresolved.** I verified the four reported odd valuations and the exact \(e=73\) residue using the full exponent \(m=R+Mk\). I also obtained a factor-free criterion for \(+25\) that reduces coordinate recovery to one bounded integer parameter and one Gaussian gcd. The short targeted prime set found no \(+25\) divisor. The progression and parity data are from [#469](https://github.com/Samsen879/a303656/pull/469) and [#486](https://github.com/Samsen879/a303656/pull/486).

### Exact scalar criterion

Put \(X=50Z^2+9\). For nonzero even \(Z\), \(t+25\) is a sum of two integer squares **if and only if** there is an integer \(s\) satisfying
\[
\boxed{\quad
X/11<s\le (X-1)/2,\qquad s\equiv1\text{ or }2\bmod8,\qquad
11s^2-Xs-1=J^2 .
\quad}
\]
When \(5\mid Z\), as at the literal index, one can also require \(s\equiv2\bmod5\) without losing completeness.

**Reduction.** Since \(5(t+25)=X^2+44\), a scaled Gaussian witness \(x+iy\), with \(x\) odd, gives the integral form
\[
[A,B,C]=[(X+x)/2,\ y,\ (X-x)/2]
\]
of discriminant \(44\) and trace \(X\). Every integral form of this discriminant is properly equivalent to \(u^2-11v^2\) or its negative. For an elementary proof, choose a primitive vector minimizing the absolute nonzero value \(|A|\), take a determinant-one companion, and shear to \(|B|\le |A|\). If \(|A|\ge4\), then \(|C|=|B^2-44|/(4|A|)<|A|\). With \(|A|\le3\), the only option besides \(|A|=1\) is \(\pm[2,\pm2,-5]\), which itself represents a value of absolute value one. At \(|A|=1\), evenness of \(B\) gives \(B=0\).

Write the two basis rows as \(u,v\), with squared lengths \(P,s\) and dot product \(J\). Both rows are primitive. When \(P-11s\) is odd, it is \(3\bmod4\), since primitive odd and even two-square norms are \(1\) and \(2\bmod4\), respectively. Since \(X\equiv1\bmod4\), the sign is forced: \(X=11s-P\). The determinant-one condition gives \(Ps-J^2=1\). The primitive row norms and \(X\equiv1\bmod8\) give \(s\equiv1\) or \(2\bmod8\).

**Bound.** The norm-one unit \(\epsilon=10+3\sqrt{11}\) acts on the rows and scales \(u\pm\sqrt{11}v\) by \(\epsilon^{\pm1}\). The product of their squared lengths is \(X^2+44\). Choose a unit power so that one squared length lies between \(\sqrt{X^2+44}/\epsilon\) and \(\epsilon\sqrt{X^2+44}\). Their sum is then at most \(20\sqrt{X^2+44}\), giving
\[
s\le \frac{10\sqrt{X^2+44}+X}{22}<\frac{X+1}{2}.
\]
Here \(X\ge23\). If \(5\mid Z\), the integer \((t+25)/25\) has the same norm status as \(t+25\). A scaled witness for \(5(t+25)\) can therefore be chosen with both coordinates divisible by \(5\). The trace form then has matrix \(2I\bmod5\). Conjugating back to the row Gram matrix gives row norms \(P\equiv3,\ s\equiv2\bmod5\). The unit reduction preserves the trace form.

**Recovery.** Take \(g=\gcd_{\mathbb Z[i]}(s,J+i)\). Then \(N(g)=s\): each odd prime dividing \(J^2+1\) occurs on only one Gaussian side, and the \(2\)-valuation is at most one. The rows \((J+i)/g\) and \(\bar g\) have determinant of absolute value one. They recover \(A,B,C\) in the negative principal form. The Gaussian integer \((A-C)+iB\) has norm \(5(t+25)\); dividing by a Gaussian prime above \(5\) gives the requested coordinates.

### Literal checks and controls

The four exact obstructions are
\[
\begin{array}{c|r|r}
o&p&(t+o)\bmod p^2\\\hline
2&523&174p\\
2&181603&168806p\\
9&3079&2038p\\
10&4583&2851p
\end{array}
\]
and \(2t+73\equiv17108403\bmod4259^2\). The targeted \(+25\) check used inert primes from the four small-exponent packets \((2W_r^2+9)^2+44\), \(1\le r\le4\), plus \(11,859,983\). None divides the fixed literal \(t+25\).

The exact positive control \(Z=60\) returns \(s=16442,\ J=3745\) and coordinates \((-52284,-61213)\). It lies outside the Pell orbit. An actual off-progression Pell control at exponent \(5\) has \(v_{23}(t+25)=1\). I did not exhaust the scalar interval at the literal \(X\).



## Replay

Run `python shift25_trace.py`. The search at the literal huge index is not exhausted; its exact status is unknown.
