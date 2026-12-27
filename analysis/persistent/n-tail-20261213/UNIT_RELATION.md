# 混合幂点低高度关系的有效排除

目的是把 [BLOCK_INDEX](BLOCK_INDEX.md) 对同指数的估计推广到两条任意整向量，特别是实际周期 $(h,g)$ 和完整关系格 $K_p$ 的一组基。先在 3 或 5 处作带变量的行列式，再把二元式按整数赋值切片。与 [POWER_RELATION](POWER_RELATION.md) 不同，这里不需两坐标有共同的幂指数。

## 1. 单个赋值的估计（P-NTAIL-446 · PROVED）

取 $(p,V)=(3,25)$ 或 $(5,81)$，正整数 $n$ 和 $P\in\mathbb Z[Z]$，$P(0)\ne0$，$e=\deg P\ge1$，$P(V^n)\ne0$。令
$$
 H=1+\ln\|P\|_1,\qquad B=\max(20,\ln(n/H)).
$$
则
$$
              v_p(P(V^n))< 2\cdot10^{16} e^3 H B^2.              \tag{R10}
$$
这里 $v_p(p)=1$。允许 $P$ 有重根和非本原内容。证明只在整数、复数中算。

### 1.1 带一个变量的矩阵

置
$$
 U=\lceil10^4 e B\rceil,\quad I=\lceil10^4 H\rceil U,\quad
 J=10^4 e U,\quad N=I J,\qquad T=N/U .
$$
有 $U\ge200000$，$N\le 2\cdot10^{16}e^3 HB^2$。若 $n<4I$，则
$v_p(P(V^n))\le \ln|P(V^n)|< H+20 e I<N$。以下设 $n\ge4I$。列以整数 $0\le i<4I,\ 0\le j<4J$ 编号，行以 $0\le t<T,\ 0\le s<U$ 编号。用多项式项
$$
      \binom X t Y^s,\qquad X=i+n j,\qquad Y=V^i Z^j.
$$

对每个 $Z=\beta\in\mathbb C^\times$，行秩都为 $N$。假设反面，则有次数分别 $<T,<U$ 的非零多项式 $F(X,Y)$ 在整盒消失。除尽 $Y$。对于 $i<2I,\ j<2J$ 的半盒点 $(a,b)$，取所有平移 $F(X+a,Yb)$，它们在半盒全消失。若有公共不可约因子 $C$，则其所有逆平移都整除 $F$。若 $C$ 真含 $X$，这些逆平移两两不相伴。否则同一多项式在某一横移非零、纵乘非零的变换下是自身常倍式，逐个比较 $Y$ 系数，其中任一正次数的 $X$ 多项式将为自身非零平移的常倍式，比较首项和次项即矛盾。这里 $X$ 值两两不同由 $n\ge4I$ 保证。故 $4N$ 个不同因子超过总次数。若 $C$ 不含 $X$，则它是 $Y-c,\ c\ne0$，此时只取 $j=0$，便有 $2I>U$ 个不同纵乘，亦不可能。

所以平移有一个线性组合与 $F$ 互素，因 $F$ 的各个因子只排除一个真子空间。消去 $Y$ 的非零 resultant 次数小于 $2TU$，却有 $4N$ 个不同横坐标为根。若 $F$ 只含 $X$ 则直接按根数即矛盾。满秩得证。此论证特意允许 $\beta=1$ 或 $\beta^j=V^i$，并未假设所有纵坐标不同。

对 $P$ 的每个不同复根选一个不消失的 $N$ 阶子式，作系数在 $1,\ldots,e+1$ 内的整数线性组合 $\Delta$，在所有根处非零。每根排除至多 $1/(e+1)$ 的系数表。于是 $\mathcal R=\operatorname{Res}(P,\Delta)$ 为非零整数。

### 1.2 实处的代价

$X\le5nJ$，$\binom Xt\le(15nJ/T)^T\le\exp(TB)$。第一步可用 $\ln(t!)\ge t\ln t-t$ 以及 $(5\exp(1)nJ/t)^t$ 在 $t\le T$ 上递增，$t=0$ 直接检查。第二步用 $15nJ/T=15nU/I\le n/H$。每项的 $Z$ 次数至多 $4JU$，系数的对数至多 $TB+20IU$。故
$$
 \begin{aligned}
 \deg\Delta&\le4NJU,\\
 \ln|\mathcal R|
 &\le e\big(N\ln N+NTB+20NIU+2\ln(e+1)\big)+4NJU H
       <0.003N^2.                                                \tag{R11}
 \end{aligned}
$$
第一行及括号由直接展开，末项由 Sylvester 行列式各行一范数相乘。除以 $N^2$，三项 $eTB/N,20e IU/N,4JUH/N$ 分别至多 $0.0001,0.002,0.0004$。其余合计 $<0.0001$，例如 $N\ge 10^{16}e^3$ 时用 $\ln N\le\sqrt N$。

### 1.3 原值列和误差列

把 $\Delta$ 在 $Z_0=V^n$ 处按 $w=Z-Z_0$ 展开。任一子式对 $w^l$，$l<N/4$ 的贡献，在按列展开的每个行列式中，至少 $a\ge3N/4$ 列取的是原值。每个原值项为
$$
  \binom Xt V^{sX}
        =\sum_{r\ge0}\binom Xt\binom Xr (V^s-1)^r .
$$
可截到所有列的最大 $X$。两个二项式乘积在 $\binom Xb$ 的基下有整数系数，且 $b\le r+t$，按两子集并集大小计数即可。故第 $b$ 个系数的赋值至少 $b-t$，因为 $p\mid V-1$。按各原值列展开，若选到相同的 $b$，两列成比例。余下列都是整数列。于是该贡献的赋值至少
$$
              a(a-1)/2-a(T-1)\ge N^2/8,
$$
由 $T\le N/200000$。所以模 $p^{N^2/8}$ 有
$\Delta(Z)\equiv(Z-Z_0)^{N/4}Q(Z)$，$Q$ 可取次数至多 $\deg\Delta-N/4$（若右端为零取零）。$4\mid N$。由 resultant 的整数多项式公式和乘法性，
$$
             v_p(\mathcal R)
             \ge\min\{N^2/8,(N/4)v_p(P(V^n))\}.                   \tag{R12}
$$
模后次数若下降，固定原第二次数的 Sylvester 式只多出 $P$ 首项的非负幂，这可由在复根上取值的公式直接看出。于是 (R11) 排除 $v_p(P(V^n))\ge N$，证明 (R10)。这里保留了首 $N/4$ 项的整除，只取常项会丢失一个 $N$ 的因子。

### 1.4 自检

`python3 -I -B -S code/unit_relation.py` 的 `minors,special`。插值重建 20 个一元行列式，56 个 Taylor 项核未放宽的赋值界，200 个二次多项式按余式范数核 (R12) 对应的最小值，48 个含 $\beta=\pm1,\pm V,V^2$ 等的特化验秩，120 组参数核 (R11) 代价。小矩阵不满足 $U$ 的大下界，验的是按实际 $a,T$ 的整式不等式。这里和下节仅为纯算术结论，均不依赖 targets、历史、parity 或任何投影。

## 2. 两条独立或相关幂向量（P-NTAIL-447 · PROVED）

令 $Z(u)=3^{u_1}5^{u_2}$，$u,v\in\mathbb Z^2$，$A=Z(u),\ D=Z(v)$，$M=\max(\|u\|_\infty,\|v\|_\infty)$。$F\in\mathbb Z[X,Y]\setminus\{0\}$ 的总次数至多 $d\ge1$，$h=1+\ln\|F\|_1$，假设 $F(A,D)=0$。则
$$
 \boxed{\ M>10^{25}d^5 h\quad\Longrightarrow\quad
     F\text{ 有一个过 }(A,D)\text{ 的有理 Laurent 二项式因子}.\ } \tag{R13}
$$
更准确地，可能交换 $A,D$ 后，该因子可取为 $X^q Y^{-w}-c$，其中
$$
       1\le q\le d,\qquad |w|\le q,\qquad (q,w)=1,\quad
       c=A^q D^{-w},\qquad \|qu-wv\|_\infty\le h .                \tag{R14}
$$
这里因子的意义是在 $\mathbb Q[X^{\pm1},Y^{\pm1}]$ 中。特别是 $F$ 在该环中不可约且支撑不共线时必有 $M\le10^{25}d^5 h$。无需 $u,v$ 独立，也不用假设两向量的行列式足够大。

### 2.1 有限处按同权分组

设 (R13) 左边成立。选 $p\in\{3,5\}$ 使两数之一在 $p$ 处的赋值绝对值等于 $M$，交换后写
$$
             x=v_p(A),\qquad y=v_p(D)=\epsilon M,\quad
             \epsilon=\pm1,\qquad |x|\le M .
$$
取 $0,1,\ldots,4d$ 乘 $x/y$ 的小数部分，放入 $4d$ 个等分箱，从同箱差约分得
$$
 1\le q\le4d,\quad |w|\le q,\quad(q,w)=1,\qquad
                  |qx-wy|\le M/(4d).
$$
$w=0$ 亦可。按 $\epsilon(wi+qj)$ 从小到大分组，把同组中第一指数 $i$ 最小的一项的单项式值提出。该组余下值即 $R(c)$，$c=A^q D^{-w}$，
$$
       R(0)\ne0,\qquad r=\deg R\le d/q,\qquad \ln\|R\|_1<h .
$$
若有非零组，取首个。其后各组每个单项式值除以提出值后的赋值都至少 $3M/(4q)$。事实上对指数差 $(l,j')$ 有
$$
              q(lx+j'y)=l(qx-wy)+(wl+qj')y
                         \ge -M/4+M.
$$
整数系数不减小赋值。由 $F(A,D)=0$，得
$$
                         v_p(R(c))\ge3M/(4q)>h .                 \tag{R15}
$$
故 $r\ge1$。又 $a=qx-wy$ 满足 $|a|\le h$，否则按 $a>0$ 或 $a<0$，常项或最高项是唯一最小赋值项，且其赋值小于 $h$。

### 2.2 吸收小的素数幂

写 $c=p^a l^b$，$\{p,l\}=\{3,5\}$，取 $V=l^k$ 如 §1，即 $k=2$ 或 4。令 $|b|=kn+j,\ 0\le j<k,\ \eta=\pm1$ 使 $b=\eta|b|$。若 $n=0$，把 $R(c)$ 乘以 $p^{r(-a)_+}l^{rj}$ 即得非零整数，对数绝对值至多
$h+r|a|\ln p+2rj\ln l<20r h$，与 (R15) 矛盾。

若 $n\ge1$，取
$$
 P(T)=p^{r(-a)_+} l^{rj}T^{r\mathbf1_{\eta=-1}}
                        R(p^a l^{\eta j} T^\eta)\in\mathbb Z[T].
$$
首尾系数非零，次数 $r$，且 $P(V^n)\ne0$。由 $j\ln l<\ln V<5$，
$$
 H=1+\ln\|P\|_1\le h+r|a|\ln p+2 r j\ln l\le 20r h .
$$
$p$ 处赋值只增不减。用 (R10) 和 $n\le2q M\le8dM$，对固定 $n$ 函数 $H\max(20,\ln(n/H))^2$ 单调增加，故
$$
   \frac{3M}{4q}
       \le v_p(P(V^n))
       <4\cdot10^{17}r^4 h\max(20,\ln(8d M/h))^2 .
$$
但 $q r^4\le d^4$。写 $z=M/h$，$z/\max(20,\ln(8dz))^2$ 在 $z>0$ 递增。在 $z=10^{25}d^5$，有 $\ln(8dz)\le61+6\ln d\le70\sqrt d$，已与上式矛盾。因此不存在首个非零组。

### 2.3 回到二项式

取任一非空组，$R(c)=0$，故 $r\ge1$，$q\le d$。有理根 $c$ 的既约分子分母各至多 $\|R\|_1$，由最高系数和常数项的整除即知。$3,5$ 不互相抵消且 $\ln3>1$，得 (R14) 的末式。同一个 $q,w,c$ 对每个非空组适用，提出单项式后余式为 $R(X^q Y^{-w})$，故所有组可共同提出 $X^qY^{-w}-c$。它是 Laurent 非单位。Laurent 单位只有非零单项式（乘积在任一线性方向的宽度相加），故二维不可约式不能满足 (R13) 左边。

一个直接例子是任意 $h_1,h_2\ge1$，取 $A=9^{h_1},D=25^{h_2}$。若 $2\min(h_1,h_2)>1+\ln\|F\|_1$，则 (R14) 不可能，必有
$$
        2\max(h_1,h_2)\le10^{25}d^5(1+\ln\|F\|_1).               \tag{R16}
$$
$h_1,h_2$ 可以互素，也可以有任意大小的公因数。

### 2.4 核验

`python3 -I -B -S code/unit_relation.py` 的 `directions`。对 6528 组有符号赋值含横轴赋值为零的情形，逐个尝试第一坐标差并核第二差的临界值，另核两种素数、正负幂和余数的 78336 个有理数等式以及 380 个真正的二项式退化。§1 的数值见 §1.4。本节的极大指数排除由不等式给出，小例只用来找符号、清分母和边界错误。

## 3. 与搜索范围无关的点数（P-NTAIL-448 · PROVED）

用 [NEWTON_BOX §1](NEWTON_BOX.md) 的 $\Delta$。具体地，$C$ 是有理 Laurent 不可约式，支撑凸包 $\mathcal P$ 二维，
$$
      \Delta=\max_{d,e\in\mathcal P-\mathcal P}|\det(d,e)|,\qquad
      b(\Delta)=1+\lfloor\log_2\Delta\rfloor .
$$
则在全部正有理 S-unit 对 $x\in\langle3,5\rangle^2$ 中，$C(x)=0$ 的不同解数满足
$$
             \boxed{\quad \#\{x\}\le10^{21}\Delta b(\Delta).\quad}       \tag{R17}
$$
没有限制指数的符号、上界或曲线系数的高度。这里的 $\langle3,5\rangle$ 是两个指定有理数生成的乘法群。

### 3.1 从一个最小重格出发

只需证明任意有限解集的同一上界。按 [NEWTON_BOX §§1.1–1.3](NEWTON_BOX.md) 作单项式幺模变换和支撑平移，使两次数为 $h\le k,\ hk\le4\Delta$，故 $h+k\le 5\Delta$。保留实现 $\Delta$ 的两组顶点差 $d,e$，按那里的四个坐标 $\xi$ 分格。这里重述所用性质以明确其范围。

* 边长 $L\ge\ln(4\Delta)$ 的四维闭格中若有多于 $4hk$ 个解，选其中一个 $x_0$，取 $C(x_0Y)$ 本原整数化为 $C_0$。则 $C_0$ 整除一个两次数至多 $2h,2k$ 且系数模至多 $\exp(501L)$ 的非零整式。证明使用相对点表的秩、短核和 resultant，点的坐标差只需不超过 $L$，半开格也适用。
* 在任意同尺度互不重复的网格划分中，超过该点数的重格至多 $2006^4$ 个。因为任意两重格的代表在每个投影下距离不超过 $1002L$，用各自本原方程的顶点系数比即可。
* 边长不超过 $2\ln(4\Delta)$ 的格中，由投影的离散性和单射性，至多 $2000\Delta$ 个点。

设总数大于 $4hk$。取含 $4hk+1$ 个点的**最小闭格边长**，即对所有此大小子集取各坐标极差最大值的最小值，记为 $L_0$。取 $L=\max(L_0,\ln(4\Delta))$ 及对应闭格、$x_0$。由第一条与 [FIXED_LOGS §5.1](FIXED_LOGS.md) 有
$$
  1+\ln\|C_0\|_1
       \le 1+501L+\ln(36\Delta)+(h+k)\ln2
       \le 600\Delta L.
$$
任意解 $x$ 相对于 $x_0$ 仍是正有理 S-unit 对。$C_0$ 保持 Laurent 不可约且支撑二维，故由 (R13)，$x/x_0$ 的两个坐标中 3、5 的指数绝对值至多
$10^{25}(5\Delta)^5\cdot600\Delta L$。于是每个 $\xi$ 坐标离 $x_0$ 的距离至多
$$
     (\ln5)(h+k)\cdot10^{25}(5\Delta)^5\cdot600\Delta L
                            <10^{36}\Delta^7 L .
$$

### 3.2 只剩由支撑决定的层数

从以 $\xi(x_0)$ 为中心、边长 $10^{37}\Delta^7 L$ 的一个格开始，每次只将重格分成 16 个半边长的孩子，直至首次边长 $<L$。所需层数至多 $250 b(\Delta)$，由 $1+37\log_2 10+7\log_2\Delta\le250 b(\Delta)$。每个末格至多 $2000\Delta$ 个点。若 $L=L_0$，用极小性便只有 $4hk$ 个，否则用第三条。非末格中轻的也至多 $4hk\le16\Delta$。计全部终止的孩子，$2006^4\cdot16\cdot2000\cdot250<10^{21}$，得 (R17)。此处用 $L_0$ 避免把一个极大高度比再次放进层数。

### 3.3 同核素数的价格

沿用 [NEWTON_BOX §2](NEWTON_BOX.md) 的互不相交包 $\mathcal P_\Lambda$ 和其对数和 $P_\Lambda$。具体为有限多个不同满秩整数格 $\Lambda\subseteq\mathbb Z^2$，各有指数 $D_\Lambda\le X$，各包内是不同素数 $p\nmid15$，且对该格内每个 $(u,v)$ 有 $9^u25^v=1\bmod p$。对 $X\ge10^6,\ T\ge100\ln(100X)$，写 $K=X/T^2$，$b_+=1+\lfloor\log_2\max(1,K)\rfloor$，则
$$
           \sum_{\Lambda:P_\Lambda\ge T}P_\Lambda
                           \le 10^{54} T K^5 b_+ .                \tag{R18}
$$
按原 (U12) 证明分 $T'=2^a T,\ K'=X/(T')^2$，取 $a\ge0$ 整数。每档至多 $8\cdot10^{24}(K')^4$ 组，每组在同一条曲线上。其二维因子有 $\sum\Delta_i\le120000 K'$，故每个 $b(\Delta_i)\le 17+b_+$。由 (R17) 替换原来的 $\ln X$ 项，连同原来一维支撑共付 $6W\le5100 K'T'$，每组最多付
$$
       K'T'\big(2\cdot10^{21}\cdot120000(17+b_+)+5100\big).
$$
用 $T'(K')^5=2^{-9a}TK^5$，$8\cdot10^{24}(2\cdot10^{21}\cdot120000\cdot18+5100)\cdot512/511<10^{54}$。这里没有要求每个 $p$ 的完整关系格等于 $\Lambda$，仅要求包含。对于 $p>5$ 惰性，可直接取完整关系格 $K_p$，此时 $D_\Lambda=D_p$。

### 3.4 复验

`python3 -I -B -S code/global_units.py`。核 1505 个半径、155 个层数、237 个组合上界、380 个二维支撑和 $X+Y=2$ 上五个 S-unit 解。在 $5<p\le20000$ 惰性样本上用 fibrekit 建 1135 个关系格，6810 个非零整数线性组合核整除及长度下界。初试剪切参数 10 超过复用脚本的法向量搜索范围，改在该程序覆盖的 $-5$ 至 4 内验算，证明的幺模变换没有搜索截断。
