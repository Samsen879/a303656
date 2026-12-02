**The entire deep pole interval contains at most one ordinary-height target across all six cofactors.** The interval starts at
\[
m_0=3\,686\,160\,730\,287\,510\,340\,781
\]
and ends at the previous effective cutoff. It contains \(3\,686\,160\,730\,287\,509\,154\,179\) integer depths. Within it, the native chart admits at most one depth, one cofactor magnitude, and one signed quotient configuration. This uses a common even direction and an exact congruence that prevents both signs of \(p\) from surviving at that direction.

The result is a uniqueness bound. The native root needed to decide whether the remaining configuration exists is still unevaluated. I found no ordinary-height hit, and depths below \(m_0\) remain open.

### One direction and one cofactor

Use the verified pole-chart bounds
\[
0.35\lambda<|s|<0.51\lambda,\qquad |k|<12b/\lambda,\qquad
m=v_5(1+s^2).
\]
Orient \(s>0\) by simultaneous reflection, keeping both signs of \(p\) available. Let
\[
D_{\max}=\left\lfloor\log_5(1+(0.51\lambda)^2)\right\rfloor
       =7372321460575020681550,\qquad
m_0=\left\lceil\frac{D_{\max}+1}{2}\right\rceil+5 .
\]
Then \(5^{m_0}>1000\lambda\). For every \(m\ge m_0\), the positive direction \(s<0.51\lambda\) must be a root of \(-1\bmod 5^{m_0}\). There are two least positive roots. They sum to the odd modulus, so **exactly one is even**. Hence the entire interval uses one possible \(s\), and that integer fixes the exact depth \(v_5(1+s^2)\).

At the inert \(103\) read, the actual rational coordinates are integral locally, so \(X+k\equiv V\equiv0\bmod103\). The quotient identity therefore gives
\[
(T-1-s^2)^2-4\delta(1+s^2)+4p^2\equiv0\pmod{103}.
\]
The native direction sets for the six \(r=|p|/g\) are pairwise disjoint:
\[
\begin{array}{c|l}
r & s\bmod103\\\hline
2&26,77\\
12&9,94\\
14&48,55\\
22&29,74\\
46&27,76\\
104&2,4,99,101
\end{array}
\]
Thus the one possible direction also selects at most one cofactor.

### The two signs cannot coexist

Write \(A=1+s^2\), \(C_s=(T-A)/2\). The exact pole cancellation condition is
\[
D(k,s)\equiv\frac{4spC_s}{A}\pmod g
\]
in \(\mathbb Z_5\). Put \(h=2sp/A\), which is \(5\)-adically integral. Expanding the actual quadratic \(D\) gives
\[
D(k-h,s)\equiv D(k,s)-h(T-A)\equiv0\pmod g .
\]
The terms involving \(Ah=2sp\) vanish modulo \(g\). Since \(5\mid A\) and \(T\) is a unit, \(D=0\bmod g\) has a unique root for this \(s\). For a fixed sign of \(p\), this pins \(k\bmod g\), and the real \(k\)-interval is narrower than \(g\).

Suppose both signs survived, with \(p=rg,-rg\) and integers \(k_+,k_-\). The common shifted root gives
\[
5^{\nu+m}\mid A(k_+-k_-)-4srg.
\]
But the real height bounds give
\[
|A(k_+-k_-)-4srg|
 <\bigl(24\cdot0.262+4\cdot0.51\cdot1.51\bigr)b\lambda
 <700g\lambda
 <5^{\nu+m}.
\]
The integer must vanish. Therefore \(A\mid4srg\). Since \(A\) is odd and \(\gcd(A,s)=1\), this implies \(A/5^m\mid r\). Its prime factors are split primes other than \(5\), so among these six \(r\)'s it could only be \(1\) or \(13\). Both are excluded at this depth: the previous Gaussian logarithm estimate already gives \(m<2S+2\) whenever \(A/5^m\le25\), with \(S=6213024000000000\) and \(2S+2<m_0\). This use needs only the weak small-residual-norm consequence of that estimate.

Thus at most one signed configuration survives. Its actual \(q=D/p\) determines the coordinates and the target. The remaining five physical reads and the exact norm height must still hold for that same configuration.

### Standalone replay

This verifies the threshold arithmetic, recomputes the native \(103\) sets, and checks the shifted-root identity on an actual smaller \(3,5\) pole target. The native-size even root is not expanded.


**The deep theorem gives at most one configuration after orienting \(s>0\), and at most one target.** If signed directions are kept, a surviving configuration has two reflected representatives. The parity and small-residual-norm arguments both check out.

I also reduced the deep candidate’s low residues to **one normalized Bézout inverse**. The signs of the native Gaussian coefficients and every other coefficient in the residue formula are certified without expanding \(5^{m_0}\). The inverse residue itself remains unevaluated.

### Audit of the deep theorem

- **Evenness.** In the pole chart \(X,Y\in\mathbb Z[1/5]\), so reduction modulo \(2\) is valid. The exact chord identity
  \[
  T=2X+2sY+1+s^2
  \]
  and native \(T\equiv1\bmod2\) force \(s\) even. This holds before orienting \(s\), and makes \(A=1+s^2\) odd.
- **The \(A/5^m\le25\) case.** I checked #837 at `d9307ce`. Its displayed contradiction is \(m<2S+2\) under \(B=A/5^m\le25\), with \(S=6213024000000000\). The argument only needs \(m\le\nu\), the logarithm bound \(\log(m+2)<51\), and the modified height bound \(\log5\) for the residual Gaussian ratio. It therefore applies at \(m_0\), even though \(m_0<\nu/2\). The possible unit case \(B=1\) is already removed by the elementary \(s^2+1=5^m\) obstruction for the native strip. Thus \(B\mid r\), which would leave only \(B=1,13\), is indeed impossible in the opposite-sign argument. [Pinned #837 proof](https://github.com/Samsen879/a303656/pull/837/files)
- **Reflection.** The involution sends \((s,p,q,Y,V)\) to their negatives and fixes \(X,k\). It preserves the exact quotient identity, pole depth, all six reads, and \(n\). Since \(s\ne0\) in the ordinary strip, its orbits have size two. The uniqueness statement is for **one oriented signed configuration** or **one numerical target**.

### Exact low-residue interface

Let \(m_0=3686160730287510340781\), \(Q_0=5^{m_0}\), and
\[
a+ib=(2+i)^{m_0},\qquad B_0=-b,\qquad M=4\,074\,886.
\]
A rational angle calculation certifies that \(a,b<0\). Also \(\gcd(a,B_0)=1\). Let \(u\) be the **normalized inverse** of \(a\bmod B_0\), with \(0<u<B_0\). Then
\[
t=\frac{Q_0u-a}{B_0}
\]
is an integer strictly between \(0\) and \(Q_0\). Indeed, putting \(v=(au-1)/B_0\) gives
\[
1+it=(a+iB_0)(u+iv),
\]
so \(t\) is a root of \(-1\bmod Q_0\). The sole even root is \(s_*=t\) for even \(t\) and \(s_*=Q_0-t\) for odd \(t\).

The actual small residues are
\[
(a,B_0,Q_0)\equiv(3109986,\ 885957,\ 1021705)\pmod M,\qquad \gcd(B_0,M)=1.
\]
Consequently a certified value of \(u\bmod M\) gives
\[
t\equiv2951484+2945675u\pmod M.
\]
Fold by parity using \(Q_0\bmod M\), then apply the native table from the dyadic parity and the three inert direction projections. **Exactly 208 inverse residues modulo \(M\)** pass this projection, partitioned among cofactors \(2,12,14,22,46,104\) with sizes \(64,16,16,32,16,64\). A value outside this set would rule out the entire deep ordinary-height candidate. A value inside selects one cofactor and leaves the exact direction bound, quotient, height, and remaining marks to check.

Two limitations are exact:

1. **Normalization is essential.** In the Bézout identity, replacing \(u\) by \(u+jB_0\) preserves the identity after changing \(v\). Since \(B_0\) is a unit modulo \(M\), this sweeps every residue of \(u\bmod M\). The small modular identity alone cannot certify the required residue.
2. **Even a truncation eighteen digits short cannot distinguish the cofactors by these direction projections.** Put \(h=m_0-18\). For every one of the 104 native even direction residues modulo \(M\), choose a root modulo \(5^h\) and a nonroot extension modulo \(5^{h+1}\). CRT gives a progression of step \(M5^{h+1}<0.16\lambda\), using \(5^{m_0}<8000\lambda\). Each progression contains an integer strictly inside \(0.35\lambda<s<0.51\lambda\), with \(v_5(1+s^2)=h\). This is a limitation on **direction tests inside the exact short strip**. It does not assert that those directions admit \(k\), a true quotient, or an ordinary-height target.

### Standalone residue replay


Run `python -I -S check_deep_uniqueness.py` and `python -I -S check_inverse_residues.py`. Neither script expands the huge native root or evaluates the normalized inverse.
