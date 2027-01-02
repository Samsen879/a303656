# 桥段中 37 至 241 的真实阶与高端公共约数

结论可直接读 [§11.2](#112-一条只读附加标签的输入) 的 (3894)–(3895)。在 42 轮中，普通高标签和指定低表等已付部分的总范数上界为 $.030279871447$，继续保留例外标签的公共约数扣款。仍需估计这些例外、其它轮和远段。

## 1. 在原有历史中替换哪些行（P-GRH-98 续，PROVED）

用 [REPORT §3.1.1](REPORT.md) 的 $M,h,g,D,k,q,a,r,C,\Gamma,I,\kappa,Z$，以及 (3750) 中删去 $E_0$ 后的桥段
$\mathcal B\setminus E_0$。取
$$
  Y=2^{46},\qquad \mathcal Q=\{37\le q\le241:\ q\text{ 为素数}\}.
$$
本文每个 $q\in\mathcal Q$ 都有 $\kappa_q=1$，且这一轮没有 $E_0$。下文只在其中一轮书写，所有 $p$ 均是 $2^{41}<p\le 2^{256}$、$p\equiv3\bmod4$、$P^+(D)=q$ 的真素数，且
$$
 \begin{gathered}
 v_p=\Gamma_p I(r_p)/D_p,\quad
 j(d)=\sum_{f\mid d}\mu(d/f)f/I(f),\\
 \mathcal L_q=\{p:\ M\le Y,\ P^+(M)=q\},\qquad
 \mathcal U_q=\{p\text{ 在本轮}\}\setminus\mathcal L_q .
                                                                    \tag{3860}
 \end{gathered}
$$
这里 $\mu$ 是 Möbius 函数。$j$ 非负，$\sum_{d\mid e}j(d)=e/I(e)$，见 [BARE §2.1](BARE.md) 的恒等式。$d$ 只取素因子均小于 $q$ 的奇正整数，含 1。用
$$
 u_d\ \ge\ \sum_{p\in\mathcal L_q:\ d\mid r_p}v_p,\qquad b_d\ge0.
$$
$u_d$ 是直接计算的一列，$b_d$ 是另一列，来自把 $M>Y,\ P^+(M)=q$ 当作候选的筛。它们在 §§3–5 规定。只需下列三条有理数上界，$X_q$ 的下标表示本轮而非二进窗。
$$
 \sum_d j(d)u_d^2\le L_q,\qquad
 \sum_d j(d)b_d^2\le H_q,\qquad
 \sum_d j(d)u_d b_d\le X_q,\qquad
 P_q=L_q+H_q+2\min\{X_q,\lceil\sqrt{L_qH_q}\rceil_{24}\}.
                                                                    \tag{3861}
$$
$\lceil x\rceil_{24}=10^{-24}\lceil10^{24}x\rceil$。于是 $\sum_d j(d)(u_d+b_d)^2\le P_q$。对两端不分 parity、不分零和非零目标。$u_d$ 收进了 $\mathcal L_q$ 所有 $C,\Gamma$，$b_d$ 给 $\mathcal U_q$ 留出可在每个 $d$ 上合并的额度。在 $P_q$ 之外只对超额部分提出附加条件。

### 1.1 先把两轴折扣留下

对 $p,p'\in\mathcal U_q$ 用 $e=(r_p,r_{p'})$。置
$$
 \begin{split}
 A_d(x)&=\sum_{p\in\mathcal U_q:\ d\mid r_p}
                    v_p\mathbf1_{x\le Z_p(d)},\qquad 0\le x\le1,
       \qquad \bar A_d=\int_0^1 A_d(x)\,dx,\\
 K_d&=\sum_{\substack{p,p'\in\mathcal U_q\\d\mid(r_p,r_{p'})}}
             v_pv_{p'}\min\{Z_p(e),Z_{p'}(e)\},\\
 K_d^+&=\int_0^1 A_d(x)^2\,dx-
             \sum_{\substack{p\in\mathcal U_q\\d\mid r_p}}
                     v_p^2\big[Z_p(d)-1/\Gamma_p\big].
                                                                    \tag{3862}
 \end{split}
$$
在 $K_d$ 中使用**完整 gcd** $e$。由 [AXISCOUPON (1874)–(1876)](AXISCOUPON.md)，$d\mid e$ 时 $Z_p(d)\ge Z_p(e)$，且 $Z_p(r_p)=1/\Gamma_p$。故 $K_d\le K_d^+$。积分逐对展开时，两项较小值由右端点的交长给出，第二项恰好纠正所有对角。$K_d^+$ 可以只排序每个 $d$ 的单端列。

以 $G_{0,q}$ 表示 (3750) 的 $G_0$ 在本轮的部分。定义
$$
 \begin{split}
 \Xi_q &= \sum_d j(d)
         [\,K_d-b_d^2 + 2u_d(\bar A_d-b_d)\,]_+,\\
 \Delta_q^2 &=\sum_d j(d)\int_0^1 [A_d(x)-b_d]_+^2\,dx,
        \qquad [y]_+=\max(0,y).
 \end{split}
$$
有
$$
 \boxed{\quad G_{0,q}\le P_q+\Xi_q\le
                       \big(\sqrt{P_q}+\Delta_q\big)^2 .\quad}        \tag{3863}
$$
两处 $\Xi_q$ 都可换成用 $K_d^+$ 的版本。$\Xi_q,\Delta_q$ 只需读整除 $\mathcal U_q$ 某一 $r_p$ 的 $d$。换 $b_d$ 时必须同时保证 (3861)。

**证明。** (1875) 中的 $e/I(e)$ 按 $j(d)$ 展开。在 $\mathcal L_q$ 两端用 $Z\le1$，一端在 $\mathcal U_q$ 时用该端的 $Z_p(e)\le Z_p(d)$，故
$$
 G_{0,q}\le\sum_d j(d)\big(u_d^2+2u_d\bar A_d+K_d\big).
$$
逐项减去 $(u_d+b_d)^2$ 后取正部，得到第一界。再用 $K_d\le K_d^+\le\int A_d^2$。积分的正部不超过正部的积分，且
$$
 [(u_d+A_d)^2-(u_d+b_d)^2]_+
     =2(u_d+b_d)[A_d-b_d]_+ +[A_d-b_d]_+^2.
$$
加总后用 Cauchy 和 (3861) 即得第二界。两端的有序对及对角均在式内。若省去直接表的单个 $u_d$，还可取
$$
 \Xi_q\le
 \sum_d j(d)[K_d^+-b_d^2]_+
     +2\sqrt{L_q}\left(\sum_d j(d)[\bar A_d-b_d]_+^2\right)^{1/2}.
                                                                    \tag{3864}
$$
这是逐项用正部的次可加性再用 Cauchy。尤其当 $A_d(0)\le b_d$ 时，该行在两种 $\Xi_q$、(3864) 和 $\Delta_q$ 中均为零。$\mathcal U_q$ 包括 $P^+(M)>q$ 以及任意大的 $C$，不需要预先决定每个候选给哪颗真素数。

### 1.2 可明确删除的份额及另一条界

若 $p\in\mathcal U_q$ 且 $P^+(M)=q$，则 $M>Y$。写
$M=q^\nu w,\ q\nmid w$，此处 $r_p\mid w$。定义
$$
 \rho_p=
 \begin{cases}
   I(w)/(C_p\Gamma_p I(r_p))&P^+(M)=q,\\
   0&P^+(M)>q .
 \end{cases}                                                       \tag{3865}
$$
因 $w/r_p\mid C_p$，$I(w)/I(r_p)\le w/r_p$，有 $0\le\rho_p\le1$。特别在 $C=\Gamma=1$ 时付全。起作用的是
$\rho_pv_p=I(w)/M$。§3 的筛给
$$
 \sum_{\substack{p\in\mathcal U_q\\d\mid r_p}}\rho_p v_p\le b_d .
                                                                    \tag{3866}
$$
因此在 (3863) 中每个正的超额都必须涉及 $1-\rho_p>0$ 的端点。通常的 $1/(C\Gamma)$ 也可取，(3865) 还用到新增素因子的 $I$。

记 $G_{*,q}$ 为 (1875) 的两端均限于 $\mathcal U_q$，乘上 $(1-\rho_p)(1-\rho_{p'})$ 后的和。实际未付标签的命中比例在原历史下的本轮范数平方还可用
$$
                  \big(\sqrt{P_q}+\sqrt{G_{*,q}}\big)^2 .          \tag{3867}
$$
确实，在 $\mathcal L_q$ 取一整份，在 $\mathcal U_q$ 取 $\rho_p$ 份，用 (1875) 丢掉该部分的 $Z$ 折扣，经 (3866) 得平方价至多 $P_q$。其余部分按 (1875) 保留折扣。每颗实际目标只给这两部分各自不超过指定份额的非负系数。两个真实命中比例函数在同一个 $P_{<q}$ 下用范数三角，无须假设 (1875) 的逐项最小值核半正定。这里不由 (3867) 反推 $G_{0,q}$ 的上界。

## 2. 接入 (3750) 或 (3900)（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

令 $\mathcal R_{3750}$ 逐字取 [REPORT §3.1.3 (3750)](REPORT.md) 左端除 $\sqrt{G_0}$ 外的整项，保留其 $F_0,F_1,L_j(C)$、正部和系数 5。两式的这一项相同。分别可用下面的充分条件
$$
 \boxed{\quad
 \sqrt{\sum_{q\notin\mathcal Q}G_{0,q}
             +\sum_{q\in\mathcal Q}
                  \min\{P_q+\Xi_q,\ (\sqrt{P_q}+\sqrt{G_{*,q}})^2\}}
        +\mathcal R_{3750}\ \le\ B .\quad}              \tag{3868}
$$
接入 (3750) 时 $B=.101182810893$，接入 (3900) 时 $B=.101611277229$。也可只使用一列，或在任意轮保留原 $G_{0,q}$。这里 $\mathcal Q$ 外仍指 $\mathcal B\setminus E_0$。$P_q+\Xi_q$ 是对原算术量的上界，单用这一列是加强的充分条件。式 (3868) **尚未证明**。§7 将第二列的补集缩小。§§8–11 的替换可在这 42 轮中只要求 $\mathcal U_q$ 内 $C>1$ 或 $\Gamma>1$ 的标签通过附加估计。

**证明。** 在 [REPORT §4.1](REPORT.md) 同一次首次越线、同一固定 parity、每颗一次给定的目标下，保留原 schedule C 和新旧全体历史。按轮直和，取 (3863)、(3867) 对实际未付命中比例的平方上界。$E_0$ 与本篇的各轮不交。与原单位见证的内积以 Cauchy 控制，故 (3868) 里的根号可用于该段。其余各项均保持 REPORT §4.1 的算法。两种预算分别保留按共同最小值计算的 $650\cdot10^{-15}$、$423357\cdot10^{-18}$ 严格差额，各自足以覆盖 $E_0$ 和远段合计小于 $242\cdot10^{-15}$ 的额外支出。由原 D-CRIT §10 (12) 得 (N)，按 REPORT §4.2 再由 P1 得 LP，另加该节的 A2、V 得 $\operatorname{density}(E)=0$。除本节与 §11.2 的条件推论外，本篇不调用零点假设。只有接回 (3750) 或 (3900) 时按 REPORT §4.1、[USEFIELDS](USEFIELDS.md)、[FULLMASS](FULLMASS.md)、[BRIDGETOP](BRIDGETOP.md) 和 [COMMONHEIGHT](COMMONHEIGHT.md) 的对应各列逐项沿用原两族的 GRH，无新增域。

## 3. 两个模数共用一列 $b_d$（P-GRH-98 续，PROVED）

取
$$
 R_1=15015,\qquad R_2=1155,\qquad
 s_\ell=\lceil16\lg\ell\rceil,\quad
 \lambda(f)=\sum_{\ell^a\Vert f}a s_\ell,\qquad
 i(d)=[736-s_q-\lambda(d)]_+ .
$$
$736=46\cdot16$。本节所用的 $R$ 是 $R_1,R_2$ 之一。记
$$
 \begin{split}
 I^*_{a,R,q}(f)&=\prod_{\substack{\ell\mid f,\ \ell\ {\rm prime}\\
                          \ell\ne q,\ \ell\nmid(a,R)}}I(\ell),\\
 T^R_{q,i}(a)&=\sum_{\substack{f\ {\rm odd},\ P^+(f)\le q\\
                       \lambda(f)\ge i,\ (2af+1,R)=1}}
                     \frac{I^*_{a,R,q}(f)}f.
 \end{split}                                                        \tag{3869}
$$
$f=1$ 允许。只有有限个素底，所有幂级数绝对收敛。以 $\widehat T^R_{q,i}(a)$ 记 §5 由正项上整得到的上界。定义
$$
 b_d=\frac{I(d)}{dq}
         \min_{R=R_1,R_2}\widehat T^R_{q,i(d)}(qd).
                                                                    \tag{3870}
$$
这里 $b_d$ 是列的额度，$s_\ell$ 才是步长。

若 $p$ 是 (3866) 中有正份额的端点，$d\mid r_p$ 则 $d\mid w$。写 $M=dqf$，$f=q^{\nu-1}w/d$。这是给定 $d$ 时从 $p$ 到 $f$ 的单射。$M>Y$ 蕴涵 $\lambda(f)\ge i(d)$，$(2dqf+1,R)=1$。且
$$
 I(w)\le I(d) I^*_{qd,R,q}(f).
$$
每个未经 $d$ 支付的素因子都异于 $q$，并且不整除 $(qd,R)$。逐端点应用 $\rho_p v_p=I(w)/M$ 即证 (3866)，不需要知道被筛候选中哪些是真素数。

记 $W(d)=j(d)I(d)^2/d^2$。将 (3870) 固定取 $R_1$，就有
$$
       \sum_d j(d)b_d^2
     \le q^{-2}\sum_d W(d)
                 \big(\widehat T^{R_1}_{q,i(d)}(qd)\big)^2.
                                                                    \tag{3871}
$$
右边按 $\min(832,\lambda(d))$ 和 $d\bmod R_1$ 汇总 $W$。对任意阶 $k\ge2$，
$W(\ell)=I(\ell)(\ell-I(\ell))/\ell^2$，
$W(\ell^k)=I(\ell)(\ell-1)/\ell^{k+1}$。可按 [PAIREDSIFT (366)–(368)](PAIREDSIFT.md) 的质量表递推，只加至 $q$ 以前的素数。把阈值列换成 (3869) 即涵盖所有目标。超出 $832$ 的质量统一在 $832$，其所需阈值已是零。

混合项只需 $R_2$。令 $V_{i,a}$ 为如下桶的上界，
$$
 \begin{split}
 V_{i,a}&\ge\sum_{\substack{d\bmod R_2=a\\\min(736,\lambda(d))=i}}
                        u_d\,\frac{j(d)I(d)}d,\qquad
 \frac{j(d)I(d)}d
   =\prod_{\ell\Vert d}\left(1-\frac{I(\ell)}\ell\right)
       \prod_{\ell^2\mid d}\left(1-\frac1\ell\right),\\
       \sum_d j(d)u_db_d
             &\le q^{-1}\sum_{i,a}
                   V_{i,a}\widehat T^{R_2}_{q,[736-s_q-i]_+}(qa).
 \end{split}                                                        \tag{3872}
$$
两个乘积均只过素数。$V$ 是直接求和的有限表。$R_1$ 和 $R_2$ 分开只在取 (3871) 与 (3872) 的各自上界时使用，正项共用的是 (3870) 的**较小值**。

## 4. 直接表不用逐颗展开全体约数（P-GRH-98 续，PROVED）

### 4.1 从 $M$ 到位置 $r$

对 $M=q^a n$ 枚举 $a\ge1$，其中 $n$ 奇，所有素因子均 $<q$。只试 $2^{40}\le M\le 2^{46}$。$M$ 奇，两个等号都不可能。取 $P=2M+1$，试除 3 至 97 的所有奇素数，并要求
$$
 2^M\equiv
 \begin{cases}
    -1\bmod P&P\equiv3\bmod8,\\
     1\bmod P&P\equiv7\bmod8 .
 \end{cases}                                                       \tag{3873}
$$
真素数一定通过。确实 $2,4,\ldots,2M$ 的最小绝对剩余值为 $1,\ldots,M$ 的排列，相同或相反会使两个序号的差或和被 $P$ 整除。负号个数为 $M-\lfloor M/2\rfloor$。相乘消去 $M!$ 得 (3873)。

对通过者，分别从 $M$ 开始，按各素因子 $t$ 由大到小，对底 $b=9,25$ 只要 $t\mid m$ 且 $b^{m/t}\equiv1\bmod P$ 就以 $m/t$ 代替当前 $m$。真素数上初值是阶的倍数，因为 3 和 5 都置换非零类，所以 $9^M=25^M=1$。每次除法保留阶的倍数，某个 $t$ 不能再除时其指数已等于阶内的指数。所得 $h,g$ 与 fibrekit 一致。在两值都去掉 $q$ 时可直接跳过。否则算 $D,r,\Gamma$。即使 $P$ 为合数，也只把这条记录视为非负额外值，不主张算到真阶。

令 $S=2^{54}$，每个留用者向 $r$ 的初始格加
$$
 \left\lceil S\Gamma I(r)/D\right\rceil .
$$
因两值都整除 $M$，$r\mid n$，且 $q$ 是剩余 $D$ 的 top。把所有初始格作一次倍数求和得到整数 $x_d$，取 $u_d=x_d/S$。这就包含 $\mathcal L_q$ 中的每一项，允许有 $\Gamma>1$，并允许多个 $P$ 到同一格。

### 4.2 下闭目录与递归顺序

把 $3\le t<q$ 的素数按递增记为 $p_1,\ldots,p_k$，取
$$
 h_i=\lfloor32\lg p_i\rfloor,\qquad
 D_0=32\cdot46-\lceil32\lg q\rceil,\qquad
 \mathcal N=\{n=\prod_i p_i^{a_i}:\ \sum_i a_i h_i\le D_0\}.
                                                                    \tag{3874}
$$
每个需要的 $n$ 都在其中。记 $c_i(m)$ 为用前 $i$ 个素数恰好达到整数长度 $m$ 的个数，初始 $c_0(m)=\mathbf1_{m=0}$，负长取零。则
$$
 c_i(m)=c_{i-1}(m)+c_i(m-h_i).
$$
对每个长度开一个连续块，从最大素因子向下按指数向量的字典序递增排。给定前缀后若还可用前 $i$ 个素数，在长度 $m$ 的块内先是指数 0 的 $c_{i-1}(m)$ 个位置，然后是指数正的 $c_i(m-h_i)$ 个位置。已知指数为 $a$ 时，略过较小指数的位移为 $c_i(m)-c_i(m-a h_i)$。这个公式也给出 $r\ne n$ 时的写入地址。

在节点 $(i,m_0)$ 存各整长的起址 $A[m]$，$0\le m\le m_0$，空块可省。先递归**正**指数子树 $(i,m_0-h_i)$，新址为
$$
                  A^+[m]=A[m+h_i]+c_{i-1}(m+h_i).
$$
再递归**零**指数子树 $(i-1,m_0)$，地址 $A[m]$ 不动。两树返回后对每一 $m\le m_0-h_i$，把 $A^+[m]$ 起的前 $c_{i-1}(m)$ 项逐格加到 $A[m]$ 起的同长块。若 $h_i>m_0$ 只访问零树。

**正确性。** 暂把所有初始值想成已预先写好。对树高归纳，两子树内已做完各自允许的倍数和。正树的前 $c_{i-1}(m)$ 项对应再去一份 $p_i$ 后不含 $p_i$ 的序号，已经汇入所有更高指数的倍数。它们与零树同长块的较小素因子向量逐项相同。故合并后零指数的每格收到所有正指数的贡献恰好一次。正指数的每格无需零树贡献。

实际在叶 $n$ 才计算 $P$。对 $r\mid n,\ r\ne n$，指数向量从大素数往下第一次不同处，$r$ 的指数严格较小，故其叶尚未访问。当前两叶的最小公共节点也尚未合并。先前完成的子树只动过各自的内部，不会读取或覆盖等待中的 $r$。所以在叶 $n$ 追加初值与预写所有初值等价。每个 $p_i\mid n$ 对应恰一次从指数 $a_i$ 向 $a_i-1$ 的合并，加法总数为 $\sum_{n\in\mathcal N}\omega(n)$。另一次遍历读取已完成的 $x_d$。

### 4.3 分数合计

以 $J_d=\lceil2^{16}j(d)\rceil$，取
$$
 L_q=2^{-124}\sum_{d\in\mathcal N}J_d x_d^2,\qquad
 V_{i,a}=S^{-1}\sum_{\substack{d\in\mathcal N,\ d\bmod R_2=a\\
                \min(736,\lambda(d))=i}}
          \left\lceil x_d j(d)I(d)/d\right\rceil .
                                                                    \tag{3875}
$$
$j(\ell)=\ell/I(\ell)-1$，$v\ge2$ 时 $j(\ell^v)=\ell^{v-1}(\ell-1)/I(\ell)$。故可用分母为 2 的幂的精确积，再上整至 $J_d$。$V$ 用 (3872) 的两个局部乘积。所有 $u_d$ 在 $\mathcal N$ 外为零。

## 5. 有向取整与实现范围（P-GRH-84 续，FINITE COMPUTATION）

### 5.1 高表和混合表

高表 [lowdirect_tail.cpp](code/lowdirect_tail.cpp) 以 `SIFT_LIBRARY`、`CLOSE_STEPS` 读 [pairedsift.cpp](code/pairedsift.cpp)，只用 `Table` 的正项小素数递推。$R_1=15015,\ N=832,\ u=16$，`parity=4` 表示不限制符号。混合表 [lowdirect.cpp](code/lowdirect.cpp) 以 $R_2=1155,\ N=736$ 独立做阈值列。两者以 $U=2^{44}$ 为单位，初值
$T_0(a)=U\mathbf1_{(2a+1,R)=1}$，$T_i=0$ 对 $i>0$。加入素数 $t$，令 $s=s_t$，在整数格上作
$$
 Y_i(a)=\left\lceil\frac{T_{[i-s]_+}(ta)+Y_{[i-s]_+}(ta)}{t}\right\rceil.
                                                                    \tag{3876}
$$
$i=0$ 从 $\lceil\max_a T_0(a)/(t-1)\rceil$ 起对上式同时迭代 52 轮，$i>0$ 依次向上。零层初值控制所有正次幂的和，故每次仍是上界。令 $c=1$ 若 $t\mid(a,R)$ 或 $t=q$，其余为 $I(t)$。新列是 $T+\lceil cY\rceil$，除 $U$ 得 (3869) 的上界。$a$ 换为 $ta$ 不改变先前素数整除 $(a,R)$ 的条件。

高表在 $t=q$ 要继续供以后的 top 使用，所以先按 $I(q)=2$ 加上 $2Y$。此轮取数时用其**同一个**整数数组减去 $Y$，恰为更新前的表加 $Y$。既没有相减两个独立上界，也没有在 $q$ 的余幂重复乘 2。$W$ 的更新按 [PAIREDSIFT §§2.1、3.2](PAIREDSIFT.md) 的 (368)，只在本轮取数后才将 $q$ 加入。$W$ 的整数表同样以 $U$ 为单位。对式 (3871) 每一项的 $\widehat T^2$ 先上整到 $U^{-1}$ 格，乘整数质量后加总，以 $q^2U^2$ 为分母，再向上到 $2^{-150}$ 格得到 $H_q$。程序同时计算一次原先将 $q$ 同时加入 $W,T$ 的上界作对照。

混合表只到 $q$，直接以 $c=1$ 作最后更新。把 (3875) 的桶整数乘以 $U\widehat T$ 后累加，除以 $q2^{98}$ 即为 $X_q$。两个阈值表均使用整长门槛，实际对数只能小于等于该长度。表内 $\widehat T$ 含 $q$ 的任意次幂，未截断正级数。

### 5.2 机器整数

* 程序中的 $s_t=1+\lfloor\lfloor32\lg t\rfloor/2\rfloor$，因 $t$ 为奇素数。$t^{32}$ 用四个 64 位字算，高表另用 GMP 的整数幂。$D_0\le1305,\ h_1=50$，所以任一 $n\in\mathcal N$ 的总重数至多 26，$nq<2^{47}$。前 13 个奇素数的积为 $6541380665835015>2^{47}$，故不同素因子至多 12 个，至多 10 个不超过 31。
* 模乘取 $B=2^{64}$。从 $z=1$ 起六次作 $z\gets z(2-Pz)\bmod B$，每次将 $1-Pz$ 平方，得到 $z=P^{-1}\bmod B$。在模 $P$ 的 $B$ 倍表示中，以 $(xy+[-xyz]_B P)/B$ 作乘法，$[\,]_B$ 取非负最小余数。它小于 $2P$，至多减一次 $P$。$x,y<P<2^{47}$，分子小于 $2^{112}$。低 64 位乘法只在求模 $B$ 的位置有意回卷。
* 算 $16\Gamma$ 时，以 $[0,2^{24}]$ 二分最小整数 $w$ 满足 $w^3 D\ge41^3 k^2$。$k\le D\le2^{46}$，故上端足够，两边都小于 $2^{119}$。若 $16k^2\le D$ 或 $D=\max(h,g)$，直接用 $16$。初始权的分子不超过 $2^{54+24+24}$，分母不超过 $2^{46}\cdot16\cdot3^{10}$。
* $2^{16}j(d)$ 的未约分分子至多 $2^{16}d\cdot3^{10}$。混合桶局部乘积的分子、分母都至多 $3^{10}d<2^{63}$，乘 64 位 $x_d$ 后有 128 位空间。缩窄、倍数合并、价格乘加都有溢出检查。阈值列每加入一个 $t$，最大整数值 $A$ 至多变为 $(1+2/(t-1))A+5$，因为 (3876) 的上界为 $A/(t-1)+2$。用所有奇数 $3,5,\ldots,241$ 的乘积因子上界 $121$，全程阈值不超过 $121(U+600)<2^{51}$。质量的上整和溢出检查沿用 PAIREDSIFT。这些界只为本次参数和更短的复核输入给出。

## 6. 有限结果与重放（P-GRH-84 续，FINITE COMPUTATION）

### 6.1 检查

[lowdirect.py](code/lowdirect.py) 的 `check` 在 $q=41$ 用 $2^{10}\le M\le2^{19}$，在 $q=101,241$ 用 $2^{10}\le M\le2^{22}$。直接扫奇数 $n<2^{J+1}/q$，其中 $J=19$ 或 $22$，由同一长度估计可知扫全。试除判定真素数，对照 (3873) 的必要筛和 fibrekit 的 `is_inert`、`periods`、`top_prime`。这三组筛后恰无合数，不外推到正式表。保留的 193、649、553 个标签中，$C>1$ 各有 23、58、47 个，$\Gamma>1$ 各有 8、8、4 个。直接列每个 $r$ 的全部约数，用有理数核对整数上界，另对 $q=41$ 独立重建混合表及 $193^2=37249$ 个有序对的合价。

正式表在 42 个 $q$ 共访问 $1644225573$ 个初始格，合并 $10021659225$ 次。每个 $q$ 分别用累计长度的另一套整数递推复核格数、边数。$q=241$ 的 $105021466$ 个格最大。两次高表旧算法对照中，$37\le q\le97$ 总数与 [原表](code/receipts/close_15015_251_16_4.csv) 的 $J=46$ 对应列逐整数相同，$101\le q\le241$ 小于原表 $101\le q\le997$ 的列。后者只核验包含关系。

### 6.2 价格及重放

正式范围是 (3860) 的 $\mathcal L_q$，不限定共同指标和两轴是否满阶。低表按 $q$ 的顺序列出 $q$、两端的 $M$ 指数、目录格数、加法数、实际 $M$ 候选数、试 (3873) 数、通过数、模拟阶保留 top 后的数、其中 $C>1$ 数、$\Gamma>1$ 数、$r\ne n$ 数、非零的 $x_d$ 格数、最大的 $x_d$，最后两列为 $2^{124}L_q$ 和 $q2^{98}X_q$。**通过数不是素数计数。** 高表按 $q$ 列 $46$、$2^{150}H_q$ 及旧式对照。以下按各区间把有理数加完后才上整。混合列是两个方向合计。

|$q$|$10^{15}\sum L_q$|$10^{15}\sum H_q$|$10^{15}\sum 2X_q$|$10^{15}\sum P_q$|
|---:|---:|---:|---:|---:|
|37–97|2879644654|18463238348|11736028240|33078911241|
|101–149|8347127324|99874239238|47521028393|155742394954|
|151–199|14314523718|263530690612|100900651736|378745866065|
|211–241|10545398957|254802922027|85015774069|350364095052|
|101–241|33207049999|618207851876|233437454197|884852356071|
|37–241|36086694653|636671090223|245173482436|917931267311|

[直接表](code/receipts/lowdirect_low.txt) 共检验 $1477312111$ 个 $M$，其中 $533093419$ 个试 (3873)，$144103251$ 个通过。保留同 top 的 $144097855$ 个记录，$16618865$ 个模拟 $C>1$，$28983$ 个模拟 $\Gamma>1$，$16618235$ 个发生跨格写入。非零的倍数和位置共 $562437917$ 个。[高表](code/receipts/lowdirect_high.txt) 各行用 $2^{-150}$ 单位。[合计](code/receipts/lowdirect_price.txt) 中 42 轮都有 $X_q<\lceil\sqrt{L_qH_q}\rceil_{24}$。单按每轮 Cauchy 和相同的开根上整，合计上界为 $.000971103769762$。

运行目录为本文所在目录，使用 Python 3 标准库、g++ 和 GMP。先校验小输入和余量表。整批低表支持 `low 37 149`、`low 151 199`、`low 211 241` 三批按次序拼接，也可按任意连续素数区间分开。下面的 `low` 逐颗起一个单线程进程。每颗有 2400 秒限时。

~~~sh
set -euo pipefail
ulimit -c 0
ulimit -v 921600
export TMPDIR="$PWD/.work"
r=code/receipts
bash code/lowdirect.sh build
bash code/lowdirect.sh check | cmp - "$r/lowdirect_check.txt"
python3 -I -B -S code/lowdirect_extra.py | cmp - "$r/lowdirect_extra.txt"
bash code/lowdirect_floor.sh | cmp - "$r/lowdirect_floor.txt"
bash code/lowdirect.sh high | cmp - "$r/lowdirect_high.txt"
bash code/lowdirect.sh low | cmp - "$r/lowdirect_low.txt"
bash code/lowdirect.sh price | cmp - "$r/lowdirect_price.txt"
~~~

正式低表 42 个进程的 CPU 合计约 1361.42 秒，单颗 top 最大 87.69 秒。三批按进程峰值分别为 311040、623360、830336 KiB。高表的 C++ 运行约 32.73 CPU 秒。中间的余类下整表 `.work/lowdirect-profile.txt` 由脚本生成，约 144 KiB。

## 7. 把未占用的候选给另一颗真素数（P-GRH-98 续，PROVED）

(3865) 只能直接支付 $P^+(M)=q$ 的素数。下面保持 $L_q,H_q,X_q,P_q$ 和 (3863) 完全不变，改进 (3867) 的 $G_{*,q}$。与 [CELLBUDGET (2191)–(2192)](CELLBUDGET.md) 一样在公共约数上计价。本节要求同一候选在它涉及的所有约数格上都只给一次。用这个规则，可以整个拿掉一些 $P^+(M)>q$ 的标签。

### 7.1 分配规则

省略固定的下标 $q$。只处理 $\mathcal U_q$，写 $\sigma_p=\Gamma_p(1-\rho_p)$。记 $\mathscr R=\{r_p:\sigma_p>0\}$，取有限集合
$$
 \begin{split}
 \mathscr M=\{m=q^b t r:\ &r\in\mathscr R,\quad 1\le b\le255,\quad
      1\le t\le31,\ t\ {\rm odd},\\
      &m>Y,\ (2m+1,15015)=1,\quad
      m\notin\{M_p:\ p\in\mathcal U_q,\ \rho_p>0\}\}.
 \end{split}                                                       \tag{3877}
$$
$m$ 不要求 $2m+1$ 是素数。特别是合数也能用。$t<q$，每个 $m$ 的 $b$ 唯一，把它只给 (3877) 中能选的**最大** $r$，称作 $r(m)$。设
$$
 c_{r,b}=\sum_{\substack{m\in\mathscr M,\ r(m)=r\\m=q^b t r}}
                        \frac{I(tr)}{t I(r)} .
$$
未出现的格取 0。对固定 $r,a$，把 $r_p=r,\ a_p=a,\ \sigma_p>0$ 的 $p$ 按
$(\mathbf1_{\Gamma_p>1},\mathbf1_{P^+(M_p)=q},p)$
字典升序排列，定
$$
 h_p^*=\min\left(\sigma_p,
       \left[c_{r,a}-\sum_{p'\ {\rm 在本格先于}\ p}\sigma_{p'}\right]_+\right).
$$
其余取 $h_p^*=0$。因 $q^{a_p}\le D_p\le 2^{255}$，可在同一 $r$ 上把不同 $q$ 幂的剩余值合并。设
$$
 \begin{gathered}
  V_r=\sum_{b=1}^{255} q^{-b}c_{r,b}
          -\sum_{r_p=r}q^{-a_p}h_p^*,\qquad
  U_r=\sum_{r_p=r}q^{-a_p}(\sigma_p-h_p^*),\\
  \theta_r=\begin{cases}\min(1,V_r/U_r)&U_r>0,\\0&U_r=0,\end{cases}
 \qquad
  \rho_p^+=\rho_p+\frac{h_p^*+\theta_{r_p}(\sigma_p-h_p^*)}{\Gamma_p}.
                                                                    \tag{3878}
 \end{gathered}
$$
每个 $V_r$ 非负。若某个 $r$ 有
$\sum_{r_p=r} q^{-a_p}\sigma_p\le\sum_b q^{-b} c_{r,b}$，
则本 $r$ 所有标签都能付全。

**证明。** 有 $\rho_p\le\rho_p^+\le1$。按 $r$ 合计后的额外需求满足
$$
 \sum_{r_p=r}(\rho_p^+-\rho_p)v_p
 \le\frac{I(r)}r\sum_{b=1}^{255}q^{-b}c_{r,b}
 =\sum_{\substack{m\in\mathscr M\\r(m)=r}}\frac{I(tr)}m .
                                                                    \tag{3879}
$$
最后一式的 $t=m/(q^b r)$ 由该项的 $m$ 决定。若 $d\mid r$，每颗 $m$ 也有 $d\mid tr$，故 (3879) 右侧逐项可以在 §3 中按 $M=m,w=tr$ 收费。两模数处都合格，因为 $1155\mid15015$。每个 $m$ 只出现于一个 $r$，且与 (3866) 中已用 $M$ 不交。两个模数分别证明 (3866) 对 $\rho^+$ 仍成立，最后取小。因此 (3867) 和 (3868) 可以用 $\rho^+$ 取代 $\rho$，**不改变** $P_q$。余下的 (1875) 每项都不增。

若真阶 $D=q^a r>Y$ 有残余，$(2D+1,15015)=1$ 且 $2D+1$ 是合数，则 $m=D$ 在 (3877) 中，$r(m)=r$，因为 $t=1$ 已给出最大选择。于是 $c_{r,a}\ge1$。本格若有 $\Gamma=1$ 且 $P^+(M)>q$ 的残余标签，至少最先的一颗能付全。即使 $C$ 很大，(3879) 仍用真 $D$ 计价。这一分配只用于上界，不把合数列为面板目标。

### 7.2 一颗实际跨 top 的标签（P-GRH-84 续，FINITE COMPUTATION）

取
$$
\begin{split}
 D&=37\cdot3\cdot5\cdot7^4\cdot11^4\cdot13^2\cdot17^3
     =16199042788163235,\\
 p&=82D+1=1328321508629385271,\qquad
 2D+1=73\cdot443809391456527.
\end{split}
$$
[收据](code/receipts/lowdirect_extra.txt) 中前三行按 $7,9,25$ 分别核验阶为 $p-1,D,D/3$。先要求 $b^n\equiv1\bmod p$，再给出各素因子 $t\mid n$ 的 $b^{n/t}\bmod p$，按 $t$ 递增排列，均非 1。由 $p-1=2\cdot41D$ 的全分解，第一行已给出 $p-1$ 个不同的单位，所以 $p$ 为素数。于是 $q=37,C=41,k=3,\Gamma=1$。有 $P^+(M)=41>q$，原 $\rho_p=0$，$\sigma_p=1$。$D>Y$，$2D+1$ 与 15015 互素。$41$ 是大于 37 的最小素数，因此同一 $D$ 上不可能有更小 $p$ 且 $P^+(M_p)>37$。由 (3878) 该颗 $\rho_p^+=1$。

另作缩尺核对。取 $2^7<p\le2^{16}$ 的真惰性素数，$Y=2^{10}$，用 $Y<m\le2^{20}$ 的全部筛候选给每个 $d$ 计算 $b_d=\sum_{d\mid w}I(w)/m$，其中 $m=q^b w,\ P^+(w)<q,\ (2m+1,15015)=1$。按 $q=37,41,101$，$\mathcal U_q$ 分别有 38、41、26 颗，合计 11 个未占用候选有多个可选 $r$。17 颗获得额外份额，4 颗付全，10 颗用到跨 $b$ 的合并。逐个 $d$ 核验 (3866) 的增强式。另把 $K_d$ 的有序对逐个相加，共 7983 次，与积分估值及对角扣款比较，并用有理数核 (3863) 的 $K_d^+$ 版。同一收据的 `sharp` 三行另按 (3880) 选择候选，分别有 26、42、6 个可分配，7 个存在多个可选 $r$。以精确候选质量之差代 $F_d$，核 (3882)–(3883)。在有 $\mathcal U_q$ 端点的格上，明确有正的保留量且 $[E_d-F_d]_+$ 恒为零者分别有 67、59、43 格。这个缩尺只测代数式。

~~~sh
ulimit -c 0
ulimit -v 921600
export TMPDIR="$PWD/.work"
python3 -I -B -S code/lowdirect_extra.py | cmp - code/receipts/lowdirect_extra.txt
~~~

## 8. 只看未付真标签时还可先减一笔（P-GRH-98 续，PROVED）

### 8.1 从命题中再拿掉普通高标签

(3863) 可逐个 $d$ 使用，但 $A_d$ 仍包含所有 $M>Y,\ C=\Gamma=1$ 的标签。这里给出另一条只需读例外标签的上界。令
$$
 \mathcal J_q=\{p\in\mathcal U_q:\ C_p>1\ \text{或}\ \Gamma_p>1\},
 \qquad R^+=15015\cdot17\cdot19\cdot23=111546435.
$$
这正是 (3865) 中 $\rho_p<1$ 的集合。若 $C>1$ 且 $P^+(M)=q$，则新增因子的 $I$ 比值严格小于 $C$。若 $P^+(M)>q$，则必有 $C>1$。因此 $\mathscr R$ 只取决于 $\mathcal J_q$。

重做 (3877)–(3878)，将 $(2m+1,15015)=1$ 和排除已占用的 $M_p$ 这两条换为
$$
 (2m+1,R^+)=1,\qquad
               \exists\,s\in[29,997]\ \text{为素数且}\ s\mid2m+1.
                                                                    \tag{3880}
$$
这里的试除数与 (3877) 的乘子独立。因 $m>Y$，后一条保证 $2m+1$ 是合数，自然未被占用。记所得系数为 $\rho_p^\sharp$，在普通标签上取 1。也可以直接用 $\rho_p$。§7.2 的真例仍然付全，因为 $73$ 合用且 $(2D+1,R^+)=1$。**本节不用未经 (3880) 限制的 $\rho_p^+$**，那一版可能把以下要保留的合数也分配出去。

记 $c_{q,k}$ 为 §§9–10 计算的非负有理数，令
$$
 \begin{split}
 k(d)&=\max(0,46-\lfloor\lg(qd)\rfloor),\qquad 0\le k(d)\le41,\\
 F_d&=\frac{I(d)}{dq}c_{q,k(d)},\\
 E_d(x)&=\sum_{\substack{p\in\mathcal J_q\\ d\mid r_p}}
             (1-\rho_p^\sharp)v_p\mathbf1_{x\le Z_p(d)},\qquad
 \bar E_d=\int_0^1 E_d(x)\,dx,\\
 D_d^{\,*}&=\sum_{\substack{p\in\mathcal J_q\\d\mid r_p,\ \rho_p^\sharp<1}}
               v_p^2\big[Z_p(d)-1/\Gamma_p\big].
 \end{split}                                                       \tag{3881}
$$
本节的 $k(d)$ 只表示长度差。§9 证明
$$
       0\le F_d\le b_d,\qquad A_d(x)\le b_d-F_d+E_d(x).
                                                                    \tag{3882}
$$
于是，置
$$
 \begin{split}
 \Omega_q&=\sum_d j(d)\left[
         \int_0^1 (E_d(x)-F_d)^2\,dx+
            2(u_d+b_d)(\bar E_d-F_d)-D_d^{\,*}\right]_+,\\
 (\Delta_q^\sharp)^2&=\sum_d j(d)\int_0^1[E_d(x)-F_d]_+^2\,dx,\\
 G_{0,q}&\le P_q+\Xi_q\le P_q+\Omega_q
                  \le(\sqrt{P_q}+\Delta_q^\sharp)^2 .
 \end{split}                                                       \tag{3883}
$$
这里 $D_d^{\,*}$ 用完整的 $v_p^2$。在 (3862) 的 $K_d^+$ 中保留部分对角扣款，再代入 (3882) 的非负右端，展开即得 $\Xi_q\le\Omega_q$。最后一界照 (3863)，因为 $u_d+b_d+E_d(x)-F_d\ge0$。若 $E_d(0)\le F_d$，该行在 $\Omega_q,(\Delta_q^\sharp)^2$ 中均为零。故两项只需读有未付例外的 $d$。在 (3868) 中可用 (3883) 后两项的任一项代第一列，也可直接只用这一列。此时若用 $\Delta_q^\sharp$，除固定的 $P_q$、$c_{q,k}$ 表，$\mathcal Q$ 各轮只读 $\mathcal J_q$ 的真标签。

### 8.2 一层筛留给下一步

对各 $m=q^b w>Y$，$b\ge1,\ w$ 奇，$P^+(w)<q$，定义
$$
 B_d^\sharp=\sum_{\substack{m\ {\rm 如上}\\d\mid w,\ (2m+1,R^+)=1}}
                 \frac{I(w)}m .
$$
真素数均大于 23。按 (3866)、(3879) 和 (3880) 的不重复分配，
$$
 \sum_{\substack{p\in\mathcal U_q\\d\mid r_p}}\rho_p^\sharp v_p
       \le B_d^\sharp .
$$
在 $R_1$ 的 (3869) 中只取 $qdf>Y$，暂记所得右侧乘 $I(d)/(dq)$ 为 $B_d^0$。精确的 $R_2$ 列不小于 $R_1$ 列，因为少筛一素数且少去掉一个可能重复的 $I$ 因子。故
$$
                   B_d^\sharp\le B_d^0\le b_d .                     \tag{3884}
$$
第一步由 §3 的单射 $m=qd f$。下面只需证明 $B_d^0-B_d^\sharp\ge F_d$。

## 9. 共享因子和一个强制合数的下界（P-GRH-98 续，PROVED）

### 9.1 保留前面整除的素数

依次考虑 $17,19,23$。取 $h\in\{0,1,2,3\}$ 为从头起连续整除 $d$ 的个数，$H$ 为这 $h$ 个素数的集合。若 $h<3$，令 $\ell$ 为第一个不整除 $d$ 的素数。取任意素数 $23\le t<q$，以及 $g\mid15015$。这里 $g$ 暂指余类条件。对 $u$ 只取所有素因子 $\le t$ 且不属于 $H$ 的奇数，定义
$$
 \begin{split}
 W_a(u)&=I^*_{a,15015,q}(u)\,\mathbf1_{(2au+1,15015)=1}/u,\\
 M_{t,h,g}&\le\min_{g\mid a}\sum_u W_a(u),\\
 N_{t,h,g}&\le\min_{g\mid a,\ \ell\nmid a}\sum_u W_a(u)\mathbf1_{\ell\mid2au+1}
                         \quad (h<3).
 \end{split}                                                        \tag{3885}
$$
最小值取所有这样的整数 $a$，只需读模 $15015$ 或 $15015\ell$。$h=3$ 时 $N_{t,h,g}=0$，有关 $\ell$ 的指示量均为 0。使用 §10 的非负下整表。令
$$
 A_h=\prod_{p\in H}\left(1+\frac{4}{3(p-1)}\right),\quad
 B_h=\prod_{p\in H}\left(1+\frac1{p-1}\right),\qquad
 J_{t,h,g}=(A_h-B_h)M_{t,h,g}+B_hN_{t,h,g}.
                                                                    \tag{3886}
$$

给定 $\nu\ge0$、素因子全在 $(t,q)$ 的整数 $w$，选一份所有素因子 $\le13$ 的奇数 $z$，使 $g\mid z$ 且 $q^{1+\nu}d w z>Y$。$g,z$ 可按 $q,d,t,\nu,w$ 预定，不能依赖下式的 $v,u$。在 (3884) 的差中只数
$$
 f=q^\nu w z v u,\qquad
    v\ \text{的素因子全在}\ H,\quad
    a=q^{1+\nu}d w z v,\qquad
    m=qdf=a u .
$$
这里 $w,v,u$ 都允许等于 1，$w$ 与上节 $m$ 的低部是不同记号。$q$ 指数先确定 $\nu$，大于 $t$ 且小于 $q$ 的素因子再确定 $w$。$z$ 已由此选好，所余 $H$ 部分恰为 $v$。故对固定 $t$ 无重复。$a$ 是 $g$ 的倍数，若 $h<3$，$\ell$ 不整除 $a$。

在 $B_d^0$ 中，单项的分子 $I(d)I^*_{qd,15015,q}(f)$ 等于
$$
        I(d) I(w)\left(\prod_{\substack{p\mid z\\p\nmid d}}I(p)\right)
                I(v) I^*_{a,15015,q}(u).
$$
乘积只过素数。若 $m$ 在 $B_d^\sharp$ 中也出现，其分子 $I(dwzvu)$ 至多为上式去掉 $I(v)$ 的值，因为 $v$ 的所有素因子已在 $d$ 中。若 $\ell\mid 2au+1$，则 $B_d^\sharp$ 中该项为零。于是对给定的 $\nu,w,z$，差至少是
$$
 \begin{split}
 &\frac{I(d)}{dq}\frac{I(w)}{q^\nu w z}
       \sum_v\frac1v\sum_u W_{a}(u)
           \left(I(v)-1+\mathbf1_{\ell\mid2au+1}\right)\\
 &\qquad\qquad\ge\
       \frac{I(d)}{dq}\frac{I(w)}{q^\nu w z}J_{t,h,g}.
 \end{split}                                                        \tag{3887}
$$
这里只去掉了一个不小于 1 的正因子。对 $v$ 的两个级数 $\sum I(v)/v$ 与 $\sum1/v$ 恰为 $A_h,B_h$。$a$ 虽然随 $v$ 变化，(3885) 的最小值逐个适用。因此可以把共享因子的节省和被 $\ell$ 筛掉的额外质量相加。

### 9.2 整长与单变量累积

令 $l_p=\lfloor16\lg p\rfloor$，$\lambda^-(n)=\sum_{p^j\Vert n} j l_p$，方向与 (3869) 相反。取 $z_0=1$，
$$
 z_i=\min_{p\in\{3,5,7,11,13\}}p z_{[i-l_p]_+}\qquad(1\le i\le736).
$$
删去一份素因子可知，$z_i$ 是 $\lambda^-\ge i$ 的最小 13-smooth 奇数。置
$$
 D_{t,h}(i)=\max_{g\mid15015}
              \frac{J_{t,h,g}}{g z_{[i-\lambda^-(g)]_+}}.
$$
在 (3887) 用 $i=[16k(d)-\nu l_q-\lambda^-(w)]_+$，按此最大值选择 $g$ 和 $z=g z_{[i-\lambda^-(g)]_+}$。由 $qd\ge2^{46-k(d)}$ 和 $\lambda^-$ 的下整方向得 $q^{1+\nu}d w z\ge Y$，等号因奇偶不可能。将所有 $\nu,w$ 加起来，这就证明只须取
$$
 0\le c_{q,k}\le
   \min_{0\le h\le3}\ \max_{\substack{23\le t<q\\t\ {\rm prime}}}
       \sum_{\nu\ge0}\sum_{\substack{w\ge1\\ p\ {\rm prime},\ p\mid w\Rightarrow t<p<q}}
          \frac{I(w)}{q^\nu w}
                D_{t,h}\big([16k-\nu l_q-\lambda^-(w)]_+\big)
                       \qquad(0\le k\le41).                         \tag{3888}
$$
实际上同一个 $d$ 只需相应的 $h$。不同 $t$ 的下界只取最大值，故不要求各个 $t$ 选中的 $f$ 互不相交。结合 (3884)，得 $b_d-B_d^\sharp\ge F_d$，证明了 (3882)。

## 10. 余类下整和大素因子累积（P-GRH-84 续，FINITE COMPUTATION）

[低素数表](code/lowdirect_floor.cpp) 用 $2^{-44}$ 单位，先求 (3885) 下界。对于 $M$ 取模数 $15015$，对于 $N$ 取 $15015\ell$。初值是 $(2a+1,15015)=1$ 的指示量，$N$ 还需 $\ell\mid2a+1$。加入素数 $p$ 时跳过 $p\in H$，$N$ 还跳过 $\ell$，因为 $u$ 在被测的类上不能被 $\ell$ 整除。若 $T$ 是旧整数列，从全零的 $V$ 开始迭代
$$
             V(a)\gets\left\lfloor\frac{T(pa)+V(pa)}p\right\rfloor
$$
共使 $p^j\ge2^{40}$ 的最小正整数 $j$ 轮，每次各格同时更新。然后 $T(a)\gets T(a)+\lfloor cV(a)\rfloor$，$c=1$ 若 $p\mid(a,15015)$，其余为 $I(p)$。没有迭代到的高幂和所有舍入均使结果偏小。每次 $p$ 更新后处理 $t=p$ 的列，即使跳过该素数也要取数。先按 $(a,15015)$ 取最小值，求 $N$ 时只读 $\ell\nmid a$ 的格。对整除类的所有倍数再取最小值得 (3885)。$T$ 的最大项至多 $121\cdot2^{44}<2^{51}$，见 §5.2。模数至多 $345345$，下标乘素数在 32 位有符号范围内。

[单变量累积](code/lowdirect_floor.py) 独立核对 $g=15015$ 的所有列。在此 $a$ 的 $15015$ 部分恒为零，只须算模 $\ell$ 的单位，或在 $M$ 的情形取模 1。按 $p$ 乘法的实际周期 $b$，精确的正幂级数为
$$
          \frac{\sum_{j=1}^b p^{b-j}T(p^j a)}{p^b-1}.
$$
同一列保留公共分母。将精确最小值与生产下整逐项对照，要求差非负且小于 $2^{-24}$。

在 (3886) 把 $J_{t,h,g}$ 乘 $S_0=2^{80}$ 下整，对 $D_{t,h}(i)$ 的每个分母再作整数除法向下。用得到的 737 项整数列作初始 $G_i$。从 $t$ 后按素数递增，计算
$$
 Y_0=\lfloor G_0/(p-1)\rfloor,\qquad
 Y_i=\left\lfloor\frac{G_{[i-l_p]_+}+Y_{[i-l_p]_+}}p\right\rfloor
                      \quad(1\le i\le736).
$$
在 $p=q$ 用 $G_i+Y_i$ 取数。为后面的 top 更新时改用 $G_i\gets G_i+\lfloor I(p)Y_i\rfloor$。由正项幂级数展开，前者为 (3888) 中 $q^\nu$ 的权，后者给 $w$ 各素因子的权。各 $t$ 取最大，四种 $h$ 取最小，读 $i=16k$，除 $S_0$ 再向下到 $10^{-18}$ 的整数格得到 $c_{q,k}$。

还要一列 $v_{q,k}\ge c_{q,k}$，满足
$$
             b_d\ \ge\ \frac{I(d)}{dq}v_{q,k(d)}.                   \tag{3889}
$$
它用 $M_{t,0,g}$ 代替 $J_{t,h,g}$，按同一 $z$ 和单变量累积法计算，下整后与 $c_{q,k}$ 取较大值。确实只在 $B_d^0$ 中保留 (3887) 的候选，取空的 $H$ 并去掉强制合数检验，有下界因子 $M_{t,0,g}$，给出 (3889)。程序核验两列对 $k$ 非增。

## 11. 在已付数和未付行之间选择（P-GRH-98 续，PROVED）

还可把 §9 留下的部分直接用于降低已付数。对每个 $q$ 独立取 $0\le\alpha\le1$。设
$$
 k_i=\max\{0,46-\lfloor(l_q+i)/16\rfloor\},\qquad
 x_i=c_{q,k_i}v_{q,k_i},\qquad y_i=c_{q,k_i}^2
                   \quad (0\le i\le736),
$$
令 $x_{-1}=y_{-1}=0$，$\delta x_i=x_i-x_{i-1}$，$\delta y_i=y_i-y_{i-1}$。取
$$
 \begin{split}
 0\le m_i&\le\sum_{\lambda^-(d)\ge i}W(d),\\
 a_q^-&\le q^{-2}\sum_{i=0}^{736}m_i\delta x_i,\qquad
 a_q^+\ge q^{-2}\sum_{i=0}^{736}m_i\delta y_i .
 \end{split}                                                       \tag{3890}
$$
两项必须用**同一** $m_i$。可取
$$
 \begin{split}
 H_q(\alpha)&=H_q-\alpha(2a_q^- -\alpha a_q^+),\\
 P_q(\alpha)&=L_q+H_q(\alpha)+
              2\min\{X_q,\lceil\sqrt{L_qH_q(\alpha)}\rceil_{24}\}.
 \end{split}                                                       \tag{3891}
$$
在 (3883) 中按下式同时替换，略去含原 $\Xi_q$ 的中间一项，
$$
 b_d\mapsto b_d-\alpha F_d,\quad
 F_d\mapsto(1-\alpha)F_d,\quad
 P_q\mapsto P_q(\alpha).
                                                                    \tag{3892}
$$
(3868) 可以使用此新版的 $P_q(\alpha)+\Omega_q(\alpha)$ 或
$(\sqrt{P_q(\alpha)}+\Delta_q^\sharp(\alpha))^2$。用 (3867) 那一列时，$P_q(\alpha)$ 只和 $\rho_p^\sharp$ 或 $\rho_p$ 合用。未按 (3880) 留出合数的 $\rho_p^+$ 只配 $P_q(0)$。

**证明。** (3882) 不变，且 $b_d-\alpha F_d\ge0$。在混合项上仍能用 $X_q$。平方项节省了
$$
 \sum_d j(d)\big(2\alpha b_dF_d-\alpha^2F_d^2\big)
 \ge q^{-2}\sum_d W(d)\alpha c_{q,k(d)}
                              (2v_{q,k(d)}-\alpha c_{q,k(d)}).
$$
因为 $v\ge c\ge0$，在这个范围 $c(2v-\alpha c)$ 随两变量均非降。取 $i=\min(736,\lambda^-(d))$，有 $k_i\ge k(d)$。故右边还能由相应的 $2\alpha x_i-\alpha^2y_i$ 代入作下界。对相邻差逐个展开，用
$2\delta x_i\ge\delta y_i\ge0$，便可将尾质量换为 $m_i$。每格先合并两项，再用 (3890) 得下界 $\alpha(2a_q^- -\alpha a_q^+)$。由此 (3861)、(3882) 的相同证明给出 (3891)–(3892)。$\alpha=0$ 保持所有例外行的原扣款，$\alpha=1$ 把保留量全部用于压低已付数。两端之间的取值只用一份容量。

**按余因子读数。** 单独使用 (3883) 或 (3892) 的 $\Delta_q^\sharp$ 时，还有一条简便的行检验。令 $f_p=D_p/(qd)$ 对 $d\mid r_p$ 定义。若
$$
  \sum_{\substack{p\in\mathcal J_q\\d\mid r_p}}
        \frac{(1-\rho_p^\sharp)\Gamma_p}{f_p^{14/19}}
                     \le(1-\alpha)c_{q,k(d)},                       \tag{3893}
$$
则该行在两种余量中均为零。因为 $(4/3)^{19}<3^5$ 且 $2^{19}<37^5$，有
$I(r_p)/I(d)\le I(r_p/d)\le f_p^{5/19}$，所以 (3893) 左端控制 $(dq/I(d))E_d(0)$。这项简化仍属充分条件。

### 11.1 尾质量的下整（P-GRH-84 续，FINITE COMPUTATION）

使用 §10 的 $S_0$，设 $G_0=S_0$，其余 $G_i=0$，从 3 起对奇素数 $p$ 递增。更新前在 $p=q$ 读 $m_i=G_i/S_0$。设 $j=[i-l_p]_+$，由 §10 同样的 $Y$ 递推，作
$$
 G_i\gets G_i+
 \left\lfloor\frac{I(p)(p-I(p))G_j+I(p)(p-1)Y_j}{p^2}
         \right\rfloor .
$$
各格都读旧的 $G$。新增量的首项和正幂级数分别是 $W(p)$ 和 $W(p^a),\ a\ge2$ 的系数，故得 (3890) 的下界。相邻差合计使用整数，$a_q^-$ 下整、$a_q^+$ 上整到 $10^{-24}$。

### 11.2 一条只读附加标签的输入

**FINITE COMPUTATION（P-GRH-84 续）。** [余量表](code/receipts/lowdirect_floor.txt) 中 `floor` 行的 $q$ 之后是 $10^{18}c_{q,k}$，$0\le k\le41$。`discount` 行的 $q$ 之后依次是 $10^{24}a_q^-,10^{24}a_q^+$。下表只展示部分 $k$，单位为 $10^{-15}$，对每个区间最小值再向下取整。§10 的精确循环对照涵盖 $308$ 个格。

|$q$|$k=0$|4|8|16|24|32|41|
|---:|---:|---:|---:|---:|---:|---:|---:|
|37–97|8826601075695|1219571903344|189501235393|4004454847|47702175|444075|1846|
|101–149|58270372776774|10288864799082|3314178883880|322638560664|19800945333|856239707|21137110|
|151–199|90201914576778|18278616638244|7435928218998|856534348840|91299766597|6204628667|220995768|
|211–241|119445500432067|26475761156860|12310645786912|1702583806676|223128272807|22314511232|1138638621|

例如 $qd>2^{46}$ 时，$101\le q\le149$ 可取 $c_{q,0}\ge.05827$，$211\le q\le241$ 可取 $c_{q,0}\ge.11944$。

[合计表](code/receipts/lowdirect_price.txt) 的 `net` 行把 $\alpha=1/2,1$ 分别代入 (3891)。

平方价两列乘 $10^{15}$ 上整。范数两列为各自总平方价开根，向上到 $10^{-12}$。

|$q$|半额平方价|全额平方价|半额范数|全额范数|
|---:|---:|---:|---:|---:|
|37–97|33068702323|33058591230|.005750539308|.005749660097|
|101–241|883801912522|882765777091|.029728806107|.029711374541|
|37–241|916870614844|915824368320|.030279871447|.030262590245|

这里“半额”是把保证空余的一半用于降低 $H_q$，另一半仍在例外行上扣除。“全额”把保证空余全用于降低 $H_q$。

**PROVED（P-GRH-98 续）。** 统一选 $\alpha=1/2$。按 (3880)–(3881) 用试除数 29 至 997 的版本，记
$$
 \mathcal D^2=\sum_{q\in\mathcal Q}\sum_d j(d)\int_0^1
                [E_d(x)-F_d/2]_+^2\,dx,\qquad
 G_{\rm rest}=\sum_{q\notin\mathcal Q}G_{0,q}.
$$
(3883) 和 (3892) 各轮分别取开根后的上界，再按 $q$ 的欧氏范数三角，得
$$
 \boxed{\quad G_0\le
   G_{\rm rest}+\big(.030279871447+\mathcal D\big)^2 .\quad}            \tag{3894}
$$
这里 $\mathcal D$ 中的 $d$ 只须取整除未付例外某一 $r_p$ 的约数。不需要作为算术输入另行知道普通高标签或低表的逐行分配。

**CONDITIONAL（P-GRH-126 续）。** 在 §2 逐字的 GRH 假设下，若
$$
 \boxed{\quad
     \sqrt{G_{\rm rest}+\big(.030279871447+\mathcal D\big)^2}
        +\mathcal R_{3750}\le .101611277229 ,
       \quad}                                                      \tag{3895}
$$
则 (3900) 成立，沿 §2 同一历史和同一用域即得原 (12)、(N) 及所述后续推论。这里只把 (3900) 左侧的一部分换成有证据的上界。(3895) **UNRESOLVED**，仍需控制 $\mathcal D$、其余 top 的桥段及远段。

若用 [REPORT (4100)](REPORT.md)，其 $G_0$ 和比较数均未变。由 (3894) 的开根单调性，(3895) 中 $\mathcal R_{3750}$ 可直接改成 (4100) 的远段和，所得输入蕴涵 (4100)。这一步只比较桥段，远段保持 [COMMONPAIR §1](COMMONPAIR.md) 的用域，含两族 $(C,C,C)$ 与 $(Qd,u,u)$、$u\mid d$。改写后的输入亦 **UNRESOLVED**。
