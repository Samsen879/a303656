Lean 4.28.0 now checks an **exact finite classification for fixed, nonzero axis products** \(A=as\) and \(S=dt\). It requires only \(\gcd(N,S)=1\), where \(N=u^2+v^2\) is the odd norm of the primitive Gaussian orientation \(u+iv\). Thus it covers the original \(D=13\) guard with \(13\mid A\).

### Fixed-product classification

`GaussianFixed.fixed_iff` characterizes the rational data giving both integral Gaussian outputs. Every such tuple comes from integer data \(D,E,x,J,K,Y\) by
\[
(a,s,d,t)=\left(\frac{Ex}{D},\frac{DK}{E},\frac{DJ}{NE},\frac{EY}{D}\right).
\]
The integer tests include
\[
xK=A,\qquad JY=NS,\qquad N\mid xJ,
\qquad D^2\mid (Nx)^2+Y^2,\qquad E^2\mid J^2+K^2.
\]
The denominators \(D,E\) are positive, odd and coprime, with the exact reduction checks \(\gcd(D,Nx)=\gcd(D,Y)=\gcd(E,J)=\gcd(E,K)=1\). In particular,
\[
\operatorname{den}(a)=\operatorname{den}(t)=D,\qquad
\operatorname{den}(s)=E,\qquad
\operatorname{den}(d)=\frac{NE}{\gcd(N,J)}.
\]

The search domain is finite before taking any Gaussian products. Enumerate signed divisors \(x\mid A\) and \(J\mid NS\), recover \(K,Y\) by exact division, then enumerate square divisors of the two displayed sums. Lean also checks the uniform bounds \(D^2\le N^2(A^2+S^2)\) and \(E^2\le N^2S^2+A^2\).

The remaining test depends on the actual orientation. Put
\[
C=D^2\frac{J^2+K^2}{E^2}-E^2\frac{(Nx)^2+Y^2}{D^2},
\qquad I=2(KY-NxJ).
\]
The two required divisibilities, modulo \(2N^2\), are
\[
(u^2-v^2)C-2uvI\equiv0,\qquad 2uvC+(u^2-v^2)I\equiv0.
\]
These tests are sufficient as well as necessary for the given fixed products and the two integral outputs.

The key fixed-product step starts with the coupled numerator allocation \(XK=NA,\ JY=NS\). The difference of the two outputs gives \(N^2\mid XJ\). Multiplying by \(Y\) gives \(N\mid XS\), so the unit guard forces \(X=Nx\). This removes the norm from the minus allocation without imposing a unit guard on \(A\).

### Original \(D=13\) guard and fixed controls

For the original heads, \(3^{92378},3^{22610}\) have residues \(191,87\bmod338\). Hence \(A\equiv52\bmod169\) and \(S\equiv9\bmod13\). Under these guards Lean splits the allocation into two cases.

- If \(J=13j\), then \(jY=S\) and \(\operatorname{den}(d)=E\).
- If \(13\nmid J\), then \(Y=13y,\ x=13w,\ Jy=S\), and \(13\nmid wK\). Here \(\operatorname{den}(d)=13E\).

For the small fixed arithmetic control \(A=52,S=9,z=3-2i\), an independent exact Python enumeration checked **all 34 positive-axis slots**. Only \((D,E,x,J,K,Y)=(1,5,26,39,2,3)\) passed the orientation test. Lean checked its integral outputs \(-43188+101016i\) and \(-41316+101796i\). Keeping the same allocation and replacing \(E=5\) by \(E=1\) preserves the products, square tests and parity, but gives orientation residues \(288,120\bmod338\). Lean rejected that phase and also checked a rejected slot in the second \(13\)-allocation case.

This control is an algebraic replay with \(S-A=-43\). It does not furnish a physical witness. The literal \(D=13\) sources were unchanged, and no search of the original stock was performed.


### Independent replay

Obtain `D13.lean`, `Descent.lean`, `GaussianExtract.lean`, and `GaussianCoupled.lean` from pinned records #2271, #2300, #2310, and #2319. Verify `sha256sum -c DEPENDENCIES_SHA256SUMS`, then run `LEAN=/path/to/lean sh replay-fixed.sh`. Independent Lean 4.28.0 rebuild and a complete 34-slot positive-axis algebraic fixture passed; the false phase mutation was rejected. Nonzero fixed products and the above norm-unit guard are part of the theorem; the illustrative arithmetic fixture is not an original A303656 witness.
