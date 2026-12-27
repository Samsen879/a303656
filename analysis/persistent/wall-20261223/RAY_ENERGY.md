# 为何未放大 (9) 的反例不能直接换成行价

## 1. 在所有短方向上反推二阶相交（P-WALL-80 · PROVED）

[HAAR_TREE](HAAR_TREE.md) 的补点每颗收 $2/D^2$，没有收 $1/H$。下面说明这个差距对那组反例是必需的。论证也适用于真实数据。

固定一份有限面板，一个 parity 和每颗一个固定 target。和 [RADIUS §1](RADIUS.md) 一样，允许用两种覆盖。$Z$ 中的每颗盖一条零纤维，$U$ 中的每颗用本标号真实纤维中的 $m_p$ 个点（也可为全部）。全都拉回同一环面。设对每颗有 $2R^2<D_p$，$R\ge1$ 为整数，且 $p\in Z$ 时 $\lambda_p>R$。令 $\mathcal V_R$ 为 RADIUS 的本原方向代表集，$b_R=|\mathcal V_R|$。对 $P=(i,j)\in\mathcal V_R$，置
$$
 n_p(P)=\#\{x\in(\mathbb Z/D_p)^\times:
            (2a+c_1,2b+c_2)\equiv (xi,xj)\pmod{(h_p,g_p)}
            \text{ 命中所取的点}\}.
$$
输出值必须从 $a,b$ 和原 parity 计算，直接把 $xi,xj$ 作为实际底数的指数可能改变符号。对 $Z$ 中的标签投影命中数为零，因平方后必须有 $e_p(i,-j)=1$。记 $q=P^+(D_p),\ L_p=q^{v_q(D_p)},\ r_p=D_p/L_p$。以下同轮是按 $q$，自项也计。设 $U\ne\varnothing$，$s=\max_{p\in U}\omega(D_p)$，$\omega$ 在此是不同素因子数。

**命题。** 发生全盖必有
$$
 \boxed{
 b_R\le K_s\sum_q\sum_{p,t\in U:\ p,t\to q}
    \frac{\varphi((r_p,r_t))}{\varphi(D_p)\varphi(D_t)}
                  \sum_{P\in\mathcal V_R} n_p(P)n_t(P),\qquad
 K_s=\frac{s^2}{2s-1}\left(\frac{2s}{2s-1}\right)^{2s-2}<3s .
 }                                                               \tag{RE1}
$$
若 $U$ 为空，取任何轨道即知不能盖。相较于 (SR1)，(RE1) 留下了同一方向上同时命中的**同轮**两标签项。

**证明。** 对每个 $P$，单位标量 $x$ 取模 $[D_p]$，按奇素数递增枚举**单位群**的完整 primary 块，每块均匀。CRT 保证投影到任意约数的单位群仍等重。由全盖，固定方向上每个 $x$ 都要命中某个 $U$。对此一维有限乘积取 R01 §3 核，$\delta_q=1/(2s)$，此处参数只在证明中使用。结算比例为给定全部先前值时刚完成的事件的并集比例。由 R01 (2)–(4) 的证明，全盖要求 $\kappa$ 乘实核二阶和至少为 1，且异项或自项历史密度放大至多 $(1-\delta_q)^{-2(s-1)}$。这三式是对任意有限乘积成立，前缀不属于这些支撑的块逐块求和即消失。这里没有假设输入是原来二维核产生的标量。

每个 $x_p\bmod D_p$ 给低位 $x_p\bmod r_p$ 上取值 $1/\varphi(L_p)$ 的条件比例，其余为零。与同轮 $x_t$ 相乘取标量 Haar，低位不兼容时为零。兼容时为
$$
 \frac1{\varphi([r_p,r_t])\varphi(L_p)\varphi(L_t)}
       =\frac{\varphi((r_p,r_t))}{\varphi(D_p)\varphi(D_t)}.
$$
同一颗内不同 $x_p$ 两两不交，比例相加。所有标号的并集比例用和上界。去掉低位兼容条件后对所有 $P$ 加总，得 (RE1)。最后 $s^2/(2s-1)\le s$，其余因子 $\le\exp((2s-2)/(2s-1))<3$。

## 2. 转成行价，含 $h\ne g$

对 $U$ 写
$$
   M=\max_p m_p,\quad A=\max_p\frac{H_p}{\min(h_p,g_p)},\quad
   C=\max_p\frac{D_p}{(h_p,g_p)},\qquad B=\max_p\frac{D_p}{\varphi(D_p)} .
$$
$E_0(U)$ 表示式 (9) 在 $U$ 上的**未乘任何 $\kappa,I$ 的行价和**，即 (HT1) 取 $F\equiv1,\ \delta_q=1/2,\ \bar w_p=1/H_p$。由 (RE1) 必有
$$
           \boxed{\quad E_0(U)\ge
                    \frac{b_R}{K_s\,B^2 A C^2 M^2} .\quad}       \tag{RE2}
$$
更精确地，可将 $C^2M^2$ 换成 $\max_p\sum_P n_p(P)^2$。因为按 (SR1) 的行列式论证，给定 $p$ 的全部 $(P,x)$ 在模 $D_p$ 的两个坐标中互异，降到 $h_p,g_p$ 至多 $D_p/(h_p,g_p)$ 重，故 $\sum_P n_p(P)\le C m_p$，用 Cauchy 即可。

**核对异长轴。** 记 $u=(r_p,r_t)$，$d_3,d_5$ 与 (HT1) 相同。把 $h_p$ 的 $q$ 部去掉为 $h'_p$。从公因子按指数比较，
$$
 u\le d_3(r_p/h'_p)(r_t/h'_t)\le d_3(D_p/h_p)(D_t/h_t),
 \qquad u\le d_5(D_p/g_p)(D_t/g_t).
$$
因此 $u H_{t|d}\le D_pD_t/\min(h_p,g_p)$，反向同理。又取 $p$ 的长轴，有 $u/(d_3d_5)\le D_pD_t/(H_p\min(h_t,g_t))$。逐一代入 (HT1) 的三个候选，
$$
     \frac{u}{D_pD_t}\le A C_{pt}(1/H) \quad(p\ne t).
$$
自项直接用 $r_p/D_p^2=1/(D_pL_p)\le 1/(H_pL_p)$。再以 $\varphi(u)\le u$ 代入 (RE1) 得 (RE2)。异长轴的损失确有可能取等，数值见 §4。

## 3. 原生单窗与模型覆盖的推论

设标签都在 $(X,2X]$，$Y=\log(2X)\ge48$。原生数据或满足 (LQ1) 的模型都有 $\lambda_p>\log X/\log225>Y/12$。因为 $e_p(W)=1$ 时 $p$ 至多为清分母后的非零整数 $|9^{i_+}25^{j_+}-9^{i_-}25^{j_-}|\le225^{\|W\|_\infty}$，见 [HEADROOM (LQ2)](HEADROOM.md)。取 $R=\lfloor Y/24\rfloor\ge Y/48$。由 $\lambda_p\le\sqrt {D_p}$，有 $2R^2<D_p$；$b_R\ge R^2/2$。

$s\le\sqrt Y+2Y/\log Y\le3Y/\log Y$，按素因子在 $\sqrt Y$ 的两侧分开计数。还有 $B\le e^{14}\log Y$。确实，$l\le Y$ 的奇素数上用 [GROWTH §2](../n-tail-20261213/GROWTH.md) 的 $w(v)=1/v$ 在 $[1,\log Y]$ 作分部求和，得 $\sum 1/l\le\log\log Y+12$；从 $1/l$ 到 $-\log(1-1/l)$ 的总余量至多 $\sum_{n\ge2}1/(n(n-1))=1$。$l>Y$ 至多有 $Y/\log Y$ 个，各付至多 $1/(Y-1)$，合计 $<1$。由此
$$
     E_0(U)\ge
          \frac{Y}{41472\, e^{28}\log Y\, A C^2 M^2}.            \tag{RE3}
$$

* 任意 $h=g$ 的**非零补点**，若行价有固定预算，则至少一颗所需的非零点数 $\gg\sqrt{\log X/\log\log X}$。更精确地，这是说 $U$ 全部 $h=g$ 时 $\max_{p\in U}\|n_p\|_2$ 有此下界，不能用许多未落到短方向上的点来补。$Z$ 的两阶无须相等，零纤维大小也无限制。若 $U$ 全为单点，则单窗独立覆盖必使其行价发散。
* [HAAR_TREE §3](HAAR_TREE.md) 负表的 $Z$ 取全部主标签，$U$ 每颗只用指定的那个点即可，故 $A=C=M=1$。即使单取插入面板，两表每颗都收 $1/H$ 时的 $B_1$ 均趋于无穷，与 (HT3) 截然不同。因为 (HT2) 与 $\sum_{e\mid n}\varphi(e)=n$ 给 $\lambda_p\ge2^{r/3}\log p$，在此不必先拼成 (FQ4)。结论甚至适用于为盖所必需的任意子表，允许在补表用整份非零 fibre 时取 $M=2$。
* (RE3) 不是对原生 (N) 的一般证明。它只限制一窗内的盖。非零纤维可能很大，$A,C$ 也可能很大，不能将含其它窗口的覆盖直接代入。

**若把 (RE1) 用作充分测试。** 设一条规则对指定方向族的全部 $P$ 累加 (RE1) 右侧，并要求对**所有**固定 targets 小于 $b_R$。对每个 $p$ 取同一个 $P_0$、共同 $x=1$ 实际给出的输出作为目标。$\lambda_p>R$ 保证没有零目标。这时每颗 $n_p(P_0)\ge1$。所以
$$
    \sum_q\left(\sum_{p\to q}1/D_p\right)^2< b_R/K_s .
$$
在 $R=X^{o(1)}$ 时，$b_R=X^{o(1)}$，按 (W0) 的轮数证明，$D$ 在原窗的密度一开端点仍为 $.7735$，正比例开端点仍为 $.8483673350\ldots$。这里方向族须在给 targets **以前**就确定，或者规则本就对所有方向同步收费。若只在看到 targets 后找一个便宜方向，这个下界便没有给出。故停在必要条件，不宣称已找到 A 档路线。

## 4. 数值检验

本目录 `python3 -I -B -S code/ray_energy.py`。所有奇数周期对 $1<[h,g]\le255$ 以同 top 两两组合，共 67373 个有序项。单取 $u/(D_pD_t)\le C_{pt}(1/H)$ 错 10268 项。加 $A$ 后全对，两端两轴都大于 1 且 $A>1$ 有 1454 项取等，其中最大比值 27。对实际 $7\le p\le200$ 惰性素数，四个 parity、$R=\min(4,\lfloor\sqrt{(D-1)/2}\rfloor)$，逐单位标量与 fibrekit 的原环面点集对照，核 8582 组非空直方图格；取 $R=1$ 逐共同低位直接求和，同 top 的 51 个有序对中 507604 个非空的目标及方向格与兼容对计数逐项相同。

另取 [RADIUS §3](RADIUS.md) 的 $257^2$ 模型，$R=3$，16 个方向共 4096 个互异单位点。$\varphi(257)=256$，每个方向恰好 256 个指定点，$K_1=1$，(RE1) 右侧恰为 16，左侧也是 16。补点的 $E_0=4096^2/257^2$。脚本复查这些方向和单位点，有限域实现另由 `code/radius.py` 核对。
