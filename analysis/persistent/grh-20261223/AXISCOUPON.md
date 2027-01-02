# 在桥段中先取两轴的剩余周期，再合并有序对

## 1. 只读阶的更小费用（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

[BARE §1](BARE.md) 的原 (12)、schedule C、固定 parity、逐颗固定目标、同一份新旧历史、$2^{41}<p\le2^{256}$ 的有限段及该文 (1608) 全部记号保持不变。对每颗惰性素数及 $d\mid r$ 定义
$$
 \begin{gathered}
    H_p(d)=\max\{h/(h,d),g/(g,d)\},\qquad t_p(d)=D/(dH_p(d)),\\
    z_p(d)=\min(1,t_p(d)/\Gamma_p),\qquad
    v_p=\Gamma_p I(r)/D,\qquad
    e=(r,r') .                                                     \tag{1874}
 \end{gathered}
$$
本篇 $z_p(d)$ 是分数，不表示在 $\mathbb F_p$ 中指定的目标。由 $[h/(h,d),g/(g,d)]=D/d$，$t_p(d)$ 为正整数。当 $d\mid f\mid r$ 时 $t_p(f)\le t_p(d)$，因为在每一轴 $h$ 上 $D(h,d)/(dh)$ 随整除非增。特别有
$$
       t_p(1)=D/\max(h,g),\qquad t_p(r)=1 .
$$
后一式因为 $D/r$ 是单个素数幂，两个剩余周期中至少有一个等于它。对一般 $d$ 不能据此宣称最大周期等于最小公倍数。

置
$$
 \mathfrak G_{\rm ax}=\sum_{q=q'}\kappa_q v_pv_{p'}
        \frac{e}{I(e)}\min\big(z_p(e),z_{p'}(e)\big).
                                                                    \tag{1875}
$$
求和范围仍为上述有限段的所有同 top 有序素数对，含全部对角。若把 (1609) 的 $\Gamma$ 全换成 1 后的有限和记作 $\mathfrak G_1$，则
$$
 \mathfrak G_1\le\mathfrak G_{\rm ax}\le \mathfrak G,\qquad
 \mathfrak G_{\rm ax}^{\rm diag}
   =\sum_p\frac{\kappa_q\Gamma_p I(r)}{Dq^{v_q(D)}} .                \tag{1876}
$$
第一式逐项取 $t_p(e),\Gamma_p\ge1$。对角的系数由 $\Gamma_p^2$ 降为 $\Gamma_p$。相对单位权增加的对角价至多为原增量的 $16/33$，因为正增量处 $\Gamma_p\ge17/16$。异对若 $r=r'$，则相对单位权的因子为两颗 $\Gamma$ 的较小者。

**定理。** 在开头 GRH 下，若
$$
          \boxed{\sqrt{\mathfrak G_{\rm ax}}+\mathfrak R
                                                   \le .0943}       \tag{1877}
$$
就得到 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。也可在 (1849)、(1860) 的有限段输入中只要求 $\mathfrak G_{\rm ax}\le.0081$，各自其余条件不动。这是更换上界，未改阈值。(1877) 尚未证明。

GRH 只在沿用相应定理的原价与无穷段处调用。按 BARE §2.3，EXACTSIEVE 中 $a,m_a$ 用两族 $(m_a,Ca,Ca)$ 和第一族 $([60,m_a],Ca,Ca)$，PLAINPOWER (1526) 的 $a$ 用两族 $(C,C,C),(Ca,C,C)$ 和第一族 $([60,Ca],C,C)$，高幂和补偿用第一族 $(1,1,1)$。按 (1849) 或 (1860) 时再用两族 $(u,u,u)$，范围取 QUARTERWEIGHT §1.2 或 BEYOND §1.3。没有使用关于 $p$ 或 $p'$ 分布的新假定。

## 2. 证明及适合按约数分组的版本

在 BARE §2.1 的投影上界之前固定实际目标，仍在首次达到 $1/25$ 的整轮用同一非负检验。由 [CENTER §1.1](CENTER.md) 所用的 Haar 条件期望，固定两轴模 $d$ 的低位后，每轴在大小为 $h/(h,d),g/(g,d)$ 的陪集中均匀。把较短轴先固定，较长轴至多有一个值可命中，包含零目标。因此均匀条件比例 $\eta_{p,d}$ 有
$$
  0\le D\eta_{p,d}\le d t_p(d),\quad
  \int D\eta_{p,d}\le\Gamma_p,\quad
  \int(D\eta_{p,d})^2\le d\Gamma_p^2 .
$$
后两式分别是 [UNIFORM (173)](UNIFORM.md) 在 $1$ 和 $d$ 的断言。给定 $e=(r,r')$ 的两轴余类后，按 Haar，两个标签在此前各素数幂其余所读位独立，因每颗只读自身模 $r$ 或 $r'$ 的位，公共部分已全给出。同一颗自配对时只须直接平方。到期块由两颗各自按 Haar 先取条件比例。故低位乘积的 Haar 期望乘 $DD'$ 后为
$$
    \int D\eta_{p,e}\,D'\eta_{p',e}
      \le e\min\{\Gamma_p\Gamma_{p'},t_p(e)\Gamma_{p'},
                                          t_{p'}(e)\Gamma_p\}.
$$
第一项用 Cauchy，其余各用一端的逐点上界。由 D-CRIT (4) 对实际历史再乘 $I([r,r'])=I(r)I(r')/I(e)$，带入 $\kappa_q$ 即为 (1875) 的单项。独立性只在换成 Haar 后使用。用 BARE §§2.2–2.3 或各自无穷端的同一首次越线矛盾即可。

写 $J(d)=\sum_{f\mid d}\mu_{\rm ar}(d/f)f/I(f)$。若只想使用独立的约数行，令
$$
   \mathfrak L=\sum_{q,d}\kappa_qJ(d)
        \int_0^1\left(\sum_{p:\ q_p=q,\,d\mid r_p}
                             v_p\mathbf1_{x\le z_p(d)}\right)^2 dx .
                                                                    \tag{1878}
$$
则 $\mathfrak G_{\rm ax}\le\mathfrak L\le\mathfrak G$。确实 $J(d)\ge0$，展开平方后积分是两个端点的较小值；它对 $d\mid e$ 不低于在 $e$ 的值，且 $\sum_{d\mid e}J(d)=e/I(e)$。所有积分均只需按有理数排序。还可直接把 (1878) 的对角收回到 (1876) 的值。本篇实际重算使用更小的 (1875)。

### 2.1 单行的整除平均

给一条不需列出全部 $d\mid r$ 的 (1878) 对角上界。选 $H_0\in\{h,g\}$ 为被 $Q=q^{v_q(D)}$ 整除的任一轴，$K=D/H_0\mid r$。若两轴都可用则取下式的较小值。
$$
 \frac{I(r)}r\sum_{d\mid r}J(d)\min(\Gamma_p,t_p(d))
 \le \min\left\{\Gamma_p,\prod_{\ell^b\Vert K}
 \left[1+(1-1/\ell)
         \left(b+\mathbf1_{b=v_\ell(r)}(I(\ell)-1)\right)\right]\right\}.
                                                                    \tag{1879}
$$
在 $d\mid r$ 取概率 $I(r)J(d)/r$，指数独立。用 $t_p(d)\le K(h_0,d)/d$，此处 $h_0=H_0$。对 $\ell^a\Vert r,\ \ell^b\Vert K$，右边单因子为 $\ell^{\min(b,a-v_\ell(d))}$。对 $1\le i\le b$，$v_\ell(d)\le a-i$ 的概率由 $J$ 的前缀和给出，为 $\ell^{-i}$，但 $i=a$ 时是 $I(\ell)\ell^{-i}$。从 1 起加相邻幂的差即得 (1879)。因此在 (1878) 的对角，原 $\Gamma_p^2$ 可以由一个 $\Gamma_p$ 乘这个局部积控制。

## 3. 只枚举含大系数的对（P-GRH-84 续，FINITE COMPUTATION）

在 [RANGESQUARE §1](RANGESQUARE.md) 的范围 $2^{41}<p\le3\cdot2^{41}$，取 $q\le97$。下表给 $10^{-18}$ 为单位的整数端点。未把第 256 窗以内的未算区间或较大的 top 算进来。

|该段|下界|上界|
|---|---:|---:|
|$\mathfrak G$|517159526002|517159772604|
|$\mathfrak G_1$|511280937194|511281180993|
|$\mathfrak G_{\rm ax}$|512015768389|512016012541|
|节省|5143757609|5143760066|
|其中对角节省|4291243351|4291245399|
|新对角|146260338837|146260408582|

两侧相对单位权的差额只是全价的一部分。只就差额而言，新界节省超过 $87.49\%$（用 $5143757609/(517159772604-511280937194)$）。这一段共 1143137 颗，$\Gamma>1$ 仅 667 颗。直接用全表两两相配代价很高，采用如下办法。

### 3.1 按最大公因数做查询

以 $S=2^{64},\,J_0=2^{20}$，保存 $w_p=\lceil S v_p\rceil$，单位权为 $w^1_p=\lceil S I(r)/D\rceil$。同一 $q$ 合并时 [rangesquare.cpp](code/rangesquare.cpp) 已按 $d$ 存了 $V(d)=\sum_{d\mid r'} w_{p'}$。只对 $\Gamma_p>1$ 的行，取 $d\mid r_p$ 的这些格，对每个素底的指数按**递增**次序作相邻差，得
$$
          V_p^{=}(d)=\sum_{(r_p,r')=d}w_{p'} .
$$
因为原坐标的 $d$ 格为这些精确和中指标是 $d$ 倍数的各格之和。沿同样的指数次序把原 $J_0 J(d)$ 作前缀和得到 $J_0d/I(d)$。该值为整数，因 $r=D/Q<2^{42}/3$ 至多含 10 个不同奇素数（前 11 个之积 $3710369067405>2^{42}/3$）。每条轴检验步幅与对应素底，程序另检验末格。

从精确和扣掉 $\Gamma_{p'}>1$ 的搭档。这些搭档和本行都在同一小表中，逐个遍历，按有序对计。剩余的就是普通搭档，反向未从普通行发出，须收两次。两边均为普通行时原价不变。原价与单位权的差按
$w_pw_{p'}-w^1_pw^1_{p'}=(w_p-w^1_p)w_{p'}+w^1_p(w_{p'}-w^1_{p'})$
计算。令 $c_p(d)=w_p(1-z_p(d))$，在整数格上取下、上两个端点。按原有取整输入，节省的分子为
$$
      \frac{J_0e}{I(e)}
         \max\{c_p(e)w_{p'},\,c_{p'}(e)w_p\},                      \tag{1880}
$$
最终再按各片乘 $\kappa_q/(J_0S^2)$。普通搭档的第二项为零，故可使用按 $e$ 聚合的精确和。含两颗大系数的对直接按 128 位乘积比较。各格及价格整数均检验进位，单项三因子和总和用四个 64 位字。每个上整输入相比实数权至多多出相对量 $2^{-22}$，因 $D<2^{42}$。所以原、单位、新价和节省都能先取整数下端，再同除 $(1+2^{-22})^2$。新价的整数下端从原分子减 (1880) 的上端。正项舍入给更紧区间时仍只用外端。

### 3.2 重放

从 FOLD 和 RANGESQUARE 的保留表开始；先按 FRONT 生成 selplus 的两份小 top 表。编译宏 AXIS_COUPON 只开启 [axiscoupon.hpp](code/axiscoupon.hpp) 的额外核算，原输出逐字比较。用 g++、libzstd、Python 3 标准库。

~~~sh
set -euo pipefail
for s in 0 1 2; do
   bash code/axiscoupon.sh 3072 "$s" 0 1
   i=3072_${s}_0_1
   cmp ".work/axiscoupon_$i.csv" "code/receipts/rangesquare_$i.csv"
   cmp ".work/axiscoupon_$i.txt" "code/receipts/axiscoupon_$i.txt"
done
python3 -I -B -S code/axiscoupon.py 3072 3 | cmp - code/receipts/axiscoupon3072_3.txt
~~~

三片 CPU 依次 $1.86797,1.19158,17.8355$ 秒，墙钟 $9.34984,4.98516,66.6039$ 秒，峰值不超过 422920 KiB。按已经对过 fibrekit 的小 top 表，$q\le31$ 有 18985 颗，$\Gamma>1$ 的 11 颗作为第一端逐颗遍历同 top 搭档共 55182 次，不用最大公因数格的 Möbius 反演，全部整数分子相同。另检验这 11 颗的所有可选 $H_0$ 在 (1879) 的整除平均中确实给出相应乘积。

### 3.3 从 $q\le97$ 扩至 $q\le997$

上端仍为 $3\cdot 2^{41}$。前 8 片 229675978 颗中只有 34238 颗 $\Gamma>1$，查询 4345185 个约数格。各片的原价输出同 RANGESQUARE 逐字节相符。下表仍为 $10^{-18}$ 的整数倍。

|该段|下界|上界|
|---|---:|---:|
|$\mathfrak G$|22765655268562|22765666124075|
|$\mathfrak G_1$|22448671676240|22448682380603|
|$\mathfrak G_{\rm ax}$|22463688550296|22463699261860|
|节省|301966718226|301966862256|
|其中对角节省|286695683388|286695820113|
|新对角|5315685040157|5315687574891|

以节省下界分别除以 $22765666124075-22448671676240$ 和 $22765666124075$，节省原增量的 $>95.25\%$，占原总价 $>1.326\%$。其中对角节省占全部节省 $>94.94\%$。这解释了大 $\Gamma$ 的影响，但不说明原价的主项已经可控。重放 §3.2，把循环改成 0 到 7，最后一行用

~~~sh
python3 -I -B -S code/axiscoupon.py 3072 8 | cmp - code/receipts/axiscoupon3072_8.txt
~~~

后五片 CPU 共 1992.689 秒，单次墙钟 727.859 至 2216.61 秒，峰值至多 1137928 KiB。

### 3.4 两个完整二进窗

取 $2^{41}<p\le2^{43},q\le997$，319363696 颗，其中 45063 颗 $\Gamma>1$，检查 5875018 个约数格。与 §3.3 同单位。

|该段|下界|上界|
|---|---:|---:|
|$\mathfrak G$|33274205022586|33274220888966|
|$\mathfrak G_1$|32914624232502|32914639927421|
|$\mathfrak G_{\rm ax}$|32935726177809|32935741882852|
|节省|338478844715|338479006177|
|其中对角节省|315577374477|315577524978|
|新对角|6428143828377|6428146893578|

节省占与全取 1 价差的 $>94.12\%$，占原总价 $>1.017\%$。对角节省占 $>93.23\%$。这些分数均用节省下界除以相应分母的上界。[RANGESQUARE §5.4](RANGESQUARE.md) 另计大 top 的对角部分。按 §3.2 重放，改为上端 4096 并循环 0 至 7，单片 CPU 最大 1065.98 秒，墙钟最大 4997.10 秒，峰值至多 1482260 KiB。基准价的两个小片还可按 RANGESQUARE §4 独立重算。总表用

~~~sh
python3 -I -B -S code/axiscoupon.py 4096 8 | cmp - code/receipts/axiscoupon4096_8.txt
~~~
