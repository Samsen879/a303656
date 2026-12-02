**The entire depth-one interval \(|k|\le g^3/(1000T^2)\) contains at most two ordinary-height targets.** This interval extends beyond \(|k|=10^{11}\) for the original constants. Cofactors \(2,12,14,22\) are excluded throughout it. For each of \(46,104\), one exact rounding of a rational number supplies the only possible slope. The depth-one lift then supplies at most one \(k\). I have not evaluated the two native roundings or certified either candidate.

### Collapse of the \(k\)-interval

Use the original notation
\[
g=5^\nu,\quad p=rg,\quad R^2=H/G,\quad
\delta=(H-h_1)/G,\quad T=(h_1-h_2)/G,\quad A=1+s^2.
\]
Take \(p>0\). Simultaneous reflection of \(p,s\) gives the same target. Set
\[
B_k=\frac{g^3}{1000T^2},\qquad d_k=k(k-1),\qquad
V_0=\frac{\delta-p^2}{2p}.
\]
With the **actual quotient** \(q=(\delta+Tk+d_kA)/p\), write
\[
V=(q-p)/2,\quad Y=p+V-ks,\quad X=(T-A)/2-sY,\quad W_0=X+k.
\]
Ordinary height gives \(W_0^2+V^2\le R^2\). The native bounds used below are
\[
R<70g,\qquad \delta>4800g^2,\qquad T>10^4g,\qquad
10^{11}<B_k<g/2.
\]
They follow from the original exponents by the integer inequalities in the replay.

The depth-one residue \(k\equiv1875\bmod3125\) gives \(|k|\ge1250\). Substituting the true quotient yields the identity
\[
2pW_0=p(T+2k-1)
-s\{\delta+(ks-p)((k-1)s-p)+Tk+d_k\}.
\]
Completing the square bounds the product in braces below by \(-p^2/(4d_k)\). Since \(d_k\ge1250\cdot1249\) and \(|Tk|\le TB_k<g^2/10^7\), the braces exceed \(4798g^2\). Together with \(|W_0|\le R\), this gives
\[
|s|\le\frac{104(T+140g+2B_k+1)}{4798g}<\frac{T}{40g}.
\]

Now \(A\le(T/g)^2\), \(d_k\le2B_k^2\), and
\[
|V-V_0|
=\frac{|Tk+d_kA|}{2p}
\le\frac{TB_k}{2g}<g .
\]
Here \(2B_k^2(T/g)^2\le TB_k\) and \(p\ge2g\). For \(r=2,12,14,22\), \(V_0>71g\), so \(|V|\le R\) is impossible.

For the remaining two cofactors, the other coordinate satisfies
\[
W_0=T/2-(p+V_0)s+(k-\tfrac12)A-s(V-V_0).
\]
The last two terms have absolute sum at most
\[
\left(\frac{3}{2000}+\frac1{80000}\right)g<g.
\]
Since \(p+V_0>75g\), **every slope in the entire \(k\)-interval** satisfies
\[
\left|s-\frac{pT}{p^2+\delta}\right|
<\frac{71g}{p+V_0}<1.
\]
The physical parity condition \(T-A\) even and the native \(T\) odd force \(s\) even. Thus the only candidate is
\[
\boxed{s_r=2\left\lfloor\frac12+\frac{pT}{2(p^2+\delta)}\right\rfloor.}
\]
At a tie, both even integers are a unit away and the strict interval rejects both. The reduction uses the exact quotient in both real coordinates. It does not require enumerating the projected \(k\)-classes.

### Certificate for either rounded slope

1. Check the radius above and \(v_5(1+s_r^2)=1\). At \(103,131,151\), use the exact \((s,k)\) tables printed by the replay. For these two cofactors, every allowed slope residue determines **one** \(k\) residue at each zero mark. A failed lookup rejects the cofactor before the large lift.
2. With \(B=A/5\), lift the unique \(k\bmod g\) satisfying
   \[
   \delta+Tk+A k(k-1)\equiv
   4r c s_r B^{-1}5^{\nu-1}\pmod g,\qquad c=(T-A)/2.
   \]
   The derivative is \(4\bmod5\). The centered representative is the only possible \(k\), since \(B_k<g/2\). Check \(|k|\le B_k\) and the three zero-mark residues.
3. Use this same \(s_r,k\) to compute \(F=\delta+Tk+A k(k-1)\) and \(q=F/p\). Require \(5q\in2\mathbb Z\), \(5q\) a unit modulo \(5\), and \(T-A\) even. Read \(W_0^2+V^2\) at \(64,27,103,127,131,151\), requiring \((16,2,0,73,0,0)\). Finally require
   \[
   0<W_0^2+V^2\le H/G.
   \]
   For the previous middle-height interval, replace this last condition by \(H/(2G)<W_0^2+V^2\le3H/(4G)\).

The cancellation congruence makes all three norms integral. Each coordinate pair has the form \((u/5,v/5)\) with \(u\equiv-s_r v\bmod5\). If \(s_r\equiv2\sigma\bmod5\), \(\sigma=\pm1\), the signed rotation yields the integer pair \(((3u-4\sigma v)/25,(4\sigma u+3v)/25)\). The factor \(6P\) times its sum and difference restores the original scale \(G=72P^2\). Thus a passing certificate produces three integer representations at one target. The open computation is the native rounding and lift, and the argument gives no count for \(|k|>B_k\).

### Standalone replay

This checks the native constants and the invertible zero-mark tables, then checks the quotient identity and rotation on a small exact ordinary-height \(3,5\) control.


Run `python -I -S check.py`. A valid candidate would require evaluating the actual rounded slope at native height and its corresponding lift. Neither has been evaluated here. The entire small-k interval is reduced to at most two targets, not proved empty or known to contain a witness.
