At depth one, the native chart has an exact **interval-and-CRT test in both directions**. Fixing \(s\) leaves at most one \(k\) in the ordinary window. Fixing \(k\), a depth-one phase, and a compatible six-mark residue cell leaves at most one \(s\). The same calculation excludes the entire strip \(|s|\ge \sqrt{H/G}/490\) for all six cofactors. The intervening strip remains undecided.

### Exact ordinary-height window

Use the original labels and write
\[
R=\sqrt{H/G},\quad g=5^\nu,\quad p=rg,\quad
A=1+s^2,\quad c=\frac{T-A}{2},\quad
F=\delta+Tk+A k(k-1).
\]
Here \(\delta=(H-h_1)/G\), \(T=(h_1-h_2)/G\), and \(|r|\in\{2,12,14,22,46,104\}\). Put
\[
q=F/p,\quad V=(q-p)/2,\quad Y=p+V-ks,\quad X=c-sY,\quad Z=Ak+c-sp.
\]
Since \(X+k=Z-sV\), the exact height identity is
\[
A\frac{n-H}{G}=Z^2+(AV-sZ)^2.
\]
For fixed \(s\), the first interval is therefore
\[
\left|k-\frac{sp-c}{A}\right|\le\frac R{\sqrt A},
\qquad \text{length } \frac{2R}{\sqrt A}.
\]
Inside it the **actual quotient** must satisfy
\[
\left|q-p-\frac{2sZ}{A}\right|
\le \frac{2\sqrt{AR^2-Z^2}}{A}.
\]
This second interval has length \(4\sqrt{AR^2-Z^2}/A\). The two tests together are equivalent to \(n\le2H\). At exact pole depth one, \(V\notin\mathbb Z\), so \(n>H\) follows.

### The depth-one lattice and the six reads

Fix \(s\bmod25\) with \(A=5B\), \(5\nmid B\). The pole cancellation is
\[
 F\equiv D_s:=4r c s B^{-1}5^{\nu-1}\pmod g,
\]
where the coefficient of \(5^{\nu-1}\) is taken modulo \(5\). With the non-\(5\) denominator conditions below, \(E=F/(2r5^{\nu-1})\) is integral and \(q=2E/5\). The only possible fractional part of \(X^2+Y^2\) is \(E(BE-2cs)/5\). The congruence cancels it and fixes exact depth because \(2cs/B\) is a unit modulo \(5\).

For fixed \(s\), \(F'(k)\equiv T\equiv4\bmod5\), and \(F(k)\equiv4k\bmod5\), so there is exactly one \(k\bmod g\) satisfying the pole congruence. All ordinary slopes satisfy \(|s|>T/(4R)\), as shown below, so the \(k\)-interval has length less than \(8R^2/T<g\).

In the reverse direction, the native calculation gives
\[
(\delta,T)\equiv(1875,704)\pmod{3125}.
\]
In \(F=\delta+k(T-A+Ak)\), the second factor multiplying \(k\) is a \(5\)-adic unit. Therefore every depth-one candidate has
\[
v_5(k)=4,\qquad k\equiv1875\pmod{3125}.
\]
For a fixed \(k\) and phase \(s\bmod25\), put \(d_k=k(k-1)\). The pole congruence is exactly
\[
s^2\equiv
\frac{D_s-\delta-Tk-d_k}{625}
\left(\frac{d_k}{625}\right)^{-1}
\pmod{g/625}.
\]
A nondivisible numerator rejects the phase. Otherwise the phase selects at most one root modulo \(g/625\), by simple-root lifting. This inversion retains \(k\) and the actual quotient relation.

For the non-\(5\) part, at each marked prime \(\ell\) use its original modulus \(m\), let \(e=\ell^{v_\ell(r)}\), and read \(s,k\) modulo \(eR_\ell\), where \(R_2=2m\) and \(R_\ell=m\) for odd \(\ell\). Require \(e\mid F\), then recover \(q\bmod R_\ell\) by cancelling \(e\) before the unit division. At \(2\) also require \(q\) even and \(T-A\) even before taking the halves. Check the literal marked values of \((X+k)^2+V^2\), namely \((16,2,0,73,0,0)\) at \((64,27,103,127,131,151)\). At any extra prime dividing \(r\), require the corresponding divisibility of \(F\). These are exact residue-cell tests, and the replay checks one native cell.

The six-mark period \(M_r=\prod eR_\ell\) is at least \(1788516364032\). After fixing a surviving cell and a depth-one phase, the reverse lift gives one class modulo \(M_rg/625\). Under ordinary height, \(|s|\le2\sqrt2 R<3R\) by subtracting the two early coordinate vectors, and \(R<100g\). Thus this CRT spacing exceeds the entire signed slope range.

For the final integer rotation, write any of the three pairs as \((u/5,v/5)\). Their norms are integral by cancellation and the two exact shift identities. All three obey \(u\equiv-sv\bmod5\). With \(\sigma=1\) for \(s\equiv2\bmod5\) and \(\sigma=-1\) for \(s\equiv-2\bmod5\), the integral rotated pair is
\[
\left(\frac{3u-4\sigma v}{25},\frac{4\sigma u+3v}{25}\right).
\]
Indeed \(u=-2\sigma v+5w\) and \(25\mid u^2+v^2\) give \(v\equiv4\sigma w\bmod5\), which cancels both denominators. Multiplying the sum and difference of the rotated coordinates by \(6P\) restores the original scale \(G=72P^2\).

### Proved empty strip

The native constants give
\[
69g<R<100g,\qquad |p|<1.51R,\qquad T/R>100,\qquad T/R^2<10^{-5}.
\]
The identity \(X+sY=(T-A)/2\) and the early norm bound give \(T\le A+2\sqrt{2A}R\). For \(|s|\le T/(4R)\), its right side is at most \(1+T^2/(16R^2)+3R+3T/4<T\), proving the lower slope cutoff.

At the other end, the first ordinary-height interval gives
\[
|k-\tfrac12|\sqrt A\le R+|p|+\frac{T}{2\sqrt A}.
\]
The residue \(k\equiv1875\bmod3125\) forces \(|k-\tfrac12|\ge1250.5\). If \(|s|\ge R/490\), the left side is at least \(1250.5R/490\), while the right side is less than \((1+1.51+490/200000)R\), a contradiction. In the remaining strip, \(|ks|=|p+V-Y|<4R\) implies \(|k|<16R^2/T\). That interval still contains too many \(k\) to exhaust. The CRT count gives a per-cell uniqueness certificate, not an ordinary-height hit or an exclusion of the middle strip.

### Standalone replay

This checks the native bounds and reads, the reverse lift at reduced precision with the same native coefficients, and both rotation signs on an exact small ordinary-height \(3,5\) control.


Run `python -I -S check.py`. To justify the forward interval spacing explicitly, the stronger native estimate T/R>2^263 from [#865](https://github.com/Samsen879/a303656/pull/865) and R<100g give 8R²/T<800g/2^263<g. Exact native residue checks and the ordinary height inequalities serve separate roles. The two actual rotation signs are checked on a smaller integer control; the original middle strip remains open.
