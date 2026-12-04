# Gap-24: near-diagonal completion on original nonunit CRT sheets

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a near-diagonal companion to [#3638](https://github.com/Samsen879/a303656/blob/5cb4a505fa8584020137b72ee63611e9360a2db8/analysis/gap24-native-short-coordinate-fejer-remainder/README.md); it concerns only the native geometric slice, not the spectrum. Its difference variable is short without either original coordinate being short.

The completion extends to a **near-diagonal wedge with genuine nonunit CRT sheets**. Write the primitive row as \((c,q)=(q+t,q)\), with \(q\asymp B=X^\beta\) and \(1\le t\le L=X^\gamma\). For
\[
 \frac25\le\beta<\frac12,\qquad \frac9{25}\le\gamma<\frac38,
\]
the original fixed-\(13\) residual geometric contribution on this wedge is
\[
 \boxed{\displaystyle
 O_{C,\epsilon,\beta,\gamma,\xi}
 \left(Ha_v X^{-(1/2-4\gamma/3)+\xi}\right).}
\]
For example, \((\beta,\gamma)=(9/20,37/100)\) gives a \(1/150\) power margin on a primitive-norm shell of size \(X^{9/20}\). Both physical coordinates are of that size. The short variable is their **difference**. The angular width is \(\asymp L/B\), since the tangent of the angle from the diagonal is \(t/(2q+t)\).

The estimate is uniform at every admissible real start, for both phases, both radial branches, and all compatible gcd fibres \(d\mid24\). A hard \(q\) prefix or a literal primitive-norm dyad is allowed. At fixed \(t\), the exact norm \(\sqrt{(q+t)^2+q^2}\) is increasing in \(q\), so either cut leaves an interval in the completed coordinate.

### Exact nonunit completion

Put \(M=216\cdot13^2\), \(k=24/d\), and \(\ell=A-b\). On a compatible sheet \(q=q_0+Mj,\ b=b_s+My,\ \ell=\ell_s+Mx\), the determinant equation becomes
\[
 qx-ty=D(j),\qquad D(j)=\frac{k-q\ell_s+tb_s}{M}\in\mathbb Z.
\]
Thus \(y\equiv-D(j)\bar t\bmod q\). Primitivity supplies the inverse even on a nonunit sheet modulo \(M\). With \(Q=(q+t)^2+q^2\), reciprocity gives the exact endpoint phase
\[
 G_\pm(q;m)-\frac{D(j)\bar q}{t},\qquad
 G_\pm(q;m)=
 \frac{k(q+c)}{MtQ}-\frac{\ell_s}{Mt}
 \ \pm\frac1M\sqrt{\frac{4m+48}{Q}-d^2-\frac{k^2}{Q^2}}.
\]
In particular, the physical norm inside the square root stays \(Q\).

For \(p^e\Vert t\), put \(r=v_p(M)\) and \(M'=M/p^r\). In the local Fourier completion, the substitution \(u=q_0+Mj\) takes \(j\bmod p^e\) bijectively to \(u\equiv q_0\bmod p^r\) in modulus \(p^{e+r}\). On units the lifted numerator is
\[
 \overline{M'}\bigl[-h(k+tb_s)\bar u+\lambda u+h\ell_s-\lambda q_0\bigr].
\]
Additive orthogonality imposes the class modulo \(p^r\). Each resulting full Kloosterman sum has inverse-coefficient gcd at most \(p^r(p^e,hk)\). Multiplying the local bounds gives
\[
 |\widehat f_t(h,\lambda)|
 \ll_M \tau(t)\sqrt{t\,(t,hk)}.
\]
If the sheet forces \(p\mid q\) at a prime dividing \(t\), the primitive local sum is zero. This argument keeps the shared prime powers in the lifted modulus. [Composite-modulus Weil bound, Lemma 4.13](https://link.springer.com/article/10.1007/s40687-025-00544-4)

### Optimized endpoint budget

The exact square root gives \(|G'|\ll Y/B^2\) and \(|G''|\asymp Y/B^3\) with fixed sign, where \(Y=\sqrt X\). The previous first- and second-derivative argument therefore applies in \(q\), now with completion modulus \(t\). With \(T_K=KY/B\), the signed nonzero Fejér harmonics at **each endpoint** cost
\[
 \ll_\xi X^\xi\left(B\sqrt{L/T_K}+L^{3/2}\sqrt{T_K}\right).
\]
The positive zero mode costs \(BL/K\). The paired principal modes separately gain \(KW/B\), with \(W=H/Y\). The Fejér guard has value \(1\) at integer arguments, so it includes the literal endpoint atoms.

Taking \(K\asymp B/(LY)^{1/3}\) gives the total support bound
\[
 \ll_\xi X^\xi\left(WL+L^{4/3}Y^{1/3}+BL^{2/3}Y^{-1/3}\right).
\]
Here \(KW/B\asymp_C X^{-\gamma/3}\), and the middle term controls the stated exponent range. The estimates hold at the two real endpoints on each ray in the original four-disk average. The original signed Brun coefficients enter the geometric sum unchanged, with their absolute envelope used after the harmonic estimate. The two limiting costs satisfy
\[
 (BL/K)\bigl(L^{3/2}\sqrt{KY/B}\bigr)^2=L^4Y.
\]
Thus \(\gamma=3/8\) is the cutoff for these two costs. This calculation gives no lower bound on the native signed sum.

### Exact replay controls

I checked eight determinant-\(24\) matrices covering both phases, both branches, and the literal lower and upper atoms. The same construction also tests a nonunit \(q\) sheet and a shared \(3^6\) in \(t\). Use \(n=M,\ X=27n^{300},\ H=9n^{200}\) and these seeds:

| \(q_0\) | \(t_0\) | \((\alpha,\ell_s,b_s)\) |
|---:|---:|---|
| 3 | 2 | \((73,966,1437),\ (181,30,33)\) |
| 1 | 1458 | \((73,462210,317),\ (181,290166,199)\) |

Set \(t=t_0(n^{111}+1)\). Starting from \(q=n^{135}+q_0\), add \(M\) until \((q,t)=1\). Solve \(y\equiv-D\bar t\bmod q\) and take the first \(b=b_s+My\) in its progression at or above each of \(\pm5n^{150}\). Then set \(A=(24+bc)/q\) and \(4m=(A-q)^2+(b+c)^2\). The starts \(m-H\) and \(m\) give the two literal atoms. The integer phase and fixed-\(13\) checks are \(m\equiv\alpha\bmod216\) and \(v_{13}(4m)=1\).

For the second sheet I also checked all \(3^6\) residues in the lift to \(3^9\). At \(h=1,\lambda=0\), the entries \(j=0,27\) have the same \(q\bmod3^6\) and different inverse phases modulo \(3^6\). This explicitly rules out collapsing the lifted \(q\)-residue to modulus \(3^6\).

The wider angular complement remains open. The result is geometric throughout, and Run `set -o pipefail; python3 -I -B replay.py | cmp - replay.out`. The finite fixture dyads use fixed comparable constants. The replay independently checks the rational completion, the eight literal atom fixtures, the full lifted prime-power congruences, and exact exponent costs.

