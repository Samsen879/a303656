**Two strips in \(D\) give exclusions across every squareclass \(h\) at once.** The rational strip has width linear in \(Z\). The \(\sqrt{10}\) strip has width of order \(Z^{2/3}\) and contains a primitive Gaussian-supported candidate on an explicit protected suborbit. That candidate passes the four checked local square tests and still fails over the integers.

Write \(D=2hr^2\equiv2\pmod{40}\) and
\[
F=D(200Z^2+36+11D)-16.
\]
A normalized reconstruction requires \(F=(10v)^2\). The exclusions below rule out even an unrestricted integer square.

### Rational strip

For every \(Z\ge31\) and every \(D\equiv2\pmod{40}\),
\[
\boxed{|D-40Z^2|\le14Z\quad\Longrightarrow\quad F\text{ is nonsquare}.}
\]

Set \(e=D-40Z^2\) and \(S=160Z^2+(27e+36)/8\). Direct expansion gives
\[
F=S^2-\frac{(5e-36)^2+1024}{64}.
\]
Since \(e\equiv2\pmod{40}\), \(S\) has fractional part \(1/4\). Also
\[
1600\bigl[F-(S-1/4)^2\bigr]
=256(500Z^2+1)-(25e-234)^2.
\]
This is positive throughout the claimed strip. Indeed, before multiplication by \(25\), its lower bound is \(220Z^2-6552Z-2180>0\) for \(Z\ge31\). Thus \(F\) lies strictly between \((S-1/4)^2\) and \(S^2\). The strip contains \(7Z/10+O(1)\) normalized values of \(D\), counted before Gaussian support screening.

The lower-square equality itself cannot give a normalized positive. It would require \(V^2=500Z^2+1\) and \(25e-234=\pm16V\). Modulo \(125\), the first equation gives \(V\equiv\pm1\), whereas \(e\equiv2\pmod5\) gives \(25e-234\equiv66\). The second equation is impossible.

### Matched Pell strip

Suppose \(Y^2-250Z^2=1\) with \(Y,Z>0\), and set \(k_D=29D-200Z^2\). Then
\[
\boxed{Z^2\ge9\,000\,000(1+|k_D|)^3
       \quad\Longrightarrow\quad F\text{ is nonsquare}.}
\]
Here the argument works for every positive integer \(D\).

In fact,
\[
S=\sqrt{10}\left(\frac{400Z^2}{29}+\frac{51k_D}{1160}+\frac9{10}\right),
\qquad
F=S^2-\frac{(k_D-36)^2}{160}-16.
\]
The exact Pell identity replaces \(S\) by
\[
S_*=\frac{80YZ}{29}+\frac{\sqrt{10}(51k_D+1012)}{1160}.
\]
The height condition implies \(|k_D|\le Z\). Then \(S>40Z^2\), \(0<S^2-F<25(1+|k_D|)^2\), and the Pell replacement error is less than \(1/(100Z^2)\). Together these give \(|\sqrt F-S_*|<(1+|k_D|)^2/Z^2\). The integer \(51k_D+1012\) cannot vanish. Factoring its quadratic norm against the numerator of any integer on the \(1/1160\) grid gives
\[
\operatorname{dist}(S_*,\mathbb Z)
\ge\frac1{1160(2\sqrt{10}|51k_D+1012|+1)}
>\frac1{9\,000\,000(1+|k_D|)}.
\]
This proves the claim.

More generally, a rational slope in \(D\), written \(D=\lambda Z^2+e\), has the exact remainder \(-16-(100e-18\lambda)^2/[\lambda(200+11\lambda)]\) after matching the leading and \(Z^2\) terms. In the \(\sqrt{10}\) branch, even if the Pell replacement cancels the irrational constant, the remaining exact error is \(11e^2+36e-16\). Its roots are irrational. Thus a rational constant offset cannot turn that cancellation into a polynomial-square family.

### Protected Gaussian-supported controls

- On the protected orbit \(k=K+Tn\), the rational strip contains \(D=(6Z+3)^2+(2Z-7)^2\). The frozen residues \(Z\equiv0\bmod12,\ Z\equiv3\bmod5\) give \(D\equiv2\bmod40\) and coprime Gaussian coordinates. Its offset is \(8Z+58\).
- On \(k=K+5Tn\), take \(t=6757\) and Gaussian coordinates \((30Z+7t)/29,\ (70Z-3t)/29\). They are coprime odd integers, and their norm gives \(D\equiv2\bmod40\) and \(k_D=2t^2=91314098\). The required \(F/100\) has residues \(1,1,9,1\) modulo \(8,5,11,29\), so it is a square at those four local places. The real strip excludes it throughout the suborbit.

Coprimality ensures every odd prime divisor of these two norms is \(1\bmod4\), so neither control relies on an unverified Gaussian support condition. I reran the nine positive identities and 47 negative blocks. Both suborbits inherit \(e73\) from \(K+Tn\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run beside the pinned orbit `verify.py`:

See `check.py`.

The strips leave \(D\) outside the two intervals undecided. No tenth protected witness was found.

Root independently replayed both exact polynomial identities on a degree-exceeding grid and the native protected residues. For the first Gaussian pair, the gcd divides 24; oddness and the frozen mod-3 condition make it one. For the second pair the gcd divides 2t, with the full t residue frozen by the pinned period. No global tenth witness.
