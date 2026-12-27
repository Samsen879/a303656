# 两种取幂的统一窗口

在同一倍增区间上给 [FAN_WINDOW](FAN_WINDOW.md) 和 [FAN_FIBRES](FAN_FIBRES.md) 配足次数。不按准确阶分别支付。这里的起点很大，目的是检查能否把混合周期的主要障碍转到一个真点的局部商。

## 1. 表和缩放（P-NTAIL-656 · PROVED）

取整数 $D$，约定
$$
 \begin{gathered}
 K=\ln D,\qquad U=K^{1/100000}\ge10^{100},\quad B=\lfloor U^{100}\rfloor,\\
 \Theta\ne\varnothing,\quad D/2<d=3^a5^b\le D,\quad
       \ell\in\{3,5\},\quad \ell^{v_\ell(d)}\ge \sqrt{D/2},\\
       R=\#\{\text{轨道}\}\le D/K .
 \end{gathered}                                                    \tag{FS0}
$$
$\ell$ 固定，$a,b$ 为非负整数，阶可不同。$\Theta$ 是 (MP0) 的无重共轭稳定扭点表，每个轨道至少有一个模素数的特化为 $(9,25)$。一个轨道可对应多个素数。对混合阶全表取较大的一个素幂即可分成这两类。

$q,u$ 分别为不小于 $U^{8000},U^{43000}$ 的最小 $\ell$ 幂，$P_0=\lfloor U^{44000}\rfloor$。对 $w\in\{q,qu\}$ 置
$$
 \begin{gathered}
 D_w=\lfloor D/w\rfloor,\quad \Theta_w=[w]\Theta,\quad
 N_w=|\Theta_w|,\quad Q_w=\operatorname{lcm}\{\text{在 }\Theta_w\text{ 的准确阶}\},\\
 T_w=\left\lceil U^{103}D/\sqrt{wK}\right\rceil,\quad
     l_w=9T_w,\qquad d_w=27T_w,\quad k_w=2d_w,\qquad
 J=\left\lfloor\frac D{q B^3 U^{20}}\right\rfloor .
 \end{gathered}                                                    \tag{FS1}
$$
$[w]$ 是两坐标同取幂，像点只取一次。$d_w$ 表示方案的可用起始次数，和原轨道阶 $d$ 不同。取实数 $c\ge D/U^{10}$。用 P651 的同一个多边形，在 $S_{l_w}$ 取所有消 $\Theta_w$、对数一范数 $\le 2D_w^{3/4}$ 的整数式，记其方案为 $\mathcal W_w$。在它上面用 P653 的 (SF1) 取 $V_w(i,c)$，指定表是 $\Theta_w$，其普通求值的子模记为 $E_w$。参数 $i$ 在使用时注明。则

* 这些方案有限，$d_w$ 以后 (FW2) 成立，且在 $i\ge d_w$ 时 (SF5) 成立。
* $i\ge d_w$ 时，$r(V)=\dim V-N_w$，$H(V)=\sum_{Z\ {\rm 环面}}\ell_Z(V) h(Z)$，$h(Z)$ 是三坐标高度。有
$$
 \boxed{\begin{gathered}
   f_{w,i}\le 2D^2/w,\qquad r(V_w(i,c))\le U^{11}D/w
                                \quad(d_w\le i\le 2J+d_w),\\
   H(V_q(i,c))\le D U^{21}\quad(J\le i\le2J),\\
   H(V_q(k_q,c))\le D U^{46001},\qquad
   H(V_{qu}(k_{qu},c))\le D U^{24501}.
 \end{gathered}}                                                   \tag{FS2}
$$
这里 $f_{w,i}$ 是 (SF1) 的极小值。$H$ 的和也允许指定扭点表上的局部厚度，它们不计高度。
* $J\le i\le2J$ 时，置 $V=V_q(i,c)$。有
$$
       [u]V\subset V_{qu}(k_{qu},c),\qquad
       [m]V\subset V_q(k_q,c)\quad(1\le m\le P_0,\ (m,15)=1).
                                                                    \tag{FS3}
$$
环面源点的各自长度不超过其像点长度。对 $\Theta_q$ 用普通总次 $w_0=32T_q$，则 P650 的满行秩与右逆假设成立，且可取
$$
               B_*\le D/U^{90000},\qquad
               \ln a_{w_0}+M_{\rm MP5}+6K\le D/U^{90000}.         \tag{FS4}
$$

### 1.1 参数的余量

全文常用 $U^{100}/2\le B\le U^{100}$，$U^{8000}\le q\le5U^{8000}$，$U^{43000}\le u\le5U^{43000}$。$K=U^{100000}$ 保证 $D^{1/10^7}> U^{10^6}$，对数化后用 $\ln U<U$ 即可。因此 $qu\mid d$，准确阶 $d/w\in(D_w/2,D_w]$。一轨在取幂后仍是一整轨，因单位群模 $d$ 到模 $d/w$ 满射（分到各素幂即可）。由 (MP1) 及把原测试向量乘 $w$，有
$$
 N_w\le D^2/(wK),\quad \ln Q_w\le 2K,\quad
             |\{d/w\}|\le K,\quad \rho_w\le 7w/K .
$$
第二式分别对 3、5 两部分取最大值，第三式按 5 的指数。最后一式在不同轨道合并时仍成立，每个像轨取一个源。对 P651 的每个顶点图，$\rho$ 最多放大 $2B$ 倍。$D_w\ge D/(2w)$，
$$
   1000D_w(2B)\rho_w\le 14000BD/K\le T_w,\qquad
    100\sqrt{N_w}\le T_w\le2U^{103}D/\sqrt{wK}\le D/(2w).
$$
末项因 $4 U^{103}\sqrt{w/K}\le20U^{103-24500}<1$。用 $H_{\rm MP}=D_w^{1/100000}$，$T_w\ge D_w/H_{\rm MP}^2$，(MP0) 中的满秩由 P631，(MP2) 由该文 §1.1 第一类。这里使用的 $K_{\rm MP}=\ln D_w$。故 P634 和 P652 §2.4 保证方案结论。$2D_w^{3/4}<c$，(SF5) 由 (FW2) 及 P645 §1.2。

另有
$$
     2d_q+2u d_{qu}+2P_0 d_q\le J/10,\qquad J>10U^{5000}.
$$
用 $J\ge D/(2qB^3U^{20})$，前三项与 $J$ 的比分别至多 $216 U^{423}$ 乘 $\sqrt{q/K},\sqrt{qu/K},P_0\sqrt{q/K}$，最后一项中 $P_0\sqrt{q/K}\le3U^{-2000}$。所以相应的幂代回后，定义式仍可用 P645 §1.2 第一条。$[m]$ 在 $\Theta_q$ 上是置换，由 P653 的 (SF6) 得 (FS3)。

对 (FS4)，按 P633 §3.3，像轨道数 $\le D/K$，故
$$
 E_0\le (D/K)(1+2\ln K),\qquad
 M_{\rm MP5}\le10^6(D/K)(1+2\ln K)+D_q/H_{\rm MP}^4.
$$
使用 $D$ 替换 $D_q$ 只增大对数项，$s\ln(eDK/s)$ 在 $s\le D/K$ 非降。P632 给 $\ln a_{w_0}\le T_q/H_{\rm MP}$。P633 的中心盒平移入普通总次 $w_0$ 后，求值行乘了模为 1 的数，右逆范数至多 $\sqrt{N_q}e^{M_{\rm MP5}}$。代 P650，两个左端均至多
$$
   10^6 D(1+2\ln K)/K+2D/H_{\rm MP}+40K \le D/U^{90000}
$$
（用 $\ln K=10^5\ln U$）。不要求 $\Theta_q$ 每个像轨在底数 9、25 处仍准确匹配。

### 1.2 极小值的大小

$d_w\le i\le2J+d_w$ 时，$\ln(20B^3i+1)\le2K$。由 P653 第一条即得 (FS2) 第一行，且
$$
           h(V_i)+(\dim V)\ln p_*\le 4D^2/w
$$
对这些极小者成立，因为 $p_*\le(21B^3)^2$、$\ln p_*< K/4$ 且 $U^{11} K<D$。环面上由 (FW3)
$$
 H(V)\le \frac{400 D^2}{w B^3(i-d_w)}\qquad (i>d_w).
$$
在 $w=q,\ i\ge J$ 用 $i-d_w\ge J/2$。在 $i=k_w$ 用 $i-d_w=27T_w$，所得上界 $\le(400/27)D\sqrt{K/w}/(B^3U^{103})$。分别代入即得 (FS2)。

## 2. 有限个短方向的核（P-NTAIL-657 · PROVED）

在 (FS0)–(FS1) 下，对每个给定 $c\ge D/U^{10}$，可以选取同一个 $i\in[J,2J]$ 使
$$
  f_{q,i}-f_{q,i-a}\le U^{322}Da
           \quad\text{对所有整数 }1\le a\le U^{5000}.             \tag{FS5}
$$
对这样一个 $i$，$V=V_q(i,c)$ 中的不同边界几何点数至多 $U^{334}$。若 $\eta$ 是某开边上的点，边坐标 $\alpha$ 为单位根，则 $t=\operatorname{ord}\alpha\le U^{670}$。**每个**本原 $v$，$\|v\|_\infty\le B$，和每个 $1\le t\le U^{670}$，都有
$$
      \#\{Z\text{ 为 }V\text{ 的环面点}:\chi^{tv}(Z)=1\}
                              \le U^{1004}.                        \tag{FS6}
$$
这里计点，不将此项直接作长度上界。

**证明。** 对二幂 $a\le2U^{5000}$，在 $J\le i\le2J$ 求和。由单调性，差非负，相消后和至多 $2aD^2/q$。逐个 $i$ 先把这些差除以 $a$ 再加起来，最小值至多
$$
       \frac{2D^2}{qJ}\left(2+\frac{5000\ln U}{\ln2}\right)
                             < U^{322}D/2
$$
由 $J$ 的下界和 $2+5000\ln U/\ln2<U/10$。对其它 $a$ 用上面最近的二幂。这给 (FS5)。

记 $r=\dim V-N_q$。$\ln(\dim V)+\ln p_*\le 5K$，$B_*+20K\le c/2$。用 (FW6) 及 $C=[1,0]$ 得点数上界 $2U^{322}D/c\le U^{334}$。因原方案和极小者均有理，边图也在有理数上，若 $\alpha$ 是本原 $t$ 次根则至少有 $\varphi(t)$ 个共轭，圆分不可约性见 [SHIFT_SPACE §2.1](SHIFT_SPACE.md)。$\varphi(t)^2\ge t/2$ 逐素幂可见，仅 $2^1$ 可能损失因子 2，因此 $t\le2U^{668}$。

对 (FS6) 取 $C=[t,tv]-[t,0]$，因 $v\in P$ 故是 $S_t$ 中的式子。在 $\Theta_q$ 上非零，由 $7qtB/K<1$。对任一环面零点 $Z$，
$$
                         \lambda(Z,\Theta_q)\le10K .
$$
事实上同一处同一嵌入下按 P650 取 $\theta$，记两点的全部 $2$ 行子式的最大模除以 $Z$ 的三坐标最大模为 $\delta$，坐标取 $(Z_1,Z_2,1)$。有限处 $\delta<1$ 迫使两坐标均为单位，$\max|Z_j-\theta_j|\le\delta$，故 $|1-\chi^{tv}(\theta)|\le\delta$。用 P525 §1.2，其损失至多 $\mathbf 1_{p\mid Q_q}\ln p/(p-1)$。复处若 $\delta<1/(100tB)$，则 $\max|Z_j|\le1/(1-\delta)$，$\max|Z_j-\theta_j|\le2\delta$。取倒数后差至多 $4\delta$，相乘至多 $2tB$ 次作望远镜，得
$$
          4/Q_q\le |1-\chi^{tv}(\theta)|
                       \le 8tB\delta(1+4\delta)^{2tB}\le16tB\delta .
$$
故复处上界 $\ln(100tBQ_q)$ 总可用，合计如所称。边界点的 $\lambda$ 取零。用 (FW5) 和 (FW4) 的 $V_0=E_q$ 情形，乘 $C$ 的核维数至多
$$
            2(U^{322}Dt+r\ln2)/c\le U^{1004}.
$$
在核的每个支撑点都有 $C=0$，反过来 $V$ 的每个这样的普通点行均在核中。这证明 (FS6)，即使核只占该点的一小部分长度。

## 3. 不含短方向例外时的总费用（P-NTAIL-658 · PROVED）

仍用 (FS0)–(FS1)、$J\le i\le2J$、$V=V_q(i,c)$。在环面点上写
$$
            m_Z=\ell_Z(V)-\mathbf1_{Z\in\Theta_q},\qquad
           r_* = U^{11}D/q,\qquad A=(9^q,25^q).
$$
$\sum m_Z\le r_*$。给一个目标 $P'$，它在边界上或为环面非扭点。可以对 $V$ 的环面点完成下列全部要求，使用一个 $J_{P'}\in S_b$，在 $P'$ 非零。

1. 若 $Z^u\in\Theta_{qu}$（幂记号指两轴同时取幂），在 $Z$ 至少 $m_Z$ 重。若只选其中部分要求，也可直接完成这条的全部。
2. 余下的 $Z$ 中任取一部分，要求在各点至少 $m_Z$ 重，但这部分不能含 P654 对 $P'$ 的待补项。

费用满足
$$
       \boxed{\qquad b\le D/(qU^{387}),\qquad
                          h_1(J_{P'})\le D/U^{77}.\qquad}         \tag{FS7}
$$
空要求取 1。另对任一非扭点 $Z$ 有
$$
             m_Z\le r_*/u,\qquad m_Z h(Z)\le DU^{24501}/u .        \tag{FS8}
$$

**证明。** 第二组按 (FS3) 取 $M_Y=\ell_Y(V_{qu}(k_{qu},c))$，只取遇到的像点。这些像不在指定表上，是新增的长度，由 (FS2)
$$
         r'\le r_*/u,\qquad H'\le DU^{24501},\qquad H\le DU^{21}.
$$
(FS8) 同时成立。由 (FF2) 第二组付
$$
 \begin{split}
   b_2&\le10^6 r_* (u^{-1/2}+B^{-4}),\\
   h_2&\le10^6\{r_*\ln(2u^2)+D(U^{300+24501-43000}
                    +U^{(21+24501-43000)/2}+2U^{21-100})\}.
 \end{split}
$$
第一组必为扭点，按完整共轭轨道 $O$ 付，$m_O$ 沿轨道相同。每轨道的准确阶 $e$ 满足 $D/(2qu)< e\le D/q$ 且只含 3、5，因为 $e/(e,u)$ 是 $d/(qu)$。故 $\varphi(e)\ge e/2$，$\sum m_O e\le2r_*$，$\sum m_O\le4U^{11}u$。每轨最短关系长 $\ge K/(7qu)$，因该关系也在取幂后的表上命中。由 (FF3) 付
$$
       b_1\le 8U^{11}u+\frac{44800 r_*qu}{K B^3},\qquad
                        h_1^{\rm cost}\le4U^{11}u .
$$
两组相加用 $r_*/B^4\le16D/(qU^{389})$，$\ln(2u^2)\le U$，$qu\le25U^{51000}$ 和 §1.1 的界，即得 (FS7)。这里非扭条件用于第一组的完整轨道分离，与目标的两个坐标各自是否扭无关。

## 4. 自检与限制

本目录 `python3 -I -B -S code/fan_scales.py`。枚举 $5<p\le300000$ 的素数，有 37 个两阶最小公倍数只有 3、5 支撑，按倍增区间和大素幂分表。181 次按公共素幂投影检查了准确阶和截到 $p^5$ 的 gcd，1098 项方向乘积可除性与大小通过。另有 90 组随机单调序列的全宽度差分测试，按 $U=10^{100},10^{180},10^{300}$ 和 $q,u,B$ 上下端作了 48 次表、48 次核和 24 次总费用的数值反查。大参数用 70 位 Decimal，含 $D$ 的巨大因子按 $U^{10^6}$ 代入下界，并保留 $K$ 的原上界，证明用正文的符号不等式。

这里 (FS0) 的 $R$ 是轨道数，不是阶的个数，也未假设同一轨道只有一个素因子。全篇是实际底数的算术与评价行的高度计算，未改变 parity、固定 targets、全部先前历史或零目标，幂像转移只用于代数商的长度和高度。仍缺短方向待补项的统一处理，(FS7) 尚不是对 $A$ 的全部所需分离。
