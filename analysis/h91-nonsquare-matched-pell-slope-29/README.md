**The frozen Pell orbit admits a growing exclusion interval at the nonsquare slope \(r/Z=10/29\).** For \(h=29\), put \(D=58r^2\) and \(j=29r-10Z\). If
\[
Y^2-250Z^2=1,\qquad Y,Z,r>0,\qquad
Z\ge 11\,000\,000\,000(1+|j|)^5,
\]
then the required integer square
\[
F=D(200Z^2+36+11D)-16
\]
is impossible. This excludes actual multiplier candidates in a two-sided interval of width \(\asymp Z^{1/5}\). It applies before screening \(r\) for Gaussian support, so it also applies with the original support and normalization imposed.

### Why the nonsquare slope works

At this slope the inner leading coefficient is \(11\cdot10^2+100\cdot29=4000\). Its square root lies in the field of the frozen Pell orbit. Set
\[
S=\sqrt{10}\left(\frac{400Z^2+51jZ}{29}
                  +\frac{1199j^2}{23200}+\frac9{10}\right),
\qquad
v=\frac{550j^2}{80000}+\frac9{20}.
\]
Substitution of \(29r=10Z+j\) gives the exact identity
\[
F=S^2+4vj(10Z+j)-40v^2-16.
\]
For \(|j|\le Z\), this gives \(S>36Z^2\) and \(|F-S^2|\le47Z(1+|j|)^3\). In particular,
\[
|\sqrt F-S|<2(1+|j|)^3/Z.
\]

Now use the exact Pell relation to replace the large irrational terms:
\[
T=\frac{(400Z+51j)Y}{145},\qquad
P=1199j^2+20240,\qquad
S_*=T+\frac{\sqrt{10}P}{23200}.
\]
The identity \(Y-5\sqrt{10}Z=1/(Y+5\sqrt{10}Z)\) gives
\[
|S-S_*|<(1+|j|)/Z.
\]
In this replacement the \(Z^2\) term contributes the constant correction \(-\sqrt{10}(400/29)/500\). That correction is included in \(20240\).

For any integer \(C\), \(K=23200(C-T)\) is an integer and \(K^2-10P^2\) is a nonzero integer. Factoring this norm gives
\[
|C-S_*|\ge \frac{1}{23200(2\sqrt{10}P+1)}
>\frac{1}{3\,500\,000\,000(1+|j|)^2}.
\]
The combined approximation error is smaller under the stated height bound. This proves the exclusion. The argument uses the Pell equation at the specified \(Z\), so it requires no distribution assumption about the orbit.

### Protected control and replay

On the frozen suborbit \(k=K+5Tn\), \(n\ge0\), the offset \(j=377\) gives an integer \(r\equiv3\pmod{10}\) and hence \(D\equiv2\pmod{40}\). The required \(v_{\rm int}^2=F/100\) has unit-square residues \(1,1,9,1\) modulo \(8,5,11,29\), respectively. It therefore passes all four indicated local square tests. The real bound still excludes this multiplier throughout the suborbit. Gaussian support of this particular \(r\) was not separately certified.

I reran the frozen protections and the separate verifier for all nine integer identities and 47 negative blocks. The suborbit inherits \(e73\) from \(K+Tn\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run beside the pinned orbit `verify.py`:

See `check.py`.

The result leaves other multipliers for \(h=29\) open and establishes no tenth protected witness.

Root independently ran the exact protected and two-sign controls. The result covers the prescribed h=29 corridor only, and the four local gates do not certify Gaussian support or actual coordinates.
