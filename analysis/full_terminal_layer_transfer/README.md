**可以在实际整数窗口上，一次纳入终端区间的全部惯性行。** 完整二进尾层有 \(L^1\) 转移界，截点同阶而相对宽度趋零的终端层还有 \(L^2\) 转移界。另一方面，星形概率平均无法直接提供 #438 的块修正：原证书最大块的二阶系数要求至少 **102.0379** 的中心总质量。这个下界针对系数归一化，仍允许未归一化总和出现额外抵消。

### 完整终端层的实际窗口转移

沿用 #438 的原始模画像。对惯性行集 \(B\)，写
\[
\Phi_B(n)=C_B\sum_\phi w_\phi(n)\,
 \mathbb E\prod_{p\in B}(1-\alpha_p I_{p,\phi}(n)),
\qquad
C_B=\prod_{p\in B}(1+1/p),\qquad \alpha_p=\frac p{p+1}.
\]
\(w_\phi\) 是实际核心模数上的相位权重。期望使用一对共同指数，保留所有行的依赖。记 \(W(n)=\sum_\phi w_\phi(n)\)。对新增行集 \(S\) 定义
\[
L_S(n)=\sum_\phi w_\phi(n)\sum_{p\in S}\alpha_p\,\mathbb E I_{p,\phi}(n).
\]
这里用额外倾斜前的边缘概率。它不要求求出已纳入行与新行的交集。 [#438 的原始因子、核心权重与外层归一化](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/tilted_blocks.py)

令 \(\Delta=\Phi_{B\cup S}-\Phi_B\)。因每个未归一化行因子都在 \([0,1]\) 内，逐点有
\[
\Delta_-\le\min(\Phi_B,C_B L_S),\qquad
\Delta_+\le(C_S-1)\Phi_B .
\]
第一式来自 \(1-\prod_{p\in S}(1-\alpha_p I_p)\le\sum_{p\in S}\alpha_p I_p\)，再将旧行乘积上界为 \(1\)。第二式来自加入新行后，未归一化乘积只会下降。于是对任意实际切片 \(\Omega\)，记 \(\bar L_S=\mathbb E_\Omega L_S\)、\(W_*=\max_\Omega W\)，有
\[
\boxed{
\begin{aligned}
\|\Delta\|_{1,\Omega}
&\le C_B\bigl[\bar L_S+(C_S-1)\mathbb E_\Omega W\bigr],\\
\|\Delta\|_{2,\Omega}^{\,2}
&\le C_B^2\bigl[W_*\bar L_S+(C_S-1)^2\mathbb E_\Omega W^2\bigr].
\end{aligned}}
\]
平方界使用 \(\Delta_-^2\le\Phi_B\Delta_-\)，并分别处理正负两部分。

设 \(\Omega=\{X<n\le2X:n\equiv r\bmod216\}\)，\(J=|\Omega|>0\)。把实际窗口进一步按核心模数 \(1728\) 的余类 \(b\) 分层，令 \(\mathcal B\) 为非空层。对 \(p>71\)，每层中的模 \(p\) 余类计数偏差至多为 \(1\)，并且每个相位的模 \(p\) 平均扣减是 \(1/(p+1)\)。所以
\[
\bar L_S\le
(\mathbb E_\Omega W)\sum_{p\in S}\frac1{p+1}
+\frac{|S|}{J}\sum_{b\in\mathcal B}W(b).
\]
这里至多八层。没有把实际窗口换成整个尾部 CRT 的均匀分布。

取 \(U\to\infty\)、\(U=O(J)\)，令 \(B\) 包含截至 \(U\) 的所有惯性行。固定模 \(4\) 的素数定理及分部求和给出 \(C_B=O(\sqrt{\log U})\)。因此：

- 若 \(S\) 是 \((U,2U]\) 的**全部**惯性行，\(\|\Delta\|_1=O((\log U)^{-1/2})\)。
- 若 \(S\) 是 \((U,U+h]\) 的**全部**惯性行，且 \(h=o(U)\)，则 \(\|\Delta\|_2=o(1)\)。固定模素数定理给出 \(|S|=o(U/\log U)\)，代入平方界即可。若 \(h\le U/(\log U)^2\)，只数整数就给出平方界 \(O(1/\log U)\)。

这些结论是完整终端层的转移。它们还不能跨越两个幂次截点之间的范围。对既有下界 \(L_B\le\Phi_B\)，可直接使用
\[
\Pr_\Omega(\Phi_{B\cup S}\le\tau)
\le\Pr_\Omega(L_B\le\tau+\epsilon)+C_B\bar L_S/\epsilon .
\]
对同一个实际高斯数据向量，平方误差的根范数也只增加相应画像差的范数乘归一化常数。这里尚未计算旧高斯误差。 [固定圆分域的素数定理及无条件误差项](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5)

### 星形平均的归一化障碍

#438 实际使用的块修正为 \(r(e)=\sum e_p+\prod(1-e_p)-1\)。在固定的扣减向量处，其二阶混合系数是
\[
\kappa_{pq}=\prod_{s\ne p,q}(1-e_s).
\]
若要以单位叶系数的星形和精确重建这些系数，设中心总质量为 \(T\)，中心概率为 \(\pi_p\)，记 \(t_p=T\pi_p\)。无论如何分配一条边到它的两个端点，必须有
\[
\kappa_{pq}\le t_p+t_q,\qquad
T\ge\frac{\sum_{p<q}\kappa_{pq}}{m-1}
\]
，其中 \(m\) 是块大小。对原始中心化行乘积，二阶形式系数全为 \(1\)，故最低总质量恰为 \(m/2\)。对实际块修正，若 \(\sum e_p\le\eta<1\)，则同样有 \(T\ge m(1-\eta)/2\)。

按 #438 的原始资格规则和首次适配分组，独立重建得到 1533 条可用行、898 个块、最大块 380 行。以每行条件私有阶的倒数限制命中率，该块在每个目标和相位都有 \(\sum e_p<0.462958407256\)，所以 \(T>102.037902621516\)。这是外层截零之前真实块多项式的系数约束。 [#438 的块修正与分组](https://github.com/Samsen879/a303656/blob/264daa80aee4bea32c44e911251d8c1e2564d386/analysis/tilted_tail_blocks/README.md)

若后续能提供与实际系数相符、叶系数固定的星形展开，以及确定包络 \(t_p(n)\le b_p\)、\(\sum_p t_p(n)^2/b_p\le M\)，则可把各星形 \(L^2\) 界按
\(\|\sum_p t_p T_p\|_2^2\le M\sum_p b_p\|T_p\|_2^2\) 组合。当前的概率平均没有提供这项带权预算。

### 原窗口的精确复验

原 152 个实际目标的 \(\mathbb E_\Omega W=5/6\)。从 \(17901\) 到 \(35801\) 的全部 875 条新增行给出
\[
\mathbb E_\Omega\Delta_-<0.065314688254,\qquad
\|\Delta\|_{1,\Omega}<0.131754043511 .
\]
从 \(35500\) 到 \(35801\) 的全部 11 条新增行给出 \(\|\Delta\|_{2,\Omega}^2<0.001224489871\)。这些是实际切片上的画像差**证书**，无需枚举两张完整画像。代码以有理数计算全部新增行的边缘平均，并用字面轨道在一条原生行上独立对照快速计数。

### Replay

Run `python terminal_layer_transfer.py` with NumPy. Unlike the selected-star results, this transfer includes every inert row in the terminal interval. It does not cross cutoffs related by a fixed power or compute the old Gaussian error.
