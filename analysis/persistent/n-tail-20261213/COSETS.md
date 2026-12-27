# 同一个非零目标的多陪集交点与投影

[TRIANGLE §1](TRIANGLE.md) 估单对，[MOMENT §1](MOMENT.md) 还给出所有对的方差。这里让一个辅助多项式同时处理任意多对。结果对尾部的作用是控制指定低位 $d$ 的二次集中，在 $d$ 只有一部分同时整除两阶时可以省幂。以下证明自足，不依赖外部引理。

## 1. 任意前 s 个的平均（P-NTAIL-225 · PROVED）

设 $p$ 素，$x,y\mid p-1$ 为正数。选取大小为 $x,y$ 的两个乘法子群的 $s\ge1$ 个**互异有序陪集对**。记这些对在同一个非零和 $z$ 处分别有 $N_i$ 个解，解的两个分量均为非零元。令 $L=xy$，则
$$
    \boxed{\quad \frac1s\sum N_i\le1+4K,\qquad
            K=\max\{(L/s)^{1/3},L/p\}.\quad}                       \tag{C1}
$$
若 $E=\sum N_i$，还有
$$
    \boxed{\qquad \sum N_i^2\le 2(1+4L/p)E+20\sqrt{LE}.\qquad}     \tag{C2}
$$
特别是 (C2) 可以用子集自己的总数 $E$。这两个式子从未把不同陪集对的目标分别取最大。

### 1.1 辅助多项式

同除以 $z$ 后可取 $z=1$。交换轴使 $x\ge y$。若 $y\le4K$，则逐行界足够。设 $y>4K$，记
$$ U=L/(sK^2)\le K . $$
同一对陪集中的两个不同解，其对应坐标的比 $\xi,\eta$ 均不是 1，且不相等。给定比就由 $a+b=\xi a+\eta b=1$ 唯一恢复第一解，第二解也就确定。所有对合计 $\sum_i N_i(N_i-1)\le (x-1)(y-1)\le L$，故均值 $\le1+\sqrt{L/s}=1+\sqrt U K$。若 $U\le16$ 已得 (C1)。

于是 $K\ge U>16$，且 $L>16K^2,\ p\ge L/K>16K$。取
$$
   m=\lfloor U/3\rfloor,\quad I=2m,\qquad D_0=0.92 L/K.
$$
对以下单项构造模 $p$ 的线性组合，所有指标为非负整数，
$$
        X^{i+jx}(1-X)^{ly},\qquad i<I,\quad jx+ly\le D_0 .
$$
候选项数至少为 $I D_0^2/(2L)$，因为三角形内逐坐标下取整后仍合格。一对陪集在和为 1 的解上由 $(X^x,(1-X)^y)=(u,v)$ 指定，且两对陪集的解不交。要求组合在每个这样的解上从 0 阶到 $m-1$ 阶的导数消失。具体用 $[X(1-X)]^d$ 乘 $d$ 阶导数，提出 $X^{jx}(1-X)^{ly}$ 代为 $u^jv^l$，余下为次数至多 $i+d$ 的多项式。令加权和作为多项式恒零即可。所有 $s$ 对要求合计至多 $s(mI+m(m-1)/2)$ 个齐次线性条件。候选项数至少 $0.92^2 sUm>(5/2)sm^2$，故有非全零的系数解。

此组合不是零多项式。取非零系数所在最小 $j$，除去 $X^{jx}$ 后看这一组，换为变量 $Y=1-X$。因 $I<y$，各 $l$ 的次数段 $[ly,ly+I-1]$ 不交，段内从 $(1-Y)^i$ 到 $Y^i$ 可逆。故该组非零，非零项数至多
$$
 I(D_0/y+1)\le \frac23(0.92+1/4)x<x .
$$
各次数均小于 $D_0+I<p$，因 $0.92+2/(3\cdot16)<1$。在 $Y=1$ 处按非零项数取从 0 阶起的导数，其降阶乘 Vandermonde 行列式是不同次数的差的乘积，模 $p$ 不为零。故这一组不能有 $x$ 重根，不能与其余组抵消。

组合的每个指定解因此至少有 $m$ 重，因 $m<p$ 且解避开 0、1。次数小于 $D_0+I$，用 $m>(1/3-1/16)U$ 得
$$
      \frac1s\sum N_i <\frac{D_0+I}{ms}
         =0.92 UK/m+2/s<1+4K ,
$$
最后用 $K>16$。各范围已穷尽。

### 1.2 去掉从大到小排列的末段

按 $N_i$ 降序排列，(C1) 可用于每个前缀。令 $P=1+4L/p,\ T_i=(N_i-P)_+,\ c=4 L^{1/3}$，则 $T_i\le c i^{-1/3}$。对任意 $b>0$ 有
$$
 \begin{split}
 \sum N_i^2
  &\le 2PE+\sum T_i^2
     \le 2PE+bE+\sum_i T_i(T_i-b)_+\\
  &\le 2PE+bE+\int_0^{(c/b)^3}
                     (c^2 t^{-2/3}-bc t^{-1/3})\,dt
    = 2PE+bE+96L/b.
 \end{split}
$$
被积函数在此段非负且递减。若 $E>0$ 取 $b=\sqrt{96L/E}$ 并用 $4\cdot96<400$，得 (C2)。零和情形直接成立。

## 2. 两轴的真实投影（P-NTAIL-226 · PROVED）

沿用 [WEIGHTED §1](WEIGHTED.md) 的 $A,B,C,D,H,M,q,r$。记短阶 $f=\min(h,g)$，$n=(h,g)$。对 $d\mid r$ 记 $v=(n,d)$。两个模 $D$ 的指数作 Haar 独立选择，给定它们模 $d$ 的余数，令 $\eta_{p,d}$ 是该条件下 $F_p$ 的概率。记
$$
          R_p(d)=H^2\int\eta_{p,d}^2\,d\mu .
$$
则总有 $R_p(d)\le d$。当 $z_p=0$ 时 $R_p(d)$ 恰为 0 或 $d(H/D)^2$。当 $z_p\ne0$ 时有
$$
     \boxed{\quad R_p(d)
          \le 2dv/f + 8H/p +20\sqrt{Hdv}/f .\quad}                  \tag{C3}
$$
尤其在 $H\asymp f^2$ 的情形，最后一项除以 $d$ 只含常数和 $\sqrt{v/d}$。若只用单对上的交点界，可能要 $d>v^2$ 才有同方向的幂节省。

**证明。** 记 $x=h/(h,d),y=g/(g,d)$，此处不必排序。两余数正好给出 $dv$ 对互异子陪集，各概率 $1/(dv)$，$xy=Hf/(dv)$。设这些对的解数为 $N_i$；总数 $E\le f$。由定义
$$
             R_p(d)=\frac{H}{fxy}\sum_i N_i^2 .
$$
逐对最多 $\min(x,y)$，又 $\max(x,y)\ge H/d$，故 $R_p(d)\le d$。零目标总解数为 0 或 $n$，非空子对上的解数为 $(x,y)=n/v$，给出整线等式。非零目标对全部子对用 (C2) 及 $E\le f$ 得 (C3)。每轴未被该标签读取的位只作独立补齐。这一论证遍历全部余数，从未从一个小块推断其投影。

### 2.1 每个低位模数的行和

对任意有限面板的一个子集 $U$，令
$$
   T_U(q,d)=\sum_{\substack{p\in U,\ q_p=q\\d\mid r_p}}
                       \frac{I(r_p)R_p(d)}{H_p}.
$$
所有先前 targets 和面板内的其它素数仍进入历史 $P_{q^-}$。在原 schedule C 下，
$$
 \boxed{\quad
   \sum_q\kappa_q\ \mathbb E_{P_{q^-}}
        \left(\sum_{p\in U:q_p=q}\tau_p\right)^2
       \le 2 \sup_{q,d} T_U(q,d)
             \sum_{p\in U}\frac{I(r_p)\tau(r_p)}{H_p}.
     \quad}                                                       \tag{C4}
$$
$\tau_p$ 是完整新块命中比例，$\tau(r)$ 是约数个数。空面板取零。这里是 (N) 的接口，没有以实际投影替换 T 的原算术价格。

固定一对同轮标签，先按 R01 §4 的支撑并边际付 $I([r,r'])\le I(r)I(r')$，把 $\tau_p\tau_{p'}$ 转至 Haar。给定两轴模 $d=(r,r')$ 后，其余低位按 CRT 独立；两个新块已经分别求过平均。条件期望的乘积积分不超过 $\sqrt{R_p(d)R_{p'}(d)}/(H_p H_{p'})$。同一标签重复时取 $d=r$，等式仍然成立。按 $d$ 分组后将准确 gcd 放宽为同时整除，**保留该组原有的 $R_p(d)$**，由非负性可行。取 $\kappa_q\le2$，得到
$$
   2\sum_{q,d}\left(\sum_{q_p=q,\ d\mid r_p}
                     I(r_p)\sqrt{R_p(d)}/H_p\right)^2.
$$
内和均限 $U$。平方用带权 Cauchy 后一因子为 $T_U(q,d)$，另一因子去掉 $R_p(d)$，求和即 (C4)。

### 2.2 检验

`python3 -I -B -S code/cosets.py`。奇素数 $p\le600$ 的 6916 组 $x\ge y$，共 1330863 个非空陪集对的排序前缀，逐个用整数核对 (C1)、(C2)，70 个前缀触发多项式分支。另查 $p=65537,786433,196831$ 的六组子群，分别有 63、125、2304、33、506、389 个前缀触发此分支。对 $U$ 在 $16.01$ 至 $1600$ 的百分网格另核常数。实际投影在 $p\le400$ 的所有惰性素数、四类、全部非空固定目标和全部 $d\mid r$ 逐点检查，非零目标 53930 组，零整线 110 组。
另用 [BATCH §4](BATCH.md) 的 7 个面板、依赖先前坐标的历史核，四类各对全零、通过原点和混合三组固定 targets 验算 (C4)，84 次全通过。

## 3. 临界长短轴比例处的行和（P-NTAIL-227 · CONDITIONAL）

本节唯一外部假设为 $\mathrm{GRH}_{9,25}$。对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。引用 [SPLITTING (F6)](SPLITTING.md) 的本地证明。

设 $X=2^j,V=\log X\ge10^5,P=1+V$。本节用 $Q>1$ 作裕量，与原轮乘积记号无关。要求
$$
      T=Q^{1/12}\ge10^{12}P^{12}.
$$
从 $X<p\le2X$ 的惰性素数中任取子面板 $U$，全部 $z_p\ne0$，并满足
$$
 \begin{gathered}
  1<A\le X^{1/4},\quad C<Q,\quad
         \sqrt{AX}/Q<B<Q\sqrt{AX},\qquad \tau(M)\le T,\\
                 q\ge \sqrt A\,Q^{12}.                           \tag{C5}
 \end{gathered}
$$
则所有先前 targets 下有
$$
 \boxed{\quad
       \sup_{q,d}T_U(q,d)\le Q^{-3/2},\qquad
       \sum_q\kappa_q\mathbb E_{P_{q^-}}
                \left(\sum_{p\in U:q_p=q}\tau_p\right)^2\le Q^{-1}.
          \quad}                                                \tag{C6}
$$
与 [BANDS §2.2](BANDS.md) 合用的意义是原来必须保留 (B6) 的部分可以再交上 $q<\sqrt A\,Q^{12}$。即使 $q$ 是小于 $A$ 的固定幂，也可以在供给相应裕量时适用。

### 3.1 已被低位指定的因子

固定 $(q,d)$，只看该行中的素数。$qd\mid M$，$q\nmid d$，可取 $qd\le X$。写
$$
       e=d/v,\quad W=A/\sqrt e,\qquad
       n=MC/(AB)\le\sqrt X Q^2/A^{3/2},\qquad
       e\mid D/n=AB/C^2 .                                        \tag{C7}
$$
由 $v\le n$ 与 $n/f=C/A$，(C3) 给
$$
              \frac{A R_p(d)}d\le10Q+30Q W .
$$
若 $e\ge A Q^{-10}$，则右侧 $\le40 q Q^{-6}$。用 $I(r)\le T,1/H=A/M\le2A/X$，并以 $X/(qd)$ 计所有可能的 $M$，这部分给 $T_U(q,d)$ 至多 $80 T Q^{-6}$。

余下有 $e<A Q^{-10}$，故 $W>1$。此时选 $u\mid A,w\mid B$，写 $b=uw$。另选整数 $z\ge1$（因子计数用，与固定 targets 无关），使
$$
        W\le qb Q^{-3},\qquad d W z\le\sqrt X Q^{-3}.             \tag{C8}
$$
分两种情形。

- 若 $q\mid AB$，取 $b=q,z=1$，共有两种轴向。第一式因 $A\le q^2 Q^{-24}$，第二式因 $d\le ne$，于是 $dW\le\sqrt X Q^2\sqrt{e/A}<\sqrt X Q^{-3}$。
- 若 $q\nmid AB$，则 $q\mid n$，故 $v\le n/q$。从 $e$ 出发依次乘上 $(AB/C^2)/e$ 的带重素因子，首次 $b\ge W Q^3/q$ 即停。因 $B>C^2$（$X>Q^{12}$），且末值至少 $A$，可以停下。所有因子属于 $D$，每步至多乘 $q$。置 $z=b/e$。若 $z=1$，上述第二式仍成立。若 $z>1$，则 $z<W Q^3/e$，所以
$$
     dWz\le\sqrt X (Q^2/q)\sqrt{e/A}\ z
        <\sqrt X\, \frac{Q^5\sqrt A}{eq}
        \le\sqrt X Q^{-7}.
$$
$b\mid AB$ 允许逐素数向两轴分配，包括有公共素因子时。若有多种选择，任取一种固定分配，不用额外的互素条件。

### 3.2 分裂计数

对已选 $(u,w)$ 用模数 $m=[qd,u,w]\mid M$，按半指数的两个轴序应用 (F6)，只放宽 $\log p\ge1$。每组主项为 $8X/(b\varphi(m))$，误差为 $2\cdot10^6\sqrt X V^3$。对这部分 $T_U(q,d)$，权至多 $80 Q T\cdot dW/X$。对主项与误差分别用 (C8)。主项可不区分 $e$，对每种 $(u,w)$ 仅用一次分裂界。误差可对同组标签中 $1/z$ 的最大值付费，再放宽为所有可能的 $e,z$ 的和。于是有
$$
 T_U(q,d)
 \le 80 T Q^{-6}
    +80T Q^{-2}\left( 8T^3 P+
                2\cdot10^6 V^3(2+T^2P^2)\right)\le Q^{-3/2}.
$$
此处用了
$$
 \sum_{u,w\ {\rm used}}\frac{qd}{\varphi([qd,u,w])}
       \le\sum_{l\le X/(qd)} T^3/l\le T^3 P,\qquad
 \sum_{e\mid d}\sum_{z\le X}\tau(ez)/z\le T^2 P^2.
$$
第一式按 $m=qdl$ 分组，$\tau(m)\le T$ 只对实际用到的模数要求，各有至多 $T^2$ 种对。第二式因 $\tau(d)\le T$，并按有序因子分解得 $\sum_{z\le X}\tau(z)/z\le P^2$。这两步不对所有可能 $M$ 强加最大约数假设。

最后按每个 $A\le X^{1/4}$ 作模数应用 (F6)，如 [BANDS (B5)](BANDS.md) 的第一式，$\sum A\le10^7 X P^3$。故 (C4) 中除上确界外的因子至多 $4\cdot10^7 T^2 P^3\le Q^{1/4}$，足得 (C6)。整个估计不依赖不同窗的历史相互独立。

### 3.3 检验

运行 `python3 -I -B -S code/rows.py` 和 `timeout 240 python3 -I -B -S code/rows.py .work/full4.bin`（输入见 [SMOOTH §5.4](SMOOTH.md)）。这是检查 (C7)、(C8) 的代数和求和步骤，小窗不具备 (C6) 的起点。先置 $Q=21/20$，只保留 $A>1,C<Q$、比例和 top 条件，$p\le250000$ 无命中。对全表扫描，先依 $B^2>8M/9$ 必要条件粗筛，再精确算不等式，18 个素数的 434 个 $d$ 中用等差上界 324 次、已知 $q\mid AB$ 103 次、无需扩充 $e$ 7 次。另取 $Q=51/50$，在 15666 组形式 $M=nAB$ 检验四分支，各 36234、28489、29065、208 次，最后一项专门覆盖扩充。求和则用 $X=61,137,221$ 的全部奇 $qd\le X$。
