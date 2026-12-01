**同一个有理锚点不能在相近的两个真实冻结位置都提升。** 设 \(k\in\mathbf Q\) 满足锚定圆
\[
(k+180)^2+y_0^2=50000,
\]
且其既约分母 \(b\le 2^E\)。若 \(t<t'\) 都使 \(Q_k(\gamma^{2(E+St)})\) 在 \(\mathbf Q(\sqrt{10})\) 中成为平方，则
\[
\boxed{t'>2t.}
\]
结合前轮的精确 5 进门，\(v_5(y_0)=2\) 的锚点在整轨道上没有提升，其余受上述分母界约束的锚点，在 \([0,H)\) 内至多有 \(O(\log H)\) 个提升。这个间隙用的是**同一个锚点的共轭范数**，不要求两处 \(W\) 的平方自由核相同。

九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决已重跑。第十个冻结整数正项仍未知。

### 共轭范数给出整数间隙

若存在提升，另一实嵌入给出的旧界
\[
-2-\frac{365}{\gamma^{2n}}<k<\frac{8800}{\gamma^{4n}},
\qquad n=E+St
\]
结合 \(b\le2^E\)，迫使 \(-2<k<0\)。两个端点都没有有理锚点。写 \(k=-a/b\)，并置
\[
A=17600b^2+2ab,\quad B=a(2b-a),\quad C=356ab,
\]
\[
P=AB,\quad Q=C(A+B),\quad R=(A-B)^2+C^2,\quad
\Delta=Q^2-4PR.
\]
若 \(y^2=Q_k(X)\)，其中 \(X=\gamma^{2n}\)，则 \(Y=by/\gamma^n\) 的平方为 \(AX+C+BX^{-1}\)，故 \(Y\) 为代数整数。取共轭范数，得到
\[
N(Y)^2=P\tau_n^2+Q\tau_n+R,\qquad \tau_n=X+X^{-1}.
\]
而
\[
\Delta=(A-B)^2(C^2-4AB)\ne0.
\]
事实上，\(A>B\)，并且 \(C^2-4AB=0\) 会要求 \(k=0\) 或 \(k^2-24640k-17600=0\)。后一个方程的判别式严格夹在 \(24641^2,24642^2\) 之间。

设两个提升的 Pell 指数为 \(n,n+\ell\)，令
\[
U_n=2P\tau_n+Q,\qquad
J=U_{n+\ell}\sqrt{U_n^2-\Delta}
  -U_n\sqrt{U_{n+\ell}^2-\Delta}.
\]
若两端提升，\(J\) 是 \(2\sqrt P\) 乘以整数，所以 \(J^2\) 是整数。记 \(x=\gamma^{2n},\ \lambda=\gamma^{2\ell}\)，再取
\[
\widehat G=4P\!\left[\frac{\Delta^2}{4}(\lambda-\lambda^{-1})^2-J^2\right].
\]
由于 \(\lambda-\lambda^{-1}=2Z_{2\ell}\sqrt{250}\)，\(\widehat G\) 也必须为整数。

以下给出足以控制其位置的显式误差。令
\[
c=\frac Q{2P},\quad \eta=\frac{|\Delta|}{4P^2},\quad
M=2c+2c(c+1)+(c+1)^2+2\eta+8(c+1).
\]
若 \(x/\lambda\) 与 \(\lambda\) 都大于 \(2^{180}b^{28}\)，则
\[
0<Q\Delta^2\lambda^2/x-\widehat G
   \le P\Delta^2M\,\lambda/x,\qquad \widehat G>0.
\]
为核对该界，令 \(r=U_{n+\ell}/U_n\)、\(\delta=1-r/\lambda\)。分式直接给出
\[
\frac c x-\frac c{\lambda x}-\frac{c(c+1)}{x^2}
\le\delta\le
\frac c x-\frac c{\lambda x}+\frac1{x^2}.
\]
有理化 \(J\) 后，将 \(|J|\) 写成 \((|\Delta|/2)(r-r^{-1})s\)，其中
\[
s=\frac{2}{\sqrt{1-\Delta/U_n^2}+\sqrt{1-\Delta/U_{n+\ell}^2}},
\qquad |s^2-1|\le2\eta/x^2.
\]
展开平方，并用 \(r^{-2}-\lambda^{-2}\le8(c+1)/(\lambda^2x)\)，即得误差上界。严格单边性来自
\[
2c\lambda/x-2(1+\eta)\lambda^2/x^2>0.
\]
系数界 \(P<2^{15}b^4,\ Q<2^{25}b^4,\ R<2^{31}b^4,\ |\Delta|<2^{51}b^8\) 保证 \(Q\Delta^2+P\Delta^2M+1<2^{180}b^{28}\)。

现在若 \(t'\le2t\)，写 \(\ell=S(t'-t)\)。实际冻结常量满足 \(S\ge2E,\ \gamma^2>2^{50}\)，故 \(n-\ell\ge E,\ \ell\ge E\)，并且
\[
j=2\ell-n=S(2(t'-t)-t)-E\ne0,\qquad |j|\ge E.
\]
因此三个所需的幂都超过 \(\gamma^{2E}>2^{180}b^{28}\)。若 \(j<0\)，则 \(0<\widehat G<1\)。若 \(j>0\)，整数 \(I=2Q\Delta^2X_{2j}\) 满足
\[
0<I-\widehat G
\le Q\Delta^2\gamma^{-2j}+P\Delta^2M\,\lambda/x<1.
\]
两种情形都与整数性矛盾。

### 原轨控制与离线复验

有理斜率
\[
s=\frac{668230885590907}{7439738256025001}
\]
对应一个精确锚点。它在真实冻结轨道上通过 \(2,5,53,79,83,107,151\) 的局部门，其中 \(s\equiv7\bmod25\)。因此新定理适用于一个连前轮 \(151\) 门也通过的锚点。这个控制只证实局部通过。原数域中的平方根仍未知。

运行 `python3 anchor_gap.py h91_crossphase.py`。第二个文件是此前完整标准库复验。入口先重跑 9/47/e73，再检查上述原轨局部控制，并用整数平方根区间独立核验两个判别式符号及 \(2\ell-n\) 的两侧。

Root exact checks passed, independent proof audit pending. Source #1934 and #1936; full protected input from #1885. This is fixed-anchor spacing, not squarefree-kernel spacing.
