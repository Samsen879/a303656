# Give an exact Gaussian orientation descent and native terminal classes

**The mixed quartic has an exact Gaussian descent that works at the first protected height.** It gives two results. Every possible square must use a Gaussian factor with both coordinates away from the axes, ruling out the original orientation and all one-prime-power norms in the stated range. A complementary norm factor also gives **ten exact terminal residue classes** on the protected family, without the late integral-point bound.

### Gaussian descent and orientation bound

Write
\[
x=5(Z+u),\qquad N=x^2+w^2,\qquad D=2N,\qquad
E=100Z^2+18+11N.
\]
Then \(F=D(200Z^2+36+11D)-16=4(NE-4)\). An integer square is equivalent to
\[
c^2+4=NE,\qquad c\in\mathbb Z.
\]

For the primitive odd norm \(N\) in this family, this is equivalent to the existence of integers \(a,b,r,s\) with
\[
a^2+b^2=N,\qquad r^2+s^2=E,\qquad br+as=2.
\]
Indeed, every odd prime of \(N\) splits in \(\mathbb Z[i]\). For each such prime, only one of its conjugate Gaussian factors can divide \(c+2i\), since divisibility by both would force the rational prime to divide \(2\). Taking the required prime powers gives \(c+2i=(a+ib)(r+is)\). Conversely, the three displayed equations give \(c=ar-bs\) and recover the original square.

There is a quantitative restriction on **every** permitted orientation \(a+ib\). Suppose \(0\le u\le Z\), \(w^2\le Z\), and \(6(2+u)<Z\). Then
\[
\boxed{\min(|a|,|b|)^2\ge \frac{Z}{54(2+u)}.}
\]
In fact, \((c/N)^2=11+(100Z^2+18)/N-4/N^2\), so with \(c\ge0\) one has \(|c/N-\sqrt{15}|<5(2+u)/Z\). The imaginary-part equation gives
\[
\frac cN=-\frac{s}{b}+\frac{2a}{bN}.
\]
Here \(b\ne0\), since the factor is primitive and \(N>1\). Thus \(-s/b\) is within \(6(2+u)/Z\) of \(\sqrt{15}\). Its distance is at least \(1/(9b^2)\), by factoring \(15b^2-s^2\). Rotation by \(i\) gives the same bound for \(a\).

Consequently, if \(54(2+u)w^2<Z\), neither the original orientation \(x+iw\) nor its conjugate can occur. If \(N\) is a power of one odd rational prime, these are the only orientations up to units, so the chart is excluded outright. For composite \(N\), a viable square would require genuinely mixed prime orientations.

### Ten terminal classes at native heights

Use the protected suborbit \(k=K+6513005139480Tn\) and write
\[
c_*=1276000\cdot2552059,\qquad
u=c_*r,\qquad w=2552059^{\,1+448000j}.
\]
As before, the Gaussian pair is primitive, \(D\equiv2\bmod40\), and \(F/100\) passes the tests at \(2,5,11,29\). The complementary norm factor is
\[
E=375Z^2+550uZ+275u^2+11w^2+18.
\]
The prime \(131\) divides the constant term of this factor at \(r=1,j=0\). This is the choice of prime used in the descent. The frozen initial point and step both give \(Z\equiv0\bmod131\). Hence
\[
E\equiv275(c_*r)^2+11\bigl(48\cdot39^j\bigr)^2+18\pmod{131},
\]
where \(39\) has order \(13\). The complete factor-zero classes are:

| \(j\bmod13\) | \(r\bmod131\) with \(E\equiv0\) |
|---:|:---|
| 0 | \(\pm1\) |
| 1 | \(\pm18\) |
| 4 | \(\pm55\) |
| 5 | \(\pm5\) |
| 8 | \(\pm61\) |

All other phases have no zero of this complementary factor. In the ten listed classes, \(c^2+4=NE\) is impossible because \(131\equiv3\bmod4\). The exclusion is uniform at every protected target. For example, take \(1\le r\le R_Z=\lfloor\sqrt Z/c_*\rfloor\) and \(0\le j\le J_Z\), where \(J_Z\) is the largest index with \(w\le\sqrt Z\). This gives at least
\[
10\left\lfloor R_Z/131\right\rfloor
  \left\lfloor(J_Z+1)/13\right\rfloor
\]
distinct ordinary-height exclusions per target. Distinct \(r\)'s separate the norms by more than the entire \(2w^2\) variation.

### Exact replay

At the finite Pell half-index \(6\), both \(j=0,r=1\) and \(j=0,r=4\) pass the four original local tests and have primitive support. Their \(F\bmod131\) values are \(115\) and \(84\). The first is nonsquare, while the second is \(52^2\bmod131\). Direct integer arithmetic finds both \(F\)'s nonsquare. Thus the second is an exact control for the scope of the terminal factor test.

I reran the nine positive identities and all 47 negative blocks, and checked inherited \(e73\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen orbit verifier.

The ten classes are closed at native heights. The orientation bound supplies a separate necessary condition on the remaining classes, but does not decide their mixed orientations. No tenth protected positive was found.
