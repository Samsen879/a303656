# 全部共同幂投影上的次数界何时能强迫一阶可和

## 1. 问题和判别式

[PRECISION.md](PRECISION.md) 用了一个共同幂 $L$ 上的多项式。现允许把**所有正整数** $L$ 的这类信息联立，并且每个 $L$ 上不限支撑、系数大小和零重数，只限制总次数。问题是这样能否排除 [TILING.md (I2)](TILING.md) 中 $S=\{3,5\}$ 的发散。它也是原 T 必须排除的情形，因为这些阶只有两轮，而原 (9) 的每个同轮有序项至少为 $1/(D_pD_w)$。

**信息类。** 标号 $i$ 有 $D_i=3^a5^b>1$，$a,b\ge0$，一个准确共同阶为 $D_i$ 的复扭点 $Z_i=(\xi_i,\eta_i)$，和实权 $\lambda_i\ge\log_3 D_i$。允许重复点。真实输入可以取 $D_i=[h_p,g_p]$，把 $9,25$ 写成模 $p$ 的一个 $D_i$ 阶生成元的两个幂，用同样的指数对取复扭点，$\lambda_i=\log_3 p$。更换生成元只改变 Galois 共轭，未改变下式。函数 $F$ 是正整数到正整数的非降函数，满足 $F(L)\ge\log_3 L$。记
$$
 G(t)=\min\{L\ge1:F(L)\ge t\},\qquad
 \mathcal R_F=\sum_{j\ge0}\frac{G(2^j)}{4^j}.
$$

给定 $C>0$，检验条件 $\mathcal H_F(C)$ 是下式对每个 $L\ge1$、每个总次数 $1\le B\le3^{F(L)}$ 的非零有理多项式 $P$、每个有限子面板 $V$ 同时成立，
$$
            \sum_{i\in V}\lambda_i\,\nu_{Z_i^L}(P)\le CLB .          \tag{Y1}
$$
$\nu$ 是复点的零重数，幂同时作用于两个坐标。注意 (Y1) 在**所有**所列次数上都直接给出次数价格，不再要求先找到低系数的多项式、证明非零求值。对真实素数没有假定这条加强成立。

**判别。**

* P-NTAIL-86 · PROVED。$\mathcal R_F<\infty$ 时，满足 $\mathcal H_F(C)$ 的所有数据都有 $\sum_i 1/D_i<\infty$。对每个整数 $J\ge5$，有明确的模数
  $$
     \sum_{i:\,D_i\ge 3^{2^J}}\frac1{D_i}
       \le40\max(C,C^2)\sum_{j\ge J}\frac{G(2^{j+3})}{4^j}.        \tag{Y2}
  $$
  用作数值界时须给出右端的有效模数，§4 给一个例子。
* P-NTAIL-87 · NEGATIVE STRUCTURAL。$\mathcal R_F=\infty$ 时存在满足 $\mathcal H_F(1/100)$ 的形式数据，所有 $D_i$ 都含 3、5，两轴都为完整阶，方向在每个 $D$ 上互异，仍有 $\sum_i 1/D_i=\infty$。数据可从任意指定的阶以后开始。其 (9) 费用对分开 3、5 的整块次序没有统一上界。这里没有要求形式的整数标号为素数或其整除对应的原生 gcd。实际素数的有限障碍另见 [TORUS.md](TORUS.md)。

这个判别对一阶和给出两向结果。收敛方向不能反推原 T 的二阶费用收敛，更没有把 (Y1) 直接列为标准假设。其用途在于判明要靠哪些次数的信息才能排除一类已知的障碍。

## 2. 收敛方向（P-NTAIL-86）

先在任意有限子集上证明。记 $T=2^j\ge32,\ W=G(8T)$，考虑 $3^T\le D<3^{2T}$。每个可能的 $D$ 由 (Y1) 取 $L=D,\ P=X-1$ 得该阶的权和至多 $CD$，所以每阶重数有限。若 $5W>3^{T/2}$，不同阶至多 $(2T+1)^2$ 个，整个块的一阶和至多 $9CT$。从 $T=32$ 起有 $5T^3\le3^{T/2}$，由端点和相邻项比值可证。故此时块和小于 $9CW/T^2$。

否则给每个 $D$ 选包含最大素数幂的 $q=3$ 或 5，$q^{v_q(D)}\ge3^{T/2}$。对同一个 $q$ 取达到 $W$ 的最小非负次幂 $L=q^v$。则
$$          W\le L\le qW\le3^{T/2},\quad L\mid D,\quad F(L)\ge8T . $$
对这组的 $Z_i^L$ 合并相同 Galois 轨道，记权和为 $w_O$，轨道点数为 $h_O=\varphi(D_i/L)$。设
$$                 U^2=\sum_O w_O^2/h_O . $$
这里所有轨道相异。因每阶 $d$ 两坐标都是 $d$ 次单位根，$\sum h_O\le\sum_{d\le3^{2T}}d^2\le3^{6T}$。Cauchy 给 $\sum w_O\le3^{3T}U$。

取 $B=3^{8T}$。若 $U>0$，按 [DEGREE.md §1.1](DEGREE.md) 在次数至多 $B$ 的空间中取各轨道重数 $(\lfloor B w_O/(h_O U)\rfloor-1)_+$，共至多 $B^2/2$ 个有理线性式。故有非零多项式的加权重数和至少为 $BU-2\sum w_O\ge BU/2>0$，它必非常数。由 (Y1) 得 $U\le2CL$。空组也成立。因 $h_O\le D_i/L$ 且 $\lambda_i\ge T$，合并轨道只使平方和增大，有
$$
             L T^2 \sum_i\frac1{D_i}\le U^2\le4C^2 L^2 .
$$
加两组，每块至多 $32C^2W/T^2$。按 $j$ 求和即可。右端移标三位只使 $\mathcal R_F$ 的相应尾部乘 64，所有步骤对任意有限部分成立，故 (Y2) 对全体成立。

## 3. 发散方向（P-NTAIL-87）

### 3.1 无须 $F$ 平滑的块权

设 $\mathcal R_F=\infty$。对 $j\ge9$ 定义
$$
 a_j=\min\left(1,\frac{G(2^{j-3})-G(2^{j-4})}{4^j}\right),\quad
 A_j=\sum_{9\le i\le j} a_i,\quad
 b_j=\frac{a_j}{1+A_j}.
$$
若 $b_j<2^{-j}$ 则把 $b_j$ 改为 0，$A_j$ 不变。所得非负列满足
$$
 \sum_{j\ge9} b_j=\infty,\qquad \sum_{j\ge9} b_j^2\le1,\qquad
       \sum_{9\le j\le m}4^j b_j\le G(2^{m-3}).                 \tag{Y3}
$$
事实上展开 $G(2^n)$ 为首项加非负增量，把每个增量在以后的 $4^{-n}$ 上求和给系数 $\tfrac43\,4^{-n}$。故取最小值以前的 $a_j$ 之和发散，截以 1 后仍发散。因 $a_j\le1$，修改前 $b_j$ 至少为 $\tfrac12\log((1+A_j)/(1+A_{j-1}))$，其平方至多为 $1/(1+A_{j-1})-1/(1+A_j)$。删去的总量有限。末式直接按增量相消。

### 3.2 整数标号和短关系

设 $C_0=2^{32}$。取 $a,b\ge1,\ D=3^a5^b,\ k=a+b\ge512$，以 $2^j\le k<2^{j+1}$ 编组。只保留 $b_j>0$ 的块。在区间 $1\le s\le N$ 上取
$$
 N=\left\lfloor\frac{D b_j}{C_0 k^2}\right\rfloor,\quad s\equiv1\bmod15,\quad
 Z=(\zeta_D,\zeta_D^s),\quad P_s=1+2D(2s-1),\quad \lambda_s=\log_3 P_s .
$$
$\zeta_D$ 为原始 $D$ 次单位根。$P_s$ 是 $3\bmod4$、$1\bmod 2D$ 的整数，因 $2s-1$ 不含 3、5，所有 $D,s$ 间标号互异。两轴阶为 $D$，$k\le\lambda_s\le4k$，后者用 $P_s<5D^2\le5^{2k+1}<3^{4k}$。又 $b_j\ge1/k$，从 $k=512$ 起有 $3^{k/2}\ge2C_0 k^3$，故 $N\ge\sqrt D$ 且至少为未取整值的一半。

取 [DEGREE.md (D1)](DEGREE.md) 的
$w(u,v)=\max(u_++v_+,(-u)_++(-v)_+)$。删去所有存在 $t\mid D$ 和本原整数对 $(u,v)$ 满足
$$
        u+vs=0\bmod t,\qquad t>k^{12}w(u,v)^4                 \tag{Y4}
$$
的 $s$。固定 $t$，若有候选，则两坐标绝对值均小于 $t^{1/4}/k^3$，至多 $9\sqrt t/k^6$ 对。任一可行对必有 $(v,t)=1$，故至多占 $N/t+1$ 个整数。因
$$
 \sum_{t\mid D}1/\sqrt t\le(1-1/\sqrt3)^{-1}(1-1/\sqrt5)^{-1}<5 ,
$$
删去的总数至多 $45(N+\sqrt D)/k^6\le N/240$。留下的个数至少为 $N/15-N/240=N/16$。因而
$$
 \sum_i 1/D_i\ge
 \sum_{j\ge9}\frac{b_j}{32C_0}
 \sum_{2^j\le k<2^{j+1}}\frac{k-1}{k^2}=\infty
$$
（每个内和至少 $1/4$）。删去任意有限前缀仍然成立。所有形式成员在任一分开 3 和 5 的整块次序下都同轮，其 (9) 价格至少为这个一阶和的平方，连自配对也满足。以下说明所有 $L$ 上的 (Y1) 仍成立。

### 3.3 非二项式因子

固定任意有限部分、任意 $L$ 和 (Y1) 允许的 $P$。次数、重数对乘积相加，只须估计有理不可约因子 $H$。先设 $H\nmid H(X^2,Y^2)$。把 $Z_i^L$ 的相同轨道合并成一个，$d=D/g,\ g=(D,L)$，轨道形如 $(\zeta_d,\zeta_d^s)$ 的全部单位幂，大小 $\varphi(d)\ge d/2$，$d=1$ 亦如此。由 [TORUS.md (T4)](TORUS.md)，命中的轨道必有
$$
 d\le 4(\deg H)^2\le 4\cdot3^{2F(L)},\qquad
  k\le\log_3 D\le5F(L).
$$
故在下列平方和中只需取这些范围的项。对每个 $g$，令 $U_g$ 是只在此 $g$ 上合并达标轨道得到的 $\sqrt{\sum_O w_O^2/\varphi(d)}$。固定 $g,d$ 就固定了 $D$。每个 $s\bmod d$ 的标签数至多 $N/d+1$，故其在 $U_g^2$ 中按此 $d$ 合计至多
$$
 \frac{32k^2}d\,N(N/d+1)
 \le32\left(\frac{g^2 b_j^2}{C_0^2 k^2}+\frac{g b_j}{C_0}\right).
$$
固定 $k$ 最多 $k-1$ 个 $D$。每个块中 $\sum_D 1/k^2\le1$，且不同阶数至多 $4\cdot4^j$。若最大所涉块为 $m$，$2^m\le5F(L)$ 给 $G(2^{m-3})\le L$，故 (Y3) 给
$$
 U_g^2\le32\left(\frac{g^2}{C_0^2}+\frac{4gL}{C_0}\right).
$$
以带 $\varphi(d)^{-1}$ 权的欧氏范数作三角不等式，合并所有 $g$ 后 $U\le\sum_g U_g$。$g$ 只取 $L$ 中支撑于 3、5 的约数，所以 $\sum g\le 2L,\ \sum\sqrt g\le5\sqrt L$。再用 (T4) 和 Cauchy，$H$ 收到的加权重数和至多
$$
 \sqrt2\,U\deg H
 \le8(2/C_0+10/\sqrt{C_0})L\deg H < (L/100)\deg H .
$$

### 3.4 二项式因子

若 $H\mid H(X^2,Y^2)$，按 [DEGREE.md §1.2](DEGREE.md) 的复因子论证，单项式无贡献，其余只须对每个本原 $(u,v)$、$w=w(u,v)$ 和 $e\ge1$，证明
$$
 \sum_{i:\operatorname{ord}((\xi_i^u\eta_i^v)^L)=e}
          \frac{\lambda_i}{w\varphi(e)}\le L/100 .            \tag{Y5}
$$
这里不能先用 (T4) 把 $d$ 截断。仍固定 $g$，则 $d=D/g,\ t=d/e$ 满足 $u+vs=0\bmod t$。因此 $t\le k^{12}w^4$。每个 $D=gte$ 上至多 $N/t+1$ 个标号。由 $\varphi(e)\ge e/2$，每个 $D$ 对左侧至多贡献
$$
 8g\left(\frac{1}{C_0 k w}+\frac{k}{gew}\right) .
$$
对每个 $j$，第一项中 $t$ 的选择至多 $(1+12(j+1)+4\log_2 w)^2$，因为 $t$ 只含 3、5。用 $1+\log_2 w\le3\sqrt w$（例如 $\log w\le\sqrt w$，$\log2>1/2$），及 $\sum_{j\ge0}(j+1)^2/2^j=12$，得第一项括号内合计至多 $169\cdot9\cdot12/C_0$。对第二项，用 $D=gte\le ge k^{12}w^4$ 得 $k/(gew)\le k^4 3^{-k/4}$，同 $k$ 不到 $k$ 个选择，所以合计至多
$$ \sum_{k\ge512} k^5 3^{-k/4}
    \le \sum_{k\ge512} 3^{-k/8}< 8\cdot 3^{-64} . $$
这里 $k^{40}\le3^k$ 从端点起由相邻比值得，$3^{-1/8}<7/8$。乘回 $8g$ 并以 $\sum g\le2L$ 合计得到 (Y5)。至此两类因子同时满足 (Y1)。

## 4. 两个明确的次数范围和检验

设 $\ell(L)=\lceil\log_2(2L)\rceil$。
* 若 $F(L)=\lceil\sqrt{L\ell(L)}\rceil$，则 $j\ge 2$ 时 $G(2^j)\ge4^j/(8j)$。事实上 $G(2^j)\le4^j$，所以 $\ell(G(2^j))\le2j+1$，乘积 $G(2^j)\ell(G(2^j))>(2^j-1)^2$。故即使次数放到这个范围仍不足。它已容纳 [RANK_LIFT.md (R6)](RANK_LIFT.md) 的 $B$ 和两倍次数。
* 若 $F(L)=\lceil\sqrt L\,\ell(L)\rceil$，$j\ge4$ 时取 $L=\lceil4^j/j^2\rceil\ge2^j$ 得 $G(2^j)\le 2\cdot4^j/j^2$。于是 (Y2) 右端至多 $5120\max(C,C^2)/(J+2)$，用首项之前的积分即可。这是**若有** (Y1) 的结果。没有非零求值或系数控制能自动给出该范围。

两例都有 $F(L)\ge\log_3 L$，因 $\sqrt L\ge\log_3 L$。界线刻画的是扭点次数信息的力量，不适用于精确求值中的整数抵消。尤其没有用整数标号指代真实原生素数，没有对 $z=0$ 删除整线，也没有从一个小块的 Haar 质量推断任意真实历史。这里只处理 (I2) 所需的算术量，四类 targets 均不进入定义。

**重放。** 本目录运行 `python3 -I -B code/profile.py`。三种半径各查 $j=9,\ldots,89$ 的逆函数、增量、共同幂选择（共 243 组）。对 $512\le k\le1600$ 的三组 $D$ 检查 3267 个标号端点，另核 $32\le T\le1999$ 的大 $W$ 分支和两个最终系数。把 (Y4) 中的 $k^{12}$ 换为 32 作小规模删除检验，9 个阶各三种长度，先于模 15 筛选共排除 1256 个，最后保留 722 个，按 9 种 $L$ 验证投影同余、重数和二项式费用中的计数。实际部分对 $p\le500000$ 的全部 $D_p$ 仅含 3、5 的 22 个惰性素数，按 fibrekit 重新取阶。在 13 种 $L$ 下逐个重建投影生成元，检查 286 项、合并后共 267 轨道及各六个指数对的准确阶。多项式维数和轨道界的独立检验另见 `python3 -I -B code/degree.py`。
