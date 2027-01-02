# 分裂位的远区间校准要精确到什么量级

## 1. 同一轮中所有分母的校准（P-GRH-60 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇 §§1–4 对每个候选只用相应的 $K=K_{M,u,v}$ 和 $L=K_{M,u,v}(i)$ 的 Dedekind zeta，均为上面两族的奇模数部分。正性、纵坐标为实及 (2356) 的低段估计都只在**真实域**使用。§5 另用 [JOINTTRACE §1](JOINTTRACE.md) 及 [DUALORDER §4](DUALORDER.md) 的真域清单。文献核查范围同 [SPLIT §1](SPLIT.md)，此处的核、相位分割和界均给出证明。

[CAUCHYSHIFT (2365)](CAUCHYSHIFT.md) 排除了在全部模数的秩上限下，对准确阶逐行使用 Cauchy 的一种估计。这里检验另一个问题。允许把秩缩至**一个分裂位**的实际低段纵坐标数，保留权矩阵全部正性、归一化和谱上限，只放宽选权时相对于最小值的容差。得到两条界，充分精度和可出错精度在 $\log Y$ 的显式幂以内。后者还能在同一窗只用两份权实现 §5 那种局部换表。

取 $b\ge128$ 为整数，$Y=2^b$。取任意非空的被检验集合 $\mathcal A$，下标 $a=(M,u,v)$ 要求
$$
      Y/2<N=2M+1\le Y,\quad M\ {\rm odd},\quad N\text{ 非完全幂},
             \quad u,v\mid M .
$$
记 $d=d_K=uv\varphi(M)$，$d_L=2d$。令 $I_a$ 为 $N$ 是素数且在 $K$ 完全分裂的指示。以下 $H$ 是移位间距。记 $H_{\min}=320\log(2Y),\ T=2^{18} b$。收集全部有关的两族域中高度绝对值不超过 $T$ 的**不同**纵坐标，合为 $\Gamma$，含两侧，零若存在也收。取正整数 $r,R$ 满足
$$
    |\Gamma|\le r\le Y^5,\qquad R\ge 2r .
$$
无需预知纵坐标，可对全集取 [SHIFTWEIGHTS (2356)](SHIFTWEIGHTS.md) 的 $r=2^{22}Y^3 b^8$，不超过 $Y^5$。若 $\mathcal A$ 只有一个模数，则用 (2356) 该模数一项已足。

设 $H\ge H_{\min}$，记 $Z_j=\exp(jH)$。用 [REMOTE §2.2](REMOTE.md) 的 $\sigma$，即 $2b$ 个 $[-1/(8b),1/(8b)]$ 上的均匀概率密度卷积后再除以其 0 处值 $c_0$，有 $2\le c_0\le4b$。上界由任一原密度的最大值给出。此次不作消根，取
$$
 G_N(t)=\tfrac12\{\sigma(t-\log N)+\sigma(t+\log N)\},\qquad
       \widehat G_N(y)=\widehat\sigma(y)\cos(y\log N).
$$
仍取 [SHIFTWEIGHTS (2352)–(2355)](SHIFTWEIGHTS.md) 的 $\widehat f(t)=\int f(x)e^{itx}dx,\ B(f)=\int f(x)\cosh(x/2)\,dx$，以及 $e_E(p^k)$。在 (2354) 只对本行的两个域求和，权 $W=\sigma$，记所得实对称矩阵为 $A_a$，对角置 0，距主对角 $j$ 处为
$$
 \sum_{E=K,L}\left(\frac{2 B(\sigma)}{d_E}\cosh(jH/2)
  -\sum_{p>Y,\,k=1,2}
     \frac{\log p}{\sqrt{p^k}} e_E(p^k)\sigma(\log(p^k/Z_j))\right).
$$
用矩阵集合及逐份的校准误差
$$
 \mathcal C=\{C=C^{\mathsf T}\in\mathbb R^{R\times R}:\quad
       0\le C\le {\rm Id}/(R-r),\ \operatorname{tr}C=1\},\qquad
 \delta_a(C)=\operatorname{tr}(CA_a)-\min_{Q\in\mathcal C}\operatorname{tr}(QA_a).
                                                                       \tag{2623}
$$
不等号按半正定序。令 $\omega_0=1,\ \omega_j=2\sum_{h=0}^{R-j-1}C_{h,h+j}$。沿用 (2355) 的取值，明确为
$$
 \begin{split}
 U_{a,0}&=0,\qquad
 U_{a,j}=\sum_{p>Y,\,p\equiv3\bmod4}
        \frac{\log p}{\sqrt p}\, e_K(p)G_N(\log(p/Z_j))\quad(j\ge1),\\
 \lambda_N&=\log N/\sqrt N,\qquad
 J_a(C)=\lambda_N^{-1}\sum_{j=0}^{R-1}\omega_j
          \left(\frac{B(G_N)}d\cosh(jH/2)-U_{a,j}\right).
 \end{split}                                                          \tag{2624}
$$
这里 $p$ 只取素数。每份 $A_a$ 与全部 $U_{a,j}$ 的素数集合互不相交，理由同 SHIFTWEIGHTS §3。零位上不读任何素数。

**定理。**

1. 所有 $C\in\mathcal C$ 均满足
$$
    -\frac{\delta_a(C)+Y^{-20}}{\lambda_N}
       \ \le\ J_a(C)-I_a\ \le\
       .32+\frac{\delta_a(C)+Y^{-20}}{\lambda_N}.                   \tag{2625}
$$
   因而 $\delta_a(C)\le\lambda_N/8$ 足以逐个舍入。以 $\sum_a\operatorname{tr}(CA_a)$ 为目标取任一最小化矩阵 $C_0$，所有行同时有 $\delta_a(C_0)<Y^{-20}$。无需读入判别式或根表。对这些 $I_a$ 做 (2359) 的 Möbius 差分时应先舍入。
2. 令 $H_0\ge H_{\min}$。除长度至多 $Y^{-13}H_0$ 的一组外，对每个 $H\in[H_0,2H_0]$ 和每个 $R\ge Y^{24}$，存在两份 $C_+,C_-\in\mathcal C$，两者对**全部** $a$ 都有
$$
             \delta_a(C_\pm)\le 2^{21}b^6/\sqrt Y .                 \tag{2626}
$$
   但对所有 $uv\ge128 b$ 同时有
$$
        J_a(C_+)>2,\qquad J_a(C_-)<-1 .                             \tag{2627}
$$
   同一个 $H$ 的例外集可用所有模数、所有 $r,R$ 的并表纵坐标一次确定。两份矩阵只证明存在，未声称用低精度的实际算法必然选到它们。若取 $R=(s+1)r$，两者都满足 (2350) 所有权约束。这排除了只利用这些约束的逐分裂位一致上界，即使另按单个模数或单个分裂位的秩重新取 $r$。第二项并不直接适用于按相同权先作 Möbius 差分的结果，也不适用于第一项那样的充分校准。

## 2. 判别式项、素数幂和充分精度

### 2.1 两个真实域

从 [SPLIT §§2.1–2.2](SPLIT.md) 知 $K$ 在 2 不分歧，奇处 $\mathcal O_L$ 由相对基 $1,i$ 给出。在 2 上同样成立。事实上任取 $z=(a+ib)/2\in\mathcal O_L$，$a,b\in\mathcal O_K$，其相对范数使 $a^2+b^2$ 被 4 整除。对 $\mathfrak p\mid2$，先模 $\mathfrak p$ 得 $a\equiv b$，再模 $\mathfrak p^2$ 得 $0\equiv(a-b)^2+2ab\equiv2ab$。因 $v_{\mathfrak p}(2)=1$，两者都在 $\mathfrak p$ 中。对每个 $\mathfrak p$ 同时成立，即 $2\mid a,b$。以 $K$ 的整基和 $1,i$ 作乘积基，迹矩阵为张量积，故
$$
 |\Delta_L|=4^d|\Delta_K|^2,\qquad
 \frac{\log|\Delta_K|}{d}-\frac{\log|\Delta_L|}{2d}=-\log 2 .         \tag{2628}
$$
符号只取 $K$ 减 $L$ 的次序。定义 $a(k)=c_K(k)/d-c_L(k)/(2d)$，$c_E$ 是 $-\zeta'_E/\zeta_E$ 的系数，(5) 给 $a(k)\ge0$。

把 [TRACEFIT (355)](TRACEFIT.md) 用于 $G_N(\cdot-t)$，次数归一后作差。记 $m_E(\gamma)$ 为重数，定义实的偶函数
$$
 \begin{split}
 F_a(t)&=\sum_\gamma
       \left(\frac{m_K(\gamma)}d-\frac{m_L(\gamma)}{2d}\right)
         \widehat\sigma(\gamma)\cos(\gamma\log N)e^{i\gamma t}\\
   &=\frac{B(G_N)}d\cosh(t/2)-(\log2)G_N(t)
     -\sum_{k\ge2}\frac{a(k)}{\sqrt k}
            (G_N(\log k-t)+G_N(-\log k-t)).
 \end{split}                                                         \tag{2629}
$$
两族 GRH 只用于真实两域。Gamma 项抵消。零移位时唯一不分歧的候选为 $N$，因为若 $k=\ell^a,\ \ell\nmid M$ 且有贡献，则 $M\mid k-1$。在 $3N/4<k<4N/3$ 中只有 $N$ 符合。$N$ 不是完全幂，且若为素数则 $N\equiv3\bmod4$。故
$$
    F_a(0)= B(G_N)/d-\lambda_N (I_a+\xi_a),\qquad 0\le\xi_a\le .32 . \tag{2630}
$$
这里 $\xi_a$ 是 $\ell\mid M$ 的各项。对每个这样的 $\ell$，至多一个幂落在支撑内。任一 $\mathfrak p\mid\ell$ 在 $K$ 有分歧指数至少 $\ell-1$，由 $\ell=\prod_{i=1}^{\ell-1}(1-\zeta_\ell^i)$ 每因子均在 $\mathfrak p$ 中即得。各剩余次数之和至多 $d/(\ell-1)$，因此 $c_K(\ell^a)/d\le(\log\ell)/(\ell-1)$。于是
$$
       \xi_a\le\sqrt{4/3}\ \frac{\sum_{\ell\mid M}(\log\ell)/(\ell-1)}{\log N}
       \le \sqrt{4/3}\ \frac{\log M+\log3}{4\log N}<.32 .
$$
这一步允许舍入；不能在需要 $Y^{-20}$ 的实数逼近中忽略 $\xi_a$。

### 2.2 不读取主对角

写 $v(x)=(e^{ijx})_{0\le j<R}$，$v_\gamma=v(H\gamma)$，并记
$$
 S_a=\sum_{E=K,L}\sum_\gamma d_E^{-1}m_E(\gamma)\widehat\sigma(\gamma)
                     v_\gamma v_\gamma^*,\qquad
 F_a^R=(F_a((h-j)H))_{0\le h,j<R}.
$$
由 $\widehat\sigma\ge0$，有 $-S_a\le F_a^R\le S_a$。对 $G_N,\sigma$ 分别用 (2629)、(355) 及 [SHIFTWEIGHTS §§3.2–3.3](SHIFTWEIGHTS.md) 的余量。该处 $W$ 换成 $\sigma$，远处算术项的估计只用支撑和实轴上的绝对值上界，不再需要 $P$ 的系数和。得到
$$
 \begin{split}
    \|S_a-A_a-(S_a)_{00}{\rm Id}\|_{\rm op}&<Y^{-35},\\
   |\lambda_N(J_a(C)-I_a-\xi_a)-\operatorname{tr}(CF_a^R)|&<Y^{-34}.
 \end{split}                                                          \tag{2631}
$$
第一行每个非零位的 Gamma 项与三次以上幂总误差用 $4b e^{-jH/2}+2^{12} b e^{-jH/8}$ 对每域各付一次，按两侧求和。第二行没有 Gamma 项，无须计二次幂，因 $p^2\equiv1\bmod4$ 时 $a(p^2)=0$，$p=2$ 的二次幂不在支撑内。三次以上幂的两侧行和至多 $2\sum_{j\ge1}2^{11}Y^3(2Y)^{1/8} e^{-jH/8}$。用算子范数界迹误差只需 $C\ge0,\ \operatorname{tr}C=1$。对角按 (2630) 单独处理，绝不删去 (2624) 的零位极点。

每个 $S_a$ 的 $|\gamma|>T$ 部分的对角小于 $Y^{-24}$，由 (2357) 和 $\widehat\sigma\le\widehat W$。全对角还满足
$$
                            (S_a)_{00}\le40 b^2 .                    \tag{2632}
$$
事实上置 $T_1=8b$，有 $\widehat\sigma(\gamma)=c_0^{-1}\operatorname{sinc}(\gamma/T_1)^{2b}\le T_1^2/(T_1^2+\gamma^2)$，其中 $\operatorname{sinc}x=\sin(x)/x$，在零点延拓。由 [SPLIT (8)](SPLIT.md) 同 (2356) 前的估计，每域 $\sum_\gamma(m_E(\gamma)/d_E)2T_1/(T_1^2+\gamma^2)\le5\log Y$。这里 $1/2+T_1<Y$、$d_E\le2Y^3$。相加即得。

在 $\Gamma$ 的所有 $v_\gamma$ 的正交补中取 $R-r$ 维实正交投影再除以 $R-r$，得 $C^*\in\mathcal C$。存在实基因纵坐标成对。每份 $\operatorname{tr}(C^*S_a)<2Y^{-24}$，因为 $v_\gamma^* C^* v_\gamma\le R/(R-r)\le2$。于是
$$
 0\le\operatorname{tr}(C S_a)
     \le\delta_a(C)+2Y^{-24}+2Y^{-35},
     \qquad 0\le \delta_a(C^*)<3Y^{-24}.
$$
(2631) 和 $-S_a\le F_a^R\le S_a$ 给 (2625)。此外最小化各 $A_a$ 之和的 $C_0$ 满足 $\sum_a\delta_a(C_0)\le\sum_a\delta_a(C^*)<3Y^{-21}$，因行数至多 $Y^3$。这证明定理第一项。

## 3. 把各分裂位放在同一组移位上

### 3.1 带固定符号的平均

以下取 $uv\ge128 b$。由 (2356) 后 $M/\varphi(M)\le b$，有 $d\ge128 M>128Y/5$。记 $\widetilde F_a$ 是 (2629) 的第一行只留 $|\gamma|\le T$ 后的函数，系数记为 $f_{a\gamma}$，未出现的 $\gamma\in\Gamma$ 系数取 0。于是
$$
   \sum_{\gamma\in\Gamma}|f_{a\gamma}|\le40b^2,\qquad
   |F_a(t)-\widetilde F_a(t)|<Y^{-24}.
$$
取**全部候选共用**的
$$
  J=[\log(Y/2)-1/4,\log Y+1/4],\qquad
   u(\gamma)=\frac1{|J|}\int_J\cos(\gamma t)\,dt .
$$
$J$ 的长度 $<1.2$。将 (2629) 对 $t\in J$ 作平均。因 $a(k)\ge0,\ G_N\ge0$，最后的和有利。判别式项的绝对值平均为 $\log2/(2|J|c_0)$，整个正半轴波峰都已包含。又 $B(G_N)=B(\sigma)\cosh((\log N)/2)\le4\sqrt Y/(3c_0)$，$\cosh(t/2)\le\sqrt Y$，故极点项至多 $20/(384c_0)$。由 (2630) 在 0 处及上述平均分别得
$$
    |\widetilde F_a(0)|< 3 b/\sqrt Y,\qquad
    \sum_\gamma f_{a\gamma}u(\gamma)<-1/(20b).                       \tag{2633}
$$
第二式用了 $c_0\le4b$、$\log2>.69$。第一式中 $\lambda_N\le\sqrt2 b/\sqrt Y$。判别式只提供这一项的有号下界，已作准确阶差分时不能声称它还在。

### 3.2 避开模 $2\pi$ 的非零圈数

令 $\epsilon=128 b/Y^{24}$。先以全窗全部候选的纵坐标为集合 $\Gamma_{\rm all}$。除去 $H\in[H_0,2H_0]$ 使以下某个条件成立的部分，
$$
         |H(\gamma-\gamma')-2\pi k|\le\epsilon,\qquad
          k\in\mathbb Z\setminus\{0\},\quad
          \gamma,\gamma'\in\Gamma_{\rm all}.                         \tag{2634}
$$
给定一对，设 $D=H_0|\gamma-\gamma'|$。若有解则 $D>2$，可能的 $k$ 至多 $D$ 个，每个区间相对长度至多 $2\epsilon/D$。由 (2356)，$|\Gamma_{\rm all}|\le Y^5$，故所删长度至多 $2Y^{10}\epsilon H_0<Y^{-13}H_0$。**未删去** $k=0$ 的小间距。这些纵坐标即使任意靠近，$u(\gamma)$ 也相应接近，因为 $|u'|\le b+1$。

### 3.3 有限矩阵上的构造

以下在圆周上用归一化测度 $dx/(2\pi)$，距离取较短弧长。给定余下的任意 $H$、$R\ge Y^{24}$ 和实际要处理的 $\Gamma$。取
$$
 n=\lfloor(R-1)/b\rfloor+1,\qquad w=32/n,\qquad
 P(x)=\left(n^{-1}\sum_{j=0}^{n-1}e^{ijx}\right)^b,\qquad
 K_0(x)=|P(x)|^2/\int|P|^2 .
$$
$n\ge R/b$，$P$ 的频率为 $0,\ldots,b(n-1)<R$。在 $|x|\le1/(nb)$，$\sin(nx/2)/(n\sin(x/2))\ge1-1/(24b^2)$，故 $\int|P|^2\ge 1/(2\pi nb)$。在 $w\le|x|\le\pi$，$|P|^2\le(\pi/(n|x|))^{2b}$，积分得
$$
     \int_{|x|\ge w} K_0(x)\le
        \frac{2b}{2b-1}32(\pi/32)^{2b}<64Y^{-6}.                   \tag{2635}
$$
令 $\phi_\pm(x)=0$，除非它与某个 $H\gamma$ 的距离至多 $w$；在后者取最近点对应的 $(1\pm u(\gamma))/2$，并列处取平均。该函数偶、介于 0 和 1，积分至多 $rw/\pi$。若 $x$ 与 $H\gamma$ 相距至多 $w$ 而最近点为 $H\gamma'$，则两点的圆周距离至多 $2w\le\epsilon$，(2634) 给实际的 $|\gamma-\gamma'|\le2w/H$。由 (2635) 得每个 $\gamma\in\Gamma$ 都有
$$
       |(K_0*\phi_\pm)(H\gamma)-(1\pm u(\gamma))/2|
                 \le (b+1)w/H+64Y^{-6}<Y^{-5} .                    \tag{2636}
$$

取 $P$ 的非负系数乘 $n$ 为 $l_j$，余下补 0。因离散均匀分布的卷积每点至多 $1/n$，有 $0\le l_j\le1,\ \sum l_j=n,\ n^2/R\le l_*=\sum l_j^2\le n$。记 $L_0=\operatorname{diag}(l_j)$，令
$$
 \begin{split}
   D_\pm &=\tfrac1{16} L_0
             \left(\int \phi_\pm(x)v(x)v(x)^*\,\frac{dx}{2\pi}\right)L_0,\\
   Q_\pm &=({\rm Id}-D_\pm)/(R-\operatorname{tr}D_\pm).
 \end{split}                                                         \tag{2637}
$$
为免混淆，(2637) 写出积分的测度。由正交性和偶性，$0\le D_\pm\le{\rm Id}/16$ 且为实对称。$\operatorname{tr}D_\pm\le n r w/(16\pi)<r$，故 $Q_\pm\in\mathcal C$。由 $|\sum l_j e^{ijx}|^2=n^2|P(x)|^2$，有
$$
  v_\gamma^* Q_\pm v_\gamma
  =\frac{1-\alpha(K_0*\phi_\pm)(H\gamma)}
          {1-\operatorname{tr}D_\pm/R},\qquad
    \frac1{16b^2}\le \alpha=\frac{l_*}{16R}\le\frac1{16}.            \tag{2638}
$$
这里没有对零点重数作任何上界或下界假设。

## 4. 两侧的精度差

把 (2638) 乘 $f_{a\gamma}$ 后求和，再将高度外对迹的影响以 $2Y^{-24}$ 计。由 (2636) 得
$$
 \operatorname{tr}(Q_\pm F_a^R)=
 \frac{(1-\alpha/2)\widetilde F_a(0)
       \mp(\alpha/2)\sum_\gamma f_{a\gamma}u(\gamma)+E}
        {1-\operatorname{tr}D_\pm/R}+E',
 \qquad |E|\le40\alpha b^2Y^{-5},\quad |E'|\le2Y^{-24}.
$$
由 (2633)，分子按正、负两种对应符号取值，其绝对值至少为
$1/(640b^3)-3b/\sqrt Y-40 b^2 Y^{-5}$。因分母在 $(0,1]$，
$$
                 \pm\operatorname{tr}(Q_\pm F_a^R)>1/(1024 b^3).
                                                                    \tag{2639}
$$
取 $\theta=2^{14}b^4/\sqrt Y<1$，置 $C_\pm=(1-\theta)C_0+\theta Q_\pm$。$C_0$ 用 §2.2 的公共最小化矩阵。由 (2632) 及 $R/(R-r)\le2$，所有行均有 $\delta_a(Q_\pm)<81b^2$，故 (2626) 成立。用 (2631) 及 $\operatorname{tr}(C_0 S_a)<2Y^{-20}$，
$$
   \pm\lambda_N(J_a(C_\pm)-I_a-\xi_a)
      >\theta/(1024 b^3)-3Y^{-20}> 10\lambda_N .
$$
因 $I_a\in\{0,1\}$，这比 (2627) 所需更强。

在 $b\ge128$ 上充分容差 $\lambda_N/8$ 与 (2626) 右边的比值（大者除以小者）至多 $2^{25}b^5$。这里校准误差是**未乘 $\sqrt N/\log N$** 的逐行差，未用全部 $\delta_a$ 的和作为放宽的容差。第一项用总目标来同时生成合格的矩阵，第二项不保证两种坏权还有同样小的**总**目标差。

## 5. 对 (12) 的方法限制（P-GRH-142 续，CONDITIONAL）

回到 §1 逐字 GRH，沿用 [JOINTTRACE (2229)–(2231)](JOINTTRACE.md) 的两窗、真实位置 $E_0,E_1$、$j_0\ge2^{2^{2000}},\ j_1=j_0^{1000000},\ X_i=2^{j_i},\ V_i=\log X_i$。真域调用除本篇 §§1–4 之外仍是 JOINTTRACE §1 的两族 $(s,d,d),\ d=1,s$ 及 $(eb,d,d),\ d\mid b$，该文所引 [JOINTBINS §1](JOINTBINS.md) 供给及 §6 的计数清单。用 [DUALORDER (2547)](DUALORDER.md) 时另用第一族 $(1,1,1)$；这里不需要任何形式 Euler 乘积满足 GRH。

在每窗令 $Y=2X_i,\ b=j_i+1$，取所有候选的全体分母，$r=2^{22}Y^3b^8,\ R\ge Y^{24}$。$H$ 可以分别避开相对长度至多 $Y^{-13}$ 的例外。只允许读出 $\mathbf1_{J_a(C)>1/2}$，每窗准备 $C_0,C_+$ 两个矩阵。两份对每个校准目标都过 (2626)。以下两种读表均保持同一套**真实**远素数、同一套 $A_a$ 和 $U_{a,j}$。

* 全取 $C_0$，每个候选的全部分裂位都是真值。
* 允许逐分裂位在上述两份中取一份，则可在每个 $p\in E_i$ 同时读成 (2229) 的两个阶，其余位置不变。因为旧的分裂位当且仅当 $u\mid M/h_p,\ v\mid M/g_p$，两个阶同除 $\ell$ 后相应两个指标同乘 $\ell$。只有从 0 到 1 的变动。每个发生变动的位都有 $\ell\mid uv$，且 $\ell>X_i^{.445}>128 b$。在这些位取 $C_+$，其它位取 $C_0$ 即可。读出的布尔表在每个位置都是两个整除条件的直积，故逐位后再验约数嵌套、最大下标、Möbius 反演唯一性都不能排除它。

第二种读数可以配上 JOINTTRACE 给出的局部方向和原符号，对原 schedule C、空旧集、parity 10、零目标、面板 $E_0\cup E_1$ 有 (2230) 的平方价 $>\exp(V_0^{3000})$。方向本身不从分轴读数恢复。在只看阶和符号的 [DUALORDER §4](DUALORDER.md) 输入中，同一批读数的 (2547) 也超过 $\exp(V_0^{3000}/3)$。这说明该精度下逐位带截断的估计不能给统一的充分结论。这里没有在任何地方把坏读数当成**真**分裂位，尤其未否定 (2625)、共用一份精确选择或共同有号差分的价值。

## 6. 数值核对

~~~sh
python3 -I -B -S code/shifttolerance.py | cmp - code/receipts/shifttolerance.txt
~~~

1. 从 $b=128$ 起核常数，另取 $129,192,256,512,1024$ 对照。涉及 $b^j/2^{b/2},\ j\le8$ 的递减由 $(1+1/128)^{16}<2$；更小的指数或更大的指数分母直接同理。核对了 (2356)–(2357)、(2630)–(2634)、(2636)、(2639) 的余量和最后混合比例。
2. 两个合成频率 $0,\pi$，有号质量分别为 $-1,+1$，将 $u$ 取为 $1,-1$，使两份掩码分别取一条圆弧。取 $b=4,7,11,17$，$n=24,33,48,64$，整数卷积后逐 lag 加和，比较 (2638) 与只保留相应中心的公式，检查 (2635) 的误差及两侧符号。共 64 个浮点比较，另加 $3\cdot10^{-12}$ 比较余量。
3. 对 $2^{15}<p<2^{17}$ 的 4391 颗惰性素数核两轴所有分母的幂检验，与 fibrekit 一致，笛卡尔积共 434452 行。核了 10810 个可能的分歧底数，9 颗有支撑内干扰候选。另查 $2^{31}$ 后的 80 颗。这里仅核局部关系、根表和上界，不是对真零点或巨大位移矩阵的实算。

实测两次运行均用墙钟 5 秒以内，用户 CPU 不超过 1.1 秒。
