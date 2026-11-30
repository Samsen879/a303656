# Construct infinitely many simultaneous-order Frobenius Haar bridges

**可以保证选出无限多个真实跨链桥。** 第 \(n\) 个桥可要求
\[
v_3(\operatorname{ord}_{p_n}9)=n+2,\qquad
v_7(\operatorname{ord}_{p_n}(5^{18}))=n+1,\qquad p_n\equiv3\pmod4 .
\]
两条原生阶链、379 桥和这批新增桥合在一起，**对任意目标记录，仍至少保留每个原种子活纤维的 \(1/6\)**。选取规则逐层保证终止，无需 GRH，也无须对增长数域假定素数分布的一致性。结论适用于这个选定的无限面板。 [原五行种子](https://github.com/Samsen879/a303656/pull/367)

### 同时指定两轴的实际阶

对任意固定 \(k,j\ge1\)，取
\[
F=\mathbb Q(\zeta_{4\cdot3^{k+1}7^{j+1}}),\qquad
L=F(\alpha,\beta),\quad \alpha=\sqrt[3]{9},\quad\beta=\sqrt[7]{5}.
\]
两个实根都不在 \(F\) 中。它们各自生成非正规实数域，而阿贝尔扩张 \(F/\mathbb Q\) 的每个子域都正规。由于 \(F\) 已含相应单位根，两扩张在 \(F\) 上分别为循环 3 次与 7 次扩张，合成后给出独立的两个根乘子。

取 \(F/\mathbb Q\) 中由以下三个同余指定的自同构：
\[
\sigma\equiv-1\bmod4,\qquad
\sigma\equiv1+3^k\bmod3^{k+1},\qquad
\sigma\equiv1+7^j\bmod7^{j+1}.
\]
它固定 \(\zeta_3,\zeta_7\)。\(L/\mathbb Q\) 是伽罗瓦扩张。把 \(\sigma\) 提升到 \(L\)，再用 \(\operatorname{Gal}(L/F)\) 调整，可使其对 \(\alpha,\beta\) 的两个根乘子都非平凡。Chebotarev 定理给出无穷多个素数，使某个上方素理想的 Frobenius 恰为这个提升。 [Chebotarev 原论文](https://link.springer.com/article/10.1007/BF01206606) · [Serre 的定理表述，§2.1](https://www.numdam.org/item/PMIHES_1981__54__123_0.pdf)

对这些素数，限制到 \(F\) 给出 \(p\equiv3\bmod4\) 和 \(v_3(p-1)=k,\ v_7(p-1)=j\)。约化两个根的 Frobenius 等式，则有
\[
9^{(p-1)/3}\not\equiv1\pmod p,\qquad
5^{(p-1)/7}\not\equiv1\pmod p.
\]
因此两个乘法阶分别取得 \(p-1\) 的完整 3 部分与 7 部分，而把 5 换成 \(5^{18}\) 保留其 7 部分。

这给出可执行选择规则：逐个测试
\[
p=2\cdot3^k7^j h+1,\qquad h\text{ 为奇数},\quad (h,21)=1,
\]
选取通过素性和上述两次幂检验的首个可用 \(p\)。允许排除有限名单。即使两条纯阶链已事先选定，在一个指定 \((k,j)\) 上也至多与每条链的一个成员重合。故取 \((k,j)=(n+2,n+1)\) 可逐层得到不同的真桥。

### 统一排除预算

原种子的两轴周期是 \((315,5)\)。在任意种子活纤维内，固定一条轴后，第 \(n\) 个桥在另一轴上分别至少有 \(3^n\) 或 \(7^{n+1}\) 个等质量的相容读值。单目标至多命中其中一个。因此桥的拒绝质量至多为
\[
\min(3^{-n},7^{-(n+1)})=7^{-(n+1)}.
\]
这一步保留两轴的实际交叉读取，只在计费时选较便宜的轴。

两条原生链、379 和全部新桥的拒绝预算为
\[
\frac12+\frac16+\frac17+\sum_{n\ge1}7^{-(n+1)}
=\frac56 .
\]
并集界遂给出 \(1/6\) 的逐纤维存活下界。略去编号 \(n>N\) 的新桥，逐纤维绝对质量误差至多为 \(7^{-N}/42\)。未选中的原生素数不在此预算中，因而本结果未决定完整面板的进入性。

### 原生复验

实际可选的前三个桥如下。首桥 2647 在原种子活纤维 \(u=0\bmod2205,\ v=0\bmod15\) 上给出 \(3\times49\) 的真实提升网格。目标 479 只删去 \((i,j)=(0,0)\)，其自身已产生行列式为 \(-1\) 的存活子矩阵。

| \(n\) | 素数 \(p\) | \(\operatorname{ord}_p9\) | \(\operatorname{ord}_p(5^{18})\) |
|---:|---:|---:|---:|
| 1 | 2647 | 1323 | 147 |
| 2 | 2278207 | 1139103 | 126567 |
| 3 | 5834431 | 2917215 | 324135 |

下面的标准 JavaScript 用整数核对素性、完整阶、真实网格及 CRT 目标。



Replay the finite original-address controls: `node verify.js`. The infinite claim uses Chebotarev independently at each fixed level, not an effective bound uniform in levels.
