# 真实核下的必要条件

## 1. 把信息损失限到指定的支撑（P-WALL-17 · PROVED）

[ORDERS §2](ORDERS.md) 的 Haar 重叠不等式不能直接代入实际到达分布。这里在 [P60 (U1)–(U3)](../n-tail-20261213/UNION.md) 与 [P138 §3](../n-tail-20261213/POSTERIOR.md) 的基础上，单独限制所测支撑的信息，再把所有 targets 的保证联立。

取 [WALL §3](WALL.md) 的完整有限树。$E$ 是某子面板 $V_0$ 所需要的数字全体，$C_z$ 是这部分的避点事件，$\mu_E$ 是这些位的 Haar。设 $P(C_z)\ge c_*>0$，这里 $P$ 包括可能的独立种子。若实际坏概率和或二阶预算 $\le b<1$，可取 $c_*=1-b$。若只给子面板，必须保证每个命中必在所收费的坏子集中至少出现一次。定义
$$
  R_E=\max_{\pi}\#\{u\in\pi:Y_u\text{ 读取了至少一个 }E\text{ 位}\},
  \quad B_{j,E}=\mathbb E_P\sum_{u\in\pi:\,Y_u\text{ 读到 }E}\alpha_u^j .
$$
$\alpha_u$ 为决定核的全坏集比例，即使混合了其它标签也用此比例。若给实际二阶预算（含 $\kappa$），$B_{2,E}$ 至多该总预算。$R_E\le\# E$，与辅助面板有多少个额外轮无关。对任意 $j\ge1$，
$$
 -\log\mu_E(C_z)
  \le -\log c_*+
     \min\!\left\{R_E\log2,\,
           2\log2\,R_E^{1-1/j}(B_{j,E}/c_*)^{1/j}\right\}.       \tag{I1}
$$
当 $R_E=0$ 时第二项按 0 计。对 $j=2$ 可将大括号内的最小值改为
$$
             -R_E\log\!\left(1-\min\{1/2,\sqrt{B_{2,E}/(c_* R_E)}\}\right).
                                                                    \tag{I2}
$$
特别地这不需要把**所有**读到辅助标签的轮都计在 $R_E$ 里。也不能只付 $V_0$ 的末轮，早期对同样的 $E$ 数字施加的扭曲仍在。

**证明。** 采用 P138 的逐步边际核变换，应用到全部节点而非一个标记轮以前。在给定历史，把新块分成 $E$ 内的 $s$ 和其余的 $t$，设相对均匀密度为 $r(s,t)$，$a(s)=\mathbb E_t r(s,t)$。参考核 $G$ 取相对密度 $r/a$，在 $a=0$ 的整片改取 1。于是 $G$ 在 $E$ 上的投影为 Haar。等价地先按 Haar 独立抽好 $E$，节点索取 $s$ 后才按该片分布抽 $t$，路径依低位分岔仍成立。种子保留相同分布。逐路径 $dP/dG=\prod a(s)$，零质量片在后续仍无 $P$ 质量。

由真实核的点密度上限，$s$ 非空处 $a(s)\le1/(1-\min(\delta_u,\alpha_u))$，而 $s$ 为空时 $a=1$。在 $P(\cdot\mid C_z)$ 对 $\log(dP/dG)$ 取平均，Jensen 给下界 $\log(P(C_z)/\mu_E(C_z))$，因 $G(C_z)=\mu_E(C_z)$。每个对数上界至多 $\log2$，也至多 $2\log2\cdot\alpha_u$。逐路径 Hölder 后在条件分布中再用凹性，并用 $\mathbb E_P[{\bf1}_{C_z}\sum\alpha_u^j]\le B_{j,E}$，即得 (I1)。用 P60 的凹函数 $-\log(1-\min(\sqrt x,1/2))$ 代替直线便得 (I2)。参考核和条件分布仅是证明工具，不要求实际算法用共同目标无关的核。

## 2. 由逐目标避点保证得到一份共同测度（P-WALL-17 续）

对 $V_0$ 中每颗写 $f_p(x)$ 为输出，$x$ 仅含 $E$ 位。固定 parity。若对**每份固定 targets** 都有 $\mu_E(C_z)\ge e^{-M}$，则存在**同一个**概率 $\nu$ 满足
$$
 \boxed{\quad
  D_{\rm KL}(\nu\Vert\mu_E)+
           \sum_{p\in V_0}\max_z\nu\{x:f_p(x)=z\}\ \le\ M .
 \quad}                                                        \tag{I3}
$$
相对熵用自然对数，$D_{\rm KL}(\nu\Vert\mu_E)=\sum_x\nu(x)\log(\nu(x)/\mu_E(x))$，零项计 0。上式可把和乘上任意固定 $0<\theta\le1$。$\nu$ 允许依 $V_0,c,\theta$，不用依赖某个目标向量。若要额外数据，取 $\theta=1$ 最强。

**有限优化证明。** 对每个 $p$ 在所有 targets 上任选概率向量 $\lambda_p$，记 $s_\lambda(x)=\sum_p\lambda_p(f_p(x))$。在独立抽取 targets 时
$$
 e^{-M}\le\mathbb E_\mu\prod_p(1-\lambda_p(f_p(x)))
        \le Z(\lambda)=\mathbb E_\mu e^{-\theta s_\lambda(x)} .
$$
令 $\lambda^*$ 在紧单纯形乘积上最小化 $Z$，取 $\nu(x)=\mu_E(x)e^{-\theta s_{\lambda^*}(x)}/Z(\lambda^*)$。从 $\lambda_p^*(z)>0$ 的 $z$ 移出一个无穷小质量给 $w$，$-\log Z$ 的右方向导数为
$\theta(\nu(F_p(w))-\nu(F_p(z)))\le0$。故每个带权的 $z$ 都是 $\nu$ 下该颗的最大目标。代入 $\log(\nu/\mu_E)$ 后
$$
       D_{\rm KL}(\nu\Vert\mu_E)+\theta\sum_p\max_z\nu(F_p(z))
                       =-\log Z(\lambda^*)\le M .
$$
事实上这就是左侧对概率的最小值，因对任意 $\nu'$，相对熵 $D_{\rm KL}(\nu'\Vert\nu)\ge0$（由 $\log u\le u-1$），且每颗最大值支配 $\lambda_p^*$ 平均。整个论证没有将某颗的 target 随输入点或低位重选。

**信息量的三档。** 以下只取 $M$ 的必要上界，允许对每个 $z$ 采用不同的自适应树。若需外面板，先任意固定其余 targets。假设输入族覆盖 $V_0$ 的所有 $z$，(I1) 的参数有同一上界和 $c_*$ 下界。

|假设|在 $V_0\subset S_i$ 可取的 $M$，记 $\bar R_0=16X^{.453}/V,\ \bar R_1=18X^{.399}/V$|
|---|---|
|实核二阶总费用 $\le b<1$|$-\log(1-b)+2\log2\sqrt{\bar R_i b/(1-b)}$|
|只有实核正部和 $\le b<1$|$-\log(1-b)+\bar R_i\log2$|
|只有 (N)|$\log \lvert G_{V_0}\rvert\le\bar R_i b_i V$，$b_i=.453,.399$|

最后一行只用至少有一个共同避点且每个位的大小至多 $X^{b_i}$。不加一致余量的「每面板费用 $<1$」也适用这一行。实际上若允许一次合批读完全环面，取 $\delta=1/2$，真实二阶 $=\alpha^2<1$ 和真实正部 $(2\alpha-1)_+<1$ 都恰好等价于该份输入有避点。因此不能给一般「严格小于 1」偷加一个统一 $b$。

由 (I3)，固定二阶预算会在某一共同测度下重现 (Z1) 型临界幂，且有换测度的熵上限。例如 $S_1$ 除 $o(|S_1|)$ 外要有所有 $\nu(F_p(z))\le p^{-a}$，每个 $a<.8005$。**这不是 Haar 的最大 fibre 上界。** 若要断言实际最大点数，还要证明两种测度在相关事件上可下界比较。Proposition H 对 $\nu$ 仍给出 $\sum_p1/p$ 下界，(I3) 没有把右端压成小于 1 的固定常数。对正部、(N) 两行，代入放宽的 $\bar R_i$ 后，[MOMENTS (J4)](MOMENTS.md) 表明甚至 Haar 本身就能在所有充分大窗上通过这个粗测试。它不保证更小的实际 $R_E$ 上的测试，不是通过真实判据。

## 3. 不按轮分组的交叠约束（P-WALL-18 · PROVED）

即使每轮可以任意合批，互相不读同一大素数的命中也不能无限挤在一起。下面给出可计算的量，并区分低位分布与高位算术交叠。

### 3.1 一个有限乘积引理

在任意有限独立乘积上，有若干事件，指定各自的坐标支撑，大小至多 $k$，$k\ge1$。对实际取值 $x$ 记 $m(x)$ 为命中事件中支撑两两不交的最大个数。允许空支撑，它们若命中可全选。则对 $t>0$，
$$
       -\log\mathbb E e^{-t m}\ \ge\
           (1-e^{-kt})\mathbb E m/k,\quad
       \Pr(m=0)\le e^{-\mathbb E m/k}.                           \tag{I4}
$$
这是 self-bounding functions 熵法的一个有限情形。未取得可核原页，以下给出所需常数的推导。

令 $m_i$ 为删去涉及坐标 $i$ 的事件再取最大值，$d_i=m-m_i$。由任一个最优选择，$d_i\in\{0,1\}$ 且 $\sum_i d_i\le k m$。写 $Z=e^{-tm}$，$\operatorname{Ent} Z=\mathbb E(Z\log Z)-\mathbb E Z\log\mathbb E Z$。独立乘积有
$$
    \operatorname{Ent}Z\le\sum_i\mathbb E\operatorname{Ent}_i Z
$$
其中下标只平均该坐标。为核对方向，把两边除以 $\mathbb E Z$，取密度 $Z/\mathbb E Z$ 的概率 $Q$。左边是 $Q$ 对原乘积的相对熵，按条件概率相乘再取对数，等于每个坐标给定前面坐标的条件相对熵之和。右边各项对应给定其它**全部**坐标的条件相对熵。前者由后者混合得到，用 $s\log s$ 的凸性即得。

对任一不含该坐标的 $C>0$，$\operatorname{Ent}_i Z\le\mathbb E_i[Z\log(Z/C)-Z+C]$，右边在 $C=\mathbb E_i Z$ 最小。取 $C=e^{-tm_i}$，得
$$
       \operatorname{Ent}Z\le k(e^t-1-t)\mathbb E[mZ].
$$
写 $L(t)=-\log\mathbb E Z$，则 $L-tL'\le k(e^t-1-t)L'$。由于从二次项起 $k^{j-1}\ge k$，
$t+k(e^t-1-t)\le(e^{kt}-1)/k$。若 $\mathbb E m>0$，有
$(\log L)'\ge k/(e^{kt}-1)=(\log(1-e^{-kt}))'$。从 $0+$ 积分并用 $L'(0)=\mathbb E m$，得 (I4)，末式取 $t\to\infty$。零均值时两式直接成立。

### 3.2 先给低位换测度，再查高位

取 (I3) 的同一 $\nu$ 和 $\theta=1$。任意将 $E$ 按坐标分成低块 $L$ 和高块 $H$，高块可将同一个 $q$ 的两轴所有位合为一坐标。写
$$
       \sigma=\nu_L\times\mu_H,\qquad
                  D_{\rm KL}(\nu_L\Vert\mu_L)\le M.
$$
固定任意子面板和每颗一个任意 target。这些选择均可在 $\nu$ 给定之后作。取高位支撑大小上限 $k\ge1$。记命中数为 $N$，高位支撑不交的最大命中数为 $m$。定义
$$
  T=\mathbb E_\sigma N,\qquad
  J=\sum_{\substack{p\ne s\\H_p^{\rm supp}\cap H_s^{\rm supp}\ne\varnothing}}
             \sigma(F_p\cap F_s),\quad
  K=\frac{k M}{1-e^{-k}} .
$$
$H_p^{\rm supp}$ 仅表示高位支撑。则同时有
$$
        \boxed{\quad \mathbb E_\sigma m\le K,\qquad
                         T^2\le K(T+J).\quad}                    \tag{I5}
$$
这里的 pairs 按**支撑**定义，与树上如何合并事件无关。

**证明。** 固定低值 $y$，在 $\mu_H$ 下用 (I4) 取 $t=1$。以 $\nu_{H|y}$ 和密度正比于 $e^{-m(y,\cdot)}$ 的 Gibbs 概率作相对熵比较，得
$$
 (1-e^{-k})\mathbb E_{\mu_H}m(y,\cdot)/k
   \le -\log\mathbb E_{\mu_H} e^{-m(y,\cdot)}
   \le D_{\rm KL}(\nu_{H|y}\Vert\mu_H)+\mathbb E_{\nu_{H|y}}m(y,\cdot).
$$
按 $\nu_L$ 平均，熵项至多 $D_{\rm KL}(\nu\Vert\mu_E)$，末项用 $m\le N$ 及 (I3) 里同一 $\nu$ 的最大概率之和。得到第一式。逐点在 $N$ 个命中标签间连边表示高位相交，令有序边数为 $J_x$。随机排列所有命中标签，选比所有邻点都早的标签，所得是独立集，平均大小为 $\sum_i(1+\deg i)^{-1}\ge N^2/(N+J_x)$。所以 $N\le\sqrt{m(N+J_x)}$，空图也成立。在 $\sigma$ 下 Cauchy 即得第二式。

若只对**一份** targets 有 $\mu(C_z)\ge e^{-M}$，可以不用 (I3)。取 $\nu=\mu(\cdot\mid C_z)$，熵至多 $M$，且在 $\nu$ 下这些命中数为 0，同样给 (I5)。还可直接由 (I4) 得，在至少 $e^{-M}/2$ 的低位 Haar 质量上，$\mathbb E_{\mu_H}m(y,\cdot)\le k(M+\log2)$。否则将 $m=0$ 的条件概率在低位平均即矛盾。单一目标版不承诺不同目标共用同一测度。

### 3.3 在光滑窗中的幂级后果

考虑 $S_1(X,3)$ 和 $c=10$。设真实二阶预算统一 $\le b<1$，可用任意固定 targets 自适应树与任意辅助标签。假设在某些任意大的窗上，有子集 $A$ 大小 $\ge\rho X/V$、$D_p\le p^{.8005-\eta}$，其中 $\rho,\eta>0$ 固定，$0<\eta<.8005$。在 $A$ 上取全部零目标。由 (Z2)，
$$
     W=\mathbb E_\mu N=\sum_{p\in A}1/D_p
                    \ge(\rho/2) X^{.1995+\eta}/V .
$$
把 $q>(2X)^{1/4}$ 的每个完整素数块当作一个高坐标。因 $D\mid p-1$，每颗至多 3 个，故 $k=3$。取 §2 第一行明确给出的 $M$，$K=3M/(1-e^{-3})$。以下取 $0<b<1$，若原上界为 0 可先放宽。必有一项成立，
$$
 \begin{array}{ll}
 {\rm (a)} & T\le X^{-\eta/2}W,\\[2mm]
 {\rm (b)} & J\ge T^2/(2K),\quad
             J/T\ge \rho X^{.1995+\eta/2}/(4VK).
 \end{array}                                                     \tag{I6}
$$
因为 $K=O_b(X^{.1995}/\sqrt V)$，当 $\rho X^{.1995+\eta/2}/(2V)\ge 2K$ 后，(a) 失败就可对 (I5) 吸收一次项。

第二项还给出一个**只在稀少的相交对上**检验的强 incidence 要求。可相交的有序异标签对数 $P_A\le 3(X^{3/4}+1)|A|$，因为对任一给定高素数 $q$，另一颗必须在 $1\bmod q$。所以 (b) 时 $P_A>0$ 且
$$
 \frac{J/P_A}{(T/|A|)^2}\ge
       \frac{|A|}{6K(X^{3/4}+1)}
           \gg_{b,\rho} X^{.0505}/\sqrt{\log X}.                 \tag{I7}
$$
分母是所有单颗平均质量的平方，并未假定每一对的两个边缘相等。若用实核 $j$ 次矩和统一正余量，则在 (I1) 用相应的 $M$。在一般 $\beta$ 上，可用任意 $\gamma\in(\beta(1-1/j),\beta)$ 取高块门槛 $(2X)^\gamma$，$k\le\lceil1/\gamma\rceil$；当 $D$ 的指数小于 $A_j(\beta)$，同一计算的 (I7) 增益幂为 $\gamma-\beta(1-1/j)$。

**精确边界。** 若不接受高位成对命中集中，就须在仍把全部高块独立均匀重抽时，仅靠熵至多 $M$ 的低位分布实现 (a)。不能拿 (I7) 单独断言真实 Haar 对必定高度相关。共同的低素数有时很容易制造 (a)，例如全体零线的某一小素数方向相同，去掉那条线就够。这里不给一般 (U) 一个无条件的 $H$ 新指数。只证明具有统一余量的实际二阶版本必须面对 **联合阶、低位压低或高位交叠** 的选择。

## 4. 小面板检查（P-WALL-17、18）

从本目录运行 `python3 -I -B -S code/information.py`，使用 [ORDERS §5](ORDERS.md) 的真实输入。

* 对 $23,67,c=01$ 全部 1541 组 targets，最小避点比例是 $100/121$。令 $\theta=\log(4/3)$，$\lambda$ 各自全部给零目标。程序以 $3/4$ 的幂为权，得到 $Z=1849/1936$，两颗在新测度下最大概率都由零目标取到，均为 $3/43$。因此该 $\lambda$ 已达到 §2 的优化值（将这份 $\nu$ 代入对任意 $\lambda$ 的相对熵上界）。
* 在 $105^2$ 面板上取四类指定 targets、两种 $\delta$、三种读序和六种 $E$。包括先读 7 再依值改次序、根节点合并 5 与 7、以及先读 3 再决定是否合并。对 144 个投影逐路径以分数核对 $P=G\prod a$、$G_E=\mu_E$、终端坏概率界、(I1) 的正部版本和 (I2) 给的避点下界。平方根先向上舍入至 $2^{-40}$ 的格点，检查向下舍入的避点下界。
* 逐一取七个非空高支撑集合，在 7900 个固定低位条件中计算最大不交命中、点数二阶计数，查 (I5) 的组合不等式以及 (I4) 的无命中和 $t=\log2$ 版本。把正指数的指数函数用 24 次 Taylor 加后项几何上界夹住，全部比较有理化。这里的有限检查没有替代 (I3) 的全体目标量词。

**引文边界。** Gibbs 变分和 self-bounding 熵法均是经典技术。检索前序方法和作者公开资料未取得可核的相应原页。这里所需有限形式均已推导，不把未经核实的外部定理作为依赖。
