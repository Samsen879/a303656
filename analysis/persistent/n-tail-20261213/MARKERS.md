# 把集中的条件风险提前到低位

目标是 (N) 的充分接口。以下仍用原 schedule C、按素数递增、每轮读完该素数两整轴。改变的是交给扭曲核的事件。若一组标签的条件概率已经集中在某个较小模数上，将这些高值状态提前作为一个集合处理。全程只用一个由全部事件生成的历史。§1–2 不需要任何 GRH。

## 1. 所有层合用的低位事件（P-NTAIL-232 · PROVED）

任取有限面板、固定 parity 和整套固定 targets。选择其中一部分 $U$，每颗标签 $p$ 记 $D_p=[h_p,g_p], H_p=\max(h_p,g_p)$，$F_p$ 为 [TARGET §2](TARGET.md) 的坏事件。两个指数都可补齐到所有 $D$ 的公倍数，按 CRT 分素数揭示，最后的投影仍是同一对指数。令
$$
    \eta_{p,d}=\mathbb E_\mu(\mathbf1_{F_p}\mid a\bmod d,b\bmod d)
            \quad(d\mid D_p),\qquad \mu_p=\mu(F_p)\le1/H_p.
$$
这个条件期望一律对完整环面的 **Haar** 取。由 [COSETS §2](COSETS.md) 的逐行逐列论证，包含零目标在内，
$$
        0\le\eta_{p,d}\le d/H_p,\qquad
        \mathbb E_\mu(\eta_{p,d}\mid\bmod e)=\eta_{p,e}
                       \quad(e\mid d).
$$

固定实数 $S\ge3$。记 $q(m)=P^+(m)$，$q(1)=1$，$k(m)=\#\{q\mid m:q\text{ 素},\ q\ge S\}$。假定
$$
 1\le k(D_p)\le R,\quad \tau(D_p)\le T \quad(p\in U),\qquad T\ge2 .
$$
$R$ 取正整数，$\tau$ 表正约数个数。取 $0<b_0,\ldots,b_R\le1$，要求对每个素数 $q\ge S$ 和 $q(d)<S$，
$$
       \left\|\sum_{p\in U:\ qd\mid D_p}\eta_{p,d}\right\|_\infty
                  \le b_0.                                      \tag{M1}
$$
特别是 $d=1$ 也要求。下文 $b_{<l}=\max_{0\le i<l} b_i$。

**构造。** 除 $U$ 的原事件外，另列低位事件
$$
    E_{q,d}=\left\{\sum_{p\in U:\ qd\mid D_p}\eta_{p,d}
                                      > b_{k(d)}\right\}
              \qquad(q>q(d)\ge S).                             \tag{M2}
$$
$q$ 必须为素数，不要求等于提供求和项的素数的 top。只列非空索引组，故事件有限。此事件的模数取 **$d$**，其轮为 $q(d)$，比 $q$ 早。对 $F_p$ 取模数 $D_p$。对列出的每一个事件 $E$，模数记为 $m$，写
$$
             q=q(m),\quad r=m/q^{v_q(m)},\quad l=k(m).
$$
真实送入第 $q$ 轮扭曲核的事件为
$$
         E^\circ=E\cap C_m,\qquad
         C_m=\bigcap_{e\mid r,\ k(e)>0} E_{q,e}^{\,c}.             \tag{M3}
$$
若 (M2) 一项也没有则理解为空集。这里交的是 (M2) 原事件的补集。$C_m$ 只读模 $r$ 的先前状态。所有 $E^\circ$ 的并包含原 $U$ 的坏事件并。若某点在 $E$ 中却因 (M3) 被删，则它在某个 $E_{q,e}$ 中，且 $k(e)<k(m)$。降到最小层必停止。无须在选定 targets 后再改变任何 $z_p$。

**估计。** 记 $\alpha_{q,l}$ 为 $q$ 轮中 $l$ 层全部 $E^\circ$ 在实际新块上的并集比例。$P_{q^-}$ 可以是合并任何其它轮事件后 R01 §3 的历史，也可以是任何有 §4 同样支撑边际上界的历史。对每个整数 $t\ge2$ 和 $1\le l\le R$，
$$
 \boxed{\quad
 \sum_{q}\mathbb E_{P_{q^-}}\alpha_{q,l}^{\,t}
       \le
       \left(T^{t+2}\frac{b_{<l}}{b_l}\right)^{t-1}
                  \frac{T^3}{b_l}\sum_{p\in U}\mu_p .
 \quad}                                                          \tag{M4}
$$
此处无 $\kappa_q$，§2 将直接使用正部。

### 1.1 用真实先前支撑证明 (M4)

每个原事件给一个项 $(p,m)$。每个 $E_{s,m}$ 对其中的每个标签也各给一个项 $(p,m)$，保留重复。每个 $p$ 至多给 $T^2$ 项，因为 $m\mid D_p$，每个 $m$ 的选择数至多 $T$（$m=D_p$ 只给原项，否则选 $s\mid D_p$）。对模数 $m$ 的事件，$\mathbf1_{E^\circ}$ 逐点不超过其各项之和，各项取
$$
                b_l^{-1}\mathbf1_{C_m}\eta_{p,m}.
$$
对原事件用 $b_l\le1$，对低位事件用 (M2)。单独对当前新块作平均，即给 $\alpha_{q,l}$ 的上界 $\beta_{q,l}=\sum_i f_i$，其中 $i$ 遍历本轮本层诸项，
$$
                  f_i=b_l^{-1}\mathbf1_{C_{m_i}}\eta_{p_i,r_i}.
$$
这里按真实完整新块，$q$ 的幂全部去掉。补齐的额外位在 Haar 下等权，(M3) 只含先前状态。

在 $\beta_{q,l}^t$ 的有序展开中对每个乘积使用 R01 §4 的支撑并 inflation。$I([r_1,\ldots,r_t])\le\prod I(r_i)\le T^t$，每项只须在 Haar 下积分。为控制 $\int\beta_{q,l}^t$，固定前 $t-1$ 项的低位 lcm 为 $L$（不是改变揭示次序）。给定两轴模 $L$ 后，前面各函数都已确定。对最后一项设 $e=(L,r_i)$。CRT 给出其条件平均至多
$$
       \frac{\eta_{p_i,e}}{b_l}
       \begin{cases}
          \mathbf1_{E_{q,e}^{\,c}},&k(e)>0,\\
          1,&k(e)=0 .
       \end{cases}                                               \tag{M5}
$$
因为有该指示时它已经包含在 (M3)，且此时模 $L$ 已读到模 $e$。其它指示可全部删去。$q e\mid D_{p_i}$，因此对同一 $e$ 的最后项求和，即使有重复，也由 (M1)、(M2) 给出上界 $T^2 b_{<l}/b_l$。这里 $k(e)\le l-1$。再用 $\tau(L)\le T^{t-1}$，得最后一项合计至多 $T^{t+1}b_{<l}/b_l$。剩余项继续同样积分，沿用这个上界即可。最后所有轮的第一项总和不超过 $(T^2/b_l)\sum\mu_p$。乘回 $T^t$ 后即 (M4)，因 $t+(t+1)(t-1)+2=(t+2)(t-1)+3$。这一步并未假设在 $P_{q^-}$ 下有条件独立。

### 1.2 数值验证

`python3 -I -B -S code/markers.py`。三个面板的两轴补齐周期为 105、315、165；$S=3,5$，四类各有全零、过原点和混合三套固定 targets。对 72 组逐点检查原并集被新并集包含，包含原命中的点次 247482。264 个低位事件中有 174 个非空，152 次有原事件被部分或全部截去，32 次有低位事件自身被再截。直接枚举所有可作 $L$ 的先前周期因子，核 (M5) 合计的 1200 组条件界。用 [BATCH](BATCH.md) 的历史核计算二到五阶矩并核 720 个 (M4) 上界。

## 2. 只剩小素数支撑的条件（P-NTAIL-233 · PROVED）

保留 §1 的 $R,S,U$。任取实数 $Z\ge2$。若
$$
     \max_{p\in U}\tau(D_p)\le Z,\qquad
       \sum_{p\in U}1/H_p\le Z,\qquad
       \sup_{\substack{q\ {\rm prime}\ge S\\q(d)<S}}
         \quad\sum_{\substack{p\in U\\qd\mid D_p}}\frac d{H_p}
               \le Z^{-18R^2},                                    \tag{M6}
$$
则有一组提前事件，其总并集包含 $U$ 的事件并；记它在第 $q$ 轮的完整条件命中比例为 $\alpha_q^*$。对所有允许的历史都有
$$
      \boxed{\quad
       \left(\sum_q\mathbb E_{P_{q^-}}(\alpha_q^*)^{R+1}
       \right)^{1/(R+1)}\le R Z^{-2} .
       \quad}                                                       \tag{M7}
$$
原 (9) 的 pair 没有被估成这个量。此处允许把一整批风险从一个轮换到不同的早轮。$q$ 的取值覆盖全部大素因子，并不限于 top。

**证明。** 取 $T=Z,t=R+1$，对 $0\le l\le R$，置
$$
     u=R-l,\qquad a_l=6(2uR+u^2),\qquad b_l=Z^{-a_l}.
$$
单调性给 $b_{<l}=b_{l-1}$。$a_0=18R^2$，所以 (M6) 给 (M1)。有
$$
    (t-1)a_{l-1}-t a_l=6(2R^2+R-u^2)\ge6t(t-1).
$$
因此 (M4) 右侧至多为 $Z^{t^2+t+2-6t(t-1)}\le Z^{-2t}$，包括 $t=2$ 等号。将各轮先前概率空间取不交并，$\alpha_q^*\le\sum_l\alpha_{q,l}$，由 $L^t$ 三角不等式得 (M7)。这说明层数为 $R$ 时采用 $R+1$ 阶的作用。若在 (M4) 一直取二阶，则递推所需的阈值指数通常随层数倍增。这里只需二次方。

### 2.1 真实整线触发 (M2) 的核验

`python3 -I -B -S code/marker_levels.py search` 检查 $1\le R\le1000$ 的 500500 个层差，另给出以下单标签测试。搜索取 $540\le i<1140,\ 1\le j\le18$ 的 $D=3^i5^j$，按 $(i,j)$ 递增，跳过 $D<((i+1)(j+1))^{72}$ 与 $2D+1$ 有至多 3000 的素因子者。第 253 个实测候选为 $D=5\cdot3^{619}$，$p=2D+1$。对 $a=9,25$ 均直接核
$$
     a^D=1\bmod p,\qquad
     (a^{D/3}-1,p)=(a^{D/5}-1,p)=1 .
$$
故任意素因子处两阶均为 $D$，其大小超过 $\sqrt p$，从而 $p$ 是惰性素数。取 $S=3,R=2,Z=1240$。$D$ 有 984 bits，$Z^{72}$ 有 740 bits，且 $d$ 在 (M6) 中只能为 1，因 $D$ 奇（无贡献的模数略去）。所以 (M6) 成立。

取 $c=(1,0),z_p=0$。因 $(-3)^D=1\bmod p$，两生成元各生成同一 $D$ 阶子群，即 $X^D-1$ 的全部根。$-3$ 属此群，零方程给斜率为模 $D$ 单位的整条仿射线。模 $3^k$ 的有效投影上条件概率恰为 $3^k/D$。所以 $E_{5,3^k}$ 在 $3^k Z^{30}>D$ 时正好是该线在这一层的投影，反之为空。$426\le k\le619$ 共 194 个非空，阈值边界用整数乘法核对。它们嵌套，(M3) 截去整个原事件。所新增的轮 3 并集比例恰为 $3^{-426}$，满足 (M7)。此例是对归一化和大整数门槛的检查，不将该单标签作为一般尾部的近似。

## 3. 逼近四分之一次幂的完整区间（P-NTAIL-234 · CONDITIONAL）

本节假设 $\mathrm{GRH}_{9,25}$，内容为对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根，数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。只使用 [SPLITTING (F6)](SPLITTING.md)。

取整窗 $X=2^j<p\le2X$ 中的惰性素数，$V=\log X,P=1+V,M=(p-1)/2,A=M/H$。令
$$
   j_\diamond=2^{8192},\quad j\ge j_\diamond,\quad
   k=\lfloor(\log_2 j)/32\rfloor,\qquad
           \boxed{\quad A\le X^{1/4-1/k}.\quad}                  \tag{M8}
$$
则可将 (M8) 中**所有**标签按与 targets 无关的规则分成 $F_j,U_j$。对 $F_j$ 保留原事件，对 $U_j$ 用 (M2)–(M3)。所有固定 targets（包括零）及其它事件引起的先前历史下，
$$
 \begin{split}
   \mathcal M(F_j)&\le e^{-V^{3/20}/2},\\
   \sum_q\frac{\mathbb E_{P_{q^-}}(\alpha_{j,q}^*-j^{-2})_+}{1-\delta_q}
                      &\le e^{-V^{3/20}} .                       \tag{M9}
 \end{split}
$$
$\mathcal M$ 是 [BANDS §2](BANDS.md) 的完整第一矩上界。$\alpha^*_{j,q}$ 只计 $U_j$ 的新并集。这里没有 (B6) 临界余项；也不要求 $q$ 本身为 $A$ 的某个正幂。$k$ 随 $j$ 增长。

### 3.1 约数与常数

取
$$
  W=V^{3/20},\quad Z=e^W,\quad S=2^{\lceil j^{4/5}\rceil},
               \qquad R=\lceil2 V^{1/5}\rceil.
$$
在给定范围内
$$
 \begin{gathered}
 \tfrac12 V^{4/5}\le\log S\le2 V^{4/5}\le V/(2k),\quad
        2^{4k+8}\log P\le V^{0.14},\\
 V^{1/20}\ge4000 k,\qquad V^{1/10}\ge10^8\log P,\qquad
 V^{1/4}\ge648 .
 \end{gathered}                                                   \tag{M10}
$$
例如置 $v=\log_2 V\ge8191$，$32k-1<v\le32k+32$，则 $4k+8\le0.13v,\ v+2<2^{v/100}$，其余比较在起点成立且指数函数除以 $v+2$ 递增。

在整个 (M8) 内有
$$
        \sum A\tau(M)^2\le X P^{2^{4k+8}}\le X e^{V^{0.14}} .      \tag{M11}
$$
如 [FIFTH §3.1](FIFTH.md)，只是这里用 $X^{1/k}$ 装组、容许 $A=1$。具体由 [WEIGHTED (W7)–(W8)](WEIGHTED.md) 的证明，
$$
       \tau(M)^2\le 2^{2k}\tau(A)^2
         \sum_{d\mid M/A,\ d\le X^{1/k}}\tau(d)^{4k+2}.
$$
固定 $A,d$ 的数目由 (F6) 两轴序至多 $8X/(A\varphi(Ad))+2\cdot10^6\sqrt X V^3$。模数为 1 时用整数个数 $X$ 已足。主项付 $\varphi(Ad)\ge\varphi(A)\varphi(d)$ 并用 (W7)，误差用 $1/2+2(1/4-1/k)+1/k=1-1/k$。两项合计至多
$$
     2^{2k}\big(8XP^{8+2^{4k+3}}
              + 2\cdot10^6 X^{1-1/k}P^{7+2^{4k+2}}\big)
           \le X P^{2^{4k+8}},
$$
给出 (M11)。将 $\tau(M)> Z$ 的标签放入 $F_j$，因 $I(r)\le\tau(M)$，$\mathcal M$ 支出至多 $4\exp(V^{0.14}-W)$。

### 3.2 去掉低位支撑很大的标签

令 $M_{<S}$ 为 $M$ 的素因子小于 $S$ 的最大因子（保留全重数）。再把余下 $M_{<S}\ge X^{1/k}$ 的标签归入 $F_j$。有
$$
    L=\sum_{\substack{d\ge X^{1/(2k)}\\ q(d)<S}}
         \frac1{\varphi(d)}
     \le(e^4 P)^{18}\exp(-V^{1/5}/(4k)).                          \tag{M12}
$$
取 $\gamma=1/\log S<1/4$，在大 $d$ 处付 $d^\gamma\exp(-V\gamma/(2k))$。对应 Euler 因子为
$$
       1+\frac{\ell^\gamma}{(\ell-1)(1-\ell^{\gamma-1})}
             \le1+18/\ell\le(1-1/\ell)^{-18}
                 \qquad(\ell<S).
$$
此处 $\ell^\gamma\le e,\ 1-2^{-3/4}>0.4$。用 [FIFTH §1](FIFTH.md) 的初等乘积界即得 (M12)。

在 $A$ 或 $M/A$ 至少一边，按重数取小于 $S$ 的素因子，能乘到 $X^{1/(2k)}$。取刚达到时的 $d$，由 (M10) 有 $d\le X^{1/k}$。若 $d\mid A$，对每个合格的 $A$ 用一次模数 $A$ 的 (F6)，主项上的 $\sum 1/\varphi(A)$ 由 $A=du$ 放宽到 $L P^2$。若 $d\mid M/A$，则按模数 $Ad$ 直接求和，主项也有这个界。两种的误差均以 (M11) 中同样的幂次控制。所以这一部分
$$
     \sum A\le16 X L P^2+4\cdot10^6 X^{1-1/k}P^3.
$$
这时 $\tau(M)\le Z$，将右端乘 $4 Z/X$ 即可付 $\mathcal M$。由 $V^{1/5}/(4k)\ge1000W$、(M10)，此项加上 §3.1 所付不到 $e^{-W/2}$。

### 3.3 剩余组满足 (M6)

现有 $M_{<S}<X^{1/k}$，故 $D\ge H\ge X^{3/4}/2$ 必有至少一个大于等于 $S$ 的素因子，带重数也至多 $R$ 个。$\tau(D)\le Z$，(M11) 给出 $\sum 1/H\le2e^{V^{0.14}}\le Z$。任取 $q\ge S$ 素，$q(d)<S$，有贡献时 $d<X^{1/k}$。对所有 $qd\mid D$ 的标签，按 $A$ 用模数
$$
                       m=[A,qd]\mid M .
$$
只计有实际贡献的 $A$。同一 $m$ 至多有 $\tau(m)\le Z$ 种 $A$。故 (F6) 给
$$
 \begin{split}
  \sum_{p\in U_j:\ qd\mid D_p} d/H_p
    &\le 16d\sum_A \frac{1}{\varphi([A,qd])}
                  +4\cdot10^6 d X^{-2/k}P^3\\
    &\le \frac{16 Z^2 P}{q}+4\cdot10^6 X^{-1/k}P^3
     \le e^{-V^{4/5}/4}\le Z^{-18R^2}.                             \tag{M13}
 \end{split}
$$
这里 $\sum_A A\le X^{1/2-2/k}$ 是对指数**取值**求和。第二行把 $m=qdl$，用 $m/\varphi(m)\le Z$ 与 $\sum1/l\le P$。最后 $R\le3V^{1/5}$，$18R^2 W\le162 V^{0.55}$。这一步保留 $q$，同时不再对 $d$ 求和。

由 (M7)，对 $t=R+1$，新事件的 $t$ 范数至多 $R Z^{-2}\le Z^{-1}$。用 $(x-h)_+\le x^t/h^{t-1}$ 和 $h=j^{-2}$，(M9) 第二行的左边至多 $2j^{2(t-1)}Z^{-t}\le Z^{-1}$。至此各组都只使用给定共同历史，合并面板的改变没有被忽略。

**自检。** `python3 -I -B -S code/marker_grh.py`，检查 $256\le k<8000$ 的 7744 个起点比较。在 $8\le j\le19$ 的真实小窗用 $A^4\le X,S=X^{1/8}$，光滑阈值 $X^{1/4}$ 检验代数与分流；在 $A$ 和 $M/A$ 上各找到 49、3181 个首过因子标签。余下 37756 个标签在 120756 个 $(p,q,d)$ 上检验 (M13) 的模数和整除数，其中 58903 项的 $q$ 并非 top。不在小窗使用 (M9) 的远端界。

## 4. 简化后的剩余命题（P-NTAIL-235 · CONDITIONAL）

假定 §3 的 $\mathrm{GRH}_{9,25}$。仍按 $X=2^j<p\le 2X$，$B=M/\min(h,g), C=(A,B)$。定义 $\mathcal R_\diamond$ 为全部 $p>4\cdot10^9,\ D>300001$ 惰性素数中满足
$$
      j<j_\diamond\qquad\text{或}\qquad
       \left(A>X^{1/4-1/k}\ \text{且}\
           q<X^{1/16}\min\{A,(ABC)^{1/3}\}\right),                \tag{M14}
$$
的那些，第二段 $k$ 同 (M8)。取 $q=P^+(D)$，此处只查 top。$v_N$ 为 $\mathcal R_\diamond$ 中 $D\le N$ 的 $(h,g)$ 格计数，亦即按 [SHAPES (Y1)](SHAPES.md) 筛出满足本条件的原生素因子。另假设 **$S_\diamond$** 为对每个正整数 $N$，
$$
        \mathcal Y(v_N)+2\sum_x L_{A_{4,*}}(x)v_N(x)
                        \le0.038818519988250877 .                 \tag{M15}
$$
$\mathcal Y,L$ 见 [WEIGHTED §2.1](WEIGHTED.md)，不改变任何 (9) 系数。则 **(N)** 成立。$S_\diamond$ 及 GRH 单独能否推出 (N) 均 **UNRESOLVED**。

**证明。** [PEEL §2](PEEL.md) 的 (J6) 可取起点 $j_\diamond$。只需检查 $\tau(n)\le X^{1/3600}$ 对 $n\le X$ 成立。大于 $2^{7200}$ 的带重素因子贡献至多 $X^{1/7200}$；其余的对数贡献至多 $2^{7200}\log(3V)\le V/7200$，由 $\log(3V)\le V^{1/16}, V\ge2^{8191}$ 即得。其余 48 阶矩常数和几何级数比较在此起点仍然成立。

任取有限面板、任意固定 parity 和 targets，补齐旧集 $O$。用如下互斥分组，在**替换标记后**的面板上运行一次原扭曲核，保留原 $\delta$。

1. $O$ 用 [RESERVE.md](RESERVE.md) 的旧余量，仍共享原小面板轨道表。
2. $A_{4,*}$ 与 (M14) 内的标签合在一起，取足够大的 $N$，按 (M15) 和 [SMOOTH §5.4](SMOOTH.md) 收取 $0.005181480011749123+0.038818519988250877=0.044$ 的实际加权二阶上界。所有跨组同轮有序项都已包括。
3. 余下 $(J5)$ 成立的标签用 (J6)。
4. 其余满足 (M8)，分窗应用 §3，用 $F_j$ 的完整第一矩和 $U_j$ 替换后的 (M9)。

原面板的事件并包含在最终并集内，故避开最终并集足够。按
$$
             1=0.78+0.21899+0.001+0.00001
$$
给前三组及第四组的标记分配各轮 $\delta_q$。$F_j$ 不分门槛。$\sum_{j\ge j_\diamond}j^{-2}\le1/(j_\diamond-1)<1/400000\le0.00001\delta_q$。所以直接对正部用次加性，由 (M9) 累计的两项各 $\le\sum j^{-100}<10^{-10}$，这里用 (M10)。第一组适用全部先前状态所生成的历史；第二、三组的矩同样在此历史上估计，不要求与第四组独立。由 R01 §10 (14) 同样的正部计算得到
$$
        P(\text{最终并集})\le0.798137+
                  0.044/0.21899+3\cdot10^{-10}<0.9991 .
$$
有理比较见 `code/marker_grh.py`。投影给出同一对避点。此论证保留了旧面板的全部事件及整数价格，提前事件只用于余下的远端组。

**比较。** [FIFTH (D11)](FIFTH.md) 中任取原来的固定参数 $k'\ge100$。其起点 $2^{96k'+417}>j_\diamond$；此后 (M8) 的 $k\ge k'$，所以 (M14) 留下的集包含在 (D11) 所选的集内。新条件不再单列临界比例、非零目标或选因子失败的例外。远端每窗仍有 [PEEL (J7)](PEEL.md) 的 $10^7 X^{9/10}P^8$ 个数上界。起点前的整段与远端短阶的费用并没有由此付清。
