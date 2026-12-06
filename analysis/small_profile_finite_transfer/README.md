**模 \(216\) 的第 11 切片上，小画像区域有一个有限窗口上界。** 用 #238 的五行选择器，平方自由惯性画像的低尾可控制为既有的 \(230.535\) ppm 上界，加阈值的至多 \(12\) 倍。这个界可接到上一轮的亚幂次截点转移上。另在一个 1214 目标的实际窗口中，我重算了旧高斯误差，保留截点变化的带符号交叉项，得到一个可复验的整数例外上界。

### 从零事件到小画像

在均匀 CRT 目标下，先按 #238 固定五行种子选出的相位。记 \(s=S_{35801}\) 为该相位的归一化硬筛存活量，\(S_U\) 为截至 \(U\ge35801\) 的存活量。#238 提供 \(C=273/10^6\)、逆矩上界 \(\mathbb E(1/s)\le B\)，以及条件尾方差界。鞅投影将尾方差界传给每个有限 \(U\)，所以
\[
\mathbb E(S_U\mid\mathcal F_{35801})=s,\qquad
\operatorname{Var}(S_U\mid\mathcal F_{35801})\le Cs.
\]
这里使用 #238 已核验的条件逆矩和完整尾常数。 [#238 固定证明](https://github.com/Samsen879/a303656/blob/2fb236f/analysis/r12_joint_phase_228ppm/README.md)

对 \(0\le t<s\)，Cantelli 给出
\[
\Pr(S_U\le t\mid\mathcal F_{35801})
\le \frac{Cs}{Cs+(s-t)^2}
\le \frac C{C+s}+\frac ts.
\]
第二步令 \(x=t/s,\ c=C/s\)。通分后只需
\(c^2-cx(1-x)+(1-x)^2\ge0\)，它由配方得到。若 \(t\ge s\)，右端已至少为 \(1\)。于是
\[
\Pr_{\rm CRT}(S_U\le t)\le \frac{CB}{1+CB}+Bt.
\]

在 \(r=11\) 切片，11 个可选相位在全部八个核心纤维中的权重均为 \(2/27\)，下方程序逐格核对。硬筛存活项是原平方自由画像的一个下界，因此
\[
\Phi_U\ge\kappa S_U,\qquad
\kappa=\frac{2}{27}\frac{71}{72}
  \prod_{\substack{7\le p\le71\\p\equiv3(4)}}(1-p^{-2}).
\]
这里 \(71/72\) 来自对 \(m\ge72\) 的整数乘积 \(\prod_m(1-m^{-2})\)，给出了余下惯性素数乘积的下界。#238 的最坏格有理上界 \(q_0=230534015944024/10^{18}\) 给出 \(B\le q_0/[C(1-q_0)]\)。精确有理比较得到 \(B/\kappa<12\)，所以
\[
\boxed{\Pr_{\rm CRT}(\Phi_U\le t)\le q_0+12t.}
\]
该斜率用于这里的平方自由惯性画像。含分裂素数核的 #380 转移另有其条件逆矩因子。 [#380 的适用条件](https://github.com/Samsen879/a303656/blob/f8485e6/analysis/.r12_cube_root/README.md)

### 实际窗口上的有限转移

令 \(P_U=\prod_{7\le p\le U,\ p\equiv3(4)}p\)，\(J\) 为切片实际大小。按模 \(1728\) 的核心纤维分层后，实际目标与模 \(P_U\) 均匀目标的总变差至多 \(2P_U/J\)。每个非空纤维大小为 \(J_b\)，其误差至多 \(P_U/(4J_b)\)，再按实际的 \(J_b/J\) 加权即可。

对任意已认证的 \(E\ge\|\Phi_V-\Phi_U\|_{2,\mathrm{actual}}^2\)，有
\[
\boxed{\Pr_{\rm actual}(\Phi_V\le t)
\le q_0+12t+\frac{2P_U}{J}+3(36E)^{1/3}.}
\]
这是在阈值 \(t+\delta\) 处应用旧画像低尾，再最小化 \(12\delta+E/\delta^2\)。例如取
\[
U=\left\lfloor\frac{\log J}{8\log\log J}\right\rfloor,\qquad
V=\left\lfloor\exp(\sqrt{\log J})\right\rfloor .
\]
最终 \(U\ge35801\) 且 \(P_U\le J^{1/8}\)。上一轮的分带矩比较和阶数尾给出 \(E=O(U^{-1/2})\)，所以实际低尾的额外损失是 \(O(U^{-1/6})\)。这一步只控制画像，没有用未知的高斯误差。

若要转移到整数例外，使用同一实际窗口的数据
\[
Z_X(n)=\frac{\log3\log5}{\pi(\log X)^2}\,G_X(n),\qquad
D_{X,V}=\|Z_X-\Phi_V\|_2^2.
\]
在 \(G_X(n)=0\) 的目标上，误差平方恰为 \(\Phi_V(n)^2\)。因此已认证的 \(D_{X,V}\) 可直接与小画像界组合。若只持有旧误差上界，则可用 \(\sqrt{D_{X,V}}\le\sqrt{D_{X,U}}+\sqrt E\)。若保留实际交叉项，则用精确恒等式
\[
D_{X,V}=D_{X,U}+\|\Phi_V-\Phi_U\|_2^2
 -2\langle Z_X-\Phi_U,\Phi_V-\Phi_U\rangle_{\rm actual}.
\]

### 已计算的整数窗口

取 \(X=2^{18}\)、模 \(216\) 第 11 切片，实际有 1214 个目标。完整枚举截至 \(19\) 与 \(71\) 的平方自由惯性画像，并以带标签重数的实际带符号平方计数计算旧误差。下表的整数以 \(10^{12}\) 为分母，均向上取整。

| 量 | 上端分子 |
|---|---:|
| \(D_{X,19}\) | 102919017306 |
| \(\|\Phi_{71}-\Phi_{19}\|_2^2\) | 433591364 |
| 三角不等式给出的 \(D_{X,71}\) | 116712967500 |
| 保留实际交叉项所得 \(D_{X,71}\) | 102456032956 |

交叉项在 \((448287856,448287857)/10^{12}\) 内，严格为正。若有 \(k\) 个整数例外，最小的 \(k\) 个画像平方之和必不超过 \(J D_{X,V}\)。这个排序检验在 \(V=71\) 上给出**至多 223 个例外**，三角吸收给 252 个。旧 \(U=19\) 的同一检验给 221 个，因此本次有限复验验证了吸收和交叉项，未改善该窗口的最佳能量界。直接算出的 \(G_X\) 向量没有零值，作为独立结果对照。


### Replay

Run `python small_profile_transfer.py`. The low-profile selector applies to mod-216 slice 11 and uses the cited fixed inverse-moment and tail bounds. The finite window is a discrepancy-absorption check; it does not improve its previous best energy bound or claim a uniform Gaussian estimate.
