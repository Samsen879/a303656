# Exclude positive pure x-squared at every self-conjugate native Y-squared anchor

**含 \(Y^2\) 的自共轭截面已得到整类排除，包括真正混合分配。** 在 \(R=v^2D\) 的齐次三次模型中，若非零的 \(F_0|_{v=0}\) 可转相成实系数，则
\[
[x^2]D\le 0.
\]
这不要求早行在 \(v=0\) 与锚行对齐，也不限制纯 \(x^3\) 系数。证明使用两条完整范数差的 \(v^2\) 层。

### 共同的系数约束

沿用 \(h_1=u^2+z^2,\ h_2=v^2+w^2,\ \Delta_i=x^2+y^2-h_i\)。假设
\[
N(F_i)-N(F_0)=v^2D\Delta_i,\qquad i=1,2,
\]
且 \(F_i=y^2L_i+yQ_i+A_i\)，其中 \(L_i\in\operatorname{span}(z,w)\)，\(Q_i\) 中含 \(x\) 的项只允许 \(xv\)。至少一个 \(L_i\ne0\)。

星号表示取 \(v=0\)。写 \(F_i=F_i^*+vE_i+v^2M_i\)，其中 \(E_i\) 与 \(v\) 无关。比较全式的 \(y^4\) 系数，得 \([y^2]D=0\)，因为 \(N(L_i)-N(L_0)\) 与 \(v\) 无关且须被 \(v^2\) 整除。又因 \(E_i\) 对 \(y\) 至多一次，比较 \(v^2xy^3\) 得
\[
[xy]D^*=0.
\]
具体地说，\(N(E_i)\) 没有 \(y^3\) 项，交叉项中唯一可能的 \(y^3\) 系数来自 \(y^2L_i\) 乘线性式 \(M_i^*\) 的 \(y\) 系数，因而与 \(x\) 无关。

### 可对齐的实截面

先设可通过单位相位使三条 \(F_i^*\) 等于同一实式 \(P\)。比较 \(v\) 一阶得 \(\Re E_i=\Re E_0\)。令 \(I_i=\Im E_i,\ B_i=\Re(M_i^*-M_0^*)\)，则两条 \(v^2\) 等式是
\[
D^*\Delta_i^*=I_i^2-I_0^2+2PB_i.
\]
记 \(d=[x^2]D\)，\(\alpha_i=[xy]I_i,\ \beta_i=[x^2]I_i\)。比较 \(x^2y^2\) 得 \(d=\alpha_i^2-\alpha_0^2\)。

- 若 \([x^3]P=0\)，再比较 \(x^4,x^3y\)，得 \(d=\beta_i^2-\beta_0^2\) 以及 \(\alpha_i\beta_i=\alpha_0\beta_0\)。于是 \(d(d+\alpha_0^2+\beta_0^2)=0\)，排除 \(d>0\)。
- 若 \([x^3]P\ne0\)，假设 \(d>0\)。可共轭一条早行，让 \(\alpha_1=\alpha_2=\alpha\ne0\)。把两条等式相减，记 \(B=B_1-B_2\)，得到
  \[
  D^*(w^2-u^2-z^2)=I_1^2-I_2^2+2PB.
  \]
  比较 \(y^3\) 得 \(B\) 与 \(y\) 无关。比较 \(x^3y\) 得 \(\beta_1=\beta_2\)，再比较 \(x^4\) 得 \([x]B=0\)。写 \([y]I_i=\alpha x+\ell_i\)，比较 \(y^2\) 的 \(x\) 项得 \(\ell_1=\ell_2\)，再比较整个 \(y^2\) 系数得 \(B=0\)。于是 \(D^*(w^2-u^2-z^2)=(I_1-I_2)(I_1+I_2)\)。秩三二次式 \(w^2-u^2-z^2\) 复不可约，且 \(I_1+I_2\) 的 \(xy\) 项非零，所以它只能整除 \(I_1-I_2\)。两边次数相同，故 \(D^*\) 与 \(I_1+I_2\) 成比例，违背 \([xy]D^*=0\)。

### 真正混合的自共轭截面

自共轭三次式若允许真正混合分配，唯一可能的因子型是 \(F_0^*=P g\bar g\)，其中 \(P\) 是实线性式、\(g\) 是非自共轭线性式。混合行取 \(P g^2\) 或 \(P\bar g^2\)，常相位可吸收。因为 \(F_0^*\) 的 \(y\) 次数恰为二，\(P\) 必与 \(y\) 无关，可把 \(g\) 归一化为 \(y+\ell+im\)，其中 \(\ell,m\) 为实线性式。锚行的 \(y^2\) 系数给 \(P\in\operatorname{span}(z,w)\)。锚行的 \(y\) 系数 \(2P\ell\) 与混合行的 \(2P(\ell\pm im)\) 均与 \(x\) 无关，故 **三条 \(F_i^*\) 都与 \(x\) 无关**。

将三条截面的 \(y^2\) 系数归一到同一实式 \(P\)。现在令 \(\alpha_i=[xy]E_i,\ \beta_i=[x^2]E_i\)，这次系数可为复数。比较 \(vxy^3,vx^2y^2\)，得所有 \(\Re\alpha_i\) 相同，所有 \(\Re\beta_i\) 相同。比较 \(v^2x^2y^2,v^2x^4,v^2x^3y\)，得
\[
|\alpha_i|^2-|\alpha_0|^2=d,\qquad
|\beta_i|^2-|\beta_0|^2=d,\qquad
\Re(\bar\alpha_i\beta_i)=\Re(\bar\alpha_0\beta_0).
\]
截面与 \(x\) 无关，所以它和 \(M_i^*\) 的交叉项不贡献这三个系数。消去共同实部后，虚部满足上一节的实数三式，再次排除 \(d>0\)。

零边界仍允许完整恒等式。前轮的自共轭对照 \(R=64v^2zw\) 已重新展开核对两条范数差，满足 \(d=0\)。原生 \(R\) 虽为平方，重建目标仍不是整数。本轮关闭的是**自共轭锚行截面**的正 \(x^2\) 分支。非自共轭锚行的真正混合分配，以及 \(v^2\nmid R\) 的模型，仍在此证明范围之外。

Re-run the exact boundary control inherited from #1291: `python3 -I -B verify_control.py`. The closure proven here concerns self-conjugate anchors with v²|R, not unrestricted native integer models.
