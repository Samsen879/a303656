# 对一个共同阶只计剩余额度以外的部分

## 1. 一个与目标无关的充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

使用 [REPORT §§2–4](REPORT.md) 的 (12)、schedule C、同一份新旧历史、给定 parity 和每颗预先固定的单一目标。桥段 $\mathfrak G_{\rm ax}$ 仍取 [AXISCOUPON (1875)](AXISCOUPON.md) 的 $(2^{41},2^{256}]$，含全部对角。以下 $p$ 取大于 $2^{256}$ 的惰性素数，$j=\lfloor\lg p\rfloor,\ X=2^j$。按 [BARE (1608)](BARE.md) 与 [ENVELOPE (2742)](ENVELOPE.md) 取
$$
 \begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,
 \quad D=[h,g],\quad C=M/D,\quad k=D/(h,g),\\
 q=P^+(D),\quad a=v_q(D),\quad Q=q^a,\quad r=D/Q,\quad K=\kappa_q I(r),\quad \Gamma=\Gamma_p .
 \end{gathered}
$$
沿用 (2742) 的 $f$、[ALLINDICES (2765)](ALLINDICES.md) 的 $F_p=\bar L_j(C)+\bar U_j(C)+V_p$、[ROUGHDIVISOR (2796)](ROUGHDIVISOR.md) 的 $Z_p$ 和 [EDGEKERNEL (2807)](EDGEKERNEL.md) 的 $W_p^*$。这些都是标量。令
$$
  b_p=\min\{\Gamma_p,f/C\},\quad
  \delta_p=\frac{K F_p+Z_p+W_p^*}{KC},\quad
  \alpha_p=b_p/\Gamma_p,\qquad
  x_p=\Gamma_p [b_p-\delta_p]_+/b_p .                               \tag{2851}
$$
$b_p=0$ 取 $x_p=0$。同一个 $D$ 上的 $K$ 相同。用 [ORDTRIM (1994)、(1996)](ORDTRIM.md) 的 $H_1,H_2$ 和下列 18 个台阶定义
$$
 \begin{split}
 \mathcal J={}&\{(376,0)\}\cup\{(512+64i,\max(i,2i-3)):0\le i\le8\}\\
   &{}\cup\{(1088+128i,15+3i):0\le i\le7\},\\
 H_\dagger(D)={}&\sum_{(l,e)\in\mathcal J}2^e\mathbf1_{D\ge2^l}
       +H_1(D)/32+H_2(D)/64+q^{1/3}\mathbf1_{q\ge2^{240}} .           \tag{2852}
 \end{split}
$$
对每个奇数 $D>1$，只取 $[h,g]=D$ 的素数。在此处 $H=H_\dagger(D)>0$。令
$$
 \begin{split}
 R_D&=\max_{0\le\lambda\le1}
      \left(\sum_{p:D} x_p\min(\alpha_p,\lambda)-H\lambda\right)\\
    &=\int_0^1\left[\sum_{p:D,\ \alpha_p>t}x_p-H\right]_+\,dt .
 \end{split}                                                         \tag{2853}
$$
这是有限个数的最大值，只需取 $0,1$ 和所有 $\alpha_p$。因为每颗均整除固定的 $9^D-1$。极远 $H_1$ 一项如需只用代数数，可在 (2852) 用 [DUALORDER §3.1 (2543a)](DUALORDER.md) 的下逼近，统一按该处的误差界计。$R_D$ 对 $H$ 是 1-Lipschitz 的，$5K/D\le20/9$，下逼近差取 $2^{-s-4}/D^2$ 时总差小于 $2^{-s}$。

**定理。** 在上列 GRH 下，以下一个附加命题已足以推出原 (12)，进而得 (N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论，
$$
 \boxed{\qquad\sqrt{\mathfrak G_{\rm ax}}
          +5\sum_{D>1,\ D\ {\rm odd}}\frac{K R_D}D\le .101275996229 .\qquad}
                                                                       \tag{2854}
$$
和取非负有限部分和的上确界。**(2854) 未证。** (2809) 蕴涵 (2854)，因为 $R_D\le\sum_{p:D}[b_p-\delta_p]_+$ 且这里右端多 $.000000132588$。若在 (2852) 删去最后的素数项，另有右端为 $.101276102229$ 的版本。不比较这两版本的强弱。这里换用 [FACTORINTEGRAL (2845)](FACTORINTEGRAL.md) 的省额，不能在 (2854) 右端再加一次。

**零点调用。** 继承 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 的完整清单。(2511)、(2521) 如 [DUALORDER §1](DUALORDER.md) 用两族 $(d,d,1),(d,1,d),(d,d,d)$ 和第一族 $(1,1,1)$。$F_p$ 用 (2755)、(2764) 所列奇 $d\le X^{1/4}$ 与奇 $[u,v]\le\sqrt X$ 的两族 $(d,d,d)$ 和 $([u,v],u,v)$ 及第一族 $(1,1,1)$，$Z_p$ 用 (2845) 的第一族 $(d,d,d)$（含 $d=1$），$W_p^*$ 按 EDGEKERNEL §1 用两族 $([u,v],u,v)$ 和第一族 $(1,1,1)$。本篇 §3 和继承 (2531) 的计算只另需第一族 $(1,1,1)$ 的 RH，§2 与分配的数值核验均不需 GRH。

## 2. 如何给同阶标签分配额度

在首次达到 $1/25$ 的完整轮用同一个非负单位见证 $F\le5$。以下全在有限面板上做。只需分配 (2511) 删除后尚未支付的类型。由 [GAPCOVER §1](GAPCOVER.md)、[UNIFORM (173)](UNIFORM.md) 有整周期命中率 $D\mu_p\le b_p$，对每个 $e\mid r$ 的模 $e$ 条件命中率有
$$
                    \frac1e\int(D\eta_{p,e})^2\le\Gamma_p^2 .
$$
前一条对零型用 $D\mu_p\le1$，对非零型用 $2.1(P^2/M)^{1/3}/C$，还可对两种型都取后一条的 $e=1$。已支付或无命中的标签可在右边补入，不增加左边。由 [BARE §2](BARE.md)、[DUALORDER §3](DUALORDER.md) 的同一历史估计，每颗一次内积价至多 $5K b_p/D$。另一方面，对权重 $w_p\in[0,1]$，若逐阶 $\sum w_p\Gamma_p\le H(D)$，取这一份的二阶价至多 [ORDTRIM (1993)](ORDTRIM.md) 的 $\sqrt{\mathcal E(H)}$。同一 top 的贡献可保留在自己的支撑内。后一断言是把 $w_p\Gamma_p$ 放入 (1993) 的两个因子，按 $D,D'$ 归并，没有假设目标能独立达到最坏值。

先以一次内积支付比例 $1-x_p/\Gamma_p$，费用不超过 $5K\delta_p/D$。剩下的取 $0\le y_p\le x_p$ 把 $y_p/\Gamma_p$ 给二阶价，限制 $\sum y_p\le H$。尚未支付的一次价至多
$$
            \frac{5K}{D}\sum_{p:D}\alpha_p(x_p-y_p).
$$
按 $\alpha_p$ 从大到小先填满，逐层 $t$ 的剩余量正好是 (2853) 的正部。任意分配各层都不可能剩得更少。去掉正部的被积函数递减，积分到某一 $\lambda$ 给 (2853) 第一行的括号，在变号处取最大，含全非负或全非正两个端点。对于缺少部分素数的有限面板，上界只会减小。

**只用单颗与异对的版本。** 写 $m_p=\min(x_p,H)$。有
$$
 \sum_{p:D}\alpha_p[x_p-H]_+
 \ \le R_D\le\
 \sum_{p:D}\alpha_p[x_p-H]_+
    +\sum_{\substack{p<p'\\D_p=D_{p'}=D}}
           \min(\alpha_p,\alpha_{p'})\,\frac{m_pm_{p'}}H .            \tag{2855}
$$
逐层先截到 $H$，只要有截去量，截后总和仍至少 $H$，故截去量可直接提出正部。对截后数 $s_i=m_i/H\in[0,1]$，将 $\sum s_i-1\le\sum_{i<j}s_i s_j$ 用于这一层。确实在独立指示量取 1 的个数为 $n$ 时有 $n-1\le n(n-1)/2$，按参数 $s_i$ 在有限立方体取平均即可。最后积分。

等价地，$R_D=0$ 当且仅当 $\sum_{p:D}x_p\le H$，因为 $x_p>0$ 时 $\alpha_p>0$。在 $16k^2\le D$ 下 $\Gamma_p=1$，当 $D\ge2^{376}$ 或 $Q\ge2^{240}$ 时，这类素数没有单颗超额。若同阶各颗都满足这一比值，可将该阶的正费直接归到出现次数高于 $H$ 的阶。

## 3. 额度至少有多大，高 top 的单独价格

对 $D\ge 2^{376},2^{512},2^{576}$ 分别至少为 $1,2,4$。$D\ge2^{1024}$ 时至少 $4\lg D$。确实在 $1024\le\lg D<1088$ 已有 10928，此后到 2048 每次新增至少 $2^{15}$，高于这整段的需求。$H_1/32$ 在 2048 已有 $2^{33}$，到 65536 够用，以后用 $2^{53+\sqrt{t\lg t}/2}$，此处 $t=\lg D\ge4\lg t$。

还有一条独立于 $D$ 大小的下界，
$$
       Q\ge2^{240}\qquad\Longrightarrow\qquad H_\dagger(D)\ge Q^{1/3}.      \tag{2856}
$$
$a=1$ 用 (2852) 最后一项。$a\ge2$ 时改记 $t=\lg Q\ge240$。取 (1996) 的 $Z_q,L_q$（局部乘积记号，均与 (2796) 无关），有
$$
  \frac{H_2}{64}=\frac Q{2^{20}a(a+1)Z_q\sqrt{q\kappa_q L_q}},\qquad
     Z_q\le 1+\log q\le t,\quad
     \sqrt{L_q}\le e^9(1+\log q)^3<2^{13}t^3 .
$$
最后一个乘积界用 [ORDCAP §2.4](ORDCAP.md) 在 (850) 前对 $(1-1/\ell)^{-6}$ 的初等比较，到 $e^3(1+\log q)$ 为止的推导对 $q\ge3$ 均适用。$\sqrt{\kappa_q}\le2,\ a(a+1)\le2t^2$，分母外除 $\sqrt q$ 后至多 $2^{35}t^6<Q^{5/12}$（取二进对数在 240 检查，然后比较导数）。再用 $\sqrt q\le Q^{1/4}$ 得证。

记 $W(D)=q^{1/3}\mathbf1_{q\ge2^{240}}$。由 (1993)、(1997) 的局部求和及此时 $\kappa_q=1$，有
$$
 \mathcal E(W)=\sum_{q\ge2^{240},\ q\ {\rm prime}}
                \frac{L_q q^{2/3}}{(q-1)^2}<(.000000106)^2.          \tag{2857}
$$
等式中两个高次幂各自求和得到 $1/(q-1)$。以下证严格上界。置 $N=2^{16}$，(1996) 至 $N$ 的 6541 个奇素因子的乘积逐项上整到 $2^{-96}$ 后得
$$
             B=3599604057719455359160235617499368/2^{96}.
$$
$\ell>N$ 的对数因子不超过 $6/\ell+11/\ell^2$，通分用 $\ell^2-16\ell+11>0$。对 $\zeta_{\mathbb Q}$ 用 RH 的 [DYADIC (121)](DYADIC.md)，如 [RESIDUALPRICE (2509)](RESIDUALPRICE.md) 在 $N,q$ 两端分部求和，得
$$
  \sum_{N<\ell\le q,\ \ell\ {\rm prime}}\frac1\ell
     \le\log\frac{\log q}{\log N}+\epsilon,\qquad
  \epsilon=\frac{.45(6+4/\log N)}{16\log N}.
$$
故 $L_q/(\log q)^6\le B\exp(6\epsilon+11/N)/(\log N)^6<.027$。对每个 $l\ge240$，在 $2^l<q\le2^{l+1}$ 用同一 RH 的 (121) 第二行。$(1+1.62/2^{60})(2^{240}/(2^{240}-1))^2<1.001$ 吸收端点误差和 $(q/(q-1))^2$。于是 (2857) 的和至多
$$
     \sum_{l\ge240}\frac{.027(.694(l+1))^6\,1.001}{l}\,2^{-l/3}.
$$
后项比小于 $.816$，用几何级数取平方根再上整到 $10^{-15}$ 得 $.000000105272298$。

## 4. 核价与重放

按 (2852) 四个非负加数占 $H$ 的比例拆分 §2 的二阶部分，前三个加数和最后一项可以分别付费。$H_1/32,H_2/64$ 由 (1995)、(1997) 的开根价合计至多 $117/2^{27}+2^{-20}$。台阶用 [PAIDMIX §2.1](PAIDMIX.md) 的 H 类。取 [ORDCAP §6 (853)](ORDCAP.md) 方法 2、$u=32$ 的 [平方表](code/receipts/couple2_32.csv)，52 个 top 片逐片算，末片另加 (850) 的 $2^{-182}$。每行每步上整平方根到 $2^{-176}$，乘 $2^e$ 后同一行先相加再平方，52 行平方合计至多 $1218399936\cdot10^{-18}$。保留各行原支撑。

取 [MIXPLAN §§1–2](MIXPLAN.md) 的 13_cut、$m=0$ 的两套计划与各列混合比例，包含低端一行和 241 个格。签名按原 $2^{41}$ 的前缀取到片 12。仅加入上述 H 类和 $117/2^{27}+2^{-20}$，分别对 (2617) 的各列重选权重。暂未扣 (2857) 或替换 (2522)，有如下严格余量。末列表示 (2617) 的 $.2$ 减去三项后的下界，单位为 $10^{-18}$。

|列|可用 $b'$|严格余量下界|
|---|---:|---:|
|00|.113542328135|168228|
|01|.127465236203|51392|
|10|.101323421829|553528|
|11|.108894774911|620662|

最后按 [ENVELOPE (2752)](ENVELOPE.md) 的方法用 (2521) 代回 (2522)。第二类的平方 $3780219886853324\cdot10^{-24}<.000061484^2$。§2 中全部 $\delta_p$ 用 (2755)、(2764)、(2845)、(2808) 支付。因此在扣除 (2857) 之前，四列可用量至少为
$$
 \begin{split}
 &.101323421829+.000192225784-.000057489457350-.000061484\\
 &\qquad-.000037002502-.000018382353-5/(4096\cdot255)-.0000544-.000006\\
 &\hspace{44mm}>.101276102229571 .                                    \tag{2858}
 \end{split}
$$
再减 $.000000106$ 仍高于 (2854) 右端。由共同见证的内积严格小于 $.2$ 得矛盾。后续按 REPORT §4。

在本目录执行以下命令。浮点仅用于提议权重，stairaudit 用有理数、整数开根重建不等式，不依赖重选权重的结果可逐字重现。

```bash
python3 -I -B -S code/stairshare.py 13 >.work/stairshare13.txt
cmp .work/stairshare13.txt code/receipts/stairshare13.txt
python3 -I -B -S code/stairaudit.py 13 code/receipts/stairshare13.txt | cmp - code/receipts/stairaudit13.txt
python3 -I -B -S code/primetopup.py | cmp - code/receipts/primetopup.txt
python3 -I -B -S code/stairloss.py | cmp - code/receipts/stairloss.txt
```

stairloss 枚举 1050 组有理输入的所有填充次序，逐一比对 (2853)、(2855)，其中 818 组有正费。另取 fibrekit 在 7 至 100000 范围内的真实惰性素数，4759 个不同阶中有 48 个重复，两档合成额度再核 96 组。该项只检验分配公式，不把合成价格当成远段证据。

## 5. 延长一片后的完整替换（P-GRH-126 续，CONDITIONAL）

沿用 §§1–4 的全部量词、原始 GRH 及逐项用域，未增加调用。将 §4 的前 1024 块按 [FRONT §6.17](FRONT.md) 重算，取 14_cut 的 $m=0$，签名到编号 13，仍用 $2^{41}$ 和 $2^{256}$ 两个端点。完整重选权重，$H$ 仍为同一组 52 行、18 阶。按 (2617) 的核验见 [stairaudit14](code/receipts/stairaudit14.txt)。

|列|可用 $b'$|$10^{18}$ 倍严格余量下界|
|---|---:|---:|
|00|.113542795948|66869|
|01|.127504767333|854820|
|10|.101367249999|792112|
|11|.108932128675|94791|

所以在 (2858) 的第一项直接替换 $.101323421829$ 为 $.101367249999$，该式的总和大于 $.101319930399571$。扣除 (2857)，得到替换
$$
 \boxed{\qquad .101275996229\ \longmapsto\ .101319824399 ,
                 \qquad .101276918729\ \longmapsto\ .101320746899 .\qquad}
                                                                    \tag{2999}
$$
第一项适用于 (2854)、(2869)、(2924)、(2941)、(2957)、(2967) 的基数及 (2973)–(2987) 进一步扣款后的相同条件；仍保留公式中的 $(\epsilon_0-\epsilon)/2$（若有）。第二项适用于先取 $\epsilon=0$ 的 (2874)、(2949)，因为 $\epsilon_0/2=.0000009225$。各后继条件仍需原证明的各自假设和 GRH 清单。上述调整只替换最终 (2858) 一行，其余解析项逐项相同。不能同时加上 (2998) 的预算改善。

~~~sh
python3 -I -B -S code/stairshare.py 14 >.work/stairshare14.txt
cmp .work/stairshare14.txt code/receipts/stairshare14.txt
python3 -I -B -S code/stairaudit.py 14 code/receipts/stairshare14.txt | cmp - code/receipts/stairaudit14.txt
~~~

## 6. 加入第 14 片签名（P-GRH-126 续，CONDITIONAL）

按 §5 拿 [FRONT §6.18](FRONT.md) 和 [15_cut 的重选系数](code/receipts/stairshare15.txt)，$H$ 仍有 52 行、18 阶。除前缀与权重外，(2858) 的量词、§§1–4 的逐字 GRH 和所用三元组均不变。[逐列复核](code/receipts/stairaudit15.txt) 得

|列|可用 $b'$|$10^{18}$ 倍严格余量下界|
|---|---:|---:|
|00|.113543200913|919919|
|01|.127544647916|88155|
|10|.101410623028|295163|
|11|.108969361290|71171|

取最小的 $.101410623028$ 代入 (2858) 首项，得严格大于 $.101363303428571$。扣 $.000000106$ 后，按 (2999) 相同两组公式、相同条件与 $\epsilon$ 约定分别替换
$$
 \boxed{\qquad .101275996229\ \longmapsto\ .101363197428 ,
                 \qquad .101276918729\ \longmapsto\ .101364119928 .\qquad}
                                                                    \tag{3338}
$$
(3338)、(2999) 和 REPORT (3337) 每次只能选一组权重。(3338) 自身不证明所需的左端界。

~~~sh
python3 -I -B -S code/stairshare.py 15 >.work/stairshare15.txt
cmp .work/stairshare15.txt code/receipts/stairshare15.txt
python3 -I -B -S code/stairaudit.py 15 code/receipts/stairshare15.txt | cmp - code/receipts/stairaudit15.txt
~~~

## 7. 加入第 15 片签名（P-GRH-126 续，CONDITIONAL）

按 §5 拿 [FRONT §6.20](FRONT.md) 和 [16_cut 的重选系数](code/receipts/stairshare16.txt)，$H$ 仍有 52 行、18 阶。除前缀与权重外，(2858) 的量词、§§1–4 的逐字 GRH 和所用三元组均不变。[逐列复核](code/receipts/stairaudit16.txt) 得

|列|可用 $b'$|$10^{18}$ 倍严格余量下界|
|---|---:|---:|
|00|.113543386061|752784|
|01|.127565153029|853993|
|10|.101432602122|901003|
|11|.108988269082|46821|

取最小的 $.101432602122$ 代入 (2858) 首项，得严格大于 $.101385282522571$。扣 $.000000106$ 后，按 (2999) 相同两组公式、相同条件与 $\epsilon$ 约定分别替换
$$
 \boxed{\qquad .101275996229\ \longmapsto\ .101385176522 ,
                 \qquad .101276918729\ \longmapsto\ .101386099022 .\qquad}
                                                                    \tag{3508}
$$
(3508)、(3338)、(2999) 和 REPORT (3507) 每次只能选一组权重。(3508) 自身不证明所需的左端界。第一式也可用在 [CUBICREAD (3506)](CUBICREAD.md)，因为最小行的未用余量仍大于 $571\cdot10^{-15}$，足以支付该节保留的 $2^{-800}$。

~~~sh
python3 -I -B -S code/stairshare.py 16 >.work/stairshare16.txt
cmp .work/stairshare16.txt code/receipts/stairshare16.txt
python3 -I -B -S code/stairaudit.py 16 code/receipts/stairshare16.txt | cmp - code/receipts/stairaudit16.txt
~~~
