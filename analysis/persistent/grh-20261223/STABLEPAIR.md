# 两处检验的失败率怎样计权

## 1. 同时为单位的辅助位置（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

先只取奇素数 $\ell$、整数 $e\ge1,\ m=\ell^e$，固定一轴 $a=3$ 或 5。真零点只用两族的 $(m,1,1)$ 和 $(m,u,v)$，其中在 $a=3$ 时 $(u,v)=(\ell,1)$，在 $a=5$ 时 $(u,v)=(1,\ell)$。**允许 $\ell=a$**。令
$$
 \begin{split}
   L&=\max(10,\log m),\quad H=\log 2,\quad
   Y=2^{\max(38,\lceil\lg((1024\varphi(m)L)^2)\rceil)},\\
   \mathcal R&=\{Y/2<r<2Y:\ r\equiv3\bmod4,\ r\equiv1\bmod m,\ r\text{ 是素数}\},\\
   \mu_r&=(1-|\lg(r/Y)|)\log r,\qquad T=\sum_{\mathcal R}\mu_r .
 \end{split}                                                         \tag{2881}
$$
任取一批惰性素数 $p>5,\ m\mid p-1$，并入 $\mathcal R$。在每处任选一个本原 $m$ 次单位根，真、受检指数 $u_p=u_p(a),\tilde u_p$ 一律用该根，见 [PAIRRAY (2839)](PAIRRAY.md)。

**检验要求。** 在 $E=\mathbb Q(\zeta_m,(a^2)^{1/\ell})$ 与 $E'=E(i)$ 只要求 [THINBAND (2785)](THINBAND.md) 到支撑 $\log(4Y)$，用原次数、判别式。要求两实纵坐标表为非负、$E'$ 的重数逐点包含 $E$ 的重数，素数幂系数满足
$$
     0\le \tilde c_{E'}(n)\le2\tilde c_E(n),\qquad
      \ell\mid\tilde u_r,\ r\in\mathcal R
        \ \Longrightarrow\
        (\tilde c_E(r),\tilde c_{E'}(r))=(d\log r,0),
        \quad d=\ell\varphi(m).                                     \tag{2882}
$$
这里的零点条件对受检表只要求存在这样的实点列。真表满足，因上述两单根域的 GRH、[TRACEFIT (355)](TRACEFIT.md) 和 [RAYTRACE (2820)](RAYTRACE.md)。在每个 $E$ 的素理想之上，剩余次数倍数按相对剩余次数计算，带上分歧指数的相对次数和为 2。故未带分歧指数的对数系数增幅至多 2，含分歧处也成立。$r$ 惰性时不在含 $i$ 的域完全分裂。对 [JOINTBAND (2828)](JOINTBAND.md) 的表，重数包含是构造条件，分歧处不动，其余系数由 (2785) 前的公式直接比较。

**结论。** 令 $\mathcal J=\{r\in\mathcal R:\ell\nmid u_r\tilde u_r\}$。则
$$
 .357\,Y/\varphi(m)<T<.365\,Y/\varphi(m),\qquad
 \mu(\mathcal J)>
     \left(.36-\frac{.857}{\ell}-\frac{15}{1024}\right)Y/\varphi(m)
 >.059\,Y/\varphi(m)>.1616 T .                                     \tag{2883}
$$
这比 (2843) 多要求 $E'$ 的受检公式及相对重数非负，换得两表在同一批位置上可用单位比较。

**证明。** 由 [ATOMS (201)](ATOMS.md) 依次用上述两族的 $(m,1,1)$ 与 $(m,u,v)$，取 $X=Y$，有
$$
 |T-\xi Y/\varphi(m)|\le3L\sqrt Y,\quad
 \left|\sum_{\ell\mid u_r}\mu_r-\xi Y/d\right|\le6L\sqrt Y,
 \qquad .36<\xi=1/(4H)<.361 .
$$
因为 $m\le3\varphi(m)/2<Y$，$2.02\log(2\varphi(m))+.70<3L$，$2.02\log(10d)+.70<6L$。故第一对界成立，真单位的权至少为 $(.36(1-1/\ell)-9/1024)Y/\varphi(m)$。

令 $k(x)=(1-|x|/H)_+$，$w=(k(x-\log Y)+k(x+\log Y))/2$。将 $k+w$ 用于 $E$，$k-w$ 用于 $E'$ 减 $E$ 的相对公式。两 Fourier 变换都是 $\widehat k(t)(1\pm\cos(t\log Y))\ge0$。先在两式中卷同一归一化的六重小区间平均再取限，见 [BANDMASS §1](BANDMASS.md)。卷积支撑增量小于 $H$，非负谱给出不等式后才在右边取限。常数项和 Gamma 项的积分分别按 $A_{E'}k(0)$ 与 $2d\,\widehat k$ 合并，因 $w(0)=0$。用 [FLATHEIGHT (2313)](FLATHEIGHT.md) 得 $A_{E'}/(2d)\le\log(30d)\le2L+\log30$，Gamma 上界小于 $7$，见 [PAIRRAY §4.1](PAIRRAY.md)。只有第一式有极点项，上界为 $.702\sqrt Y$。合并的素数幂项为
$$
     2\sum_{n\ge2}\frac{\tilde c_{E'}(n) k(\log n)
             +(2\tilde c_E(n)-\tilde c_{E'}(n))w(\log n)}{\sqrt n}.
$$
它被前三项之和控制。保留 (2882) 指定的 $r$，除以 $2d$，得
$$
 \sum_{\ell\mid\tilde u_r}\mu_r
 \le\sqrt{2Y}\left(4L+.351\sqrt Y/d\right)
 \le6L\sqrt Y+.497\,Y/d .
$$
相减并取 $\ell=3$ 的最差常数即得 (2883)。

## 2. 逐行检验与带权恢复

令 $b_{pr}=1$ 当且仅当 $p\ne r$ 且有至少一个 $h\bmod m$ 使 (2842) 失败。$\ell=a$ 时其左边改用 [RAMIFIEDPAIR (2877)](RAMIFIEDPAIR.md) 的 $L=e+1$。同一对不论多少个 $h$ 都只记一次。由 (2839)、(2877) 这等价于存在
$$
             u_p=h u_r,\qquad \tilde u_p\ne h\tilde u_r
                     \quad\bmod m .
$$
设 $\delta_p=T^{-1}\sum_{r\in\mathcal R}\mu_r b_{pr}$。则

* 若 $\gcd(u_p,m)\ne\gcd(\tilde u_p,m)$，必有 $\delta_p>.1616$。
* 对任意有限支撑的 $c_p\ge0$，存在一个单位 $\lambda\bmod m$，使
$$
 \boxed{\quad
     \sum_{p:\ \tilde u_p\ne\lambda u_p} c_p
       \ \le\ \frac{T}{\mu(\mathcal J)}\sum_p c_p\delta_p
       \ \le\ 6.19\sum_p c_p\delta_p .\quad}                       \tag{2884}
$$
同一 $\lambda$ 对各 $\ell^j\mid m$ 同时适用，权可取已给定的任意一套费用。

确实每个 $r\in\mathcal J$ 都给出单位 $\lambda_r=\tilde u_r/u_r$。只需取 $h=u_p/u_r$，则偏离该倍数的每个 $p$ 都检出。$p=r$ 时不会偏离。第一条由所有这些 $r$ 给出；第二条在 $\mathcal J$ 按 $\mu$ 平均再取最小。故逐行上界 $.1616$ 已强制单轴分裂位全对。对两轴与各素数幂，可在位错误时用第一条分别付费并取并集，**无需**不同模数有同一个 $\lambda$。

## 3. 每个相关大素模数都可以有极小的整批失败率

对 [JOINTBAND (2828)](JOINTBAND.md) 的同一份改表，设 $i=0,1$，$X=X_i,\ V=\log X,\ \ell\in\Delta_i,\ m=\ell$，两轴分别取 $a=3,5$。保留 (2782)–(2785)、(2828) 的全部检验和原历史超支。对
$$
  \mathcal P_X=\{X<p\le2X:\ p\equiv3\bmod4,\ p\equiv1\bmod\ell,\ p\text{ 是素数}\}
$$
及 (2881) 有
$$
 \boxed{\quad
 \frac{\sum_{p\in\mathcal P_X}(\log p)\delta_p}{\sum_{p\in\mathcal P_X}\log p}
      <30 V X^{-.443}< X^{-.4429},\qquad
 \frac{\sum_{p\in\mathcal P_X,\ r\in\mathcal R}b_{pr}}
              {|\mathcal P_X|\,|\mathcal R|}< X^{-.4429}.
 \quad}                                                             \tag{2885}
$$
但是由此 $\ell$ 造成超支的每个面板位置 $p$，即 $p\in E_i,\ \ell\mid p-1$，**两轴都有 $\delta_p>.983$**。按 (2783) 的 $\mathcal N$ 与该处实际并集定义，这些位置绝不能按整窗比例均摊。

**用域。** 构造只用 (2828) §1 所列的真域，包括该文对规范 $n$、奇 $u,v\mid n$ 的第一族，真位置用 [THINBAND §1](THINBAND.md)、[JOINTTRACE §1](JOINTTRACE.md) 的清单。本节额外计数在两族 $(\ell,1,1)$ 和本轴对应的两族 $(\ell,\ell,1)$ 或 $(\ell,1,\ell)$ 以内。全取开头的假设。两个单根域和加 $i$ 的对应域在 (2784) 可检验到 $\log(4X)$，因 [PAIRRAY (2844)](PAIRRAY.md) 有 $2Y<X^{.891}$，支撑够用。

**证明。** 第一，只有被指定的 $\ell$ 会改到面板位置上的该分量。[JOINTBINS (2221)](JOINTBINS.md) 给 $P^+(F)\le X^{.4448}<\ell$，且 $A,B\le V^{100}<\ell$。指定的两轴指数原来均非零，现在均为零。每个 $\ell$ 在第 0 窗对应一颗，在第 1 窗由 (2234) 对应少于 $X^{.1101}$ 颗，(2786) 的删除只减少数目。辅助位置不在任何面板上，因 $Y/2>X^{.88}$，另一窗与之分离。对辅助位置，若该轴模 $\ell$ 的真指数非零，改后仍为原值，这是 (2787) 的逐分量 CRT 规则。故对上述每个面板位置，
$$
 \delta_p\ge1-\frac{.361/\ell+6/1024}{.357}>.983 .
$$
第二式由 $\ell>X^{.445}$ 和 (2788) 得出。

第二，须计面板外的修正，尤其不能把整个 $\mathcal R$ 当作未动。设 $\mathcal C$ 是 (2787) 改了本轴模 $\ell$ 的所有额外位置，$\eta=X^{-.388}$。用 THINBAND §3.1 的 (2789) 在 $s=0$ 和第一族单根域 $(\ell,\ell,1)$ 或 $(\ell,1,\ell)$ 上的 (2780)，得
$$
 \sum_{t\in\mathcal C}\frac{\log t}{\sqrt t}
 \le 2 X^{-.389}+1.1 V\eta <5V\eta .                              \tag{2886}
$$
这里 $\mathcal C$ 取自同窗，可能包括非惰性位置。因为 $\ell\Vert t-1$，候选落在该单根域恰好指本轴真指数为零，修正时也只把零改成 1。其它改动没有影响。

第三，设 $T_X=\sum_{\mathcal P_X}\log p$。用 [SUBFIELD (492)](SUBFIELD.md) 的 $m=\ell,\ t=1,\ W=0$，只用两族 $(\ell,1,1)$。由 (2788) 有
$$
 T_X\ge X/(2\varphi(\ell))-40\sqrt X V^2>.49 X^{.555}.
$$
真零指数的第一位置对数和 $\le1.1V\sqrt{2X}$，由 (2780)。真指数只要在第一位置改了，就允许它和一切辅助位置都被检出。否则只有辅助位置改动且真指数为零才可能检出，后者又要求第一位置真指数为零才有可用的乘子。故 (2885) 第一式左边最多
$$
 \frac{2VX^{.1101}+5V\eta\sqrt{2X}}{.49X^{.555}}
 +\frac{1.1V\sqrt{2X}}{.49 X^{.555}}\,
   \frac{5V\eta\sqrt{2Y}}{.357Y/\varphi(\ell)} .                    \tag{2887}
$$
用 $\sqrt Y\ge1024 L\varphi(\ell)$ 和 $L\ge.445V$ 得到所示常数。对纯人数，第一位置各项比例增加至多 $\log(2X)/\log X<2$，辅助位置分子原已用 $\log r$，可先除以 $\log(Y/2)$，分母用 $|\mathcal R|\ge T/\log(2Y)$，也增加不到 2 倍。于是 $120 V X^{-.443}<X^{-.4429}$。整个推理是对每个 $\ell\in\Delta_i$ 分别成立，未声称改动方向时所用的一切较小模数也有 (2885)。

## 4. 用于费用的范围

给定一套有限的惰性位置，设 $w_p\ge0$。取任意有限的奇素数幂清单，只在 $m\mid p-1$ 处要求比较。对每个 $m,a$ 按 (2881) 选辅助集合。设 $\mathcal E$ 是至少一个被检验的两轴分裂位与真的不同的位置。由 §2 直接有
$$
 \sum_{\mathcal E}w_p
    \le 6.19\sum_{m,a}\sum_{p:\,m\mid p-1}w_p\,\delta_p(m,a).       \tag{2888}
$$
若清单包括各 $(p-1)/2$ 的所有极大素数幂，则在 $\mathcal E$ 之外，两轴阶、$D,q,r$ 和只依赖这些数据的权完全相同。若比较非负的有序二次和，可把每对的原价和受检价的较大者分别计入各端 $w_p$，自对只记一次。涉及分裂错误的全部对就受 (2888) 控制。这里限于行列本身由阶决定的量，不据此声称真实并集或低位方向也不改变。若计不同位置的权，(2885) 的对数权不能代替这些 $w_p$。在真表上 (2888) 两边都是零，因此该不等式本身也不给出真表的上界。

## 5. 有限检验

~~~sh
python3 -I -B -S code/stablepair.py | cmp - code/receipts/stablepair.txt
~~~

按有理数检查 (2883)、(2884)、(2887) 的取整方向。对 $m=3,5,7,9,11$ 的全部 24309 个真、改四元组逐个枚举乘子，含非单位。在 11 个模数各前 40 颗合格真惰性素数上核 fibrekit 分裂层，两轴各造 12 张改表，指定前 12 颗作缩小辅助集。以正整数权检查 §2 未除以 $T$ 的原始平均式，共 123552 对，16418 次失败，1205 个 gcd 错行全部检出。这些小例没有用 (2881) 的大 $Y$，也未验证改表的显式公式或 GRH。
