# Construct protected Gaussian norms in constant-width rational exclusion windows

**There is a protected family of primitive Gaussian norms in constant-width rational intervals with reduced denominators between \(Z/420\) and \(Z/392\).** At every target on the frozen suborbit \(k=K+160Tj\), the construction gives at least
\[
\frac{Z^{1/4}}{4\cdot10^8(7\cdot53\cdot1276000)\,2^{4096}}
\]
distinct \(D\)'s. Each passes the local square tests at \(2,5,11,29\), and each fails the integer square test by the exact interval certificate. This reaches the \(q\asymp Z\) regime. It gives no weighted proportion for all short intervals.

### Affine construction

Let \(m=1276000\). For a positive offset \(n\le Z^{1/3}/10^8\) with \(n\equiv57\pmod m\), use
\[
 X=\frac{24Z}{7}-3775296n,\qquad D=(X+5)^2+(X-5)^2,
\]
\[
 p=\frac{53Z}{672}-73458n,\qquad q=\frac Z{56}-25207n .
\]
The frozen residue gives integrality, \(X\) even and \(5\nmid X\), and \(D\equiv2\pmod{40}\). The two Gaussian coordinates are coprime since their difference is \(10\). With \(F=D(200Z^2+36+11D)-16\), the residues of \(F/100\) modulo \(8,5,11,29\) are \(1,1,9,1\), respectively.

The construction starts at \(t_0=53/12\), where \(200/(t_0^2-11)=2(24/7)^2\). The transferable step is to match the linear and quadratic offset terms of the interval center. For \(f(t)=200/(t^2-11)\), write \(p/q=t_0+c/(q_0q)\), \(q=(Z+\lambda c)/L\), and \(X=gZ+\alpha c\). The two matching conditions are
\[
4g\alpha=\frac{f'(t_0)L}{q_0},\qquad
2\alpha^2=\frac{f''(t_0)L^2}{2q_0^2}-\frac{f'(t_0)L\lambda}{q_0}.
\]
Here \(L=56,\ q_0=12,\ c=454475n\). This leaves a cubic error after division by the quadratic denominator, which is why \(n\) may grow as \(Z^{1/3}\) while the \(D\)-error stays bounded.

For the exact check, put \(N=p^2-11q^2\) and \(J=ND-(200Z^2+36)q^2\). Expansion gives
\[
\begin{aligned}
N={}&25Z^2/9216-13475Zn/8-1593243575n^2,\\
J={}&28033Z^2/225792+34476641852083200Zn^3
       -207239Zn/4\\
    &\quad-45416554882638828134400n^4-102536321314n^2 .
\end{aligned}
\]
For the stated offset range these give \(N>Z^2/400\), \(|J|<Z^2/8\), and therefore \(|D-(200Z^2+36)q^2/N|<50\). Also \(4<p/q<5\) and \(Z/60\le q\le Z/56\).

### Reduced denominators and count

Choose \(n\) coprime to \(Z/56\), and impose \(q/7\not\equiv0\pmod7\) and \(q\not\equiv0\pmod{53}\). Then \(\gcd(p,q)=7\). Indeed \(12p-53q=454475n\), with \(454475=25\cdot343\cdot53\). Coprimality eliminates primes from \(n\), \(q\) is a unit modulo \(5\), and the two extra restrictions handle \(7\) and \(53\). Both \(p,q\) are divisible by \(7\) on this suborbit.

The restrictions at \(7\) and \(53\) each exclude at most one residue besides zero, so one can fix a unit progression for \(n\) modulo \(m'=7\cdot53m\) extending \(57\bmod m\). Inclusion–exclusion for the remaining prime divisors of \(Z/56\) gives the stated count. Explicitly, its error is at most \(2^{\omega(Z/56)}\) and its density is at least \(2^{-\omega(Z/56)}\). Using \(2^{\omega(Z/56)}\le2^{4096}Z^{1/12}\) gives the displayed bound for \(Z\ge2^{2\,000\,000}\), below the first frozen height. The \(D\)'s are distinct since \(X>0\) and strictly decreases with \(n\).

For the reduced fraction the interval radius \(Z/(q/7)\) lies between \(392\) and \(420\), comfortably above the error bound \(50\). The previous integer-square gap certificate therefore applies.

### Exact controls

I reran the frozen verifier, including the nine integer identities and all 47 negative blocks. The new suborbit inherits \(e73\) from \(K+Tj\). The finite negative check below uses a residue-equivalent test height. It gives \(n=1276057\), \(\gcd(p,q)=7\), and \(\lfloor Z/(q/7)\rfloor=392\). The separate positive check is a genuine integer-coordinate \(+25\) identity off the protected orbit. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the exact bundled frozen orbit verifier.

No tenth protected positive was established.
