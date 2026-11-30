**可以控制一整类没有长素数、也没有固定素数核心的混合根路由。** 把较大一侧按素因子从小到大取最短前缀，得到两条可同时变化的复合轴。原 Selberg 权可用正除子指标和有限 Fourier 精确分离，#668 的小有效模数界仍然适用。

特别地，对固定 \(\epsilon>0\)，这覆盖 \(X<m\le2X\) 内满足 \(P^+(m)\le X^{1/2-2\epsilon}\)、且较小一侧乘积至少为 \(X^\epsilon\) 的**全部混合根分配**。素因子数不设固定上限。 [#668 的有效模数机制](https://github.com/Samsen879/a303656/pull/668/files) · [#625 的逆元能量输入](https://github.com/Samsen879/a303656/pull/625/files)

### 精确范围

沿用原生标签 \(s,t<X\)、\(h=(t-s)/4\ne0\)、\(J=432\)、\(B=220\)，以及 \(s,t\equiv8\bmod16\)。令 \(I=(l,r]\subseteq(X,2X]\) 为任意实际窗口，\(N_*\) 为其中 \(B\bmod J\) 的目标数。使用原最优 Selberg 权和硬截止 \(Z=X^\theta\)，其中 \(1/2<\theta<1\)。

令 \(m=AQ\) 为好素数支撑的平方自由模数，\((m,Jh)=1\)，\(X<m\le2X\)。把较大根乘积记为 \(A\)，其对应标签记为 \(s_0\)，另一标签为 \(t_0\)。在 \(A\) 的递增素因子序列中，令 \(x\) 是乘积首次达到 \(X^\epsilon\) 的前缀，\(y=A/x\)。选取满足 \(Q,y\ge X^\epsilon\) 的路由。若 \(C_B\) 是 \(xy\mid n-s_0,\ Q\mid n-t_0\) 的实际窗命中数，则
\[
\boxed{\displaystyle
\left|\sum_{\text{所选路由}}
 W_h(m)\left(C_B-\frac{N_*}{m}\right)\right|
\ll X^{1-\delta},\qquad 0<\delta<\epsilon/16 .
}
\]
此界对标签和窗口端点一致。较大侧由根分配决定，前缀唯一，故不重复计数。一个充分条件是 \(P^+(A)\le AX^{-2\epsilon}\)：因为 \(x<X^\epsilon P^+(A)\)，剩余的 \(y\) 自动达到阈值。\(A\ge\sqrt X\) 给出开头的全混合根子类。

### 证明

**原窗口与所有有效模数。** 固定 \(Q\) 及 \(x,y\bmod D\)，其中 \(D=J/4\)。取
\[
v_0=[((B-s_0)/4)\overline{xy}]_D,\qquad
k=[(((t_0-s_0)/4)\overline{xy}-v_0)\bar D]_Q .
\]
实际计数是下式在 \(e=r,l\) 的差：
\[
\left\lfloor \frac{(e-s_0)/(4xy)-v_0}{DQ}-\frac{k}{Q}\right\rfloor .
\]
均匀长度恰为 \(|I|/(Jm)\)。冻结端点后，非零频率 \(j=(Q/d)b\)、\((b,d)=1\) 的有效模数为 \(d\)。循环区间的几何和给出 \(|\widehat f(j)|\ll d/[Q\min(b,d-b)]\)。因此 \(d\le X^{\epsilon/2}\) 的频率，即使用平凡估计，总系数质量也只有 \(X^{-\epsilon/2+o(1)}\)。

对其余 \(d\)，设两轴尺度为 \(L_1,H_1\)。在每个非空箱中 \(L_1H_1\gg Q\)。若一轴达到 \(d\) 的尺度，先聚合模 \(d\) 的剩余类，保留地址重数。Parseval 给出的相对界为
\[
O\!\left(\frac d{L_1H_1}+\frac1{L_1}+\frac1{H_1}+\frac1d\right)^{1/2}.
\]
若两轴都短于 \(d\)，Cauchy–Schwarz 和 Parseval 把四次方界降到短轴逆元差的能量。对非零差 \(z\)，有
\[
\sum_{z\ne0}J_d(z,T)\gcd(z,d)\ll T^2\tau(d),
\qquad T\asymp L_1,\quad T\le d.
\]
这是因为 \(e\mid\bar x-\bar x'\) 等价于 \(e\mid x-x'\) 对单位 \(x,x'\) 成立，而非零差为 \(e\) 倍数的对数为 \(O(T^2/e)\)。结合 Lemma 5.1，计入零差后得到相对四次方界
\[
X^{o(1)}
 \left(\frac d{H_1L_1^2}+
       \frac{\sqrt d}{H_1\sqrt{L_1}}+\frac1{H_1}\right).
\]
因此固定弧段的相对节省至少为 \(X^{-\epsilon/8+o(1)}\)。这个论证只使用两轴为整数集合及其系数有界，允许两轴均为复合数，也允许 \(d\) 有无界数目的素因子。 [Kerr–Shparlinski–Wu–Xi，Lemma 5.1](https://arxiv.org/pdf/2204.05038#page=19)

**原权的精确分离。** 对每个 \([d,e]=m\)，按三个互素轴唯一写成 \(d=d_xd_yd_Q,\ e=e_xe_ye_Q\)。把两个 \(V_{h,d}(Z/d),V_{h,e}(Z/e)\) 展开为正除子和，先固定指标 \(w_1,w_2\)。于是互素条件逐轴分开。剩下的硬条件是
\[
d_x\le \left\lfloor\frac{Z}{w_1d_Qd_y}\right\rfloor,\qquad
e_x\le \left\lfloor\frac{Z}{w_2e_Qe_y}\right\rfloor .
\]
对每个不等式，用辅助模数 \(2\lceil2X\rceil+1\) 上的区间指示表示整数差，有限 Fourier 展开的系数绝对和为 \(O(\log X)\)，并保留等号。前缀最短条件 \(x/P^+(x)<X^\epsilon\) 是单轴条件。次序条件 \(P^+(x)<P^-(y)\)、\(xy\ge Q\)、实际乘积带和分箱掩码也都是整数阈值比较，可同样精确分离。次序条件保证 \(x,y\) 互素。

每条轴聚合其局部左右放置后的绝对系数至多
\[
3^{\omega(x)}\prod_{\ell\mid x}(1+g(\ell))^2=X^{o(1)}
\]
或相应的 \(y\) 版本。固定 \(Q\) 的放置也只支付 \(X^{o(1)}\)。两个正除子指标的归一化总质量至多一。整个过程保留 \(\mu(d)\mu(e)\) 的符号和原硬截止。

最后按 \(xy\) 的相对宽度 \(X^{-\epsilon/16}\) 分箱。两个真实端点漂移 \(O(X^{-\epsilon/16})\)，用无权边界条带和 \(|W_h(m)|\le3^{\omega(m)}\) 控制。零频使用实际合格质量，网格误差 \(O(1/Q)\)。每个内层箱规模为 \(O(X/Q)\)，对 \(Q\) 求和只付对数。把 \(|I|/J\) 换回 \(N_*\) 每项只付 \(O(1/m)\)。这给出定理。

该范围包含极光滑删除之外的模数。比如选 \(4k\) 个来自 \((T,2T]\) 的不同好惯性素数，\(T=\exp(e^{k^2})\)，取 \(X=2m/3\)，把其中 \(3k\) 个分给较大侧。各素因子是 \(X^{o(1)}\)，两条前缀轴和对侧却均可达到固定正幂。将素因子分成等大的两组还会产生通过固定 \(Z=X^\theta\) 的原权支撑对。同时，这些素因子大于 #639 的极光滑删除阈值。 [固定模素数计数](https://doi.org/10.1016/j.jnt.2006.12.015) · [#639 的删除范围](https://github.com/Samsen879/a303656/pull/639/files)

### 同窗双底数复验

两组使用同一实际窗口、模数和有限硬截止。每组的两条变化轴及对侧都由两枚素数组成。程序核对唯一前缀、端点等号、真除数频率、原权分组的全部支持对，以及直接整数平方检验。两组均有实际混合命中和一个另行找到的真实两平方对。

Run `python replay.py` for real window controls on both base pairs.
