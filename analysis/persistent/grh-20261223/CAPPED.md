# 把二阶矩的缺口换成有界权的一次和

## 1. 一个共用的检验向量（P-GRH-47 · PROVED）

沿用 [MOMENTS §1](MOMENTS.md) 原 (12) 接口，惰性素数、固定 parity、固定 targets、原 schedule C，以**新旧面板全部先前事件**确定 $P_{q^-}$。以下是有限维不等式和非负极限，不使用 GRH。$\kappa_q,I,D,r$ 见 [GRH §2](GRH.md)，$j(e)$ 见 [DIFFERENCE §1](DIFFERENCE.md)。在奇素数 $q$ 和只含较小奇素因子的 $e\ge1$ 上赋有限支撑的数 $t_{qe}$，置
$$
 \begin{split}
 |t|_G^2&=\sum_{q\in G}\kappa_q\sum_e t_{qe}^2/j(e),\qquad
       |t|^2=\sum_G |t|_G^2,\qquad S_D(t)=\sum_{e\mid r}t_{qe},\\
 d_p&=\kappa_q I(r)/D,\qquad
 P_p(t)=d_p\min\left\{5 b_p,\ \gamma_p S_D(t)\right\}.
 \end{split}                                                     \tag{183}
$$
$G$ 为 top 的任意有限个不交组，覆盖所有 top。以下 $t$ 不代表目标。选 $0\le b_p\le\gamma_p$，使
$$
 D\mu(F_p)\le b_p,\qquad
 W_p(l)=l^{-1}\int(D\eta_{p,l})^2\,d\mu\le\gamma_p^2\qquad(l\mid r).     \tag{184}
$$
这里 $F_p$ 是单颗的坏事件，$\mu$ 为 Haar；$\eta$ 为 [PROJECT (128)](PROJECT.md) 的条件比例。$l=1$ 保证可将任何合法的 $b_p$ 缩到 $\gamma_p$。零目标可取 $b_p=\gamma_p=1$，不活跃可取零。非零目标可取 [GRH §8](GRH.md) 的 $b_*$ 与 $Z'_1/C$ 及 $\gamma_p$ 中最小者作 $b_p$，$\gamma_p$ 取 (167)、(172)、(173) 等适用界中最小的合法值。若两个目标类型都要覆盖，可取两者中较大值。

把 $p>10^7$ 的任意有限子面板分为三组。

* 第一组按 top 各组已有 $\mathcal N_G\le y_G$，其中 $\mathcal N_G$ 限于 $q\in G$，$y_G$ 已经开方。
* 第二组的全体 $\mathcal N\le a$。
* 第三组 $R$ 每颗只要求 (184)。第一、二组的界也须在同一全体历史下成立。

记新集总范数为 $n$。若 $n\ge1/5$，**存在**有限支撑实数 $0\le t_{qe}\le5$ 和 $w_G\ge |t|_G,\ \sum w_G^2=1$，使
$$
       \boxed{\quad n\le a+\sum_G y_G w_G+\sum_{p\in R}P_p(t).\quad}       \tag{185}
$$
因此要证原 (12) 中 $B_V<.04$，只需对所有这些检验给右边一个严格小于 $.2$ 的**统一**上界。可允许 $\sum w_G^2\le1$，并仅核有理 $w,t$。可把 $R$ 放到无穷候选集、把 $P_p$ 放成所有允许类型的最大值。所有权非负。即使无限候选集不知是否收敛，也只要求每个有限截断同一个上界。

### 1.1 同时做内积比较

在真实低位空间上用内积 $\langle f,g\rangle=\sum_q\kappa_q\mathbb E_{P_{q^-}} f_qg_q$，$g=\alpha_V/n$，$\alpha_V$ 是整批新集并事件的条件比例。于是 $\|g\|=1,\ 0\le g\le5$。置 $w_G=\|g\|_G$。把一颗 $p$ 的 $\tau_p$ 看作只在其轮非零的向量 $x_p$。在 [DIFFERENCE](DIFFERENCE.md) 的 $\mathcal J$ 空间定义
$$
          Y_{p,qe}=\frac{I(r_p)\gamma_p}{D_p}
                      \mathbf1_{q=q_p,\ e\mid r_p}.
$$
由 (184) 及 [PRICE §1.3](PRICE.md) 的先 inflation、再给定共同低位 $l=(r_p,r_s)$、最后 Cauchy，
$$
       \langle x_p,x_s\rangle
            \le\langle Y_p,Y_s\rangle_{\mathcal J}.
$$
同轮时右边为 $\kappa_q I([r_p,r_s])l\gamma_p\gamma_s/(D_pD_s)$，含自项。故对任意**非负**系数 $\lambda_p$ 有
$\|\sum\lambda_p x_p\|\le\|\sum\lambda_pY_p\|_{\mathcal J}$。这里没有断言两个 Gram 矩阵的差正半定。

在一组 $G$ 内删去 $Y_p=0$ 的零向量，在其余 $\lambda_p\ge0$ 上最大化
$$
 \left\langle g,\sum_p\lambda_p x_p\right\rangle
                    -\tfrac12\left\|\sum_p\lambda_pY_p\right\|_{\mathcal J}^2.
$$
因 $Y_p$ 坐标非负且各自非零，二次项中包括每个正的对角，故在有限维有最大点。写 $z_G=\sum_p\lambda_pY_p$ 取该点的值。向每个坐标增加系数的导数非正，正系数处导数为零，故
$$
   \langle g,x_p\rangle\le\langle z_G,Y_p\rangle_{\mathcal J},\qquad
   \|z_G\|_{\mathcal J}^2=\left\langle g,\sum_p\lambda_p x_p\right\rangle
                 \le w_G\|z_G\|_{\mathcal J}.
$$
这给同一个非负 $z_G$，无须为每颗各选一次单位向量。空组取零。设 $t_{qe}=j(e) z_{qe}$，则 $|t|_G\le w_G$，内积给 (183) 第二项。同时 $g\le5$，按 D-CRIT (4) 只用一次 inflation 得第一项。若某个 $t_{qe}>5$，改为 5，任何含它的标签仍有 $\gamma_p S_D(t)\ge5b_p$，不减小最小值。故得到所需的有界 $t$。

最后 $n=\langle g,\alpha_V\rangle$。并集比例不超过前两组的并集比例加第三组单颗比例之和，故得 (185)。对固定有限面板，检验只需有限个坐标。先把 $t$ 略缩，再用足够近的有理 $w,t$ 从可行域内部逼近，包括 $w_G=0$ 时令该组两者保持为零。由连续性，一致上界保持不变。这里的 $1/5$ 和 5 都出自原 (12) 的门槛。

## 2. 截断对重数的影响

以下可只对未付部分用 (185)。在 (184) 已覆盖所有允许类型时固定单价。写 $A_D(\lambda)=\sum_{p\in R:D_p=D}\lambda_p\gamma_p$，给任意非负 $B\in\mathcal J$。则对有限 $R$ 有等式
$$
\begin{split}
 &\sup_{\substack{|t|\le1,\ 0\le t\le5}}
 \left[\sum_{p\in R}P_p(t)-\sum_{q,e}\kappa_q B_{qe}t_{qe}\right]\\
 &\quad=\min_{0\le\lambda\le1}
 \left\{\big\|(T(A(\lambda))-B)_+\big\|_{\mathcal J}
                  +5\sum_{p\in R}(1-\lambda_p)d_p b_p\right\}.
\end{split}                                                       \tag{186}
$$
上确界中只取有限支撑。按 $\lambda$ 将每个 min 用加权和上界再用 Cauchy，即得 $\le$。反向在最小值处把范数 $\|u\|$ 换成 $\sqrt{\|u\|^2+\epsilon^2}$，$\epsilon>0$。取这个连续函数在紧盒上的最小点，令
$$
        u=(T(A(\lambda))-B)_+,\qquad
        t_{qe}=j(e)u_{qe}/\sqrt{\|u\|^2+\epsilon^2}.
$$
这里 $u$ 只在 $R$ 产生的有限坐标上可能非零。关于 $\lambda_p$ 的导数为 $d_p(\gamma_p S_D(t)-5b_p)$，利用了正部平方在 0 可微。因此该 $\lambda_p$ 正好使 min 的加权和取到 min，包含端点。所得左边表达式是平滑最小值减 $\epsilon^2/\sqrt{\|u\|^2+\epsilon^2}$，因为 $u$ 只在正部上支撑。若 $t>5$ 仍可逐格截到 5，只会减小扣款。令 $\epsilon$ 趋零即得 (186)。

取 $B=T(F)+T(V)+H$，三项分别见 (176)、(179)、(170)。$\lambda=1$ 给更直接的上界 $\|(T(A(1))-B)_+\|_{\mathcal J}$，它又不超过 (169) 中 $f=F+V$ 的偏差。若某 $D$ 上一批单位标签的重数为 $m$，仅取这批，$B=0$，(186) 两边恰为
$$
   m\,\frac{\kappa_q I(r)}D\min\left(5,\sqrt{r/(\kappa_q I(r))}\right).
                                                                    \tag{187}
$$
确实 $S_D(t)$ 的未截最大值是 $\sqrt{\sum_{e\mid r}j(e)/\kappa_q}$，以 $t_{qe}$ 正比于 $j(e)$ 取到。这说明大 $r$ 处能把开方后的每颗费用再压低一个随 $r$ 增长的因子。(185) 的条件 $n\ge1/5$ 很关键，不能把 (187) 当成任意小子面板独立的范数上界。

## 3. 数值核对

本目录运行 `python3 -I -B -S code/capped.py`。选 $7,19$ 在第一轮，$11,31$ 在第二轮，$43,71,127,211,631,883$ 在第三轮，对应 $q=3,5,7$。全环面补为两个 315 周期。按 fibrekit 的两阶与 fibre，遍历四类、每类 16 套 targets 和四种估价子集。历史总是全部十颗决定。D-CRIT §3 的两个分段逐点使用，算每一轮的真实联合比例、每颗的单独比例和交叉内积。

小例取 $b_p=D\mu(F_p)$、$\gamma_p=D/H$（由逐行界）。程序使用未归一的 $g=\alpha_V$，故截点先取 1。逐轮将相同 $r$ 的内积要求除以 $I(r)\gamma_p/D$ 后取最强者，在矩阵 $((r,s)/I((r,s)))_{r,s}$ 上枚举正系数支撑，逐个解等式并验证其余不等式。这里 $I((r,s))$ 指 $I(\gcd(r,s))$。所有量用 Python Fraction。256 套中 127 套满足 $n^2\ge1/25$，这些套的见证除以 $n$ 后可将截点 $1/n$ 放到 5。共核 768 轮、6656 个有序项，枚举 2564 个候选支撑。未归一时有 1614 个正的单颗内积，249 个标签的平均项严格优于见证给出的共同约数项，含平均为零的项。没有把该数量解释成真实大标签上的获益比例。

程序计算 $q$ 后从共同阶逐次除尽 $q$。例如 883 的 $D=63$，$q=7,\ r=9$，与 43 有共同低位 3。fibrekit 的 `top_prime_power` 取数值最大的素数幂，在这里为 9，和所需的 7 是两种量。
