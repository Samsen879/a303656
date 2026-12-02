# Native D=13: a signed tangent-lattice certificate for the rationally missed band

The **entire missed band around \(65B/8\)** is excluded for the fixed native \(D=13\) stock. It contains exactly \(28C^2\) integer magnitudes inside physical height. The signed lattice reduction produced **zero integer lines in 24 ternary-order bands on each sign**. The rational-center family still misses this band.

### Signed tangent-lattice reduction

The native shells give \(13^3\mid X\), both limbs even, and
\[
\sigma=v_3(X)\in[1,K-1]\cup[K+1,2K-1],\qquad v_3(Y)=2K-\sigma .
\]
For each band \([a,b]\) of at most 1,900 consecutive orders, write
\[
X=T_x i,\qquad Y=T_y j,\qquad
T_x=4394\cdot3^a,\quad T_y=2\cdot3^{2K-b}.
\]
The 13-cube remains on \(X\) for either sign.

Invert the signed difference endpoints by integer square roots to obtain \(L\le X\le U\). With \(M=\lfloor(L+U)/2\rfloor\) and \(\delta=\max(M-L,U-M)\), the exact identity for \(Y=Q/X\) gives
\[
j+\alpha i=\beta+\epsilon,\qquad
\alpha=\frac{QT_x}{M^2T_y},\quad
\beta=\frac{2Q}{MT_y},\quad
0\le\epsilon\le E=\frac{Q\delta^2}{M^2LT_y}.
\]
Let \(i_0=\lceil L/T_x\rceil,\ i_1=\lfloor U/T_x\rfloor\), and use the last convergent \(p/q\) of the exact rational \(\alpha\) with \(q\le N=3^{16}(i_1-i_0+1)\). Then the integer \(k=qj+pi\) lies in an explicitly computable interval of width at most
\[
|p-q\alpha|(i_1-i_0)+qE.
\]

The width is below 1 throughout these bands. In fact, \(L>2B\), \(Q<43B^2\), and \(\delta\le28C^2\) give \(E<4300C^4/(BT_y)\). For \(i_0<i_1\), the approximation term is below \(3^{-16}\), and \(T_xT_y=8788\cdot3^{2K-(b-a)}\) with \(B/C^4=3^{1938}\) puts the second term below \(28/3^{23}\). A singleton index is checked by exact division. If a line survives, its intersection with the stock equation is the exact quadratic \(pi^2-ki+qQ/(T_xT_y)=0\), or a fixed \(j=k/q\) when \(p=0\).

The exact replay found no integer \(k\) on either sign. The two previously established native seven-row positives remain positive outside this excluded band; this replay certifies absence of lines inside the stated band, not construction of new positives.


## Native scope and replay

From #2444 the exact limbs are X=169ad and Y=st with as=A, dt=S. The original orientation places 13³ on X; the dyadic head makes both limbs even. Since each of (a,s) and (d,t) splits a stock with ternary valuation K, the ternary head's exact one unit among a,d,s,t rules out valuations 0, K and 2K for ad. Thus the 24 bands exhaust the allowed valuations in each sign. There are no sieve assumptions in the integer-line rejection. The two signs are treated independently and the 13-cube stays on X. #2456 shows this same band falls outside the hypotheses of every admissible rational-center window. #2452 gives only a smaller independent interval within it.

The tangent identity follows by multiplying out
```text
Q/X = 2Q/M − Q X/M² + Q (X−M)²/(M² X).
```
For a signed band, the ratio error times the literal integer i interval has explicit lower and upper endpoints. The remaining nonnegative curvature term is bounded upward with the exact lower root L. The executable integer comparison checks the actual interval is narrower than one *and* contains no integer, rather than deriving emptiness from width alone. Each hypothetical remaining line would intersect the product equation in at most two roots. Other physical heights and stocks remain open.

Run `python3 -I -B verify.py`, standard library only, for exact root brackets, all 48 bands and the integer exclusion. It also retains the separate #2456 control and interval checks.
