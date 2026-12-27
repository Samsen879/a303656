# 大阶范围的联合消元

本篇从 [SPLITTING.md (F6)](SPLITTING.md) 直接估计 (9) 连同交叉项。两个指数的重要区别是：较小的指数给出 $1/H$，较大的指数有一个因子可以和 top 一起使用。只知道两个指数各自的边缘分布不足以运行下文估计。

## 1. 保留 top 的有序项和（P-NTAIL-209 · PROVED）

对每个惰性 $p>5$，仍用 $D=[h_p,g_p],H=\max(h_p,g_p),q=P^+(D),r=D/q^{v_q(D)}$。按 [TARGET §2](TARGET.md) 的 schedule C，$I(r)=\prod_{\ell\mid r}(1-\delta_\ell)^{-1},\ \kappa_q=1/(4\delta_q(1-\delta_q))$。用 [SPLITTING §2](SPLITTING.md) 的 $M=(p-1)/2$，但**按大小重排**两个指数，
$$
       A=\frac M H\le B=\frac M{\min(h_p,g_p)},\qquad
                 C=(A,B)=M/D,\quad B/C=D/\min(h_p,g_p).
$$
本篇的 $B$ 无下标表示整数。用 $\tau(n)$ 表示正约数个数。对有限素数集 $U$ 取 [GROWTH.md (G2)](GROWTH.md) 的正定上界，直接记成
$$
 {\cal E}(U)
   =\sum_q\kappa_q
     \sum_{\substack{p,p'\in U\\q_p=q_{p'}=q}}
                 \frac{I([r_p,r_{p'}])\,(r_p,r_{p'})}{H_p H_{p'}} .
                                                                    \tag{W1}
$$
每一项均上界原价中的相应项。对角用 $H/L\le r$，异素数沿任一端长轴取共同低阶 gcd。这个上界的平方根是半范数，因为令 $j(d)=\sum_{e\mid d}\mu(d/e)e/I(e)$，就有
$$
     {\cal E}(U)=\sum_q\kappa_q\sum_d j(d)
           \left(\sum_{\substack{p\in U\\q_p=q,\ d\mid r_p}}
                                      \frac{I(r_p)}{H_p}\right)^2 .
                                                                    \tag{W2}
$$
$d$ 只取奇数。局部非负性见 [SHAPES §1](SHAPES.md) 的 $J(d)$。使用三角不等式及跨窗 Cauchy 时只使用这个上界或另有证明的正定核；原 (9) 本身不能如此处理，见 [GRAM.md](GRAM.md)。

设 $X\ge4,\ V=\log X$，$U\subset (X,2X]$。则
$$
              \boxed{\quad
       {\cal E}(U)\ \le\ \frac{8(1+V)}X
                    \sum_{p\in U}\frac{A_p^2 \tau(M_p)^3}{q_p}.
                \quad}                                             \tag{W3}
$$
而且对每个 $p$，存在一个正整数 $b$ 满足
$$
       b\mid B,\quad A\le b\le Aq,\quad
                   \frac{A^2}{q}\le\frac{A^3}{b}.                  \tag{W4}
$$
特别无需小因子分布假设。这里的 $A^2/q$ 是整个二阶行和的权，并非在一个轴上做了独立性近似。

**证明。** 记 $m=M/q$。有 $r\mid m$ 且固定 $q,m$ 只对应一个可能的 $p=1+2qm$。因 $p\ge7$ 且 $X<p$，即使 $X$ 为实数也有 $X/(p-1)<7/6$。用 $1/H\le 7A/(3X),\ \kappa_q\le4/3,\ (7/3)^2(4/3)<8,\ I([r,r'])\le\tau(m)\tau(m')$，并把 $A A'$ 换成 $(A^2+(A')^2)/2$。由对称性只需看固定一行，对余下的和用
$$
 \begin{split}
 \sum_{m'\le X/q}\tau(m')(m,m')
   &\le\sum_{d\mid m}\varphi(d)\tau(d)\frac X{qd}(1+V)\\
   &\le\frac Xq(1+V)\tau(m)^2 .
 \end{split}
$$
这里先展开 gcd，再用 $\tau(dt)\le\tau(d)\tau(t)$ 和初等调和和。代回得 (W3)。对 (W4)，从 $C$ 出发，按任何顺序逐个乘入 $B/C$ 的带重素因子，第一次达到 $A$ 即停。因 $C\le A\le B$，且 $B/C\mid D$，每步乘数至多 $q$；在 $C=A$ 时直接取 $C$。两种轴序均可用。

**检验。** `python3 -I -B -S code/weighted.py` 在 $j=8,\dots,16,\ X=2^j$ 的 6127 个真实标签上选 $b$，其中 145 个选到 $b>A$。对 33437 个有序项核原价不超过 (W1)、按 $m$ 的行界及 (W3) 换用 $1+j$ 的有理数版本。另对每颗验证实下端 $X=p-1/2$ 时换用的单项界。没有删掉自配对或强行给异方向套用等阶公式。

## 2. 实际有限部分的价格（P-NTAIL-210 · FINITE COMPUTATION）

把 [SMOOTH §5.4](SMOOTH.md) 的 $A_{4,*}$ 按各自 $X=2^{\lfloor\log_2p\rfloor}$ 分三组，0 为 $A\le X^{1/8}$，1 为 $X^{1/8}<A\le X^{1/5}$，2 为其余。这两个指数是分组用的分界，不在这里声称已经能解析处理等号。对 $A_4$ 原表的三组人数分别是 $94327584,305003,17729$，两个 $D$ 窗的额外素数都归组 2。

对 $A_{4,*}$ 表中的每块，按 (W1) 对**一个方向**计费。数值为外向端点乘 $10^{-15}$。总数行对异组乘 2，对角组已含两个方向。

|组|下|上|
|---|---:|---:|
|0,0|8264319076517|8264319083044|
|0,1|1362095200507|1362095201064|
|0,2|995728564810|995728565154|
|1,1|2034974444604|2034974444699|
|1,2|259622572274|259622572284|
|2,2|11901977019551|11901977019593|
|合计|27436163215858|27436163224336|

只算 $A_4$ 的区间为 $[0.027435962438549,0.027435962447027]$。即使组 2 只有 17731 颗素数，组内 (W1) 价格超过全体的 $43\%$。这是**上包络**的分布，不能反推原 (9) 有同样的比例。

**方法。** `code/psd4.cpp` 逐标签枚举 $d\mid r$，按 (W2) 将 $2^{56}I(r)/H$ 的下、上整两种整数分别在 $(q,d,\text{组号})$ 内相加，再对每个 $q,d$ 作三组之间的普通乘积。共 649446098 个带标签的约数。$j(d)$ 在局部 $\ell^a$ 的分母用 $b=4$ 或 $2$（依 $\ell\le31$ 与否），分子在 $a=1$ 时为 $\ell(b-1)-b$，否则为 $\ell^{a-1}(\ell-1)(b-1)$。因此分母为 $2^z,\ z\le16$，分子小于 $2^{16}\cdot4\cdot10^8<2^{45}$。按整数乘法付分子后再除 $2^z$ 并作外向取整，网格 $2^{-112}$。每次累加及最终乘分子均检查溢出。$r$ 的约数乘法不超过 $r$，$q=3$ 时 $r=1$；否则 $r\le4\cdot10^8$，至多 8 个不同奇素因子，试除到 20000 即可。收据按两种 $\kappa_q$ 分段，最后由 Python 作有理合计。

两颗额外素数按 §5.4 的方式取全部同轮标签，对角、自组、跨组按 (W1) 另在 $10^{-30}$ 网格上包围。测试先对照 fibrekit 和独立的逐项 (W1)，计算 6 窗的全部 70、516、5979、30906、10171、404 个同轮有序项，按组和 $\kappa_q$ 核对包围。全窗 (W2) 用时 79.0683 秒，峰值 42744 KiB。此算法没有用 (Y5) 的阶比分组。

```sh
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/psd4.cpp -o .work/psd4
timeout 2100 .work/psd4 .work/full4.bin >.work/psd4.csv
cmp .work/psd4.csv code/receipts/psd4.csv
python3 -I -B -S code/psd4.py .work/raydata .work/psd4 code/receipts/psd4.csv .work/full4.bin
```

### 2.1 更新后的整数判据（P-NTAIL-211 · CONDITIONAL）

令 $a_4$ 为 $A_{4,*}$ 的精确阶对重数，$Y=4\cdot10^9$。依 [HEIGHT (H1)–(H3)](HEIGHT.md) 定义 $b_Y(h,g)$，对整数 $N\ge1$ 置
$$
       v_N(h,g)=\mathbf1_{300001<[h,g]\le N}\ b_Y(h,g)
$$
（仅取奇正整数阶对）。$\mathcal Y$ 为 [SHAPES (Y3)](SHAPES.md) 的原价，$L_{A_{4,*}}$ 为该核与这个已知前缀的一端和。使用以下三个假设中的**任意一个**即可，均要求对每个 $N\ge1$：

* $S_4$ 为
$$
        \mathcal Y(v_N)+2\sum_x L_{A_{4,*}}(x)v_N(x)
                           \le0.038818519988250877.               \tag{W5}
$$
* $S_{4,K}$ 为 $\mathcal D(v_N)\le0.016792553561$，其中 $\mathcal D$ 按 [COMPRESS (K9)](COMPRESS.md)。
* $S_{4,E}$ 为 $\mathcal E(v_N)\le0.008420117508$，即以阶对重数替代素数标签重复 (W1)。

**结论均为 T。** 后二者分别推出第一条。若 $P$ 为所用核在 $A_{4,*}$ 上的已知上界，$s$ 为相应门槛，则 $s+2\sqrt{Ps}$ 上界 (W5) 左边，因两种上包络均逐项支配原价且半正定。用 $P=0.007222594158758441$ 和 $0.027436163224336$ 分别代入，将右边减 $s$ 再平方即得所需比较，`psd4.py` 已以整数核对。第一条与前缀原价上界相加为 $11/250$。严格不等号及任意固定 targets 的适用性同 [SHAPES §4](SHAPES.md)。所有剩余标签也可用 $p>Y$ 的 (Y1) **真实计数**替换高度上界。若再把 (W5) 右边改成 $11/250-\mathcal Y(a_4)$，则真实计数版本与 T 等价。三条充分假设均未证明；$S_{4,E}$ 的好处是左边可直接用下一节处理一大段。

## 3. GRH 下原价可完全划走的一段（P-NTAIL-212 · CONDITIONAL）

唯一附加假设 $\mathrm{GRH}_{9,25}$ 如下。对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取任意整数 $k\ge100$，令
$$
 \epsilon=1/k,\quad \lambda=1/8-\epsilon,\quad R=6k+6,\quad
 L=2^{R+20},\qquad j_0=2 L^{16}.
$$
对整数 $j\ge j_0,\ X=2^j,\ V=\log X$，取
$$
       U_j=\{X<p\le2X:p\equiv3\bmod4,\ p\text{ 素},\ M/H\le X^\lambda\}.
$$
则
$$
       \mathcal E(U_j)\le V^{-80},\qquad
       \mathcal E\left(\bigcup_{j\ge j_0}U_j\right)\le j_0^{-60}.
                                                                  \tag{W6}
$$
这里无限和表示任意有限子集上确界，第二式含跨窗费用。条件只看一条长轴。结论保留 (9) 的 $1/H$，零目标与非零目标均不另用节省。极大的 $j_0$ 是一个明确限制，未把前段默认作已验证。

### 3.1 将除数权缩短

记 $P=1+V$。对正整数 $r$ 有
$$
 \sum_{n\le T}\tau(n)^r\le TP^{2^r},\qquad
 \sum_{n\le T}\tau(n)^r/n\le P^{2^r}\qquad (1\le T\le X).         \tag{W7}
$$
事实上 $\tau(n)^r$ 不超过把 $n$ 分成 $2^r$ 个有序正整数之积的方法数。对素数幂 $\ell^e$，可把 $r$ 个介于 0 与 $e$ 的整数编码成 $e$ 个子集的重数，第 $i$ 个子集记录哪些整数至少为 $i$。各整数可由重数恢复。对有序积逐因子用调和和即得。另有 $n/\varphi(n)\le\tau(n)$，$\varphi(uv)\ge\varphi(u)\varphi(v)$，均逐素数可见。

若 $n\le X$，则
$$
        \tau(n)^3\le 2^{3k}
          \sum_{\substack{d\mid n\\d\le X^\epsilon}}\tau(d)^R.     \tag{W8}
$$
先取出 $>X^\epsilon$ 的素因子，带重至多 $k$ 个。余下素因子按任意顺序贪心装成不超过 $X^\epsilon$ 的积，直到再乘下一个会超过才另开一组。相邻两组之积超过 $X^\epsilon$，故至多 $2k+1$ 组。用 $\tau$ 次乘性，每组都付最大的组约数数目即可。空时用 $d=1$。若先把 $n$ 换成 $M/u$，必须保留 $\tau(u)^3$ 并使 $d$ 整除 $M/u$，仅要求 $d\mid M$ 会失去可用的同余。

### 3.2 大小 top 对应的附加模数

按长轴方向分两类，平手只算一次。置 $y=P^{2L}$，由于 $V\ge L^{16}$ 有 $y\le X^\epsilon$。写 $a=A$ 且按 (W4) 选 $b$，记 $l=[a,b]\mid M$。

* 若 $q\ge y$，取 $c=1$，则 $A^2/q\le\min(a^2/y,a^3/b)$。
* 若 $q<y$，有 $l\le a^2y$，而 $D\ge H\ge X/(2a)$。整数 $D/(D,l)$ 整除 $M/l$，且至少 $X/(2a^3 y)>X^\epsilon$。它的每个素因子至多 $y$，依次乘入直到首次超过 $X^\epsilon$，得到
$$
      c\mid M/l,\quad X^\epsilon<c\le X^{2\epsilon},\quad P^+(c)\le y .
$$
  此时 $A^2/q\le\min(a^2,a^3/b)$。

在两类中都将 (W8) 用于 $M/(lc)$。于是 $m=lcd\mid M$，$\tau(M)^3$ 的权至多为
$$
    2^{3k}\tau(a)^3\tau(b)^3\tau(c)^3
            \sum_{d\mid M/(lc),\ d\le X^\epsilon}\tau(d)^R .
$$
对每个 $a,b,c,d$ 用同一个 min 界乘 (F6)，然后主项与误差分别取 min 的一端。即使 $m=1$，不带 $\log p$ 的计数也至多 $X$，适用同一右边。$m>1$ 时用 $\log p\ge1$。轴序交换时交换 (F6) 的两根。放宽各项求和范围只在用了 (F6) 后进行。

### 3.3 主项

先看 $a,b$。因 $a\le b$，
$$
  \frac{a^2}{ab\varphi(l)}
       \le\tau(a)\tau(b)\frac{(a,b)}{b^2}
       \le\tau(a)\tau(b)\frac{(a,b)}{ab}.
$$
代回约数权，将 gcd 展成 $\sum_{t\mid(a,b)}\varphi(t)$，并写 $a=tu,b=tv$。以 (W7) 先对 $u,v$ 再对 $t$ 求和，有
$$
   \sum_{a,b\le X}\frac{\tau(a)^4\tau(b)^4(a,b)}{ab}
        \le P^{16+16+256},\qquad
   \sum_{d\le X}\frac{\tau(d)^R}{\varphi(d)}\le P^{2^{R+1}} .
$$
小 top 额外付
$$
    Z=\sum_{\substack{c>X^\epsilon\\P^+(c)\le y}}\frac{\tau(c)^4}{c}
      \le X^{-\epsilon/(4L)}
           \prod_{\ell\le y,\ \ell\ {\rm prime}}
                    (1-\ell^{-1+1/(4L)})^{-16}.
$$
这里仍用有序积上界。对 $0\le z\le 2^{-3/4}$ 有 $-\log(1-z)\le3z$，故
$$
          \log Z\le -V/(4kL)+48\sqrt P(1+2L\log P)\le-V/(8kL).
$$
合计两个方向、两类 top，主项至多
$$
  8\cdot 2^{3k} X P^{288+2^{R+1}}(1/y+Z)
                                         \le X P^L(1/y+Z).       \tag{W9}
$$

### 3.4 误差及起点

现在用 $a^3/b$，把 $b$ 的和改成调和和，故不必为 $Aq$ 的右端付长度。误差至多
$$
 \begin{split}
 &4\cdot10^6\,2^{3k}\sqrt X V^3
     \sum_{a\le X^\lambda}a^3\tau(a)^3
     \sum_{b\le X}\tau(b)^3/b
     \sum_{c\le X^{2\epsilon}}\tau(c)^3
     \sum_{d\le X^\epsilon}\tau(d)^R\\
 &\qquad\le
 4\cdot10^6\,2^{3k} X^{1/2+4\lambda+3\epsilon}
                        P^{27+2^R}
           \le X^{1-\epsilon}P^L .                               \tag{W10}
 \end{split}
$$
这解释 $1/8$。仅用 $q\ge3$ 会多出 $b$ 的长度，直接将 $a=b=A$ 代进 (F6) 则通常没有相应的第二个整除条件。

为逐个核实起点，$k\le L,\ L\ge2^{626},\ \log P\le 2 V^{1/8},\ \sqrt P\le2\sqrt V$。所以 $2kL\log P\le V$，且
$$
  8kL\cdot48\sqrt P(1+2L\log P)
       \le3840 L^3 V^{5/8}\le V,\qquad
                8kL(2L+200)\log P\le V .
$$
对数幂常数的并入用 $4\cdot 2^{R+1}+10^6<L$ 与 $3k+1<L/10$。由 (W9)–(W10)，(W3) 的求和因子 $\sum A^2\tau(M)^3/q$ 至多 $3 X P^{-L}$，因而得单窗结论。最后用 (W2) 的三角不等式，$\sum_{j\ge j_0}V^{-40}\le 2^{41}j_0^{-39}\le j_0^{-30}$。这是对每个有限面板的统一界。

**检验。** §1 的 `weighted.py` 另核 27018 组 (W8) 分组和单素数幂的 (W7)，在 25580 组整数阶型上验证 $D/(D,l)\mid M/l$ 及主项不等式，$k=100,120,500,1000,10000$ 核对起点的幂次。不是对巨大起点之后的素数抽样，也没有以有限计算认证 GRH。

## 4. 交叉项能再转移半次 top（P-NTAIL-214 · CONDITIONAL）

唯一附加假设为 §3 逐字的 $\mathrm{GRH}_{9,25}$。把 (W1) 中每轮乘以 $q^s$ 记作 $\mathcal E_s$。用 §3 的同一 $U_j$ 和起点，有更强的
$$
  \mathcal E_{1/2}(U_j)\le V^{-80},\qquad
  \mathcal E_{1/2}\left(\bigcup_{j\ge j_0} U_j\right)\le j_0^{-60}.    \tag{W11}
$$
特别是和其它组作 Cauchy 时，另一端可用 $\mathcal E_{-1/2}$，余集的这一要求比对所有 top 取同一上界弱。

**证明。** 因 (W3) 在固定 $q$ 下逐轮成立，所要估计的是 $\sum A^2\tau(M)^3/\sqrt q$。小 $q<y=P^{2L}$ 的部分，(W9) 中含 $Z$ 的项及 (W10) 只需多乘 $P^L$。由 §3.4 两个起点不等式，这部分合计 $\le2X P^{-200}$。

对 $q\ge y$，置 $w=P^L$。将 (W4) 的停止点从 $A$ 换到 $A\sqrt{w/q}$。此数至多 $A$，若 $C$ 已达到它，取 $b=C$；否则同样逐个乘入 $B/C$ 的带重素因子直到达到。两种情形都给出
$$
     b\mid B,\qquad A\sqrt{w/q}\ \le b\le\ A\sqrt{wq}.
$$
这相当于把跨度 $q$ 分配到所用因子的两边。以 $a=A$ 记，
$$
        \frac{a^2}{\sqrt q}
          \le\min\left\{\frac{ab}{\sqrt w},
                             \frac{a^3\sqrt w}{b}\right\}.        \tag{W12}
$$
现在可能 $b<a$。主项直接用第一端，约去 (F6) 的 $ab$，以
$1/\varphi([a,b])\le\tau(a)\tau(b)(a,b)/(ab)$ 代回，得到与 (W9) 相同的和，$1/y$ 换成 $1/\sqrt w$。此处
$8\cdot 2^{3k}P^{288+2^{R+1}}\le P^{L/4}$，故至多 $X P^{-L/4}$。误差用第二端，(W10) 多乘 $\sqrt w$，至多 $X P^{-200}$。余下同 §3.4，所有平方根都作用于正定核。`code/weighted.py` 另核 102061 组 $q\ge w^2$ 的完整区间和主项比较，其中 87937 组可直接取 $C$，共乘入 15898 个素因子。

### 4.1 只在原价上留出 $10^{-18}$（P-NTAIL-215 · CONDITIONAL）

保留 §3 逐字的 GRH 假设并固定其中任一 $k$。用 §2.1 的双前缀 $A_{4,*}$。在 (Y1) 的素数条件中取 $p>4\cdot10^9$，要求 $300001<[h,g]\le N$，并剔除属于 $\bigcup_{j\ge j_0}U_j$ 的素数，所得各阶对的**真实重数**记作 $b^*_N$。阶对确定后 $U_j$ 的测试只读 $p$ 和 $H$，不在 gcd 的对数高度上误用这个测试。取算术假设 **$S_{\rm cut}(k)$** 为对每个整数 $N\ge1$，
$$
 \begin{split}
   \mathcal Y(b^*_N)+2\sum_x L_{A_{4,*}}(x)b^*_N(x)
                  &\le 0.038818519988250876,\\
   \mathcal E_{-1/2}(b^*_N)&\le j_0^{40}.
 \end{split}                                                       \tag{W13}
$$
**这两行和 GRH 推出 T。** 第一行合并前缀给 $11/250-10^{-18}$。第二行和前缀合并后的 $\mathcal E_{-1/2}$ 范数至多 $1+j_0^{20}$，由 (W2) 和 §2。对于任何有限面板，将其余项（全是 $U_j$ 中的成员）记为 $U$。在 (W2) 的向量上对两个方向分别乘 $q^{1/4}$、$q^{-1/4}$，逐项支配原 (9) 后，多出的两方向交叉与 $U$ 内全部项至多
$$
             2(1+j_0^{20})j_0^{-30}+j_0^{-60}<10^{-18}
$$
由 (W11)。这避免了要求未处理集合本身有小的 (W1)，也没有假定原价正定。数值比较只需 $j_0\ge 10^4$。量词是任意全体历史、任意固定 parity 与 targets，包括零。前缀以外到 $2^{j_0}$ 的所有素数仍在 (W13)，此条件未证。

另一项更短的充分假设是对每个 $N\ge1$ 有 $\mathcal E(b^*_N)\le0.008420117507$。它推出 (W13) 或可直接使用 (W11) 和 §2.1 的 $S_{4,E}$ 余量。具体地，后段的 $(\sqrt{0.008420117507}+j_0^{-30})^2$ 小于 $0.008420117508$。
