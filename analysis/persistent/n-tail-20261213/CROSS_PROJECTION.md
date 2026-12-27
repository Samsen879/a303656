# 用两轴的实际公共约数估计跨组项

## 1. 仅给一边加上约数权（P-NTAIL-248 · PROVED）

取两组原阶标签 $U,Z$，允许每颗有任意非负重数。可以相交。记 $\mathcal Y(U,Z)$ 为 [SHAPES (Y3)](SHAPES.md) 的双线性版本，即一个方向的 (9) 总和，相同标签也用正确自项。这里给出一个不对称的 Cauchy 不等式。其中 $U$ 端用带约数权的 (W1)，$Z$ 端只在两个低位的 gcd 大于原项所用分子时才需加价。两端可交换。本节无 GRH 假设。

按 [TARGET §2](TARGET.md)，每个标签 $x$ 有 $h_x,g_x,H_x$ 及去尽 top $q$ 后的两轴 $m_x,n_x$，记 $r_x=[m_x,n_x]$，$I$ 仍取原 schedule C。令
$$
 b_x=\frac{I(r_x)}{H_x},\qquad
 F_x(d,e)=\min\{H_xd/h_x,H_xe/g_x\}.
$$
以下代数也允许形式奇阶，只要 $D_x=[h_x,g_x]>1$。同轮 $x,y$ 记
$$
 u=(m_x,m_y),\quad v=(n_x,n_y),\quad g=(r_x,r_y),\qquad
 f=\min\{F_x(u,v),F_y(u,v)\},\quad a=g/f .
$$
$g$ 无下标表示 gcd，$a$ 可以不是整数。则 $1\le f\le[u,v]\le g$，这里 $F_x(d,e)\le[d,e]$，因为有一轴长为 $H_x$。原价单项为
$$
                 Y_{xy}=\kappa_q b_x b_y\,f/I(g)                 \tag{C1}
$$
（含对角），由 [ENERGY (E4)](ENERGY.md)。异轮一切核为 0。定义
$$
\begin{split}
 \rho(n)&=\prod_{\ell^i\Vert n}(2i+1),\qquad
 K(n)=\tau(n)\rho(n)^2\prod_{\ell\mid n}\frac{\ell+1}{\ell-1},\\
 \Delta(g,a)&=\max\left(1,\max_{t\mid g}
           \tau(t)I(t)\min\{\sqrt{t/a},a/t\}\right),\\
 \mathcal E_s^+(U)
     &=\sum_{x,y\in U}\kappa_q q^s b_x b_y
                    \sqrt{K(r_x)K(r_y)}\,g/I(g),\\
 \mathcal R_{-s}(Z)&=\sum_{x,y\in Z}q^{-s}\Delta(g,a)Y_{xy}.
\end{split}                                                       \tag{C2}
$$
均按重数乘积计。则对任意实数 $s$，
$$
 \boxed{\qquad
 \mathcal Y(U,Z)^2\le \tfrac43\mathcal E_s^+(U)\mathcal R_{-s}(Z),
 \qquad
    1\le\Delta(g,a)\le\min\{a,2\sqrt a\}.
 \qquad}                                                          \tag{C3}
$$
因此 (C2) 的第二个费用逐项夹在只加 $q^{-s}$ 权的原价和 [WEIGHTED (W1)](WEIGHTED.md) 同样加权的上包络之间。若 $a>1$，$\Delta<a$。第一项端点的好处是只用**一颗**的约数权，§2 将证明对 [FACTOR_PRICE (P3)](FACTOR_PRICE.md) 无须更改入选条件。

### 1.1 证明跨组估计

记 $L=[d,e]$，$h(L)=\tau(L)\rho(L)$。固定 $q,d,e$，定义
$$
  B_U(z)=\sum_{\substack{x\in U:\ q_x=q\\d\mid m_x,\ e\mid n_x}}
                b_x\,\mathbf1_{z\le F_x(d,e)}
       \quad(0<z\le L),
$$
$B_Z$ 同理。由非负性，
$$
     \mathcal Y(U,Z)\le
      \sum_{q,d,e}\frac{\kappa_q}{I(L)}
                       \int_0^L B_U(z)B_Z(z)\,dz .              \tag{C4}
$$
每对标签单取 $d=u,e=v$ 已经足够，因为 $I([u,v])\le I(g)$。这没有使用不同 $d,e$ 对应的阈值事件相互独立。

用 Cauchy，平方后的 $U$ 侧权取 $q^s h(L)\sqrt{L/z}$，$Z$ 侧取倒数，两侧都有 (C4) 的公共系数。对任意同侧的一对 $x,y$，置
$t_{de}=\min(F_x(d,e),F_y(d,e))\le\min(f,L)$。两边积分掉阈值后，去掉 $\kappa_q b_x b_y$ 和 $q^{\pm s}$ 的项分别为
$$
 2\sum_{d\mid u,e\mid v}\frac{h(L)\sqrt{L t_{de}}}{I(L)},
 \qquad
 \frac23\sum_{d\mid u,e\mid v}
          \frac{t_{de}^{3/2}}{\sqrt L\,h(L)I(L)} .              \tag{C5}
$$
权在 $z=0$ 可积。$L\mid g$，同一 $L$ 至多 $\rho(L)$ 对 $(d,e)$，因为 $\max(v_\ell(d),v_\ell(e))=i$ 恰有 $2i+1$ 种指数对。

左边利用 $\sqrt{L t_{de}}\le L$，括号内未乘 2 的和至多
$$
  \sum_{L\mid g}\tau(L)\rho(L)^2\frac L{I(L)}
      \le \tau(g)\rho(g)^2\frac g{I(g)}
                           \sum_{t\mid g}\frac{I(t)}t
      \le \frac g{I(g)} K(g).
$$
这是因为 $I(g)\le I(L)I(g/L)$，而 $I(\ell^i)\le2$，几何和为 $1+2/(\ell-1)$。$K(g)\le\sqrt{K(r_x)K(r_y)}$。

右边取 $t=g/L$，有
$$
  \frac{\min(f,L)^{3/2}}{\sqrt L\,f}
                 =\min(\sqrt{t/a},a/t),\qquad
     \frac{I(g)}{\tau(L)I(L)}
         \le \frac{\tau(t)I(t)}{\tau(g)} .
$$
因此右边至多 $(2/3)f\Delta(g,a)/I(g)$，这里确实对 $\tau(g)$ 个 $L$ 取了平均。相乘得 (C3) 第一式。下文若希望更紧，可以直接保留 (C5) 的右和。

### 1.2 可计算的乘子

任意奇数 $t>1$ 有 $\tau(t)I(t)<t$，逐素数幂用 $2I(\ell)<\ell$。再有
$$
             \tau(t)I(t)\le2\sqrt t .
$$
分别除以 $\sqrt{\ell^i}$，$i\ge1$ 的最大值在 1，因为 $(i+2)/(i+1)\le3/2<\sqrt3$。可能大于 1 的只有 $3,5,7$，三个比值之积 $512/(27\sqrt{105})<2$。代入 (C2)，在 $t\le a$ 和 $t>a$ 两段得到 (C3) 第二式。取 $a>1$ 时 $t>1$ 及 $t=1$ 各自都严格小于 $a$。

更一般地对每个整数 $k\ge2$ 有
$$
 \Delta(g,a)\le D_k a^{1/k},\qquad
 D_k=\prod_{\substack{\ell<4^k\\\ell\text{ 奇素数}}}
        \max_{0\le i\le 2k}(i+1)I(\ell^i)\ell^{-i/k}.            \tag{C6}
$$
$\ell\ge4^k$ 时 $2(i+1)\le4^i$ 对 $i\ge1$ 成立，较小素数从 $i=2k$ 起比值递减，因 $1+1/(2k+1)<3^{1/k}$。所得 $\tau(t)I(t)\le D_k t^{1/k}$ 代回两段即得。于是只要 $a\le q^{ks}$，这一对在 $\mathcal R_{-s}$ 内就只用付至多 $D_k$ 倍的原价。特别 $s=1/2,a\le q$ 时只需两倍。关于 $a$ 还有单标签界
$$
      a\le\max\!\left\{\frac{D_xD_y}{H_x\min(h_y,g_y)},
                       \frac{D_xD_y}{H_y\min(h_x,g_x)}\right\}.  \tag{C7}
$$
例如 $g/u\le(r_x/m_x)(r_y/m_y)\le(D_x/h_x)(D_y/h_y)$，第一步逐素因子比较，第二步允许加回 $q$。再除以 $H_x/h_x$ 或 $H_y/h_y$ 即得相应两界，另一轴相同。

**检验。** `python3 -I -B -S code/cross_projection.py`。先用 [GRAM §1](GRAM.md) 的两组真素数确认普通 Cauchy 的失败比为 $4/3,3/2$，再查本节的同组和交换两侧。共做 210 组真实、45 组形式面板检查。在各面板内按互异阶对缓存，共计 6042、1598 个有序项，展开 (C5) 的 25133、30954 个约数格。$a>1$ 的 900、1200 项均有严格节省。对 (C5) 的平方根取 $2^{-72}$ 下整，检验两侧下界的乘积仍能覆盖 (C4) 的平方；两式上界的检验另用 $\sqrt{Lt_{de}}\le L$、$\Delta^2$ 和有理数比较。$a$ 和 (C7) 逐项核对。

## 2. 同一个分裂范围足以支付 $\mathcal E^+$（P-NTAIL-249 · CONDITIONAL）

假设 $\mathrm{GRH}_{9,25}$，即对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根，数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。按 [FACTOR_PRICE §§1–3](FACTOR_PRICE.md) 的 $j_\diamond=2^{8192}, j\ge j_\diamond,\ X=2^j,V=\log X,P=1+V,k,Y,L,S,T,F,G,J,R_m,W_*$ 和 $U_j(s)$。则对 $0\le s\le1/2$，
$$
   \mathcal E_s^+(U_j(s))\le e^{-T/2},\qquad
   \mathcal E_s^+\left(\bigcup_{j\ge j_\diamond}U_j(s)\right)
                              \le j_\diamond^{-60}.              \tag{C8}
$$
关键是 $\tau$ 的大幂在单个素数的高次幂处要收回一部分。否则与 (P3) 的 $J(m)$ 不能同时使用。

### 2.1 保留不同素因子的权

取乘性函数
$$
        N(n)=\tau(n)^3\rho(n)^3 2^{\omega(n)}\le\tau(n)^{10}.
$$
每个因子都次乘（即 $N(ab)\le N(a)N(b)$），$\rho(n)\le\tau(n)^2$。在 (P1) 的证明中把 $A$ 换成 $A\sqrt{K(r)}$，组内使用 $I([r,r'])\le2^{\omega(r)}2^{\omega(r')}$。对固定 $r$ 用
$$
 \sum_{r'\le X/(Qc)}2^{\omega(r')}(r,r')
       \le \frac{XP}{Qc}\sum_{d\mid r}2^{\omega(d)}
           =\frac{XP}{Qc}\rho(r).
$$
这是因为 $\sum_{t\le z}2^{\omega(t)}\le z(1+\log z)$。$K(r)$ 中最后的素数乘积至多 $(e^4P)^2$，逐项用 $(\ell+1)/(\ell-1)\le(1-1/\ell)^{-2}$。用原来的 $w_{q,Q}(c)$，其分母除 $\operatorname{rad}(c)$ 外的 $\prod i^2$ 至多 $\tau(M)^2$。从而对任意单窗 $U$ **无条件**有
$$
        \mathcal E_s^+(U)
            \le\frac{8e^{16}P^6}{X}
                     \sum_{p\in U}N(M)\frac{A^2 q^s}{G}.         \tag{C9}
$$
$\mathcal E_s^+$ 的向量即 (W2) 中每颗标签先乘 $\sqrt{K(r)}$，故跨组所用的三角不等式可直接沿用，(C9) 不需要原价自身正定。

### 2.2 短模数的长度

置 $w=11/10$。我们要使用的调和和为
$$
 \sum_{\substack{m\le X\\m\ {\rm odd}}}
            \frac{\tau(m)^3N(m)^w J(m)}m \le (e^4 P)^{2^{36}} .  \tag{C10}
$$
对任意素数 $\ell$，$N(\ell^i)^w\le32(i+1)^7$，因为 $2i+1\le2(i+1)$，$2^{4w}<32,\ 6w<7$。按 (P5) 的证明，局部常数只须
$$
 32\left(\sum_{i\ge1}\frac{(i+1)^{10}}{3^{i-1}}
                   +2^{10}\sum_{i\ge1} i^{-2}\right)<2^{36}.
$$
第一和从 30 起相邻比至多 $1/2$，可直接核。若一开始在 $m$ 上用 $N(m)^w\le\tau(m)^{11}$，第二个级数就不会收敛。

另一方面 $M/m$ 上可用 $\tau^{11}$。置
$$
      k'=\lceil4k/7\rceil,\qquad Y'=X^{1/k'}\le Y^{7/4},
       \qquad b=22k'+11 .
$$
把 (W8) 的装箱用于 $M/m$，得
$$
 N(M)^w\le N(m)^w\,2^{11k'}
             \sum_{\substack{r\mid M/m\\r\le Y'}}\tau(r)^b .
$$
因此在 (P7) 改用 (C10)、(P6)、(W7)，
$$
 \mathcal A'=\sum_p\sum_{m\mid[A,B]}R_m N(M)^w
 \le 2^{11k'}(e^4P)^{2^{36}} X
       \left(8 P^{2^{b+1}}+
             \frac{2\cdot10^6 V^3}{Y^{1/4}} P^{2^b}\right)
 \le X e^{V^{0.41}} .                                            \tag{C11}
$$
两项来自同一个 $m,u,v,r$ 的分裂估计，误差长度为 $Y'$，没有加一次额外的平滑数长度。由 (P8) 的原 $\mathcal B$，Hölder 给出
$$
 \sum_p W_* N(M)\le F^{-1}\mathcal A'
                 +F(\mathcal A')^{10/11}\mathcal B^{1/11}
 \le X\left(e^{-T+V^{0.41}}
       +e^{T+10 V^{0.41}/11-\sqrt V/(44k)}\right).
$$
置 $v_0=\log_2 V>32k-1$。$22k'+20\le0.4v_0$，(C11) 取对数的正项总和（除 $X$ 后）至多 $2^{22k'+20}\log P\le V^{0.41}$。另有 $V^{11/400}\ge2000,\ V^{1/16}\ge1000k$，故 $T\ge2000 V^{0.41}$、$\sqrt V/(44k)>20T$。比较方法与 (P7) 相同，在 $k=256$ 用整数幂，线性式由系数比较，指数函数除以 $v_0+3$ 递增。代入 (C9)，$\log(16e^{16}P^6)\le V^{0.41}$。跨窗照 (P4) 对半范数求和，得到 (C8)。

**校验。** `python3 -I -B -S code/cross_weight.py`。399 个局部幂、7744 个 $k$ 和级数端点通过。对 $7\le j\le16$ 的 6140 个标签做了 46851 个约数的次乘检查，以及 27318 个固定 $q,Q,c$ 的有序项的行界和组界检验。测试用 $\sqrt{K(r_x)K(r_y)}$ 的下整检查组价，并独立检查逐行整数权。

### 2.3 更弱的附加条件

取 [FACTOR_PRICE (P11)](FACTOR_PRICE.md) 的 $b_N$ 和相同的 $s$。在本节的 $\mathrm{GRH}_{9,25}$ 之外，假设 **$S_{\rm cross}(s)$** 为对每个正整数 $N$ 皆有
$$
 \begin{split}
      \mathcal Y(b_N)+2\sum_x L_{A_{4,*}}(x)b_N(x)
                                      &\le 0.038818519988250876,\\
                       \mathcal R_{-s}(b_N)&\le j_\diamond^{40}.
 \end{split}                                                       \tag{C12}
$$
则推出 **T**。确实由 (C3)，$\mathcal R_{-s}(b_N)\le\mathcal E_{-s}(b_N)$，所以 (P11) 推出 (C12)。把中间已知面板 $A_{4,*}$ 与 $b_N$ 分别作 (C3) 的 $Z$ 端，不需要在 $\mathcal R$ 上作 Cauchy。由 [WEIGHTED §2](WEIGHTED.md)，$\mathcal R_{-s}(A_{4,*})\le\mathcal E_0(A_{4,*})<1$。以 (C8) 估 $U$ 端，允许两个方向的交叉，合计新增
$$
        \le 2\sqrt{4/3}\,j_\diamond^{-30}(1+j_\diamond^{20})
                 + j_\diamond^{-60}<10^{-18}.
$$
故 (C12) 第一行加前缀原价后仍有严格余量。任何有限面板都包含在相应的三组内，原价全非负，先前历史、四个 parity class、固定零目标均无需特殊限制。

第二行可以只对 $a>q^{ks}$ 的有序项求和并把门槛换成 $j_\diamond^{40}-D_k$，$k\ge2$ 在这里是 (C6) 的任意固定整数，因为第一行中的 $\mathcal Y(b_N)<1$。例如 $s=1/2$ 时只管 $a>q$ 且可减去 2 即足。根据 (C7)，这要求至少一端的 $D/\min(h,g)$ 或 $D/H$ 较大。**一般的 (C12) 未证明**，特别是对任意 $j<j_\diamond$ 没有渐近通行证。

## 3. 一个真实余集样本（P-NTAIL-250 · FINITE COMPUTATION）

用 [FACTOR_PRICE §4](FACTOR_PRICE.md) 的 6、7 格合并，取 $s=1/2$，这里仍是 $L=\sqrt X,F=1$ 的分类实验。7057 颗真素数，1037 个 top，267277 个同轮有序项含自项。其中 176430 项有 $\Delta<a$，14823 项有 $\Delta>\sqrt q$。后者不能由 $q^{-1/2}$ 抵消全部附加系数。最大的 $\Delta^2/q=67108864/203391$，一对为 $(1126509931,622518751)$。

|费用|下整和乘 $10^{28}$|上整和乘 $10^{28}$|
|---|---:|---:|
|$\mathcal Y$|1584811330358285514156612|1584811330358285514423889|
|仅乘 $q^{-1/2}$ 的 $\mathcal Y$|195602371442836968984262|195602371442836969251539|
|$\mathcal R_{-1/2}$|1231325824669914736686681|1231325824669914736953958|
|$\mathcal E_{-1/2}$|11914579526149975569462633|11914579526149975569729910|

重放 `timeout 450 python3 -I -B -S code/cross_projection.py .work/full4.bin`。先按原始表中的 $p,q,h,g$ 选出两格，对入选者用 fibrekit 重求阶。每项直接算 (C1) 和有理的 $\Delta^2$，核 $\mathcal E_0$ 为原价乘 $a$，平方量乘 $10^{56}$ 后向下整再作整数平方根，上界逐项加 1。原窗耗时 93.131 秒，数据来源见 [SMOOTH §5.4](SMOOTH.md)。这四列都只在选中集合内部，不含它与其余有限标签的交叉。整表不是 (C12) 的验证。
