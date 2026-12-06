# Control growing rational leading denominators in ordinary-height H91 charts

**The ordinary-height two-Pell exclusion extends to rational leading coefficients with growing reduced denominator.** The useful saving comes from a Gaussian leading slope. For
\[
D=2(A/d)^2Z^2+e,
\]
the second Pell field is governed by \(100d^2+11A^2\), of size \(O(d^2)\) when \(A/d\) is bounded. Clearing the denominator \(d^2\) without first removing the square factor would instead suggest a radicand of size \(O(d^4)\).

On an explicit sequence of protected indices, this gives distinct supported exclusions whose leading coefficients have reduced denominators \(5483^{2i}\), with \(i\) unbounded. They retain the four local square tests and \(e73\).

### Uniform exclusion

Write \(X=Y+Z\sqrt{250}=\beta^\ell\) for the frozen Pell orbit. Suppose \(A,d\) are positive integers with \(1\le A/d\le6\), \(e\in\mathbb Z\), and the squarefree part \(h\) of \(100d^2+11A^2\) is neither \(1\) nor \(10\). Then
\[
\boxed{\quad
\ell\ge10^{116},\qquad d^4\le\ell,\qquad
\log(1+|e|)\le\ell^{1/3}
\quad\Longrightarrow\quad
F=D(200Z^2+36+11D)-16\ \text{is nonsquare}.
\quad}
\]

To see the field reduction, put \(s=d^2,\ a=2A^2,\ e'=se\), and set
\[
N=a(200s+11a)=4A^2(100d^2+11A^2),\qquad
B=(200s+22a)e'+36sa.
\]
If \(F=C^2\), then \(\eta=2NZ^2+B+2sC\sqrt N\), with \(C\ge0\), has norm
\[
L=4s^2\bigl((100e'-18a)^2+16N\bigr).
\]
Writing \(c=N/250\) gives the exact trace
\[
\eta+L/\eta=c(X^2+X^{-2})+2B-2c.
\]
The comparison with \(cX^2\) is nonzero: \(\eta\in\mathbb Q(\sqrt h)\), while \(X^2\) is irrational in the distinct field \(\mathbb Q(\sqrt{10})\).

Let \(E=1+|e|\). In the stated range \(s,E\le X\). The bounds \(s^2/2<c<600s^2\), \(|B|\le4000s^2E\), and \(L<10^8s^4E^2\) give
\[
cX^2/4\le\eta<2000s^2X^2,\qquad
0<|\eta/(cX^2)-1|\le10^{10}EX^{-2}.
\]
Since \(h<500d^2\), the continued-fraction bound for a norm-one unit \(\epsilon_h\) gives
\[
\log\epsilon_h\le20\sqrt h(1+\log(4h))^2
\le U:=10^5d(1+\log d)^2.
\]
For the first bound, reduced complete quotients of \(\sqrt h\) have denominator below \(2\sqrt h\) and at most \(4\cdot2^{\omega(q)}\) possible numerators at each denominator \(q\). Summing bounds the period by \(8\sqrt h(1+\log(2\sqrt h))\). The norm-one convergent occurs within twice that period, with partial quotients at most \(2\sqrt h\).

Normalize \(\eta=\gamma\epsilon_h^n\) with \(\sqrt L\le\gamma<\epsilon_h\sqrt L\). Then \(n<100\ell\), and admissible height parameters for \(\gamma/c,\epsilon_h,\beta\) are \(100(U+1+\log s+\log E),2U,40\). Here \(\gamma\) is integral and its other conjugate is at most \(\sqrt L\). The real multiplicative logarithm bound therefore requires
\[
2\ell\log\beta-\log(10^{10}E)
<8\cdot10^{16}U(U+1+\log s+\log E)(6+\log\ell).
\]
Under the cutoff the right side is at most \(2\cdot10^{28}\ell^{7/12}(6+\log\ell)^5<\ell\), while the left side exceeds \(19\ell\). [Bugeaud–Mignotte–Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf)

### Actual protected choices with growing denominator

Use \(p=5483,\ w=2552059,\ m_*=1276000,\ c_*=m_*w\), and \(J=6513005139480\) from the preceding protected local-pass family. Put \(\ell_0=2(R+MK)\) and \(S=2MTJ\). The frozen arithmetic gives \(\gcd(S/2,2741p)=1\).

For \(j\ge4\), take \(d_j=p^j\) and choose the unique \(n_j\) in
\[
[d_j^4,\ d_j^4+2741d_j)
\]
for which \(\ell_j=\ell_0+Sn_j\) is divisible by \((p-1)d_j\). The Pell step is split modulo \(p\), so this exponent divisibility gives \(d_j\mid Z\). For every \(4\le i\le j\), take
\[
d_i=p^i,\qquad A_i=5d_i+c_*,
\qquad D_{i,r}=(A_i Z/d_i+w_r)^2+(A_i Z/d_i-w_r)^2,\qquad
w_r=w^{1+448000r}.
\]
The leading coefficient has reduced denominator \(d_i^2\). Its radicand is nonsquare in \(\mathbb Q(\sqrt{10})\): modulo \(p\), \(100d_i^2+11A_i^2\equiv11c_*^2\), which is a nonsquare, while \(10\) is a square. Also \(A_iZ/d_i\equiv5Z\pmod{c_*}\). This preserves primitive Gaussian support, \(D\equiv2\pmod{40}\), and the residues \(1,1,3,1\) of \(F/100\) modulo \(8,5,11,29\).

For \(0\le r\le\lfloor\ell_j^{1/3}/10^8\rfloor\), the offset \(e=2w_r^2\) meets the cutoff. The bands for successive \(d_i\) are disjoint: their leading terms differ by at least \(10c_*Z^2/d_j\), above the entire offset range. Thus each \(\ell_j\) has at least
\[
(j-3)\bigl(1+\lfloor\ell_j^{1/3}/10^8\rfloor\bigr)
\]
distinct supported exclusions with genuinely varying slope.

I independently checked the native choices \(j=4,5\), giving \(d=903801345497521\) and \(4955542777362907643\). The unrefined starting index has \(Z\equiv209001395829585\bmod5483^4\), so the extra divisibility is a genuine requirement. I also reran the nine positive identities and all 47 negative blocks. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

This uses a height-dependent rational leading coefficient and preserves the original protected tests. It does not cover general Laurent slope offsets or produce a tenth protected integer-coordinate positive.
