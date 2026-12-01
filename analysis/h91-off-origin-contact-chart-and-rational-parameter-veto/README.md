**There is a new off-origin quadratic norm chart over \(K=\mathbb Q(\sqrt{10})\).** Its two contact points satisfy \(T^2=-178/4401\). It has no preimage on the frozen Pell orbit. In fact, the same 2-adic obstruction applies to **every rational contact parameter** in the family \(Q=T^2-r\). An explicit \(r\in K\setminus\mathbb Q\) shows that this obstruction can disappear, but its conic fails at a prime over \(3\).

### Exact contact elimination

Write \(s=\sqrt{10}\), \(V=T^2\), and
\[
F(T)=f(V),\qquad
f(V)=V^4+356V^3+49286V^2+356V+1
     =(V^2+178V+1)^2+17600V^2.
\]
On the frozen orbit, \(F=10000T^4W\). Consider \(F=P^2+(T^2-r)^2D\) with \(r\in K\), \(\deg P\le4\), and \(\deg D\le2\).

Up to sign, coefficient comparison gives \(P=T^4+aT^2+bT+c\). If \(b\ne0\), the odd coefficients force \(a=-2r\) and \(c=r^2\). Evaluating the even identity and its derivative at \(V=r\) then gives
\[
f(r)-rf'(r)=1-49286r^2-712r^3-3r^4=0.
\]
This quartic has no root in \(K\). Embed \(K\) in \(\mathbb Q_{13}\) using \(s\equiv6\bmod13\). A root must be integral there since the leading coefficient is a unit, and the quartic has no root mod \(13\).

Thus \(P=T^4+aT^2+c\) and \(D=dT^2+e\). The complete rule in this family is to choose \(w\in K\) with \(w^2=f(r)\), then set
\[
a=\frac{f'(r)}{2w}-2r,\qquad c=w-r^2-ar,\qquad
d=356-2a,\qquad e=49286-a^2-2c+2rd .
\]
Here \(f(r)>0\) in the real embedding, so \(w\ne0\). The value and derivative conditions give divisibility by \((V-r)^2\), and the leading coefficients give the displayed \(d,e\).

### A new quadratic chart

Take
\[
r=-\frac{178}{4401},\quad w=-\frac{158778401}{19368801},\quad
\rho=\frac{8802}{158778401},\quad
h=-28262555378,\quad j=85102651917.
\]
The contact rule gives \(D=\rho^2(hT^2+j)\), with \(D\ne0\) at both roots of \(Q\). For an explicit point on \(Y^2=hT^2+j\), take
\[
(x,y,z,\ell)=(66301415287,-226100443024,-304805,-21094521295365506).
\]
With \(H=y^2-hz^2>0\), these integers satisfy \(hx^2+jH=10\ell^2\). Consequently
\[
T_*=\frac{xy-sz\ell}{H},\qquad Y_*=\frac{s\ell y-hxz}{H}
\]
satisfy \(Y_*^2-hT_*^2=j\). The slope parametrization is
\[
T(u)=T_*+\frac{2hT_*-2Y_*u}{u^2-h},\qquad
Y(u)=Y_*+u(T(u)-T_*).
\]
The map \(T(u)\) has degree two because \((2hT_*)^2-h(2Y_*)^2=-4hj\ne0\). The resulting exact identity over \(K(u)\) is
\[
W(T(u))=
\left(\frac{P(T(u))}{100T(u)^2}\right)^2+
\left(\frac{\rho\,Q(T(u))Y(u)}{100T(u)^2}\right)^2.
\]
The new chart has real branch values over the \(T\)-line. The demonstrated \(r=0\) chart has nonreal branch values.

### Why rational \(r\) cannot lift to the frozen orbit

In \(K_2=\mathbb Q_2(s)\), the frozen \(T_t\) satisfy \(T_t^2\equiv1\bmod8\). Indeed, \(\gamma=39480499+12484830s\) has \(\gamma^2\equiv1\bmod4\), and both frozen exponents \(E,S\) are even.

Put \(B(V)=V^2+178V+1\). For rational \(r\), \(v_2(f(r))\) is even. The constant term dominates when \(v_2(r)>0\), and the leading term dominates when \(v_2(r)<0\). For odd \(r\) in \(\mathbb Z_2\), the normalized unit is \(f(r)/16\equiv5\bmod8\) when \(r\equiv1\bmod4\), and \(f(r)/64\equiv3\) or \(7\bmod8\) when \(r\equiv3\bmod4\). A rational number square in \(K_2\) is a square or \(10\) times a square in \(\mathbb Q_2\). This rules out odd \(r\) and lets us use rational \(w\) in the remaining cases.

For \(x\in2\mathbb Z_2\setminus\{0\}\), set \(\nu=v_2(x)\). Choose the sign \(\epsilon\) with \(w_x\equiv\epsilon B(x)\bmod4\), where \(w_x^2=f(x)\). Factoring \(w_x^2-B(x)^2\) and differentiating \(f\) give
\[
w_x=\epsilon B(x)+\delta,\quad v_2(\delta)=5+2\nu,\qquad
u_x=\frac{f'(x)}{2w_x}=\epsilon B'(x)+\eta,\quad v_2(\eta)\ge6+\nu .
\]
For integral \(r\) use \(x=r\) and \(P(V)=(V-x)^2+u_x(V-x)+w_x\), with \(P\) here written in \(V\). For a pole use \(x=1/r\) and the reciprocal polynomial \(R(V)=1+AV+CV^2\), where
\[
C=\frac{xu_x-w_x+1}{x^2},\qquad A=u_x-2xC,\qquad w_x=w/r^2.
\]
The reciprocal discriminant is \(\widetilde D(V)=r^2(d+eV)\). At \(V^{-1}\) it differs from \(dV+e\) by the square \(r^2/V\) whenever \(V=T^2\).

In the table, \(L(V)=dV+e\) for integral \(r\) and \(L(V)=\widetilde D(V)\) for a pole.

| Contact parameter | Sign | \(v_2(L(1))\) | Normalized unit mod \(8\) |
|---|---:|---:|---:|
| \(v_2(r)>0\) | \(+\) | \(6\) | \(3\) |
| \(v_2(r)>0\) | \(-\) | \(2\) | \(3\) |
| \(v_2(r)<0\) | \(+\) | \(6\) | \(3\) or \(7\) |
| \(v_2(r)<0\) | \(-\) | \(2(1-2\nu)\) | \(7\) |

For the first two rows, the estimates give \(P(1)\equiv180\bmod128\) and \(P(1)\equiv-178\bmod16\), respectively. For the third row they give \(C\equiv1\bmod32\), \(A\equiv178\bmod128\). For the last row they give \(C=2/x^2-1+O(32)\) and \(A=-178-4/x+O(128)\), so \(v_2(R(1))=v_2(C)=1-2\nu\). Subtract the relevant square from \(f(1)=50000\) and divide by \((1-x)^2\) to obtain the table. The slope of \(L\) has valuation at least \(v_2(L(1))\) in all four rows, using slope \(1-C^2\) in the reciprocal cases. The same residues therefore hold on \(V\equiv1\bmod8\), including after \(V\mapsto V^{-1}\). At \(r=0\) the two discriminants are \(17600\) and \(712V+17604\), which give the first two rows directly.

The valuations in the table are even. After dividing out their powers of \(2\), neither \((3,0)\) nor \((7,0)\) mod \(8\) can be the two coefficients of a square \((a+bs)^2\) with \(a,b\in\mathbb Z_2\). This proves the frozen obstruction for the whole rational-\(r\) family.

### An algebraic contact that passes at \(2\)

Take
\[
r=\frac{89+35s}{39},\qquad w=-\frac{974150+249200s}{1521},\qquad M=3363711.
\]
The rule gives
\[
d=\frac{1259015360+492209312s}{M},\qquad
e=\frac{-464490308824160-149891921769632s}{M^2}.
\]
Here \(d/10^5\) is integral at \(2\) and \((d+e)/10^5\equiv3+6s=(1+3s)^2\bmod8\). The root on the right is a unit. Hensel's lemma, with \(v_s(8)=6>2v_s(2)=4\), gives a local square at **every** frozen \(T_t\).

At the prime over \(3\) with \(s\equiv1\bmod9\), the homogeneous conic has the form \(Y_1^2=AT^2+BZ^2\), where \(A=M^2d\equiv6\bmod9\) and \(B=M^2e\equiv8\bmod9\). Mod \(3\) forces \(3\mid Y_1,Z\), and mod \(9\) then forces \(3\mid T\). This contradicts primitivity. Thus this contact passes the literal local test at \(2\) and its conic has no \(K\)-point.



Run `python3 verify.py` to replay the exact contact factoring, real conic point and both local controls, and use #2187 to check the original nine positives, 47 negatives and e=73. The frozen veto covers rational contact parameters in this ansatz, not all function-field charts or pointwise Gaussian representations.
