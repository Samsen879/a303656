# Give an effective ordinary-height nonsquare-leading Pell exclusion

**A new effective exclusion covers ordinary-height charts with positive leading coefficient nonsquare in \(\mathbb Q(\sqrt{10})\).** It applies to \(D=aZ^2+e\), where the height-dependent offset \(e\) may grow exponentially in the Pell index divided by its logarithm. This differs from the earlier small-\(D\) two-Pell bound: here \(D\asymp Z^2\).

Let \(X=Y+Z\sqrt{250}=\beta^\ell\), with \(\ell=2(R+Mk)\) as in the frozen orbit. For any integer \(1\le a\le99\), set \(N=a(200+11a)\). If \(\sqrt N\notin\mathbb Q(\sqrt{10})\), then
\[
\boxed{\quad
\ell\ge10^{30},\qquad
\log(1+|e|)\le\frac{\ell}{10^{20}(6+\log\ell)}
\quad\Longrightarrow\quad
F=D(200Z^2+36+11D)-16\ \text{is nonsquare}.
\quad}
\]
The leading squareclass of \(F\) in the half-index Pell parameter is that of \(N\). The conclusion allows arbitrary integer \(e\) in the stated range, including choices that vary with the protected target.

### Second Pell equation at ordinary height

Put \(E=1+|e|\) and \(b=(200+22a)e+36a\). If \(F=C^2\) with \(C\ge0\), the exact identity is
\[
(2NZ^2+b)^2-4NC^2
=4\bigl((100e-18a)^2+16N\bigr)=:L>0 .
\]
Thus \(\eta=2NZ^2+b+2\sqrt N\,C\) is an algebraic integer of norm \(L\) in the real quadratic field of \(\sqrt N\). With \(c=N/250\), its trace is
\[
\eta+L/\eta=c(X^2+X^{-2})+2b-2c.
\]
The key comparison is now with \(cX^2\). Equality \(\eta=cX^2\) is impossible because the two distinct quadratic fields intersect in \(\mathbb Q\), and \(X^2\) is irrational.

The elementary estimates \(1/2<c<600\), \(|b|\le4000E\), \(L<10^8E^2\), and \(E\le X\) give
\[
cX^2/4\le\eta\le2000X^2,\qquad
0<\left|\frac{\eta}{cX^2}-1\right|\le10^{10}E X^{-2}.
\]
For the squarefree part \(h\) of each eligible \(N\), the finite continued-fraction certificate below gives a norm-one unit \(\epsilon_h>1\) with \(\log\epsilon_h<260\). Normalize \(\eta=\gamma\epsilon_h^n\) with \(\sqrt L\le\gamma<\epsilon_h\sqrt L\). Then \(0\le n<60\ell\). In the real degree-four compositum, valid height parameters for \(\gamma/c,\epsilon_h,\beta\) are \(1000(1+\log E),520,40\). In particular both conjugates of the integral \(\gamma\) are bounded by \(\epsilon_h\sqrt L\).

The real multiplicative version of Matveev’s bound now yields the necessary inequality
\[
2\ell\log\beta-\log(10^{10}E)
<3\cdot10^{20}(1+\log E)(6+\log\ell).
\]
Under the stated cutoff, the right side is below \(4\ell\) and the left side exceeds \(19\ell\). [Bugeaud–Mignotte–Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

### Protected nonsquare-leading family

Take \(a=50\), so \(N=37500=50^2\cdot15\), and put
\[
D_j=(5Z+w_j)^2+(5Z-w_j)^2,\qquad
w_j=2552059^{\,1+448000j}.
\]
On the protected suborbit \(k=K+6513005139480Tn\), these Gaussian coordinates are coprime, \(D_j\equiv2\pmod{40}\), and \(F/100\) has unit-square residues \(1,1,3,1\) modulo \(8,5,11,29\). All offsets
\[
0\le j\le\left\lfloor\frac{\ell}{10^{28}(6+\log\ell)}\right\rfloor
\]
satisfy the cutoff with \(e=2w_j^2\). They give a growing number of distinct supported exclusions per protected target. Their leading coefficient is outside the square class required by the preceding effective trace argument.

I verified the frozen congruences, replayed the nine positive identities and all 47 negative blocks, and checked the inherited \(e73\) congruence. The finite control at half-index \(6\) uses the exact Pell coordinates and confirms the four local passes, primitive support, and nonsquare \(F\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

This closes the stated nonsquare-leading quadratic charts with a height-dependent constant offset. General nonsquare-leading Laurent charts, larger offsets, and a tenth protected integer-coordinate witness remain open.
