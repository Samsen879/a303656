# 同时延拓扭点的整数值和真点的局部值

[PRODUCT_LIFT](PRODUCT_LIFT.md) 的局部乘积理想容许指定若干额外的 Taylor 系数，但那里要求扭点表上的值全为零。在沿斜线取余时，需要在表上给**非零**数据。这里先将代数系数分离式改为一个公共整数乘子，随后对整环中的所有相容数据一次给出界。

## 1. 一个与数域次数无关的取整引理（P-NTAIL-681 · PROVED）

给有理子空间 $L_{\mathbb Q}\subseteq\mathbb Q^n$，$L=L_{\mathbb Q}\cap\mathbb Z^n$，$\dim L_{\mathbb Q}=l>0$。若 $v\ne0$ 在 $L_{\overline{\mathbb Q}}$ 内，且 $h_1(v)\le H$，其中 $h_1$ 在各有限处用最大模、复处用一范数，对各嵌入平均后相加如 [P648](PROJECTIVE_PRESSURE.md)，则
$$
    v\in \operatorname{span}_{\overline{\mathbb Q}}
        \{z\in L:\ \|z\|_2\le 16l e^H\}.                          \tag{FLI1}
$$
特别地，任给在 $v$ 处非零的线性泛函，右侧有一件整数向量也使该泛函非零。可以用同一空间内的全部代数向量检验，没有单独的域判别式成本。

**证明。** 用 $L_{\mathbb R}$ 内的 Euclidean 对偶格 $L^*$。每个 $y\in L^*$ 是整行 $z$ 的正交投影，因为 $L$ 饱和而可补为整基。在各有限处用 $zv$，在复处用 $yv$，二者均为同一代数数，且对每个嵌入同样成立。若 $yv\ne0$，积公式给
$$
             0\le h_1(v)+\ln\|y\|_2 .
$$
故长度 $\le\rho=e^{-H}/2$ 的所有对偶行都消去 $v$。令 $Z\subset L_{\mathbb R}$ 为这些行的共同正交空间。它有理，因为 $L^*$ 中的行都是有理的。由 [P367 (X12)](DUAL_SPECTRUM.md)，对每个 $u\in Z$ 和每个实 $t$，
$$
                        \operatorname{dist}(tu,L)\le4l/\rho.
$$
这里可以把距离直接换成张成。对 $u$ 单位，取 $\epsilon>0$ 使 $8l/\rho+\epsilon$ 严格小于下一个大于 $8l/\rho$ 的格向量长度。这样的正间隔由有界球内格点有限得到，下面不使用其量值。对 $t=j\epsilon$ 逐个取最近格点 $z_j$，$z_0=0$。相邻之差长度 $\le8l/\rho+\epsilon$，因此实际 $\le8l/\rho$。所有 $z_j$ 都在这些短向量的张成中，而 $z_j/(j\epsilon)\to u$。闭性给出 $Z$ 的包含关系。最后用有理行消元把包含关系扩到代数数域即可。也可以从一开始用步长 $1$ 和 $16l e^H+1$，无需找间隔。这个论证只对齐次的有理子空间使用。

## 2. 统一的整数乘子

采用 [P656](FAN_SCALES.md) (FS0)–(FS1)、[P662–663](FAN_DELETION.md) 的 $i,c$，$i$ 满足 (FS5)。以下
$$
 \Theta=\Theta_q,\quad Q=Q_q,\quad A=(a,b)=(9^q,25^q),\quad
  x=X-a,\quad y=Y-b,\quad w=32T_q,\quad j=i+d_q .
$$
$E$ 为表的普通求值行，$V=V_q(i,c)=V_-\oplus\mathcal A$，$\mathfrak b$ 是 $\mathcal A$ 对应的局部理想，$s$ 最小使 $(x,y)^s\subseteq\mathfrak b$，允许 $\mathfrak b=(1),s=0$。由 [P677](SHARP_PLATEAU.md) 及 [P667](RELATIVE_JET.md) 有 $s<K^{12}$，见 P680 §1 前。记
$$
             h_*=80 B^3 D/(qU^{387}).
$$
有固定的普通整数式 $H$ 满足
$$
 \boxed{\begin{gathered}
      \deg H\le h_*,\qquad HV_-\subset E,\qquad H(A)\ne0,\\
      \ln\|H\|_1\le D/U^{75},\qquad
                    \ln |a_w H(A)|\le D/U^{74}.
 \end{gathered}}                                                    \tag{FLI2}
$$
$a_w$ 是 P525 在该表上的指数。(FD2) 补次前的分离式及普通化见 P679 §3，给出前三个条件及 $h_1\le D/U^{76}$，系数允许代数数。$V_-$、$E$ 都有理，乘法用有理坐标，故 $HV_-\subset E$ 是关于 $H$ 的有理线性条件。在次数 $\le h_*$ 的普通列中使用 (FLI1)，取在 $A$ 非零的一件即可。此处 $n\le D^2$，由二范数到一范数连同 $16l$ 的对数费用 $\le 5K$。用 (FS4)、$\ln b<4q$ 得末式。

若 $p^e\Vert G$，$G$ 为 [P665](RELATIVE_JET.md) 的准确匹配积，$\theta_p=A+\Delta_p$ 是该处分支，则
$$
    \sum_{p^e\Vert G}\min(e,v_p(a_w H(\theta_p)))\ln p
          \le\ln|a_w H(A)|.                                      \tag{FLI3}
$$
这只需模 $p^e$ 同余。即便某些轨道被 $H$ 整体消掉，它们的原始匹配量仍由右端支付。没有把 $H$ 在每个表点的值当成单位。

## 3. 所有相容数据的短整数延拓（P-NTAIL-682 · PROVED）

令 $R_*=\prod_O\mathbb Z[\xi_{d_O}]$，每个共轭轨道用一个所选代表和该点阶的本原单位根，所有复嵌入给表上的值。取任意 $v\in R_*$，取 $\nu\in\mathbb Z[x,y]$ 总次 $<s$（$s=0$ 取零）。假设
$$
 v_p\big(v(\theta_p)-\nu(\Delta_p)\big)\ \ge\ m_p[\mathfrak b]
                    \quad(p\mid G).                              \tag{FLI4}
$$
这里 $m_p[\mathfrak b]$ 为 $\mathfrak b\cap\mathbb Z[x,y]$ 中整式在 $\Delta_p$ 上的最小赋值。记
$$
       h=\ln\max(1,\|v\|_\infty,\|\nu\|_1),\qquad
       \|v\|_\infty=\max_{\theta\in\Theta}|v(\theta)|.
$$
则存在整数 Laurent 式 $P\in S_j$，满足
$$
 \boxed{\begin{gathered}
       P|_{\Theta}=a_w H|_{\Theta}\,v,\qquad
       P(a+x,b+y)\equiv a_w H(a+x,b+y)\nu\pmod{\mathfrak b},\\
       \ln\max(1,\|P\|_1)\le\max(c,h)+D/U^{73}.
 \end{gathered}}                                                   \tag{FLI5}
$$
局部同余在有理截断环内。$a_w,H$ 对所有数据相同。条件 (FLI4) 是在 $R_*$ 内对**乘 $a_w H$ 前**的数据作的检验。下文不声称乘此因子之后还需要原强度的条件。

### 3.1 真正的整数像与实插值

由 [P642 (LQ2)](LOCAL_QUOTIENT.md)，取其中根次数 1，$v-\nu|_{\Theta}$ 属于该文的 $\mathfrak d$，这里 $\nu|_{\Theta}$ 表示在 $X-a,Y-b$ 取值。其逐处检验正是 (FLI4)，在 $p\mid Q$ 处因 $Q$ 只含 3、5，差的某个坐标为单位。故存在普通整数式 $P_0$，次数 $\le w+s$，在表上的值为 $a_w v$，在真点模 $\mathfrak b$ 为 $a_w\nu$。$s=0$ 时直接用 $a_w$ 定义。没有对它作高度估计。

另有同次数实式 $P_1$，有相同的值和局部类，且
$$
          \ln\max(1,\|P_1\|_1)\le h+D/U^{1000}.                  \tag{FLI6}
$$
取 $P_1=a_w(\nu+y^s T)$。用 (FS4) 配给的普通次数 $w$ 实插值，在表上取 $T=(v-\nu)/y^s$，共轭点数据共轭，可将实部与共轭平均。$N=|\Theta|$，由逆矩阵范数估计，一范数上界为
$$
 a_w e^h\left[(1+b)^s+
    (w+1)N e^{M_{\rm MP5}}\left(\frac{1+b}{b-1}\right)^s
                     (1+(1+b)^s)\right].
$$
其超出 $h$ 的对数部分 $\le D/U^{90000}+12qs+10K$，用 (FS1) 即得。因 $y^s\in\mathfrak b$，局部类正确。

### 3.2 对短行同时保持局部类

置 $R=(E+\mathcal A)_j$，$L=R^\perp\cap\mathbb Z^{S_j}$，在 $R^\perp$ 内取对偶。若 $z_0\in L^*$ 且 $\|z_0\|_2<e^{-c}$，则
$$
                 z_0(F)=0\quad(F\in V_i^\perp) .                 \tag{FLI7}
$$
$F$ 以中心单项式补入 $S_j$。确实取 $z_0$ 的整行原像 $z$，则 $\operatorname{dist}(z,R)<e^{-c}$。按 P678 (IL4) 的降次证明，这次不乘任何 $x,y$。具体地，方案生成式的各单项式倍都消去 $R$，范数 $<e^c$，故 $z$ 在这些式上的整数读数为零。依 (FW2)，$z$ 属于全方案的行空间。它的全部 $d_q$ 次单项式降次投影距 $V_i$ 小于 $e^{-c}$。把这些整行加到 $V_i$，因 $d_q$ 次单项式张满方案上的代数，得到子模。每次增秩，饱和格体积至多乘该投影到已有空间正交补的长度，若真增加则违反 (SF1) 的极小性。故 $z$ 在所述 $F$ 上为零。$z-z_0\in R$ 在这些 $F$ 上也为零，得 (FLI7)。

由 (FLI2)，
$$
              H(P_0-P_1)\in V_i^\perp ,
$$
因为两代表同值于表、同类于真点。其普通次数 $\le h_*+w+s< JB^3/1000$，故在 $S_i$ 中确有全部所需列（P651 (FW1)）。由 (FLI7) 和 P367 (X12) 取 $D'=e^{-c}/2$，这个差在 $R^\perp$ 内距 $L$ 至多 $8l e^c$，$l=\dim R^\perp$。零维时直接取差为零。于是从 $H P_0$ 减去最近的 $L$ 元得到 (FLI5) 的 $P$。其一范数至多
$$
     (20B^3 j+1)(\|H\|_1\|P_1\|_1+8l e^c).
$$
由 $j\le3J,\ \ln(20B^3 j+1)\le2K,\ l\le(20B^3j+1)^2$ 与 (FLI2)、(FLI6) 得上界。只在最后的取整中使用 Laurent 式，故没有误取负幂在 $A$ 的系数为整数。

## 4. 模任意整式保留全截面（P-NTAIL-683 · PROVED）

仍用 (FLI2) 的同一个 $H$。给普通整数式 $R,F$，$R(\theta)\ne0$ 对所有表点，且 $v=F/R|_\Theta\in R_*$，即逐轨作除后仍在整数幂基内。若可取总次 $<s$ 的整式 $\nu$ 满足 (FLI4)，则有整数 Laurent 式 $L$，满足
$$
 \begin{split}
    L|_\Theta&=0,\quad L\equiv a_w H F\pmod R,\\
    L(a+x,b+y)&\equiv a_w H(F-R\nu)\pmod{\mathfrak b},\\
     \ln\max(1,\|L\|_1)&\le D/U^{72}+
         \max\{\ln\max(1,\|F\|_1),\ln\|R\|_1+\max(c,h)\}.
 \end{split}                                                       \tag{FLI8}
$$
这里 $h$ 仍按 (FLI5) 之前定义，第一同余在整数 Laurent 环，第二同余在真点有理局部商，省去后者右端代换。支撑在 $HF$ 和 $R S_j$ 两个允许支撑的并内。取 $L=a_w HF-RP$ 直接得证。即便 $R$ 在 $A$ 为零，第一同余也保留整个截面，包括 $R$ 的全部重数。

例如，记 $\theta=(\zeta,\eta)$。给 $f\in\mathbb Z[X]$ 满足
$$
        \left.\frac{(X-a) f(X)}{Y-b}\right|_\Theta\in R_* .          \tag{FLI9}
$$
取 $R=Y-b,\ F=(X-a)^{s+1}f(X)$，可用 $\nu=0$。因为 $m_p[\mathfrak b]\le se$，且 $v_p(\zeta_p-a)\ge e$，其中 $\theta_p=(\zeta_p,\eta_p)$，故 (FLI4) 成立。于是有 $L$ 如上，在整条直线上恰有
$$
               L(X,b)=a_w H(X,b)(X-a)^{s+1}f(X).                 \tag{FLI10}
$$
这里 $H(a,b)\ne0$，额外因子在 $X=a$ 的重数**恰**为 $s+1$。由 $|\eta-b|\ge b-1$ 得 $h\le\ln\max(1,\|f\|_1)+4q(s+1)$。所以 $L$ 的对数一范数（零时截为 0）不超过 $\max(c,\ln\max(1,\|f\|_1))+D/U^{71}$。这允许把满足 (FLI9) 的全部不同一元式接到**同一个**直线乘子上。尚未去掉 $s+1$ 次因子。

## 5. 数值反查及边界

本目录运行 `OPENBLAS_NUM_THREADS=1 python3 -I -B code/full_lift.py`。使用 [P525](TORUS_INTERPOLANT.md) 的幂基、[P642](LOCAL_QUOTIENT.md) 的局部商及 SymPy、NumPy。32 个二次域子空间上测试 128 次单位伸缩、2880 个对偶配对，另核 14 个真正非零的短对偶行。先在 $R_*$ 内独立生成残余理想，再对全部数据的整基用 Hermite 检验。30 个小系统、326 列相容数据全部通过，25 个系统有非平凡接合指数，15 个不用公倍数便不能全部提升。另核了 48 次保值取整。在 $(a,b)=(9,25)$ 取阶 $1,3,5,9,15$ 的轨道，检验 60 次 (FLI9) 与 (FLI10)，45 次先乘 $X-a$ 确实减少分母。整数可解性用整基，而整条线的等式用同一组方程的有理解另验。每次模 Hermite 的输入倍数均为实际独立方子式的绝对值。16 组缩放端点另核次数及误差。

小表不取代巨大起点下对 $V$ 的证明。特别地，(FLI1) 没有承诺原向量的坐标分母可控。(FLI8) 需要在**整个**表上整，并在匹配处另外通过 (FLI4)，即便 $G$ 很大也不能任意挑截面。证明与四个 parity、固定 targets 和全部先前历史无关，P-z0 的整线和 P-proj 的约束均未改动。尚缺从相容数据中取得比匹配积更小的非零整数。
