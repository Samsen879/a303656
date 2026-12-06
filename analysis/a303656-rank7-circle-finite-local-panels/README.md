# Rational circle charts passing any prescribed finite local norm panel

**The circle parametrization gives a degree-two chart that passes the full rational-function norm tests at \(3\) and \(7\).** Its two distinct finite branch values avoid the obstruction for anchored powers. One explicit radius fails at \(11\), while multiplying that radius by \(11\) makes the chart pass all three primes. The literal \(C\) remains UNKNOWN.

Keep
\[
F(T)=T^{54}-T^{40}+3^{540}-3^{113}+7986363,\qquad
T_0=5^5,\quad D=441\cdot39929,\quad C=F(T_0)/D.
\]
For \(s\in\mathbb Q^\times\), use
\[
\phi_s(S)=T_0+\frac{2sS}{1+S^2}.
\]
It hits \(T_0\) at \(S=0\). Its branch values are \(T_0-s\) and \(T_0+s\), both finite. The fibre above \(T=\alpha\) is governed by
\[
Y^2=s^2-(\alpha-T_0)^2,
\]
as follows from the rational parametrization of \(Y^2+(T-T_0)^2=s^2\).

### Full local test for this chart

Let \(p\) be an odd inert prime at which \(C\) is a local norm. If
\[
v_p(s)>v_p(F(T_0)),
\]
then \(F(\phi_s)/D\) is a Gaussian norm in \(\mathbb Q_p(S)\).

Indeed, every root \(\alpha\) of the monic integral \(F\) is integral, and each \(v_p(T_0-\alpha)\) is bounded above by their sum \(v_p(F(T_0))\). In the root field \(K=\mathbb Q_p(\alpha)\), the fibre radicand satisfies
\[
s^2-(\alpha-T_0)^2
=-(\alpha-T_0)^2\left(1-\frac{s^2}{(\alpha-T_0)^2}\right).
\]
The parenthetical unit is a square by Hensel lifting. Hence every fibre field above every zero contains \(i\), or already had \(i\) in \(K\). This checks the degree-40 Eisenstein factor at \(3\) as well as the rational roots. Every pole contributes even order, a multiple of \(54\). Pairing the split factors over \(\mathbb Q_p(i)\) leaves a constant norm test, which passes by evaluation at \(S=0\), where the value is \(C\).

For the literal \(F\), both \(v_3(F(T_0))\) and \(v_7(F(T_0))\) are two, and \(C\) is a unit at both primes. Thus **every nonzero radius divisible by \(21^3\) passes the two full local tests**. More generally, any finite panel of odd inert primes at which \(C\) is locally a norm can be passed by choosing a single radius with the stated valuation bounds.

### Explicit separation at \(11\)

For \(s=21^3=9261\), the simple root \(\alpha\equiv9\pmod{11}\) has fibre radicand \(3\bmod11\), a nonzero square. The fibre therefore splits into simple rational points over \(\mathbb Q_{11}\), giving an odd zero order and vetoing a norm. An independent direct check is \(S=2\), where
\[
\phi_{9261}(2)\equiv31\pmod{121},
\qquad F(31)\equiv11\pmod{121}.
\]
Since \(11\nmid D\), this specialization has valuation one. In contrast, \(s=101871=11\cdot9261\) passes at \(11\) too, by the full local test and \(C\equiv4\pmod{11}\).


Run `python -I -B verify.py`. Root replayed the literal p=3,7,11 chart and explicit odd valuation countercontrol. The underlying original Gaussian norm is still unknown.
