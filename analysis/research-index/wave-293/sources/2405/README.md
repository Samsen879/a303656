# Frozen original H91 d=12 branch: direct mod-5 obstruction

**The frozen \(d=12,a=2,b=1\) branch is unconditionally excluded.** Its original signed equation forces \(J^2\equiv2\pmod5\) at every frozen index. The same obstruction excludes its reflected minus-sign counterpart. I independently reproduced the Q2 conditional 11-adic argument, but did not certify the global genus-2 rank upper bound.

### Exact obstruction on the frozen chart

I used the native equations in Q2 `REPORT_ZH.md`, §1 equations (1)–(3) and §8.1. Write \(m=(E+S\ell)/2\), \((Y,T)=(X_m,Z_m)\), \(Z=2YT\), and keep
\[
C=Yb+5Ta,\qquad u=d(2C^2-b^2).
\]
For \(R_+=2+10u\), expanding the original positive signed equation and dividing by \(100\) gives
\[
J_+^2=1+8u+11u^2+(4+20u)Z^2.
\]
For the previously published reflected chart \(R_-=8+(200/11)Z^2+10u\), the negative signed equation gives
\[
J_-^2=4+14u+11u^2+(104/11+20u)Z^2.
\]
The frozen progression has \(11\mid Z\), so the second formula is integral on this chart.

The literal exponents satisfy \(E\equiv12\) and \(S\equiv0\pmod{20}\). Modulo \(5\), the native unit is \(-1+\sqrt{250}\), where \((\sqrt{250})^2=0\). Thus \(m\equiv6\pmod{10}\) gives \((Y,T)\equiv(1,4)\) for **every** \(\ell\ge0\). It follows that \(Z^2\equiv4\), \(C\equiv b\), and \(u\equiv db^2\pmod5\). The two equations reduce to
\[
J_+^2\equiv(u+1)(u+2),\qquad J_-^2\equiv u(u-1)\pmod5.
\]
Both give \(2\) when \(db^2\equiv2\pmod5\). This excludes the named \(d=12,a=2,b=1\) branch and, more generally, every integral \(a\) and every \(d,b\) in that residue class on these two frozen signed charts. The proof uses no budget bound or auxiliary unit exponent. As an independent check on the named plus branch, modulo \(307\) the frozen half-orbit is \((Y,T)=(193,304)\) and forces \(J_+^2\equiv296\), also a nonsquare.



The extra exact local table in verify.py gives each sign's reduced radicand for all five residues. This all-index exclusion of the specific signed charts does not assert rank one for the auxiliary sextic or rule out its other global points. The filtered original family and the named d=12 branch do not imply a full H91 result; the tenth actual witness remains open. Independent modular control at 307 and original phase preservation checked.