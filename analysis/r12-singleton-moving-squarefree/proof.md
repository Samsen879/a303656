可以统一。对固定 \(1+a\) 路由、\(a\ge2\)，若每个核心素数至少为 \(X^\epsilon\)，则允许平方自由移动辅因子
\[
1\le c\le X^\eta,\qquad 0\le\eta<\epsilon/6.
\]
保留原 Selberg 硬截断及真实窗口后，所选块的带符号余项为 \(O(X^{1-\delta})\)，其中任意固定
\[
0<\delta<\frac{\epsilon}{24}-\frac{\eta}{4}
\]
均可。关键是把辅因子相位展开成乘法特征。Type I 要支付扩大模数的成本，Type II 可在 Cauchy–Schwarz **之前**把长轴特征吸收到系数里，因此部分对角的估计不增加辅因子成本。 [#628 移动辅因子](https://github.com/Samsen879/a303656/pull/628/files) · [#631 单素数路由](https://github.com/Samsen879/a303656/pull/631/files)

### 精确范围

固定 \(a\ge2\)、\(Z=X^\theta\) 且 \(1/2<\theta<1\)，以及全模数的固定带 \(c_1X<m\le c_2X\)。令 \(s,t\le2X\) 为不同的原生 \(3/5\) 标签，\(s\equiv t\bmod16\)，\(h=(t-s)/4\)。固定 \(432\mid J\)，在 \(B\bmod J\) 单元上取任意真实窗口 \(I=(l,r]\subseteq(X,2X]\)，其中 \(B\equiv4\bmod216\)、\(B-s\equiv4\bmod16\)。

核心由 \(a+1\) 个互异的好素数构成，均为 \(7\bmod12\)、至少为 \(X^\epsilon\) 且与 \(Jh\) 互素。写 \(A=p_1\cdots p_a\)，固定 \(p_1<\cdots<p_a\)，核心路由为 \(A\mid n-s,\ p\mid n-t\)。辅因子 \(c\) 由允许的惯性筛素数组成，与核心和 \(J\) 互素。可对每个 \(c\) 取全部根分配或预先指定的子集。共同根只计一次。令 \(m=cAp\)，\(C_B\) 为该路由的实际命中数，\(N_B\) 为原单元的目标数。结论估计的是
\[
\sum W_h(m)\left(C_B-\frac{N_B}{m}\right),\qquad
W_h(m)=\sum_{[d,e]=m}\lambda_d\lambda_e,
\]
也适用于 \(W_h=1\)。对指定辅因子集 \(\mathcal C\)，下述证明给出更细的界
\[
X^{1-\epsilon/24+o(1)}\sum_{c\in\mathcal C}c^{-3/4}.
\]

### 证明

**辅因子进入真实单元。** 固定一个分配 \(c=c_s c_t\)，把 \(c_s\mid n-s,\ c_t\mid n-t\) 与原单元合并为 \(n\equiv B_c\bmod Jc\)。令 \(D=Jc/4\)。记变化侧乘积为 \(M\)，对侧固定模数为 \(Q\)，两侧标签为 \(s_0,t_0\)。在单素数变化的分支中交换两侧记号，但保留同一个 \(B_c\)。置
\[
v_0=[((B_c-s_0)/4)\bar M]_D,\qquad
k=[(((t_0-s_0)/4)\bar M-v_0)\bar D]_Q.
\]
实际计数是下式在 \(e=r,l\) 的差
\[
\left\lfloor\frac{e-s_0}{4MDQ}-\frac{v_0}{DQ}-\frac{k}{Q}\right\rfloor.
\]
因此均匀项的长度恰为 \(|I|/(Jm)\)。频率 \(j\ne0\bmod Q\) 把辅因子的影响集中在
\[
e_Q(-j\bar D v_0(M\bmod D)).
\]
它在单位群上模长为一，乘法特征展开的系数绝对和至多 \(\sqrt{\varphi(D)}\ll_J\sqrt c\)。在两轴分支，\(\chi(xY)=\chi(x)\chi(Y)\)；在单素数分支则需要下面的扭曲素数和界。

**两轴分支。** 设 \(P\) 是单素数尺度，\(L,H\) 是 \(x=p_1\)、\(Y=p_2\cdots p_a\) 的尺度。当 \(P\le LH X^{\epsilon/3}\) 时，固定单素数并变化 \(x,Y\)。逆元能量的相对四次方界为
\[
X^{o(1)}
\left(\frac{P}{HL^2}+\frac{\sqrt P}{H\sqrt L}+\frac1H\right).
\]
在此带给出相对节省 \(X^{-\epsilon/12+o(1)}\)。若一轴达到模数尺度，则用按剩余类聚合过的系数做 Parseval，保留地址重数。乘法特征只改变有界轴系数，故同一估计适用。 [Kerr–Shparlinski–Wu–Xi，Lemma 5.1](https://arxiv.org/pdf/2204.05038#page=19) · [#631 的两轴论证](https://github.com/Samsen879/a303656/pull/631/files)

**长单素数分支。** 当 \(P>LH X^{\epsilon/3}\) 时，固定 \(Q=A\) 并变化 \(p\)。每个非零频率降到
\[
d=Q/\gcd(j,Q)>1,\qquad d\ge X^\epsilon,\qquad P/d\gg X^{\epsilon/3}.
\]
在每个 \(d\) 上估计 \(\chi(p)e_d(b\bar p)\)，其中 \(b\) 为单位，保留 \(p\equiv7\bmod12\)。Vaughan 参数取 \(\lfloor P^{1/8}\rfloor\)。

- **Type I** 的短乘积至多 \(P^{1/4}\)。在长变量上按模 \(D\) 分类后完成。长度 \(T\) 的总代价为 \(X^{o(1)}(T/d+D)\sqrt d\)，因为每类只含 \(O(T/D+1)\) 项且 \((D,d)=1\)。于是相对界为
  \[
  X^{o(1)}\bigl(d^{-1/2}+D P^{-3/4}\sqrt d\bigr).
  \]
  第二项至多 \(X^{\eta-3\epsilon/4+o(1)}\)，用到了 \(P\gg X^{2\epsilon+\epsilon/3}\)。因此它不决定最终的 \(\eta\) 范围。
- **Type II** 先用 \(\chi(uv)=\chi(u)\chi(v)\) 吸收两轴特征，再对长轴做 Cauchy–Schwarz。长轴系数的平方范数只会减小。第二因子可在展开前扩到所有长轴整数；其平方非负。此后只保留固定模 \(12\) 的限制以及逆元所需的单位条件。对每个短轴对，内层完成的逆元系数为 \(b(\bar v_1-\bar v_2)\)。全对角有 \(O(V+V^2/d)\) 对；其余对满足
  \[
  \sum_{v_1\not\equiv v_2\bmod d}\sqrt{\gcd(v_1-v_2,d)}
  \ll V^2\sum_{e\mid d}e^{-1/2}\ll_a V^2.
  \]
  对任意 \(e\mid d\)，非零差为 \(e\) 的倍数的对数至多 \(O(V^2/e)\)。因此共享任意多个素因子的部分对角都已计入。CRT 与 Weil 界随后给出相对界
  \[
  X^{o(1)}\left(V^{-1}+d^{-1/2}+\sqrt d/U\right)^{1/2},
  \]
  其中 \(U\gg\sqrt P\)、\(V\gg P^{1/8}\)。这也给出 \(X^{-\epsilon/12+o(1)}\) 节省。去掉素数幂并分部求和后，对每个实际内层子区间一致。 [#604 的平方自由完成](https://github.com/Samsen879/a303656/pull/604/files) · [Vaughan 恒等式](https://doi.org/10.4064/aa-37-1-111-115) · [Weil 完整和界](https://www.pnas.org/doi/10.1073/pnas.34.5.204)

**端点和硬截断。** 把 \(M\) 按相对宽度 \(\Delta=X^{-\epsilon/24}c^{1/4}\) 分箱。第一项端点漂移 \(O(\Delta)\)，因为完整 \(m=cMQ\asymp X\)。弧段端点可暂去掉 \(v_0/(DQ)\)，但频率相位仍保留它；两条宽 \(O(\Delta+1/Q)\) 的边界条带控制这一步。零频按箱内实际质量求和，非零频率支付
\[
X^{o(1)}\Delta^{-1}\sqrt c\,X^{-\epsilon/12}.
\]
两项合为相对 \(X^{o(1)}\Delta\)。

原权重按 \([d,e]=m\) 展开。对变化素数使用有限恒等式 \(V_{h,E\ell}(y)=\sum_{j\ge0}(-g(\ell))^jV_{h,E}(y/\ell^j)\)，约定 \(y<1\) 时为零。长单轴可直接用有界变差和分部求和；两轴上固定伴随元组后，每个原始乘积截止给 \(x\) 一个精确区间，有限 Fourier 展开后再按唯一乘积地址分组。这样保留截止等号。辅因子固定因子、根分配数和权重支撑数至多带来 \(X^{o(1)}\)，因为固定 \(K\) 时 \(K^{\omega(c)}=X^{o(1)}\)。

每个内层箱的大小为 \(O(X/(cQ))\)，外层倒数和只损失对数。把 \(|I|/J\) 换回 \(N_B\) 每项误差 \(O(1/m)\)。因此每个 \(c\) 的余项为 \(X^{1-\epsilon/24+o(1)}c^{-3/4}\)，求和即得结果。若还纳入核心共同根，则 \(|h|\le X\) 只有 \(O_\epsilon(1)\) 个至少为 \(X^\epsilon\) 的素因子；固定其中一个 \(p_*\) 后，其余核心乘积为 \(O(X/(cp_*))\)。用平凡窗口界和有序因子计数，额外总贡献为 \(O(X^{1-\epsilon+o(1)})\)。

### 原生复验

两例均取 \(X=2^{92},\epsilon=1/5,\eta=1/32,c=7\)，实际满足 \(7^{32}\le X\)。两例都含真实命中，交换辅因子根后命中消失。长变量例在同一固定模 \(12\) 条件下实现两个非平凡部分对角，并检查一个模 \(D\) 特征在长轴相消。程序使用完整 \(p-1\) 因子和阶证书验证大素数。

Run `python replay.py`; pointwise fixtures check arithmetic only, and the asymptotic estimate is justified by the preceding proof.
