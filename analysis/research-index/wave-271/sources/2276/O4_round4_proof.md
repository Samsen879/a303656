# A303656 / O4 第四轮：原模 216、真实差 24 的 Boolean 窗口入口

研究日期：2026-12-01。项目基线：`main 21ca85cc4eb2058ea165ceedabeb60425532a54d`。

本文给出可逐步审计的无条件证明稿。外部输入是已发表的谱隙、预迹公式及短区间乘法函数上界；各自的适用范围和本题所需的一致性在下文列明。有限程序校验不代替这些分析证明。

## 1. 结论、量词与未解决的问题

记

\[
r(n)=\#\{(u,v)\in\mathbb Z^2:u^2+v^2=n\},\qquad
b(n)=\mathbf1_{\{r(n)>0\}}.
\]

以下记 $r_0(n)=r(n)/4$。对 $\alpha\in\{73,181\}$，定义实际整数计数

\[
B_\alpha(Z,H)=\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha\ (216)}}b(m)b(m+24).
\]

**主定理（统一窗口形式）。** 存在绝对常数 $F_0>1,X_0>1,c_*>0$，使得对所有实数 $X\ge X_0$、所有实数 $Z,H$ 满足

\[
X/3\le Z\le X,\qquad F_0X^{2/3}\le H\le X,
\]

以及两个原相位各自，都有

\[
\boxed{\displaystyle
B_\alpha(Z,H)\ge c_*\,
\frac{H\log(H/X^{2/3})}{(\log X)^2}.}
\tag{1}
\]

常数同时独立于 $X,Z,H,\alpha$。本文没有计算可执行的数值 $F_0,X_0,c_*$。所有对数均为自然对数。

**正阶推论，保持原来的每窗口量词。** 对每个固定 $2/3<\theta\le1$，令 $e=\theta-2/3$，取

\[
X_\theta=\max\{X_0,F_0^{1/e}\}.
\]

则对所有实数 $X\ge X_\theta$、所有 $X/3\le Z\le X$、所有 $X^\theta\le H\le X$，以及各 $\alpha\in\{73,181\}$，

\[
\boxed{B_\alpha(Z,H)\ge c_*e\,H/\log X.}\tag{2}
\]

所以，例如 $\theta=3/4<5/6$ 已包含在内；实际上任意固定 $\theta>2/3$ 都成立。这里没有“几乎所有窗口”、平均起点或剔除异常集合。

**临界尺度的较弱密度。** 对每个固定 $q\in(1,2]$，设

\[
E(q)=\frac{2^q-2}{q-1}.
\]

同一方法给出常数 $c_q>0$，在主定理的全部窗口上有

\[
B_\alpha(Z,H)\ge c_q H\,
\frac{[\log(H/X^{2/3})]^{E(q)-1}}{(\log X)^{E(q)}}.\tag{3}
\]

因为 $E(q)\downarrow2\log2\simeq1.38629436$ 当 $q\downarrow1$，在固定充分大的常数倍 $X^{2/3}$ 长度上，可得任意指数 $2\log2+\varepsilon$ 的对数损失下界。它不是 $H/\log X$ 正阶。

统一的 $q\in[1,2]$ 矩常数还允许令 $q$ 随 $X$ 优化，得到固定充分大 $F=H/X^{2/3}$ 时
$B_\alpha\gg_F H(\log X)^{-2\log2}\exp[-C\sqrt{\log\log X}]$；完整推导见 optimized_critical_moment.md。另有直接构造实际矩阵的每窗口弱密度
$B_\alpha\gg_\varepsilon H^2/X^{1+\varepsilon}$，适用于 $X\ge10^{18}$、$10^9\sqrt X\le H\le X$；其完全不同的证明见 primitive_row_lower_bound.md。这两个附加结论均不改变下段所说的正阶限制。

**没有证明：** 在任何一个固定常数倍 $C X^{2/3}$ 长度上达到 $H/\log X$ 正阶；尤其没有证明前系数为 1 的该结论。也没有证明任何固定 $\theta<2/3$ 的正阶结论，或原 Boolean 的尖锐中心、尖锐相关常数。附录中的反控均明确限定为某种推断或估计方法的障碍，不冒充这些未解决命题的整数反例。

## 2. 冻结对象与实际 determinant

本轮读取了 #2213 的入口证明及算术核验，按其冻结基线继续。引用的 #2213 文件版本是提交
`0e9708b0e1e5885cc0a58de3d9f79d9f5b70014c`，其 base 为题给冻结 main。没有把后续浮动 main 当作基线。

对每个实际表示

\[
m=u^2+v^2,\qquad m+24=x^2+y^2,
\]

作整数矩阵

\[
M=\begin{pmatrix}x+u&y+v\\v-y&x-u\end{pmatrix}.
\]

逐项展开给出精确等式

\[
\det M=24,\qquad \|M\|_F^2=4m+48.\tag{4}
\]

反向公式为

\[
u=(M_{11}-M_{22})/2,\quad v=(M_{12}+M_{21})/2,\quad
x=(M_{11}+M_{22})/2,\quad y=(M_{12}-M_{21})/2.
\]

所需整性恰为 $M_{11}\equiv M_{22}\pmod2$、$M_{12}\equiv M_{21}\pmod2$。因此这是实际整数表示与实际 determinant-24 矩阵之间的双射。

每个这样的矩阵有唯一分解 $M=\gamma H$，其中 $\gamma\in\mathrm{SL}_2(\mathbb Z)$，而

\[
H=\begin{pmatrix}a&b\\0&d\end{pmatrix},\qquad
ad=24,\quad a,d>0,\quad0\le b<d.
\]

共有 $\sum_{d\mid24}d=60$ 个 $H$，包括所有非本原矩阵的轨道。把 $H$ 除以 $\sqrt{24}$ 不改变其分式线性作用。双曲距离满足

\[
2\cosh d_{\mathbb H}(i,\gamma H i)
=\|\gamma H\|_F^2/24=m/6+2.\tag{5}
\]

所以高度 $m\le Y$ 对应 $T=Y/6+2$ 的双曲圆，面积**恰好**为 $\pi(T-2)=\pi Y/6$。没有将 determinant 方程改成同余条件。

## 3. 随模数一致的带权计数引理

以下 $\lambda\ge1$ 只含 $p\equiv1\pmod4$ 的素因子。定义乘法函数

\[
G_0(p^a)=\frac{2(a+1-a/p)}{p^a(1+1/p)}.
\]

**引理 A。** 存在绝对常数，使得当

\[
Y\ge2592\cdot216^3\lambda^4
\]

且 $Y$ 超过一个绝对常数时，两个相位均满足

\[
\begin{aligned}
W_{\lambda,\alpha}(Y)
&:=\sum_{\substack{0<m\le Y\\m\equiv\alpha\ (216)\\\lambda\mid m(m+24)}}r(m)r(m+24)\\
&=\frac8{27}Y G_0(\lambda)
+O\!\left(\lambda^{1/3}\tau(\lambda)^{4/3}Y^{2/3}
+\lambda\tau(\lambda)Y^{39/64}\log(2Y)\right).
\end{aligned}\tag{6}
\]

隐含常数独立于模数、相位和高度。下面给出一致性的证明；仅引用某个固定模数的 $O_\lambda(Y^{2/3})$ 不足以得到本结论。

### 3.1 精确局部计数与 SL/PSL 因子

取 $q=216\lambda$、$I=|\mathrm{SL}_2(\mathbb Z/q\mathbb Z)|$，并令 $\Lambda$ 是主同余群在 $G=\mathrm{PSL}_2(\mathbb Z)$ 中的像。于是

\[
[G:\Lambda]=I/2,\qquad \operatorname{vol}(\Lambda\backslash\mathbb H)=\pi I/6.
\]

因为 $4\mid q$，在反向公式的奇偶子格上 $m\bmod q$ 由 $M\bmod q$ 确定：一个坐标改变 $q/2$ 的整数倍，其平方改变 $q$ 的整数倍。对每个 $H$，原相位及 $\lambda\mid m(m+24)$ 选择若干不同的投影同余类 $\Lambda\sigma$，记其集合为 $S_H$、大小为 $K_H$，并令 $K=\sum_HK_H$。

原整数矩阵的正负号仍是两个不同矩阵。因此实际带权计数是对应 PSL 计数的 **2 倍**，而不是直接等于它。

局部计数给出精确等式

\[
2K=I\kappa_\lambda,\qquad
\kappa_\lambda=\frac8{27}G_0(\lambda).\tag{7}
\]

模 $8,27$ 的手算证书如下（完整推导见 `local_density_handproof.md`）：

| H 的数量 | 模 8 成功的 SL 类数，各相位 | 模 27 成功类数 |
|---:|---:|---:|
| 36 | 0 | 972 |
| 16 | 64 | 972 |
| 8 | 128 | 972 |

因此总数为 $(16\cdot64+8\cdot128)972=1,990,656$，除以 $384\cdot17496=6,718,464$ 得 $8/27$。这个计算也分别由模 $8\times27$ 和 $32\times27$ 的独立整数程序复验。

在 split 素数 $p$ 处，$H$ 可逆；零范数的解数为 $p^a(a+1-a/p)$，单位范数的解数为 $p^a(1-1/p)$。条件 $p^a\mid m(m+24)$ 分成不交的 $m=0$ 和 $m=-24$ 两支，因此比例正好是 $G_0(p^a)$。特别地

\[
1/\lambda\le G_0(\lambda)\le\tau(\lambda)^2/\lambda.\tag{8}
\]

CRT 在这里仅识别同余类；实际高度的计数由下一步谱论完成。

### 3.2 选中同余类的整体 Gram 界

对谱参数上限 $L\ge1$，取半径 $r=c/L$ 的非负、径向递减、光滑、总质量为 1 的小核 $f_r$，令 $\ell_r=f_r*f_r$。它的支撑半径至多 $2r$、上确界 $O(L^2)$，谱变换为 $h_r(t)^2\ge0$。通过把 $f_r$ 写成小圆盘的正混合，可得在实 $|t|\le L$ 以及全部虚谱参数上 $h_r(t)^2\gg1$。光滑性使预迹公式的使用不依赖于尚待证明的局部 Weyl 界。

固定 $H$，令 $w=Hi$、$S=S_H$、$k=K_H$。对每个 $\rho\in S$，映射

\[
(\eta,\sigma)\longmapsto\rho^{-1}\eta\sigma,
\qquad \eta\in\Lambda,\ \sigma\in S
\]

是到 $G$ 的单射。这是**群元素**的单射，稳定子不会造成遗漏。因此

\[
\sum_{\sigma\in S}\sum_{\eta\in\Lambda}
\ell_r(d(\rho w,\eta\sigma w))
\le\sum_{g\in G}\ell_r(d(w,gw))\ll L^2.
\]

最后一个常数对 60 个固定 $w=Hi$ 一致。对 $\rho$ 求和并用完整预迹公式（包括所有 cusp 的 Eisenstein 连续谱）得到

\[
\sum_{|t_j|\le L}\left|\sum_{\sigma\in S}u_j(\sigma w)\right|^2
+\text{相应连续谱质量}\ll kL^2.\tag{9}
\]

同一方法在 $i$ 给出 $O(L^2)$ 的单点质量。Cauchy–Schwarz 因而把任一 dyadic 谱带的绝对交叉质量控制为 $O(\sqrt{k}L^2)$，不是逐同余类相加的 $O(kL^2)$。

这里调用的是完整的两点预迹公式；可对照 Iwaniec 的 Theorem 7.4、(7.17)，以及 Petridis–Risager §4 对该公式的说明。Petridis–Risager 的 Proposition 4.1 本身是其积分特化，不被误当作完整两点陈述。主同余群没有非恒定残谱；恒定函数单独取出，阈值 $t=0$ 列入有界实谱。

### 3.3 两侧平滑、低谱与一致误差

把半径 $R=\operatorname{arcosh}(T/2)$ 的闭圆盘，夹在半径 $R\pm\delta$ 与归一小圆盘卷积之间。这里 $0<\delta\le1/4$，先得到各个锐端点的估计，最后才相减。

Petridis–Risager 的圆盘变换公式给出高实谱包络

\[
|h^\pm(t)|\ll T^{1/2}|t|^{-3/2}
\min\{1,(\delta|t|)^{-3/2}\},\qquad |t|\ge1.
\]

结合 (9) 并对 60 个 $H$ 求和，非恒定高谱为 $O(\sqrt K T^{1/2}\delta^{-1/2})$。恒定项的边界代价为 $O(KT\delta/I)$。

主同余群的 Kim–Sarnak 谱隙为 $\lambda_1\ge975/4096$，故非恒定虚谱参数满足 $\operatorname{Im}t\le7/64$。其圆盘变换直接从积分式得 $O(T^{39/64}\log(2T))$，这个写法在参数趋于 0 时仍一致。连续谱和小实谱已包含在 (9)，没有丢掉随 level 增加的 cusp。于是总误差是

\[
O\left(KT\delta/I+\sqrt K T^{1/2}\delta^{-1/2}
+\sqrt K T^{39/64}\log(2T)\right).\tag{10}
\]

取 $\delta=(I^2/(KT))^{1/3}$。条件 $I^2\le KT/64$ 确保 $\delta\le1/4$。由 (7)、(8) 和 $I\le(216\lambda)^3$，上述 $Y\gg\lambda^4$ 的明确 gate 足够。代回 (10) 正好得到 (6)。恒定项由圆面积、协体积和 SL 的 2 倍给出 $(8/27)YG_0(\lambda)$。

**两个实际端点。** 对 $X/3\le Z\le X,0<H\le X$，分别在 $Z+H$、$Z$ 使用 (6)，再相减。若 $X\ge7776\cdot216^3\lambda^4$，得到完全相同的窗口误差，以 $X$ 代替 $Y$，主项为 $(8/27)HG_0(\lambda)$。两个锐估计可以使用不同的最优平滑宽度；它们在相减之前已经去掉了平滑。

## 4. 一个显式、有界的下 Brun 权

**引理 B。** 对所有充分大的 $v$，存在整数权 $\rho(d)$，仅支撑在 split 素数不超过 $v$ 的平方自由 $d\le v^{29}$，满足

\[
|\rho(d)|\le1,\qquad
\sum_{d\mid M}\rho(d)\le\mathbf1_{\{M\text{ 无 split 素因子}\le v\}},\quad M\ge1,
\tag{11}
\]

以及

\[
\sum_d\rho(d)\frac{2^{\omega(d)}}d\ge\frac1{4\log v}.\tag{12}
\]

这里仅筛权的支撑 $d$ 是平方自由；主证明不要求实际 $m,m+24$ 的 split 部分平方自由。

构造如下。把素数分到

\[
P_j=\{p\equiv1(4):v^{2^{-j-1}}<p\le v^{2^{-j}}\},\quad k_j=6+j.
\]

设 $e_r$ 是该箱变量的 $r$ 阶初等对称多项式，$U_j=\sum_{r\le2k_j}(-1)^r e_r$、$V_j=e_{2k_j+1}$。取

\[
\mathcal L=\prod_jU_j-\sum_j V_j\prod_{i\ne j}U_i.
\]

各项支撑不重叠，系数只能是 $0,\pm1$，且

\[
\log_v d\le\sum_{j\ge0}2(6+j)2^{-j}+1=29.
\]

把变量置为 $\mathbf1_{p\mid M}$，Bonferroni 恒等式与乘积不等式直接证明 (11)。

把变量置为 $g(p)=2/p$。Rosser–Schoenfeld 的 $\pi(t)<1.25506t/\log t$ 给每一箱 $\sum g(p)<3$。于是 $U_j(g)\ge\prod_{p\in P_j}(1-g(p))\ge e^{-5}$，且

\[
\sum_j V_j(g)/U_j(g)
<\frac{1594323}{24527360}<\frac12.
\]

故 $\mathcal L(g)\ge\tfrac12\prod_{p\le v,p\equiv1(4)}(1-2/p)$。固定模 4 的 Mertens 定理给该乘积 $\sim C_W/\log v$，其中

\[
C_W=\pi e^{-\gamma}\prod_{p\equiv1(4)}\left(1-\frac2{p(p-1)}\right)>\frac{19}{16}>1.
\]

例如，乘积 $>19/24$ 来自 $\sum 2/[p(p-1)]<\pi^2/48<5/24$，而 $\gamma<\log2$。这证明充分大的 $v$ 上的 (12)。完整有理数界见 `bounded_brun_proof.md`。

## 5. 新的物理转换：正权支撑加矩估计

这是主证明相对于平方自由截断路线的简化。令

\[
y_0(p)=\frac{p+1}{2p-1},\qquad
c_p=1-y_0(p)=\frac{p-2}{2p-1}.
\]

对 split $p\ge5$，有 $1/2<y_0(p)<1$，以及精确恒等式

\[
y_0(p)G_0(p)=2/p.\tag{13}
\]

取 $D=v^{29}$、$y_0(d)=\prod_{p\mid d}y_0(p)$，设

\[
w_0(N)=\sum_{d\mid N}\rho(d)y_0(d),\qquad
P_v(N)=\prod_{\substack{p\le v,p\equiv1(4)\\p\mid N}}c_p.
\]

对固定整数 $N$，在它的小 split 素因子集合上，以概率 $y_0(p)$ 独立选取每个素数，将 (11) 对所得有限集合取期望，得到

\[
w_0(N)\le P_v(N).\tag{14}
\]

这只是有限多线性多项式的证明，不假设实际整数的素因子独立。尤其 $w_0$ 可以为负，(14) 仍逐点成立。

现在定义正乘法权

\[
h_v(n)=r_0(n)\prod_{\substack{p\le v,p\equiv1(4)\\p\mid n}}c_p.
\tag{15}
\]

它的支撑**恰好**是 $b(n)=1$。因为 split 素数不能整除 24，它不能同时整除 $m,m+24$，所以

\[
16h_v(m)h_v(m+24)=r(m)r(m+24)P_v(m(m+24))
\ge r(m)r(m+24)w_0(m(m+24)).\tag{16}
\]

所有 split 素数的高次幂都保留了。例如对 $p\le v,p\equiv1(4)$，

\[
h_v(p^a)=(a+1)c_p\quad(a\ge1),
\]

而不是把 $a\ge2$ 的整数删除。这也解释了为什么这里没有遗留的平方因子尾项。

### 5.1 Nair–Tenenbaum 的一致矩上界

**引理 C。** 存在绝对 $C>0$，对所有充分大的 $X$、$X/3\le Z\le X$、$X^{1/2}\le H\le X$、$5\le v\le X^{1/4}$ 和全部 $1\le q\le2$，都有

\[
\sum_{Z<m\le Z+H}[h_v(m)h_v(m+24)]^q
\le C H\frac{(\log X)^{2^q-2}}{(\log v)^{2^q-1}}.\tag{17}
\]

常数甚至可在 $q\in[1,2]$ 上统一。这里只需上界，因此求和可以包含全部整数，而不施加模 216 条件。

**适用条件核对。** 使用 Nair–Tenenbaum, *Acta Math.* 180 (1998), Theorem 1，取 $Q_1(t)=t,Q_2(t)=t+24$。积多项式无固定素因子，次数 2，平方自由部分的判别式 $24^2=576$ 固定。取该定理参数 $\varepsilon=1/64,\delta=1$，它要求 $y\ge x^{1/4}$。把原区间等分四段即可同时满足 $y\le x$；所有起点仍 $\asymp X$。

函数 $F(n_1,n_2)=h_v(n_1)^qh_v(n_2)^q$ 在该定理要求的 $M_2(4,B,1/192)$ 类中，且 $B$ 与 $v,q$ 无关：因为 $0\le h_v(n)\le r_0(n)\le\tau(n)$，并且函数在互素参数下乘法。

**Euler 上界核对。** 对 $p\nmid6$，该定理的互素参数条件给局部因子

\[
\left(1-\frac2p\right)
\left(1+2\sum_{a\ge1}\frac{h_v(p^a)^q}{p^a}\right).
\]

高次幂部分统一为 $O(p^{-2})$。一次项分别是：inert 素数为 0；small split 为 $[2c_p]^q\le1$；large split 为 $2^q$。所以对数上界为

\[
-2\sum_{p\le x,p\equiv3(4)}\frac1p
+(2^{q+1}-2)\sum_{v<p\le x,p\equiv1(4)}\frac1p+O(1).
\]

固定模 4 的 Mertens 公式把它变成

\[
(2^q-2)\log\log x-(2^q-1)\log\log v+O(1),
\]

即 (17)。坏素数 2、3 只影响固定常数；inert 偶次幂没有被丢掉。完整细节见 `positive_moment_lemma.md`。

## 6. 统一付款：证明主定理

令

\[
F=H/X^{2/3},\qquad D=F^{3/8},\qquad v=D^{1/29}=F^{3/232}.
\tag{18}
\]

因为 $H\le X$，有 $F\le X^{1/3}$、$D\le X^{1/8}$、$v\le X^{1/232}$。故引理 A 对每个 $d\le D$ 在两个端点的 level gate 都在一个绝对 $X_0$ 后成立。

展开有限筛权，没有无穷 Möbius 尾项。由 (6)、(12)、(13)，

\[
\begin{aligned}
S_0&:=\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha(216)}}
r(m)r(m+24)w_0(m(m+24))\\
&\ge\frac{2H}{27\log v}-E_{\rm high}-E_{\rm low}.
\end{aligned}\tag{19}
\]

利用固定的除数界 $\tau(d)^{4/3}\le19d^{1/3}$ 和 $\tau(d)\le9d^{1/4}$，得到具有绝对常数的误差。后一界可逐素数证明：对 $p\ge17$ 用 $(a+1)^4\le16^a$；对 $p=2,3,5,7,11,13$，$(a+1)^4/p^a$ 的最大值分别在 $a=5,3,2,1,1,1$，这些最大值的乘积小于 $9^4$。前一界再用 $9^4<19^3$。所以

\[
E_{\rm high}\ll X^{2/3}D^{5/3}=HF^{-3/8},\tag{20}
\]

\[
E_{\rm low}\ll X^{39/64}\log(2X)D^{9/4}
=H X^{-11/192}\log(2X)F^{-5/32}.\tag{21}
\]

先选绝对 $F_0$ 足够大，使 $v\ge v_0$ 且 $F^{-3/8}\log F$ 对所有 $F\ge F_0$ 足够小。再选绝对 $X_0$ 足够大，并可取 $X_0\ge\max(F_0^3,150)$。注意

\[
\sup_{F\ge1}(\log F)F^{-5/32}=32/(5e),
\]

故 (21) 相对于 $H/\log v$ 的小量是**对全部允许的 $H$ 一致**的。可使两误差之和至多 $H/(27\log v)$，于是

\[
S_0\ge H/(27\log v),\qquad
T_v:=\sum_{\substack{Z<m\le Z+H\\m\equiv\alpha(216)}}h_v(m)h_v(m+24)
\ge H/(432\log v).\tag{22}
\]

最后，正权的支撑恰为实际 Boolean 对。对这个有限实际整数集合使用 Cauchy–Schwarz 和 (17) 的 $q=2$ 情形：

\[
T_v^2\le B_\alpha(Z,H)
\sum_{Z<m\le Z+H}[h_v(m)h_v(m+24)]^2.
\]

因此

\[
B_\alpha(Z,H)\ge
\frac1{432^2C}\frac{H\log v}{(\log X)^2}
=\frac3{232\cdot432^2C}\frac{H\log F}{(\log X)^2}.
\]

取 $c_*=3/(232\cdot432^2C)>0$，即证明 (1)。这里 $C$ 是引理 C 的统一常数；没有把带权计数称为 Boolean 计数。

一般的 Hölder 不等式为 $T_v^q\le B_\alpha^{q-1}M_q$，结合 (17)、(22) 得 (3)。所有依赖和量词均已在引理中固定。

## 7. 原生 n 窗口的回译

固定任意满足

\[
c\text{ 为偶数},\quad c\ge4,\quad2\sqrt X\le3^c\le X/2
\]

的整数 $c$，置 $s=3^c+1,t=3^c+25$。令 $m=n-t$，则 $n-s=m+24$。由于 $3^c\equiv81\pmod{216}$，

| 原 $n\bmod216$ | $m=n-t\bmod216$ |
|---:|---:|
| 71 | 181 |
| 179 | 73 |

而 $n\in(X,X+H]$ 对应 $m\in(Z,Z+H]$、$Z=X-t\in[X/3,X]$，后者在 $X\ge150$ 时由 $3^c\le X/2$ 保证。因此 (1)–(3) 对所有这些 $c$ 同时适用，不需对 $c$ 平均。

这仍只证明所列两个原相位与两种 $5^d$ 选择的 O4 入口，不是完整 A303656 全体整数表示定理。

## 8. 实际整数、有限复验与边界

例取 $X=10^8,c=10,s=59050,t=59074,H=215444=\lceil X^{2/3}\rceil$。以下都是直接平方恒等式：

| 原相位 | $n$ | $n-s=m+24$ | $n-t=m$ |
|---:|---:|---|---|
|71|100000511| $969^2+9950^2=99941461$ | $2114^2+9771^2=99941437$ |
|179|100001051| $5720^2+8199^2=99942001$ | $1029^2+9944^2=99941977$ |

这些例子没有被用来证明任意尺度的渐近定理。

另有两个专门检查高次幂与非本原矩阵的实际例子：

- $m=15625=35^2+120^2=5^6$，$m+24=68^2+105^2$，$m\equiv73\pmod{216}$，对应 $M=\bigl(\begin{smallmatrix}103&225\\15&33\end{smallmatrix}\bigr)$。
- $m=218125=125^2+450^2=5^4\cdot349$，$m+24=257^2+390^2$，$m\equiv181\pmod{216}$，对应 $M=\bigl(\begin{smallmatrix}382&840\\60&132\end{smallmatrix}\bigr)$，矩阵 content 为 2。

两矩阵 determinant 均为 24。旧平方自由筛会丢弃这些点；新权在这些点严格为正。正权有时大于 1，因此最终的 Cauchy–Schwarz / Hölder 支撑转换是必需步骤。

独立有限复验包括：实际 determinant 枚举与四个表示坐标枚举逐 $m\le20000$ 一致；模 $8\times27$ 与 $32\times27$ 的不同实现得到相同局部常数；两种独立平方和判定对截至 $2\cdot10^8$ 的原相位序列共 1,851,852 个标志逐项一致。具体覆盖、整数计数及运行方式写在复验包说明中。

最短入口程序 `verify_o4.py` 只使用 Python 标准库，重做核心有限局部证书、筛参数恒等式和实际整数例子。它不声称以有限测试证明谱隙、Nair–Tenenbaum 定理或渐近量词。

## 9. 下一步

1. 对本统一证明作一次独立数学审稿，重点只需检查三处：选中同余类的 Gram 一致性；Nair–Tenenbaum 的函数类、坏素数及 uniform $v$；(20)、(21) 的全部窗口付款。无需重做大规模有限扫描来“验证渐近”。
2. 若目标继续是 $H=X^{2/3}$ 的 $H/\log X$，必须增加新的信息。只调节平滑宽度、丢弃径向相位后求绝对谱和、或仅核对固定阶素因子矩，均有附录所列障碍。
3. 最直接的下一步是固定一个小 $\beta>0$，取 $v=X^\beta,D=v^{29}$，对实际合并余项

\[
\mathcal R_\beta=\sum_{d\le D}\rho_v(d)y_0(d)
\left(W_d(Z,Z+H)-\frac8{27}HG_0(d)\right)
\]

证明统一的单侧下界 $\mathcal R_\beta\ge-H/(27\beta\log X)$，覆盖两个相位、全部 $X/3\le Z\le X$ 与 $X^{2/3}\le H\le X$。这个尚未证明的门若成立，现有正权二阶矩立即给 $B_\alpha\ge\beta H/(432^2C\log X)$。不必先证明每一个 $W_d$ 的更强渐近，也不必要求双侧小量。附录给出完整的条件推论及其他路线的限定障碍。

## 10. 公共数学来源及其确切作用

- Petridis–Risager, *Local average in hyperbolic lattice point counting*, Math. Z. 285 (2017), 1319–1344，§§4–5：完整预迹公式及圆盘变换。使用的是其工具公式，不把局部平均结论套成每点定理。<https://arxiv.org/pdf/1408.5743>
- Sarnak, *Spectra of Hyperbolic Surfaces*, 2003 Baltimore notes，低能谱部分：主同余群谱分解与 Kim–Sarnak $975/4096$ 谱隙。原始 Kim 论文的 AMS 页面本轮返回 403，因此不声称读到了其原 PDF；这里直接核对的是作者 Sarnak 的讲义陈述。<https://web.math.princeton.edu/sarnak/baltimore.pdf>
- Rosser–Schoenfeld (1962), *Approximate formulas for some functions of prime numbers*, (3.6)：显式素数计数上界，用于有界 Brun 箱。<https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf>
- Williams (1974), *Mertens' Theorem for Arithmetic Progressions*, Theorem 1：固定模 4 的素数乘积与调和和。<https://people.math.carleton.ca/~williams/papers/pdf/057.pdf>
- Nair–Tenenbaum (1998), *Short sums of certain arithmetic functions*, Acta Math. 180, 119–144，Theorem 1、定义 (16)：正乘法权的短区间矩上界，包含系数和判别式依赖。<https://tenenb.perso.math.cnrs.fr/PPP/ShortSums.pdf>
- 本项目 #2213 冻结入口：<https://github.com/Samsen879/a303656/blob/0e9708b0e1e5885cc0a58de3d9f79d9f5b70014c/analysis/native-gap24-boolean-long-window-entrance/long_window_entrance.md>

附录另核对了 2025/2026 的 Heegner 点结果；其不同基本判别式、固定 level 或平均量词不直接提供本题所需的统一端点改进。这里不宣称上述数学工具或整体路线在文献中具有首创性。
