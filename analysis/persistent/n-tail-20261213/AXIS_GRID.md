# 两个独立指数的完整 gcd

用
$$
       Q(h,g)=\gcd(9^h-1,25^g-1),\qquad b(v)=1+\lfloor\log_2 v\rfloor
$$
（$v\ge1$）。这里 $h,g$ 是一般正整数，不要求是某颗素数的准确阶。因此对 $(h,g)$ 分类时**重复使用全部素数幂**。以下给出全局八次大值估计。对于准确阶包，它改善 [GLOBAL_LATTICE §3](GLOBAL_LATTICE.md) 的十二次估计。对于 $h=g$，仍用 [BLOCK_INDEX §3](BLOCK_INDEX.md) 的六次估计更好。

## 1. 一个短矩形的全部求值行（P-NTAIL-451 · PROVED）

取整数 $v\ge1$，置
$$
            K=10^{32}v^2 b(v),\qquad J=10^{24} b(v).
$$
给正整数 $X,Y$，把 $[X,2X)\times[Y,2Y)$ 切为 $K^2$ 个等长宽的半开小矩形。则每个小矩形内
$$
       \boxed{\quad\#\{(h,g):\ln Q(h,g)\ge\sqrt{XY}/v\}<K.\quad}   \tag{A1}
$$
这给出整个 dyadic 矩形的 $K^3$ 界。证明使用原来的两个幂底数，未假定各个 $Q$ 互素。

### 1.1 直线集中

假设有 $K$ 个不同的入选点。由单轴上界 $\sqrt{XY}/v\le 8\min(X,Y)$。固定 $h$，在所选点中至多有 $16v\sqrt{X/Y}$ 个。否则可取 $l=\lceil16v\sqrt{X/Y}\rceil\le24v\sqrt{X/Y}$ 个。由
$$
  \prod_i Q(h,g_i)\ \mid\
     (9^h-1)\prod_{i<j}(25^{|g_i-g_j|}-1)
$$
得到
$$
 16X\le l\sqrt{XY}/v\le 8X+2l^2Y/K <9X.
$$
整除逐素数即最大赋值加两两较小赋值的总和至少为赋值和。相应的两两 gcd 整除所列幂差。交换两轴同理，固定 $g$ 至多有 $16v\sqrt{Y/X}$ 个。

置 $H=\max h_i,\ G=\max g_i$，取 $K+1$ 个实点
$$
       P_i=(9^{H-h_i},25^{G-g_i}),\qquad P_*=(9^H,25^G).
$$
新添的 $P_*$ 不与其余点共享任一坐标。

### 1.2 从带权次数分离每个点

设
$$
                n=KXY,\qquad N=\lceil16\sqrt{Jn}\rceil.
$$
对单项式 $A^iB^j$ 取权 $Xi+Yj\le2N$，则这 $K+1$ 个点的求值行线性无关。为证明，任选一目标点 $P$，把另外 $K$ 个点沿
$$
                    (x,y)\longmapsto(x^X,y^Y)
$$
拉回成 $n$ 个不同的复点 $\Omega$，取 $P$ 的一个原像 $P'$。令 $\mathcal I\subset\mathbb Q[x,y]$ 为在 $\Omega$ 消失的理想，商维数为 $n$。确实每个原点 $(a,b)$ 给有理理想 $(x^X-a,y^Y-b)$，商维数 $XY$，各理想两两互素，在复数上由分裂可见每份都是不同点的函数代数。

若 $\mathcal I$ 的总次 $\le2N$ 部分全在 $P'$ 消失，则其次数 $\le N$ 部分的有理 gcd $\Gamma$ 在 $P'$ 消失。这里用 [JET_INDEX §2.1](JET_INDEX.md) 的代表论证。若 $\Gamma(P')\ne0$，除掉 $\Gamma$ 后可取两个互素式 $F,G_0$ 在 $P'$ 消失。将 $\mathcal I$ 中在 $P'$ 非零的任一式模 $(F,G_0)$ 换成次数至多 $\deg F+\deg G_0-2$ 的有理代表。这样的式可取其余点横纵坐标差中不为零的一项逐点相乘再拉回。代表乘回 $\Gamma$ 即矛盾。此论证只用有理多项式及 $P'$ 处的求值，不要求 $P'$ 有理。

对 $x,y$ 分别作 $X,Y$ 次单位根旋转，复数上的 gcd 只差一个常数。理由是理想在扩标量后恰是消失理想，有理向量空间的低次部分也按同一矩阵扩标量。去掉有理 gcd 后仍无复公因子，可用两个互素式的 resultant 验证。故 $\Gamma$ 支撑上的指数分量分别模 $X,Y$ 恒定。去掉单项式因子，得一非零有理式的拉回。取其在 $P$ 消失的有理不可约因子 $C(A,B)$，那么 $C^*=C(x^X,y^Y)$ 整除全部低次式。记
$$
 d=\deg C^*,\qquad \lambda=\#\{R\in\Omega:C^*(R)=0\}.
$$
空间维数比较先给 $d\le2n/(N+2)\le N/8$，因为 $\binom{N+2}2-\binom{N-d+2}2\le n$。

* 若 $C$ 有二维支撑，令 $u,w$ 为两坐标次数，则 [UNIT_RELATION (R17)](UNIT_RELATION.md) 的 $\Delta\le2uw,\ d\ge\max(Xu,Yw)$。若 $\Delta\le 2K$，则 $b(\Delta)\le120 b(v)$，所以 $\lambda\le XY\cdot10^{21}\Delta b(\Delta)\le Jd^2$。若 $\Delta>2K$，直接用 $\lambda\le n<XYuw\le d^2$。
* 若支撑秩为一，则在非零有理点上因含 $P$，$C=0$ 等价于某个非平凡单项式等于常数。确实取本原支撑方向，所得 Laurent 一元式有有理非零根，依不可约性只剩一次。若两个分量都非零，则 3 与 5 的独立性使这 $K+1$ 个点中只有 $P$ 在上面，故 $\lambda=0$。只含横坐标则 $d\ge X$，由 §1.1 有 $\lambda\le 16vXY\sqrt{X/Y}\le16v\sqrt{XY}d$。纵坐标同样。

两界都给 $\lambda\le Nd/8$，因为 $2Jn/(N+2)<N/128$ 且 $16v\sqrt{XY}\le N/8$。令 $H_0(j)$ 为总次 $\le j$ 的式在商中的像维数，$H_1(j)$ 为对 $(\mathcal I:C^*)$ 的相应量。用 [LOG_DILATION (D3)](LOG_DILATION.md)，以及全商中乘 $C^*$ 的核维数为 $\lambda$，得
$$
 \begin{split}
 d(2N+3-d)/2&=H_0(N)-H_1(N-d)\\
 &\le H_0(N)-H_0(N-d)+\lambda\\
 &\le 2nd/(N-d+3)+Nd/8<Nd/2 .
 \end{split}
$$
第一式是低次部分恰由冒号理想的低次部分乘 $C^*$ 得到。左边大于 $Nd/2$。矛盾，故总次 $\le2N$ 内有式在 $\Omega$ 全零而在 $P'$ 非零。

将此式按两指数的模 $X,Y$ 余类分解为 $x^r y^s F_{rs}(x^X,y^Y)$ 之和。每个 $F_{rs}$ 在其余 $K$ 点为零，由每份 $XY$ 维商的余式基可知。至少一个在 $P$ 非零。其带权次数至多 $2N$，这就证得逐点分离。

### 1.3 重复整除和行列式

取上述 $K+1$ 行的一个非零方子式。在每个 $P_i$ 行减去 $P_*$ 行，得整行被 $Q(h_i,g_i)$ 整除，故子式被它们的**乘积**整除。另一方面，原来每个 $P_i$ 行的最大元素至多 $25^{2N/K}$，$P_*$ 行至多 $25^{4N}$。于是
$$
     K\sqrt{XY}/v\le 6N\ln25+\ln((K+1)!)<400\sqrt{JKXY}.
$$
为核末步，放得下 $K$ 个点要求
$K\le(1+X/K)(1+Y/K)\le1+3XY/K$，故
$(K+1)\ln(K+1)\le (K+1)\sqrt K\le 6\sqrt{KXY}$，又 $N\le17\sqrt{JKXY}$。这与 $\sqrt K=10^4v\sqrt J$ 矛盾。

### 1.4 核验

`python3 -I -B -S code/axis_gcd_grid.py`。7 个长宽组合中，355 个系统按带权次数递增，528 次判秩，取到满秩即验证全部最大子式的 gcd 被乘积整除。301 个多中心系统有重叠素数，41 个除去共同因子 8 的基本重复后仍有损耗。另有 264 组同列、240 组同行的重数整除检验，14997 组 Hilbert 常数和 2530 组取整检查。取整程序覆盖整数参数样本，证明本身用 $2K<2^{120 b(v)}$，由 $v<2^{b(v)}$ 直接得。

## 2. 无上限的两个指数（P-NTAIL-452 · PROVED）

对任一整数 $v\ge1$，
$$
 \boxed{\quad \#\{(h,g)\in\mathbb Z_{\ge1}^2:
            \ln Q(h,g)\ge\sqrt{hg}/v\}\le 10^{110}v^8 b(v)^5.\quad} \tag{A2}
$$
证明如下。用 [GLOBAL_LATTICE §2](GLOBAL_LATTICE.md) 中基为 $(h,0),(0,g)$ 的格，次序按长度递增。此时 $W=\min(h,g), V=\max(h,g), D=hg$。以 $P=\ln Q(h,g)$ 代入 (G1)。那里用素数包作 Taylor 整除的证明逐字适用于 $p^e\Vert Q(h,g)$，因两幂均模 $p^e$ 为 1，与 15 互素，且 $P\le4W$。在不同格重复出现也允许。故 (G1) 成立。

取 $k=30000v^2,\ m=2k$，由该文 §3 前两段，入选的 $D$ 可用至多 $100m\log_2m\le10^8v^2 b(v)$ 个比值为二的半开区间覆盖。确实 $W\ge\sqrt D/(4v),\ V\le4v\sqrt D$，越过起始范围后任意相邻比例大于 $(k a^4)^2$ 的 $k$ 个都会违反 (G1)。若 $Z\le D<2Z$，则
$$
          \sqrt Z/(4v)\le h\le6v\sqrt Z .
$$
因 $24v^2<32v^2$，与此范围相交的 $[X,2X)$（$X=2^i,\ i\ge0$ 为整数）至多 $10 b(v)$ 个。固定这样的 $X$ 后，$Z/(2X)<g<2Z/X$，至多涉及三个 $[Y,2Y)$。应用 (A1)，总数为
$$
              \le 10^8 v^2 b(v)\cdot30 b(v)\cdot K^3
                 \le10^{110}v^8 b(v)^5 .
$$

(A2) 同样适用于 $c(h,g)\ln(2[h,g]+1)$ 代替 $\ln Q(h,g)$，其中 $c$ 为 [ENERGY (E1)](ENERGY.md) 的准确双阶计数，因 $p\ge2[h,g]+1$。这是对全部准确阶的一个边际界，不假定 targets 的分布，也没有对投影或零目标用非零目标的结论。它不控制同一阶格内大量小素因子造成的高额 pair，亦未给出最后一个异常的位置。

核验同 §1.4，另见 [GLOBAL_LATTICE §4](GLOBAL_LATTICE.md) 对负箱及不等长次数的检查。
