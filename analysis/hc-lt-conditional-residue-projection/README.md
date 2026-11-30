**上一轮的全切片中心化目标 (5) 不成立。** 在 \(10,14\bmod24\) 上，只加入 \(n\bmod7\) 的真实条件均值，就能证明异值标签对的中心化和有严格正的 \((\log X)^3\) 下界。模 \(7\) 和模 \(11\) 还产生一个严格正的混合投影项。正确的下一步是估计扣除联合条件均值后的剩余相关。

### 真实布尔投影给出的下界

记 \(L=\log X\)，\(K\) 为 Landau–Ramanujan 常数，\(\alpha=K/(\log3\log5)\)。在 \([X,2X]\cap\{n\equiv r\bmod24\}\) 上取实际均匀平均 \(\mathbb E_r\)，保留完整 \(\mathcal H_X\) 及标签重数。令 \(f_\lambda(n)=b(n-h_\lambda)\)，\(R_X=\sum_\lambda f_\lambda\)。这两个切片上，移动截断的零事件逐点等于 \(R_X=0\)。 [#1071 的窗口和核心定义](https://github.com/Samsen879/a303656/pull/1071)

设 \(P_Q\) 为按实际样本纤维计算的模 \(Q\) 条件期望。所得下界为
\[
\liminf_{X\to\infty}\frac{1}{\alpha^2L^3}
 \sum_{h_\lambda\ne h_{\lambda'}}
 \operatorname{Cov}_r(f_\lambda,f_{\lambda'})
\ \ge\
\begin{cases}
29/23814,&r=10,\\
43/23814,&r=14.
\end{cases}
\tag{1}
\]
求和按有序标签对计。证明只用真实布尔函数的**首矩**。没有使用两平方对相关渐近。

对有限惯性素数集 \(S\subset\{7,11,19,\ldots\}\)，令 \(M=\prod_{p\in S}p\)。取同一对指数 \(c,d\) 在共同完整周期上均匀遍历。可取两个轴均为 \(T=\operatorname{lcm}(2,(p-1)_{p\in S})\)。使用最终周期值 \(h=3^c+5^d\)，其中模 \(3\) 的 \(3^c\) 取稳定值 \(0\)。写
\[
\beta_8=(1,2,2,0,1,2,0,0),\qquad
\beta_p(x)=1+\frac1p-\mathbf1_{p\mid x}\quad(p\equiv3\bmod4).
\]
设 \(w_r(c,d)=\beta_8(r-h)\beta_3(r-h)\)。固定 \(S\) 时，真实首矩给出在全部 \(M\) 个目标类上一致的极限
\[
\frac{P_{24M}R_X(n)}{\alpha L^{3/2}}
=F_{r,S}(n\bmod M)+o_S(1),\qquad
F_{r,S}(t)=\mathbb E_{c,d}\!\left[
 w_r(c,d)\prod_{p\in S}\beta_p(t-h)\right].
\tag{2}
\]
这里 \(\beta_p\) 来自固定模两平方首项。惯性素数整除的质量占 \(p^{-2}\)，因为 \(b(m)=1,\ p\mid m\) 蕴含 \(p^2\mid m\)，且可除去 \(p^2\)。单位质量在 \(p-1\) 个单位类中等分。二进因子由 \(b(2m)=b(m)\) 和奇两平方数为 \(1\bmod4\) 得到。联合单位类的等分用固定级数的特征标分解，非单位类用上述精确除法和减法归约。实际端点 \(X-h,2X-h\) 均与 \(X\) 同阶，差为 \(X\)。完整标签族与指数矩形只差 \(O(L)\) 条，固定周期中每个相位的计数误差也是 \(O_S(L)\)，故这些项不改变 (2)。 [Balog–Wooley 的固定级数计数](https://doi.org/10.4153/CJM-2000-029-6)

两切片的 \(F_{r,\varnothing}\) 均为 \(13/12\)。在 \(S=\{7\}\) 时，按 \(t=0\)、非零平方、非平方排列，实际原生周期给出
\[
\begin{array}{c|ccc|c}
r&0&\text{非零平方}&\text{非平方}&
\mathbb E_t(F_{r,\{7\}}-13/12)^2\\\hline
10&71/63&263/252&419/378&29/23814\\
14&83/84&845/756&817/756&43/23814
\end{array}
\]
因此全窗方差至少有表中所列的投影能量。等值有序标签对仅 \(O(L^3)\) 个，因为给定 \(h,d\) 至多有一个 \(c\)。每对的布尔命中率至多 \(O(L^{-1/2})\)，故等值部分只贡献 \(O(L^{5/2})\)。这就证明了 (1)。

### 共享相位的精确配对平均

固定一个模 \(p\) 的目标坐标，精确二点核为
\[
\mathbb E_{t\bmod p}\beta_p(t-h)\beta_p(t-h')
 =1+\frac{p\mathbf1_{p\mid h-h'}-1}{p^2}.
\]
所以对任意有限 \(S\)，
\[
\|F_{r,S}\|_2^2
=\mathbb E_{\lambda,\lambda'}w_r(\lambda)w_r(\lambda')
 \prod_{p\in S}\left(1+\frac{p\mathbf1_{p\mid h-h'}-1}{p^2}\right).
\tag{3}
\]
乘积来自**目标**坐标的 CRT。指数仍共享同一周期。Nowak 上界的有限素数乘子也可在同一矩形精确平均。将 \(\prod_{p\in S}(1+2\mathbf1_{p\mid h-h'}/p)\) 展开后，每个除子 \(d\mid M\) 的项是 \(2^{\omega(d)}/d\) 乘以加权标签碰撞 \(h\equiv h'\bmod d\)。这两种局部核各有用途。式 (3) 精确计算真实首矩投影的平方，Nowak 乘子用于上界真实两点计数。

联合模 \(7\cdot11\) 的纯混合能量
\[
\big\|F_{r,\{7,11\}}-F_{r,\{7\}}-F_{r,\{11\}}+13/12\big\|_2^2
\]
在两切片上分别为 \(29/20010375\) 和 \(43/20010375\)。因此分别扣除两个单素数条件均值后，仍留下一个可证的主阶投影。

这个障碍适用于**任何固定模 \(Q\)**，其中 \(24\mid Q\)。取任意遗漏的惯性素数 \(p\ge7\)，\(p\nmid Q\)。在 \((p-1)^2=N\) 个指数地址上，将每个权乘以 \(3\)，按 \(h\bmod p\) 归入整数箱 \(C_i\)。有 \(\sum_i C_i=13N/4\)，而 \(p\nmid13N/4\)。因此箱重不可能均匀。若 \(t\) 是 \(13N/4\bmod p\) 的最小非负代表，则
\[
\|F_{r,\{p\}}-13/12\|_2^2
 \ge \frac{t(p-t)}{9N^2p^2}>0.
\tag{4}
\]
这个最小值由整数箱重相差至多 \(1\) 时取得。再细分到 \(Qp\)，CRT 下新模 \(p\) 的零均值函数与模 \(Q\) 的函数在固定模极限中正交。于是 (4) 也下界 \(\liminf_X\|(I-P_Q)R_X\|_2^2/(\alpha^2L^3)\)。这说明固定条件化只能移除已读到的主项。

平方自由投影本身还有一个统一尾界。若 \(S_Y\) 包含到 \(Y\) 的全部惯性素数 \(p\ge7\)，则
\[
0\le\sup_{S\supset S_Y}
 \left(\|F_{r,S}\|_2^2-\|F_{r,S_Y}\|_2^2\right)
 \ll \frac{(\log\log Y)^2}{\log Y}.
\tag{5}
\]
证明是绝对展开 (3) 的新增因子。共同碰撞除子 \(d\) 的平均至多 \(O(1/\operatorname{ord}_d(3))\)，因为固定另外三个指数后，剩下一个 \(c\) 只有一个阶数类可命中。另外一部分因子由 \(\sum_e e^{-2}\) 支付。若大素数落在碰撞除子上，则 \(\operatorname{ord}_d(3)\gg\log Y\)。阶至多 \(T\) 的所有 \(d\) 都整除 \(\prod_{j\le T}(3^j-1)\)，其平方自由倒数和至多 \(O((\log(2T))^2)\)。按阶的二进区间求和给出 (5)。若大素数只落在平方倒数因子中，尾为 \(O(Y^{-1})\)。式 (5) 控制的是先取固定模整数极限后的投影能量。

### Nowak 的统一性与剩余量词

独立核对了 Nowak 的 Lemma 1 和 (4.3)–(4.8)。对 \(m,m+\Delta\)，\(\Delta\ne0\)，可直接删掉 \(p\mid\Delta\) 的惯性素数。其余素数模 \(p^2\) 的两组 \(v_p=1\) 禁类互斥，共 \(2(p-1)\) 类。取筛参数 \(\sqrt Z\)，筛分母乘以 \(\prod_{p\mid\Delta,\ p\equiv3(4)}(1+2/p)\) 后，下界是一个与 \(\Delta\) 无关、量级为 \(\log Z\) 的正和。这就给出统一的 \(O(Z/\log Z)\) 乘该因子的上界，起效阈值也与 \(\Delta\) 无关。若直接在固定进程 \(n=a+Qj\) 上筛，行列式变成 \(Q(h-h')\)，须把 \(p\mid Q\) 另计入固定成本。该上界没有给出扣除首矩投影所需的有符号误差。 [Nowak 原文](https://doiserbia.nb.rs/img/doi/0350-1302/2005/0350-13020591071N.pdf)

实际窗上应使用恒等式
\[
\operatorname{Var}_r R_X
=\operatorname{Var}_r(P_QR_X)
 +\sum_{\lambda,\lambda'}
   \left\langle(I-P_Q)f_\lambda,(I-P_Q)f_{\lambda'}\right\rangle_r.
\]
第一项可用上述方法计算。第二项仍是关键布尔估计。具体而言，令 \(Z_X=R_X/(\alpha L^{3/2})\)，对任意 \(\eta>0\) 有
\[
\mathbb P_r(R_X=0)
\le \mathbb P_r(P_QZ_X<\eta)
 +\eta^{-2}\|(I-P_Q)Z_X\|_2^2.
\]
若沿一条嵌套模数链，先对固定 \(Q_j\) 取 \(X\to\infty\) 的上极限，再令 \(j\to\infty\)，第二项的剩余能量趋零，并且条件均值的近零质量随 \(\eta\downarrow0\) 趋零，就能得到所求的 \(o(X)\) 零事件。式 (5) 只支付平方自由局部投影的尾部；它没有支付该真实正交剩余或条件均值的近零质量。



`python3 -I -S -B replay.py` verifies the exact rational profiles and the finite-window conditional-variance identity.
