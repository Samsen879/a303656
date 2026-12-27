# 长方形中所有短关系的秩与初阶

记 $A=(a,b)=(9^L,25^L)$。行 $F$ 指整式，称其精确若 $F(A)=0$，称高度为 $\ln\|F\|_1$，零行高度记为 $-\infty$。窗口 $d\times W$ 表示 $0\le i<d,\ 0\le j<W$ 的单项式 $X^iY^j$。以 $Y$ 指数作时间坐标。各秩在有理数域，除非另有说明。用以下参数
$$
 \ell=\ln L\ge10^6,\quad h=L^{.499},\quad d=\lceil L^{.746}\rceil,\quad
     10^{12}(d/h)\ell^6\le t=\ln D\le h/100,                     \tag{S1}
$$
$L,D$ 为正整数。譬如可取 $D=\lceil\exp(L^{.248})\rceil$。假设
$$
 \text{没有过 }A\text{ 的本原有理不可约整式 }C
     \text{ 满足 }\deg C\le1001L/h,\quad h_0(C)\le60L/d,          \tag{S2}
$$
$h_0(C)$ 为对数 Mahler 量。由 [GRAM_MULTIPLE (G3)](GRAM_MULTIPLE.md)，当有整数 $1\le v\le L^{.0005}$ 使 $\ln\gcd(a-1,b-1)\ge L/v$ 时 (S2) 成立。将在 (S1)–(S2) 下证
$$
 \begin{split}
 \mathcal F&=\{F\text{ 精确，在 }d\times D\text{ 内，高度}\le h\},\\
 \operatorname{rk}\{F(X,1):F\in\mathcal F\}&\ge d-20L/h,\\
 \min_{0\ne F\in\mathcal F}\operatorname{ord}_{(1,1)}F
             &\le5\sqrt{L/t}.                                    \tag{S3}
 \end{split}
$$
只读复核提出了短轴方法和商格上的 Jacobian 估计。以下按构造、延拓、商格分别证明。这里不涉及 targets、历史和投影命中数，特别没有把非零目标条件用于零目标。

## 1. 一张单根的精确矩阵（P-NTAIL-434 · PROVED）

在 (S1)–(S2) 下有一个 $d\times d$ 整多项式矩阵 $B(Y)$，每行对应高度 $\le h/8$ 的精确行，$Y$ 次数 $<W'$，其中
$$
 \ln W'\le6000(d/h)\ell^2,\quad
 0\ne P(Y)=\det B(Y),\qquad \ln\|P\|_1<2\ln b.                    \tag{S4}
$$
特别 $b$ 是 $P$ 的单根，且 $\ker B(b)$ 由 $(1,a,\ldots,a^{d-1})^\top$ 张成。

### 1.1 内表的公因子

取 $X,Y$ 次都 $<d/2$、高度 $\le h/16$ 的全部精确行，称为内表。对 $m=\lceil1000L/h\rceil$ 和 $m=\lfloor d/4\rfloor$ 各可取到非零精确行，次数 $\le m$，高度 $\le12L/m$。直接在总次 $\le m$ 的单项式上取 $0$ 至 $\lfloor e^{10L/m}\rfloor$ 的系数，取值数的对数至多 $2\ln(m+2)+10L/m+mL\ln25+\ln2<4mL$，系数表数对数大于 $5mL$。取两表的差，所给高度由 $2\ln(m+2)<2L/m$ 保证。这两行都在内表，后者高度 $\le60L/d$。

令 $\Gamma_0$ 为内表非零行的本原 gcd。若 $\Gamma_0(A)=0$，则取过 $A$ 的因子，用第一行给次数，第二行给 Mahler 量（整因子 Mahler 对数非负），违反 (S2)。所以 $\Gamma_0(A)\ne0$。并且 $\Gamma_0$ 在内表及其允许的 $X$ 平移（$X$ 次数 $<d$）的 $\mathbb Q(Y)$ 行空间内。事实上以 $X$ 次数最大的一行 $F_*$ 为模，设该次数为 $e>0$。在 $\mathbb Q(Y)[X]$ 取 Bezout 组合后，把其他乘子都模 $F_*$ 约到次数 $<e$，差额除 $F_*$ 给剩下的乘子，次数至多 $e$。故所需 $X$ 次数至多 $2e<d$。若 $e=0$ 则直接成立。

### 1.2 相邻等秩窗口

置
$$
 J=\lceil1000d\ell/h\rceil,\qquad W_j=L^{1+5j},\quad
 h_j=h/16+10\sum_{i=1}^j\ln(dW_i),\qquad 0\le j\le J .
$$
这里 $h_j$ 仅表示高度阈值，$h_0(C)$ 始终带多项式参数。因 $d/h\le2L^{.247}$，有 $\ln W_J\le6000(d/h)\ell^2,\ h_J<h/8$。例如第二个增量小于 $10^9 L^{.494}\ell^3<h/16$。以下类似的幂比较可用
$e^{.001\ell}>10^{13}\ell^6$（在 $10^6$ 核对再比较对数导数）。

令 $M_j$ 为 $d\times W_j$ 窗口内高度 $\le h_j$ 的精确行在 $\mathbb Q(Y)^d$ 中的张成，秩 $r_j=d-s_j$，自然嵌套。若取其任意一组由合格行构成的基，每个 $r_j$ 阶子式都在 $b$ 消失。否则可用 Cramer 在 $b$ 正则地表示 $\Gamma_0$，因为 §1.1 的内表平移在其中。代 $Y=b$ 再代 $X=a$ 即矛盾。

存在这样一组基 $F_i$ 满足，写 $W=W_j$，
$$
 \sum_{i=1}^{r_j}\ln\|F_i\|_1+s_j h_j
                \le\ln b+8d(\ln(dW)+L/W).                         \tag{S5}
$$
全精确格 $\Lambda$ 在整数系数表中由一个等式给出。其秩 $n=dW-1$，体积对数至多
$(W-1)\ln b+(d-1)\ln a+\ln(dW)$。因法向量 $y=(a^ib^j)$ 有首坐标 1，取其余坐标的单位向量逐个校正首坐标即得一组基，体积等于 $\|y\|_2$。

每次选离开已有张成的最短 Euclidean 格向量，得到长度 $\rho_1\le\cdots\le\rho_n$。在对应的 Gram–Schmidt 正交单位坐标轴取边长 $\rho_i/\sqrt n$ 的开盒。两点差不可能为非零格向量，因为最后一个非零坐标若为 $i$，长度严格小于 $\rho_i$。由模格单射得 $\prod\rho_i\le n^{n/2}\operatorname{covol}(\Lambda)$。令 $b_i=\ln(\sqrt{dW}\rho_i)$，它是所选第 $i$ 行高度上界。前 $(l-1)W+1$ 行在 $\mathbb Q(Y)$ 上秩至少 $l$，否则投到 $l-1$ 个合适的 $X$ 坐标即可单射，底域维数最多 $(l-1)W$。故可按顺序在 $b_{(l-1)W+1}\le h_j$ 时添加独立行，再用任意合格行补齐。左边至多
$$
 \sum_{l=1}^d\min(b_{(l-1)W+1},h_j)
       \le W^{-1}\big(\sum_{i=1}^n b_i+h_j\big),
$$
末块仅少一项。代入体积和 $\ln a<3L$ 得 (S5)。

取一非零最高阶子式。其一范数至多所选行的一范数之积（展开的各项由各行取不同列），又是 $Y-b$ 的非零整倍式，一范数至少 $b$，可先去最低幂再看常数。故 $s_0\le128d(\ln(dL)+1)/h<J$。存在 $j<J$ 使 $M_j=M_{j+1}$。固定此 $j$，写 $W=W_j,\ W'=W_{j+1}=L^5W,\ r=r_j$。

### 1.3 等秩窗迫使满秩

对有理子空间 $E$，写 $\mathcal H(E)$ 为饱和格（子空间与环境整数格的交）的体积对数，零空间取 0。有
$\mathcal H(E)=\mathcal H(E^\perp)\ge0$，投到任意坐标子集不增 $\mathcal H$。第一句因为互补最大子式成比例，饱和整基的子式 gcd 为 1（整数辗转相除可延拓为整格基），并用 Gram 展开。第二句先取投影核饱和格的基再扩充，把其余向量投到核的正交补。核体积至少 1，正交补到指定坐标的投影只缩小体积，像格饱和化再缩小。

在大窗全精确格中取饱和子格 $\Lambda_0$ 最大化
$$
                 k h_j-\mathcal H(\Lambda_0),\qquad k=\operatorname{rk}\Lambda_0,
$$
平手取最大秩。这里子空间与其饱和格共用高度记号。最大值存在，因为有界整数 Plücker 坐标只有有限种。它包含小窗合格行的一切在大窗内的 $Y$ 平移，否则添行再饱和不会降目标且升秩。故 $k\ge r(W'-W)$，由 $r$ 行在有理函数域上的独立性。

该格又有一组基全部在 $M_{j+1}$ 中。对任一已取的饱和子格 $\Lambda_1$，比较目标得往正交补投影的商格体积对数至多 $(k-\operatorname{rk}\Lambda_1)h_j$。于是逐次取最短商向量，长度至多 $\sqrt k\,e^{h_j}$（等边盒模格取两点差），非零最短向量本原。提升时由后向前减已取整基的整数倍，使每个已取正交方向的长度不超过该基向量正交化长度的一半。得到基的一范数至多 $(dW')^2e^{h_j}\le e^{h_{j+1}}$，确实全在 $M_{j+1}=M_j$ 中。

投 $r$ 个 $X$ 坐标使在 $M_j$ 上单射，所得空间 $E\subset\mathbb Q^{rW'}$ 维数为 $k$。上述整基在 $b$ 求值后秩 $<r$，否则其中 $r$ 行也是 $M_{j+1}$ 的合格基，违反 §1.2 的子式结论。因此 $E^\perp$ 含某向量 $(c_i b^l)_{i,l}$，有一个有理 $c_i\ne0$，且 $\dim E^\perp=\delta\le rW$。投这一通道得 $U$，含 $(1,b,\ldots,b^{W'-1})$。于是
$$
 \mathcal H(\Lambda_0)\ge\mathcal H(E)=\mathcal H(E^\perp)
             \ge\mathcal H(U)\ge(W'-\delta)\ln(b-1).               \tag{S6}
$$
末步因 $U^\perp$ 的整数行都是 $Y-b$ 的整倍式，乘以 $Y-b$ 由三角不等式在各方向至少放大 $b-1$，原整数商行体积至少 1。

最后拿全精确格与最大值比较，$k\le rW'$，得
$$
 (d-r)W'h_j\le h_j+(W'-1)\ln b+(d-1)\ln a+\ln(dW')
                              -(W'-rW)\ln(b-1)
                 \le h_j+10dWL .
$$
这里 $W'\ln(b/(b-1))<1$，且 $\ln(dW')<L$。右边小于 $W'h_j$，所以 $r=d$。应用大窗的 (S5)，$8d(\ln(dW')+L/W')<\ln b$，得 (S4)。二重因子会使一范数至少 $b^2$，故 $b$ 为单根，若在 $b$ 亏秩至少 2 则按行求导行列式的一阶导数也为零，矛盾。这证明 §1。

### 1.4 反查

`python3 -I -B -S code/short_axis_spectrum.py`。用实际的 $a,b$ 做了 48 个小矩阵的行列式及 $b$ 核验算，84 个单通道格检验互补体积和 (S6) 的末步。首测脚本的零列共享了可变列表，修复后复验通过。测试没有声称这些小矩阵满足 (S1) 或高度截断。

## 2. 去掉真幂项并压缩有理谱（P-NTAIL-435 · PROVED）

继续用 (S1)–(S2)。令 $S$ 是把序列 $x(j)$ 变为 $x(j+1)$ 的前移。在 §1 的矩阵上记 $m=dW'$，则 $\ln m\le7000(d/h)\ell^2$。设 $N=\lfloor D/4\rfloor$。存在有理的双向 $d$ 通道序列空间 $V$，在 $S^{\pm1}$ 下不变，满足

1. $S$ 在 $V$ 上只有单位根作为特征值，且
$$
               R=\dim V\le32dL/h.                                \tag{S7}
$$
2. $V$ 有一组基 $f$，各基向量都有某个 $\alpha_f\in\mathbb Q$ 使
$$
  f_i(j)\equiv \alpha_f a^i b^j\bmod1\quad(j\ge0),\qquad
       |f_i(j)|\le2e^{-h/3}\quad(0\le j<N).                       \tag{S8}
$$
3. 若 $0\le i<d$ 的各 $z_i(j)\in\mathbb Q[j]$ 次数 $<D/8$，且在 $d\times D$ 上与 $\mathcal F$ 全部正交，则双向序列 $z$ 属于 $V$。

### 2.1 小对偶向量

在全窗口令 $\pi$ 投到 $y^\perp$，$y=(a^ib^j)$，$\rho=e^{-h/3}$。$\mathcal F$ 的正交补包含于
$$
 \mathbb R y+\operatorname{span}_{\mathbb R}
   \{\omega\in\pi\mathbb Z^{dD}:\|\omega\|_2\le\rho\}.              \tag{S9}
$$
这里需要包含关系，单说两批行总计张满不够。对任意正交向量 $z$，由 [DUAL_SPECTRUM (X12)](DUAL_SPECTRUM.md) 用精确格、其对偶 $\pi\mathbb Z^{dD}$ 和半径 $e^h/\sqrt{dD}$，整条直线 $u\pi z$ 到该对偶的距离不超过 $4(dD)^{3/2}e^{-h}<\rho/4$。对任意 $u>0$ 将从零到 $u\pi z$ 的线段细分至每步长度小于 $\rho/4$，各点取最近对偶向量。差的长度小于 $\rho$，故终点的最近向量在所列张成中。除以 $u$ 令其趋于无穷，得 (S9)。

对这样的 $\omega$，每一行高度 $\le h/8$ 的精确关系及其能放入的平移都消去它，因为配对是绝对值小于 1 的整数。因此 $B(S)\omega=0$ 在 $0\le j\le D-W'$ 成立。用伴随矩阵左乘得 $P(S)\omega=0$ 在 $0\le j<D-m$ 成立。去掉 $P$ 的全部零根，在区间 $[m,D-m)$ 上，各通道都是一个首尾系数非零的有理递推的段。可唯一双向延拓（首尾各解出一项）；因 $B(S)$ 仍在内部连续 $m$ 项上为零，它在延拓后处处成立。

### 2.2 用整 Hankel 矩阵排除其余非扭根

在 $[m,D-m-1)$ 上，$(S-b)\omega$ 各元均为绝对值至多 $2b$ 的整数，由 $\omega$ 和某整数向量之差是 $y$ 的有理倍数。取单一通道的延拓，若非零，最小递推阶 $n$ 满足 $1\le n\le m$。写本原整最小递推式为 $U$，首尾系数非零。以 $m$ 为新起点，记该通道 $z(j)$，取
$$
 C=(z(i+j))_{0\le i,j<n},\qquad C_l=(z(i+j+l))_{0\le i,j<n},
 \quad l=\lfloor D/3\rfloor .
$$
$C$ 非奇，否则有次数 $<n$ 的非零组合连续 $n$ 项为零，递推延伸使它恒为零。列移位由最小递推的伴随算子 $E$ 表示，$C_l=C E^l$，其特征根即 $U$ 根。故 $\det(C_l-ZC)$ 是 $E^l$ 特征式的非零有理倍式。按 [SHIFT_SPACE §1.2](SHIFT_SPACE.md) 中 (X3) 之前的本原 resultant 论证，本原整化的特征式的对数 Mahler 量是 $l\ln\mathfrak M(U)$。行列式是整式，给出
$$
 l\ln\mathfrak M(U)\le\ln(n!)+n\ln(4b)\le n\ln(4bn).
$$
由 $\ln m\le7000(d/h)\ell^2$ 及 (S1)，$100m^5\ln(4bm)<l$。同一节自证的非扭因子间隔 $1/(100 n^4)$ 排除了全部非扭根。

令 $T_0$ 是 $P$ 的全部单位根因子的首一乘积，保留重数，$\tau=\deg T_0\le m$。在延拓上
$$
            \omega_i(j)=f_i(j)+c a^i b^j,\qquad T_0(S)f=0.         \tag{S10}
$$
事实上 $T_0(S)(S-b)\omega=0$，因各通道递推式整除去零根后的 $P$，且 $b$ 单。用 $T_0$ 与 $Y-b$ 的 Bezout 式分解，$B(S)$ 分别消两部分，§1 的核给真幂项的系数。系数和两部分都是有理的。对 $j_*=D-2m-1$ 处施 $T_0(S)$，后续各项仍在原区间，且 $\|T_0\|_1\le2^\tau,\ |T_0(b)|\ge(b-1)^\tau$。故 $j\in[m,j_*]$ 上 $|f_i(j)|\le2\rho$，包括 $\tau=0$ 时。

### 2.3 模一延拓、张成与正交的多项式

把 $m$ 设为新起点，用各 $\omega$ 所得 $f$ 的全部整数平移张成 $V$。$T_0$ 的首尾系数为单位，故只取最初 $\tau$ 个平移即够，$R\le d m$。若 $\tau=0$ 取 $V=0$。由 (S10) 和投影定义，取基的每个此种平移在至少 $N+\tau$ 个初始位置满足 (S8) 的两条。用 $T_0(S)$ 得 $\alpha_f T_0(b)\in\mathbb Z$（取 $i=0$），于是 $f_i(j)-\alpha_f a^i b^j$ 的递推右侧全为整数，首一性把模一关系延拓到全部 $j\ge0$。

若 $z$ 如第 3 条，(S9)–(S10) 说明其重编号序列在中间区间是 $V$ 和真幂项的实线性组合。全体都满足首尾系数非零的递推 $(S-1)^{\lceil D/8\rceil}T_0(S)(S-b)$，区间长度超过递推阶。因此全时间相等。真幂项由特征值不同必为零。实张成中的有理向量在有理张成内（取独立子式求解），用平移不变性撤销重编号即可。

### 2.4 一个短的非消失测试行

令 $\mathcal J\subset\mathbb Z[Y]^d$ 是消去 $V$ 的行模，即 $G\in\mathcal J$ 满足 $\sum_iG_i(S)f_i=0$ 对每个 $f\in V$ 成立。内表及其允许的 $X$ 平移在其中，因为它们在原窗消去 $\omega$ 和真幂项，继而消去 $f$ 的连续 $\tau$ 项，再按递推延伸。

存在 $G\in\mathcal J$，$\deg_YG\le d$ 且 $G(A)\ne0$。先从这些内表平移取 $\mathbb Q(Y)$ 独立基，任选其一非零最高阶子式。若 $b$ 处不满秩，做可逆有理常数行操作使一行在 $b$ 为零，将该行除以 $Y-b$。仍消 $V$，因为 $S-b$ 在 $V$ 上可逆。最高 $Y$ 次不增加，所取子式在 $b$ 的阶减一。反复至满秩，清整数分母。若各行在 $A$ 全消失，§1.1 的 $\Gamma_0$ 用 Cramer 表示便也在 $A$ 消失，矛盾。

### 2.5 循环分母给出 (S7)

置 $D_1=\gcd\{G(A):G\in\mathcal J\}>0$。由 (S8) 对每个 $G$ 有 $\alpha_f G(A)\in\mathbb Z$。在 $d\times N$ 上取 $V$ 的上述小基，$N>m$ 保证限制单射。其整张成模整点是阶至多 $D_1$ 的循环群，因为模整均在 $(1/D_1)y$ 的张成中。其与整点格的交在该基生成格中指数至多 $D_1$，再饱和只减体积，故
$$
                 \mathcal H(V)\le\ln D_1-R h/4.
$$
这里每个基长至多 $2\rho\sqrt{dN}\le e^{-h/4}$。投到首 $d+1$ 层得 $V_E$，取其饱和整基并添上该窗 $y_E$，由 §2.4 这会升秩。逐个最大子式沿 $y_E$ 展开，余子式组成的整数行正交于 $V_E$，由 $V$ 的平移不变性它在 $\mathcal J$ 中。因此每个最大子式被 $D_1$ 整除，至少一个非零。所得体积给
$$
     \ln D_1\le \mathcal H(V_E)+\ln\|y_E\|_2
              \le \mathcal H(V)+8dL .
$$
相加即 (S7)。$V=0$ 时也成立。

### 2.6 反查

`python3 -I -B -S code/short_axis_spectrum.py` 中 120 个 Hankel 多项式由 $\pm1$ 处的整数 Taylor 截断构造，逐项验模一和移位行列式。程序计算的是 $\det(C+ZC_l)$，逆序换符号即证明所用形式。另有 51 个小窗用所有最大子式验 $\gcd=(b-1)^m$ 和所需的体积比较，这里的 $m$ 仅指单块的重数。

## 3. 单个单位根的商格（P-NTAIL-436 · PROVED）

仍假设 (S1)–(S2)。若 $R>0$，记 $\eta$ 遍历 $S$ 的互异特征值，$r_\eta$ 为广义特征空间维数，$n_\eta$ 为特征空间维数。本节证
$$
          n_\eta\le20L/h,\qquad r_\eta\le10L/t.                   \tag{S11}
$$
随即得到 (S3)。不存在的特征值的两项维数都记为零。

### 3.1 商格只用一次分母

固定 $\xi$，取 $K=\mathbb Q(\xi),\ O=\mathbb Z[\xi],\ e=[K:\mathbb Q]$，把 $V_K=V\otimes K$ 看成首 $N$ 层的向量空间。取
$$
        \Gamma=V_K\cap O^{dN},\qquad T=S-\xi .
$$
由 $T_0$ 的整递推得 $T\Gamma\subset\Gamma$。在各嵌入的 Euclidean 空间取直和，复共轭对取共轭一致的实子空间（等价于每对取一个复嵌入并把长度乘 $\sqrt2$）。对在 $k$ 维 $K$ 空间内张满的 $O$ 格 $M$，取
$$
             H_K(M)=(\ln\operatorname{covol} M-k\ln\operatorname{covol} O)/e.
$$
$O$ 有 $\xi$ 前 $e$ 次幂作整基，嵌入矩阵是非奇 Vandermonde。下用的整格都在某 $O^n$ 中且张满时包含一组 $K$ 基的 $O$ 张成，因而是实满格。若 $M$ 在 $O^n$ 内，投一个单射的 $k$ 坐标，像格在 $O^k$ 中，故 $H_K(M)\ge0$。用核与正交投影的体积乘法可逐嵌入计算线性映射在商上的体积变化，两个共轭嵌入的模行列式合给平方。无需 $O$ 为主理想环。

令 $\bar\Gamma$ 为 $\Gamma$ 在 $V_K/TV_K$ 中的像，用逐嵌入正交商范数。写 $\operatorname{Jac}'(T)$ 为所有非零奇异值之积（空积为 1），$\overline{\ln\operatorname{Jac}' T}$ 为各嵌入的均值。以整格交取商并用核高度非负，有
$$
 \begin{aligned}
 H_K(\bar\Gamma)
    &=H_K(\Gamma)-H_K(\Gamma\cap TV_K)\\
    &\ge H_K(\Gamma)-H_K(T\Gamma)
      =H_K(\Gamma\cap\ker T)-\overline{\ln\operatorname{Jac}' T}
      \ \ge-\overline{\ln\operatorname{Jac}' T}.                  \tag{S12}
 \end{aligned}
$$
商格由普通整格沿有理子空间投影得到，故离散。具体地 $TV_K$ 由 $T\Gamma$ 张满，交格可先取饱和整数基再扩充。奇异值乘积公式也可在此基上将核的正交补取一组正交单位坐标直接算出。

从 (S8) 的有理小基中取 $n_\xi$ 个在商中独立的像，令其 $O$ 张成为 $M'$。加入 $\bar\Gamma$ 的模群
$(M'+\bar\Gamma)/\bar\Gamma$ 是循环 $O$ 模。事实上在取商前，各 $f$ 模 $\Gamma$ 的 $O$ 张成，按 (S8) 等同于某些有理数 $\alpha_f$ 在 $K/O$ 中的 $O$ 张成，首坐标为 1 使对应精确。清一个分母后用整系数 Bezout 得一个生成元，取商后仍至多一个。此外 $(S-b)f$ 是整向量（用 (S8) 至 $j=N$），故 $(b-\xi)$ 杀掉这个模群。其阶至多 $|\operatorname{Norm}_{K/\mathbb Q}(b-\xi)|\le(b+1)^e$，因为 $O/(b-\xi)O$ 的阶是整乘法矩阵行列式的绝对值。由 $H_K(M')\le-n_\xi h/4$（各嵌入小基长度相同，投影缩短），(S12) 给
$$
 n_\xi h/4\le\ln(b+1)+\overline{\ln\operatorname{Jac}' T}
                    \le4L+\overline{\ln\operatorname{Jac}' T}.     \tag{S13}
$$

### 3.2 长时间窗口上的近正交性

在单个复嵌入上，每个广义块的序列为 $x_\eta(j)=\eta^j P_\eta(j)$，$P_\eta\in\mathbb C^d[j]$ 次数 $<R$。这由 $S-\eta$ 作用相当于差分得到。令 $M_\eta$ 为后者在实区间 $[0,N]$ 的最大 Euclidean 长度。对其任意单位线性泛函应用 Chebyshev 展开，系数模至多 $2M_\eta$（代入 $\cos\theta$ 后用余弦正交积分），且 $|T_k'(x)|\le k^2$ 在 $[-1,1]$ 成立（$|\sin(k\theta)|\le k|\sin\theta|$）。映回 $[0,N]$ 再取上确界，得
$$
  \max\|P_\eta'\|\le4R^3 M_\eta/N,\qquad
  \|x_\eta\|_2\ge M_\eta\sqrt N/(8R^{3/2}).
$$
第二式用距最大点不超过 $N/(8R^3)$ 的 $0\le j<N$，至少有 $N/(16R^3)$ 个。因此 $S-\eta$ 在本块上的算子范数至多 $32R^5/N$。

各根的阶 $\nu$ 满足 $\varphi(\nu)\le R$，因为有理算子的特征式包含整个圆分因子（[SHIFT_SPACE §2.1](SHIFT_SPACE.md)）。逐素数幂给 $\nu\le2\varphi(\nu)^2$。于是不同根之距至少 $R^{-4}$，因角差的分母至多 $4R^4$，用 $|\exp(2\pi i x)-1|\ge4\|x\|_{\mathbb R/\mathbb Z}$。对内积作分部求和，几何和模至多 $2R^4$，多项式内积的端值加总变差至多 $(1+8R^3)M_\eta M_{\eta'}$。所以
$$
 |\langle x_\eta,x_{\eta'}\rangle|
 \le20R^7 M_\eta M_{\eta'}
 \le(1280R^{10}/N)\|x_\eta\|_2\|x_{\eta'}\|_2 .
$$
从各块的正交直和到时间向量的自然相加映射及其逆，算子范数均至多 $1+10^4R^{11}/N$，由展开模方并用 $2xy\le x^2+y^2$。这里连 $10^6 R^{12}<N$ 也由 (S1)、(S7) 保证。

取 $\operatorname{rk} T$ 次外幂的算子范数，正是 $\operatorname{Jac}' T$，可在奇异值分解下逐项看出。上述相似变换只付 $(1+10^4R^{11}/N)^{2R}<\exp(1)$。在 $\xi$ 块用算子范数，其余块用行列式，有
$$
  \operatorname{Jac}'T\le\exp(1)\,(32 R^5/N)^{r_\xi-n_\xi}
                          \prod_{\eta\ne\xi}|\eta-\xi|^{r_\eta}.
$$

### 3.3 算术均值与闭合

令 $w(z)=\ln p/\varphi(p^a)$ 若 $z$ 是 $p^a$ 阶单位根，$a\ge1$，其他情形取 0。把所有根放入一个圆分域，平均时可将 $\xi,\eta$ 同时作互素幂旋转，因其余根集连重数不变，且每个嵌入重复相同次数。若比值阶为 $q>1$，对数距离的平均为 $\ln\Phi_q(1)/\varphi(q)=w(\xi/\eta)$。该值由 $q=\prod_{l\mid q,l>1}\Phi_l(1)$ 归纳即得。由 $\ln(N/(32R^5))\ge t/2$，(S13) 给
$$
  n_\xi h/4+(r_\xi-n_\xi)t/2
        \le4L+1+g_\xi,\quad
  g_\xi=\sum_{\eta\ne\xi}r_\eta w(\xi/\eta).                       \tag{S14}
$$
记 $r_*=\max r_\xi,\ g_*=\max g_\xi$，取 $Q=\sqrt{R/r_*}\ge1$。比值阶 $q\le4R^4$，故 $\ln q\le10\ell$。对 $q\le Q$，固定 $\xi$ 时至多 $\varphi(q)$ 个邻根；对 $q>Q$ 且 $w>0$ 用 $\varphi(q)\ge q/2$。于是
$$
  g_*\le10\ell Qr_*+20\ell R/Q=30\ell\sqrt{Rr_*},
       \qquad r_*\le2(4L+1+g_*)/t .
$$
若 $g_*\ge L/2$，则 $r_*\le22g_*/t$，再代回给
$g_*\le19800\ell^2 R/t\le19800\cdot32 L/(10^{12}\ell^4)<L/2$，矛盾。因此 (S14) 给 (S11)。

### 3.4 回到精确关系

$F(X,1)$ 的系数行张成的正交补中，每一向量沿时间取常数就得 §2 第 3 条的 $z$，故维数至多 $n_1$。这给 (S3) 的第一界，特别有非零行。若最小初阶为 $m_0$，取 $k=\min(d,m_0)$。所有
$$
          z_i(j)=\binom i u\binom j v,\qquad u,v\ge0,\quad u+v<k
$$
与全部精确短行正交，由 $(1+U,1+V)$ 的系数可知。它们在窗口上独立（两套 Pascal 矩阵均是单位三角），且 $k<D/8$，所以全在 $V$ 的特征值 1 的广义块中。由 $k(k+1)/2\le10L/t$ 和 $d>5\sqrt{L/t}$ 得 (S3)。

### 3.5 自检与缺口

`python3 -I -B -S code/short_axis_spectrum.py`。25 个单块小例用 Gram 比值计算非零奇异值之积的平方，验 (S12) 及同块算子范数所给上界，10 组有理指数比较核对 (S1) 的幂余量。此处没有援用现成的数域格收缩定理。

在 [INVERSE_JETS (I27)–(I29)](INVERSE_JETS.md) 中若直接用这些关系，所能保证的对数高度量级为 $h+m_0(t+3)$。由 (S3) 可控的是 $m_0^2 t\le25L$，不能据此推出 $10^5v^3m_0(h+m_0(t+3))\le L$。即使后一不等式成立，仍须处理由它产生的曲线的具体高度范围。故以上没有证明 $G(L)$ 的幂节省或 T。
