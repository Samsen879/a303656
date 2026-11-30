# Construct a second protected slope and prove the affine cubic obstruction

**A second independent center, \(p/q\to333/68\), gives primitive Gaussian-supported exclusions on the same protected suborbit as \(53/12\).** Both families occupy constant-width intervals with reduced denominators between \(Z/420\) and \(Z/392\). The new family has \(D<16Z^2\), while the earlier family has \(D>23Z^2\), so their counts are disjoint. I also proved that cubic cancellation is impossible in the homogeneous affine model, even with real coefficients.

### Second protected family

On \(k=K+160Tj\), let \(m=1276000\) and take
\[
1\le n\le Z^{1/3}/10^{10},\qquad n\equiv1214753\pmod m .
\]
Set
\[
p=\frac{333Z}{3808}-2615382n,\qquad q=\frac Z{56}-954247n,\qquad
X=\frac{136Z}{49}-120647232n,\qquad D=(X+5)^2+(X-5)^2.
\]
The frozen residue makes these coordinates integral, with \(X\) even and \(5\nmid X\). Thus the Gaussian coordinates are coprime and \(D\equiv2\pmod{40}\). For \(F=D(200Z^2+36+11D)-16\), the residues of \(F/100\) modulo \(8,5,11,29\) are \(1,1,4,1\).

Put \(N=p^2-11q^2\) and \(J=ND-(200Z^2+36)q^2\). The exact coefficient identities are
\[
\begin{aligned}
N&=\frac{1225Z^2}{295936}-\frac{660275Zn}{8}-3176237701175n^2,\\
J&=\frac{1417393Z^2}{7250432}
+1851649417919684275200Zn^3-\frac{11599319Zn}{4}\\
&\quad-92465072990928864403894886400n^4-191593029191074n^2.
\end{aligned}
\]
The offset bound gives \(N>Z^2/250\), \(|J|<Z^2/5\), and \(Z/60\le q\le Z/56\). Hence \(D\) is within \(50\) of the rational interval center. Its ratio satisfies \(4<p/q<5\).

Impose \(\gcd(n,Z/56)=1\), keep \(q\) a unit modulo \(3,37\), and keep \(q/7\) a unit modulo \(7\). Then \(\gcd(p,q)=7\). Indeed,
\[
68p-333q=139918275n=3^2\,5^2\,7^5\,37n .
\]
Both \(p,q\) are divisible by \(7\), and \(q\) is already a unit modulo \(5\) from the frozen residue. At each of \(3,7,37\) the extra condition excludes just one offset residue, in addition to choosing \(n\ne0\) there. One can therefore fix a progression modulo \(m'=3\cdot7\cdot37m\) and sieve only the remaining primes of \(Z/56\). Inclusion–exclusion, with \(2^{\omega(Z/56)}\le2^{4096}Z^{1/12}\), gives at least
\[
\frac{Z^{1/4}}{4\cdot10^{10}m'\,2^{4096}}
\]
offsets at every frozen height. The norms are distinct because \(X>0\) strictly decreases. The reduced interval radius is at least \(392\), so the error bound \(50\) proves nonsquareness by the exact integer-square gap certificate.

### Why the affine construction cannot cancel its cubic term

Let \(f(t)=200/(t^2-11)\) and \(W=t_0^2-11>0\). In the homogeneous affine model, write the Gaussian vector as \(gZ+\alpha c\), with \(\|g\|^2=f(t_0)\), and the slope as \(t_0+Ac/(Z+\lambda c)\), where \(A>0\). Write \(f_i=f^{(i)}(t_0)/i!\). Matching the linear and quadratic terms requires
\[
2g\cdot\alpha=f_1A,\qquad
\|\alpha\|^2=f_2A^2-f_1A\lambda.
\]
Put \(H=\|\alpha\|^2/A^2\). The cubic coefficient in the center, divided by \(A^3\), is
\[
\frac{H^2-(f_2^2-f_1f_3)}{f_1}.
\]
Here \(f_2^2-f_1f_3=(200/W^2)^2\). But the forced linear projection and Cauchy–Schwarz give
\[
H\ge\frac{f_1^2}{4f(t_0)}=\frac{200t_0^2}{W^3}>\frac{200}{W^2}.
\]
Thus the coefficient is strictly negative, with magnitude at least \(1100(2t_0^2-11)A^3/(t_0W^4)\). This bound is sharp when \(\alpha\) is parallel to \(g\). For the constructions with a fixed perpendicular Gaussian offset, the residual consequently grows once \(c/Z^{1/3}\to\infty\) with \(c=o(Z)\). An improvement by cubic cancellation needs a different coordinate model.

### Exact controls

I verified the new residue and the common protected suborbit, and reran the separate verifier for the nine positive identities and all 47 negative blocks. The protected suborbit inherits \(e73\). The negative check below uses a finite residue-equivalent height and gives reduced radius with integer part \(392\). The positive check is an actual integer-coordinate \(+25\) identity off the protected orbit. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

The two families give an absolute count in the short-interval regime. A positive weighted proportion of the full union and a tenth protected integer witness both remain open.
