# Effective two-Pell height obstruction for the protected h=5 slice

**The locally passing candidate \(D=342250\) is impossible at every frozen H91 index.** An explicit two-Pell height bound excludes it before integer reconstruction. The same proof excludes the entire \(h=5\) slice with \(1\le r\le\exp(10^{80})\). No tenth \(+25\) witness was found.

### Effective integer obstruction

For \(D=10r^2\), the square test with \(C=2c\) requires
\[
c^2-500r^2Z^2=L_r,\qquad L_r=275r^4+90r^2-4.
\]
On the actual frozen orbit,
\[
X=Y+Z\sqrt{250}=\beta^\ell,\qquad
\ell=2(R+Mk),\qquad
\beta=39480499+2496966\sqrt{250}.
\]
Take \(c\ge0\), put \(a=r\sqrt2\), and set \(\eta=c+10rZ\sqrt5\). Its norm in \(\mathbb Q(\sqrt5)\) is \(L_r\), and
\[
\eta-\frac{L_r}{\eta}=a(X-X^{-1}).
\]
Normalize \(\eta=\gamma\epsilon^n\) with \(\epsilon=(3+\sqrt5)/2\) and \(\sqrt{L_r}\le\gamma<\epsilon\sqrt{L_r}\). Here \(\gamma\) is an algebraic integer, and \(0\le n<40\ell\). Indeed \(\eta/\sqrt{L_r}\le1+X\), since \(a<\sqrt{L_r}\).

The multiplicative error is nonzero. If \(\eta=aX\), the displayed identity gives \(L_r=a^2\), which is impossible. Since \(\eta\ge aX/2\), we have
\[
\left|\frac{\eta}{aX}-1\right|
=\left|\frac{L_r}{aX\eta}-X^{-2}\right|
\le366r^2X^{-2}.
\]
Whenever this upper bound is at most \(1/2\), the nonzero real logarithmic form
\[
\mathcal L=\log(\gamma/a)+n\log\epsilon-\ell\log\beta
\]
has \(|\mathcal L|\le732r^2X^{-2}\).

Apply Matveev’s Corollary 2.3 in the real degree-four field \(\mathbb Q(\sqrt2,\sqrt5)\). The three height parameters can be taken as \(20(1+\log r),2,40\), with coefficient bound \(40\ell\). In particular, both conjugates of \(\gamma\) exceed one, so \(h(\gamma)=\frac12\log L_r\), and \(4h(\gamma/a)\le12\log r+14\). Rounding the theorem’s field-and-dimension factor up to \(10^{16}\) gives the necessary inequality
\[
\boxed{\displaystyle
2\ell\log\beta-\log732-2\log r
<
1.6\cdot10^{19}(1+\log r)(6+\log\ell).
}
\]
All logarithms are natural. [Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)

For \(r=185\), the inequality fails for every \(\ell\ge10^{24}\). At that endpoint the right side is below \(7\cdot10^{21}\), the left side exceeds \(10^{24}\), and \((6+\log\ell)/\ell\) decreases thereafter. The frozen start already has \(\ell\ge2R>10^{110}\). More generally, for \(\log r\le10^{80}\) and \(\ell\ge10^{110}\), the small-error condition holds, the left side exceeds \(\ell\), and the right side divided by \(\ell\) is below \(10^{-8}\). This proves the uniform exclusion without enumerating native indices or multipliers.

### Protected control

For \(h=5,r=185=5\cdot37\), I independently recomputed \(D=342250\) and \(L_r=322124502121\). The scalar right-hand side still has unit-square residues \(2,5,20,3210\) at \(7,19,31,4259\). The height proof excludes this candidate despite those local passes.

I reran the original verifier and obtained `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 replay also passed, and I rechecked the actual protection \(2t+73\equiv4259\cdot4017\bmod4259^2\). [Pinned original verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

This decides the specified candidate and the stated bounded-multiplier family. Larger multipliers and other squareclasses remain outside this exclusion.
## Lower-bound convention

One can apply [Matveev's result](https://doi.org/10.1070/IM2000V064N06ABEH000314) directly to the nonzero multiplicative form `gamma/a * epsilon^n * beta^(-ell) - 1`; the upper bound 366 r² X^(-2) is already stronger than the one with 732 used in the displayed inequalities. This avoids any issue distinguishing logarithmic and multiplicative forms.

Run `python -I -B height.py` beside pinned #1436 `verify.py`. Root independently replayed the protected ordinals, all four unit-square residues, literal lower bound on R, and elementary comparisons. No claims for larger multipliers or other squareclasses.
