The uniform two-Pell bound excludes **every** \(D=2hr^2\) in the following range on the original frozen H91 orbit:
\[
\boxed{1<h\le10^{82},\qquad 1\le r\le \exp(10^{46}),}
\]
where \(h\) is an admissible odd squarefree part. This includes a native control with \(h=17\) that passes all seven protected scalar tests below. The proof uses the original \(R,M\) and does not enumerate Pell indices or multipliers.

### Uniform bound for the Pell unit

Let \(\epsilon_h>1\) be the least positive norm-one Pell unit in \(\mathbb Z[\sqrt h]\). An explicit bound is
\[
\log\epsilon_h\le U_h:=20\sqrt h\,(1+\log(4h))^2.
\]

Indeed, a reduced complete quotient of \(\sqrt h\) has the form \((\sqrt h+b)/d\), with \(1\le d<2\sqrt h\), \(b^2\equiv h\bmod d\), and \(\sqrt h-d<b<\sqrt h\). For each \(d\), that interval contains at most one representative of each root class. Since \(h\) is odd and squarefree, there are at most \(4\cdot2^{\omega(d)}\) root classes. Summing using
\[
\sum_{d\le x}2^{\omega(d)}
\le\sum_{j\le x}\lfloor x/j\rfloor
\le x(1+\log x)
\]
bounds the continued-fraction period by \(8\sqrt h(1+\log(2\sqrt h))\). The positive Pell unit occurs at a convergent within twice the period. Bounding the partial quotients by \(2\sqrt h\) gives the stated \(U_h\).

### The two-Pell comparison

Write
\[
X=Y+Z\sqrt{250}=\beta^\ell,\quad
\ell=2(R+Mk),\quad
L=11h^2r^4+18hr^2-4,\quad a=r\sqrt{2h/5}.
\]
If the integer square test passes, choose \(c\ge0\) with \(c^2-100hr^2Z^2=L\), and put \(\eta=c+10rZ\sqrt h\). Then
\[
\eta-L/\eta=a(X-X^{-1}).
\]
Normalize \(\eta=\gamma\epsilon_h^n\) with \(\sqrt L\le\gamma<\epsilon_h\sqrt L\). Since \(\eta/\sqrt L\le1+X\), we have \(0\le n<40\ell\).

The ratio \(\eta/(aX)\) cannot equal one, since the identity would then force \(L=a^2\). Also,
\[
\left|\frac{\eta}{aX}-1\right|\le146hr^2X^{-2}.
\]
When this is at most \(1/2\), apply Matveev’s Corollary 2.3 to the nonzero real form
\[
\log(\gamma/a)+n\log\epsilon_h-\ell\log\beta .
\]
The field \(\mathbb Q(\sqrt{10},\sqrt h)\) has degree four. Valid height parameters are \(20(U_h+1+\log h+\log r),\,2U_h,\,40\). For the first one, \(\gamma\) is integral, its conjugate is \(L/\gamma\le\sqrt L\), and \(h_{\rm abs}(\gamma)\le(\log\epsilon_h+\log L)/2\). The theorem applies even if the logarithms are dependent. Exact cancellation was already excluded by \(L\ne a^2\). With the field-and-dimension factor rounded up to \(10^{16}\), it gives
\[
2\ell\log\beta-\log(292h)-2\log r
<
1.6\cdot10^{19}U_h(U_h+1+\log h+\log r)(6+\log\ell).
\]
[Matveev, Corollary 2.3](https://www.mathnet.ru/eng/im314)

In the stated range, \(U_h<8\cdot10^{46}\) and \(U_h+1+\log h+\log r<10^{47}\). The original frozen constant gives \(\ell\ge2R>10^{116}\). The small-error condition holds there, and the left side exceeds \(\ell\). The right side divided by \(\ell\) is below \(0.36\) at \(10^{116}\) and decreases thereafter. This contradicts the necessary inequality.

### Native local survivor and protected controls

Take \(h=17,\ r=5^5 37^2=4278125\), so \(D=622280019531250\). On the original frozen progression, the scalar right-hand side for \(c^2\) gives these **unit squares**:

| \(p\) | 3 | 7 | 11 | 19 | 23 | 31 | 4259 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Residue | 1 | 4 | 1 | 4 | 4 | 9 | 3982 |
| Root | 1 | 2 | 1 | 2 | 2 | 3 | 1310 |

They lift at every listed prime for the actual native \(Z\). The height bound excludes this \(D\) at every frozen index despite those passes. I reran the original verifier and got `PASS: 9 integer identities +47 coprime negative blocks`. The first-48 replay passed, and I independently checked \(2t+73\equiv4259\cdot4017\bmod4259^2\). [Pinned original verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [Pinned first-48 verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

The exclusion is effective within the stated range. Larger squarefree parts or multipliers remain open, as does the protected tenth integer witness.

## Independent replay

Run `python3 -I -B verify.py /path/to/pinned-first48/verify.py`. The supplied certificate checks the literal frozen R, seven actual unit squares and their frozen phase, the protected e73, and the exact rational inequalities. The pinned original verifier separately replayed all nine integer positives and all 47 coprime negatives. Apply Matveev directly to the nonzero multiplicative form if using the multiplicative version. This addresses a bounded parameter box, not the full H91 existence problem. See #1519 for the fixed h=5 precursor.
