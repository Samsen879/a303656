# Primitive Gaussian support on both sides of H91 rational exclusions

**On every protected target in \(k=K+5Tn\), the full rational interval union has at least \(Z^{39/40}/4096\) Gaussian-supported exclusions and at least \(Z^{39/40}/4096\) Gaussian-supported values in its complement, all in \(17Z^2\le D\le29Z^2\).** Every counted value has \(D\equiv2\pmod{40}\) and passes the four local square tests at \(2,5,11,29\).

There is also a relative bound. Truncating the rational intervals at \(q\le Z/(\log Z)^4\) captures at most \(O(1/\log Z)\) of the same support-and-local-pass pool. A positive proportion for the full union would therefore have to come from its shortest intervals.

### A complement inside the same slope range

Put \(K_Z=200Z^2+36\) and \(F=D(K_Z+11D)-16\). For reduced \(p/q\in[4,5]\) with \(q\le Z/20\), write
\[
D_0=\frac{K_Zq^2}{p^2-11q^2},\qquad \ell=\frac Zq .
\]
The interval \([D_0-\ell,D_0+\ell]\) is the previously proved nonsquare certificate. Take its right half \(I=[D_0,D_0+\ell]\) and the neighboring interval \(G=[D_0+2\ell,D_0+3\ell]\).

Different reduced fractions have centers at distance at least \(8Z^2/(qq')\). Since \(q,q'\le Z/20\), this exceeds \(3Z/q+3Z/q'\). Thus every \(G\) misses the **full** rational interval union, and the selected \(I\)'s and \(G\)'s are pairwise disjoint. Restricting to \(p/q\in[17/4,19/4]\) puts both families in the stated fixed \(D\) range.

The frozen data supply
\[
m=1276000,\qquad Z\equiv775808\pmod m,\qquad
(x,y)\equiv(56191,551941)\pmod m .
\]
The norm \(D=x^2+y^2\) in these classes is \(2\bmod40\), and \(F/100\) has residues \(1,1,9,1\) modulo \(8,5,11,29\). No prime dividing \(m\) is forced to divide both coordinates.

For either \(I\) or \(G\), choose \(x\) as the largest integer in its class at most \(\sqrt{D_0-\ell}\). The positive \(y\) interval for that norm window has length at least
\[
\frac{\sqrt Z}{2q\sqrt{4+14m}}.
\]
This follows from \(D_0+3\ell-x^2\le(4+14m)Z\). Among the \(y\)'s in the required progression, inclusion–exclusion guarantees a coprime choice once the number of terms exceeds \(4^{\omega(x)}\).

For \(q\le Z^{39/80}\), the number of progression terms exceeds \(2^{-35}Z^{1/80}-1\). Separating primes below \(2^{320}\) gives
\[
4^{\omega(x)}\le 4^{2^{320}}(7Z)^{1/160}.
\]
Thus \(Z\ge 2^{2^{330}}\) suffices, and the frozen Pell exponent already puts every target of the suborbit above that threshold. Coprimality gives Gaussian support, since an odd prime \(3\bmod4\) cannot divide a primitive norm.

Finally, there are at least \(Q^2/1024\) reduced fractions in \([17/4,19/4]\) with denominator at most \(Q\) for \(Q\ge16\). Apply the injective map \(t\mapsto t/2+9/4\) to reduced fractions in \([4,5]\) with denominator at most \(\lfloor Q/4\rfloor\), then use the elementary coprime-pair bound. Taking \(Q=\lfloor Z^{39/80}\rfloor\) gives the announced count in each family.

### What the support weighting implies

The same fixed range contains \(\gg_m Z^2/(1+\log Z)^3\) distinct Gaussian-supported values passing the four tests. To see this, take \(x,y\in[3Z,7Z/2]\) in the pinned residue classes. With \(A=Z/(2m)\), common primes remove at most
\[
\tfrac34 A^2+2A(1+\log(4Z))+4Z
\]
pairs by a union bound. This leaves \(\gg_m Z^2\) primitive pairs. Each \(D\) has at most \(4\tau(D)\) representations, and \(\sum_{D\le X}\tau(D)^2\le X(1+\log X)^3\) by \(\tau^2\le d_4\). Cauchy–Schwarz gives the distinct-value bound.

Intervals with denominator at most \(Q\) contain at most \(3ZQ\) integers in total, using at most \(q\) centers of denominator \(q\) and length \(2Z/q\) per interval. Dividing by the support-and-local-pass lower bound gives the \(O(1/\log Z)\) claim at \(Q=\lfloor Z/(\log Z)^4\rfloor\). The missing distribution estimate is for the remaining intervals, whose lengths range from constant to polylogarithmic.

### Exact controls

I reran the frozen residue computation and the nine positive identities and 47 negative blocks. The suborbit inherits \(e73\). At the finite residue-equivalent test height below, the primitive rounding gives one \(I\) value and one \(G\) value for \(p/q=22/5\). Both pass the four local tests. The \(G\) value is outside the full rational union, and direct arithmetic also finds it nonsquare. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

`python3 -I -B verify.py` runs the exact controls. The theorem and native scale bounds are separate from these executable controls.

The bounds establish a quantitative complement, but no positive limiting proportion for either side of the full union. They give no tenth protected integer-coordinate witness.
