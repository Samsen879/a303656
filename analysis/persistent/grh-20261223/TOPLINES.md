# 在共同低位和终止轮上按混合阶的损失合并零线

## 1. 删除规则（P-GRH-77、126 续 · PROVED）

本篇是原 [D-CRIT (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 的局部支付工具，不调用零点假设。接回 (336) 时保留 [BLEND](BLEND.md) 的 GRH 原文和全部已付组的假设。原 schedule C，同一次完整新旧历史，固定 parity，每颗一个固定目标。这里只估零目标。$D=[h,g]$，$h,g$ 为模 $p$ 的 $9,25$ 的阶，$D>1$，$q=P^+(D)$，$k_p=D/(h,g)$，$\delta_\ell=1/4$ 对 $\ell\le31$，其余 $1/2$；$\gamma_\ell=1/(1-\delta_\ell)$，$\kappa_\ell=1/(4\delta_\ell(1-\delta_\ell))$。

给定 $b\in\{1,\ldots,8\}$，对每个 top $q$ 及每个奇素数 $\ell\le q$，任选至多 $t=2^b$ 个本原整数对组成 $\mathcal V_{q,\ell}$。同一个 $(q,\ell)$ 全表共用，允许针对每个有限截断重新选定。置
$$
 d_{\ell,p}=\max_{(u,v)\in\mathcal V_{q,\ell}}
             v_\ell\!\left(\frac D{\operatorname{ord}_p(9^u25^v)}\right),
 \qquad K_p=\prod_{\ell\le q}\ell^{d_{\ell,p}}.                    \tag{758}
$$
空集最大值按 0 计。每个 $d_{\ell,p}$ 只需阶和模幂，$K_p\mid D$。例如两个坐标向量给 $K_p=k_p$，再加 $(1,1),(1,-1)$ 给
$K_p=[k_p,D/\operatorname{ord}_p225,D/\operatorname{ord}_p(9/25)]$，其中分式在 $\mathbb F_p$ 内取值。

取 $i=\lfloor\lg q\rfloor$，$\lg=\log_2$。允许把以下任一条成立的可解零型从 (336) 的候选中另行支付，$\Theta^\pm_b(i)$ 在 §3 定义。
$$
 \boxed{\quad
        q\mid K_p,\quad K_p\ge 2^{\Theta^+_b(i)}
  \qquad\text{或}\qquad
        q\nmid K_p,\quad K_p\ge 2^{\Theta^-_b(i)} .
       \quad}                                                       \tag{759}
$$
第一条还可额外加入 $q^{d_{q,p}}>2^{86+2b}$，不论总门槛。每个 $b$ 的新增真实并集范数小于 $2^{-42}$，八个 $b$ 同时用也小于 $2^{-39}$。同一实际见证只取一笔。按 §7 与 (542) 合并时，(336) 及 (550a) 原有的四个额度都可沿用。这里不对 W5 的 pair 费用作同一扣除。

取 $b=1$ 和上述两轴，便能去掉 **所有** $q\mid k_p$ 且 $k_p\ge2^{1889}$ 的零型，或 $q^{v_q(k_p)}>2^{88}$ 的零型，不论 $C$、$q$ 在 $D$ 中的指数和 $D/q^{v_q(D)}$。这里  $q\mid k_p$ 就是两轴在 $q$ 上的阶指数不同。具体逐窗阈值更低。第二条在小 top 而两轴都含完整 top 幂时也有用。

## 2. 同一轮内先合并

令 $A=2x+c_1,\ Z=2y+c_2$。若命中零目标，则 $9^A=25^Z$。取 $9,25$ 所生阶 $D$ 群的生成元，指数分别记为 $a,c$，故 $(a,c,D)=1$。若 $\ell^j\mid D/\operatorname{ord}_p(9^u25^v)$，则模 $\ell^j$ 有 $au+cv=0,\ aA-cZ=0$。因 $a,c$ 至少一个为单位，
$$
                        v A+u Z=0\bmod\ell^j.                     \tag{760}
$$
这同时给出终止轮及全部早期块上的限制。不需要命中该直线就可解的逆命题。

固定 $q$，每块取足以容下全表的深度 $m_\ell$。若某个轴原深度不足，则在该轴上独立补 Haar 高位。所有实际目标均与补位无关，故低位原转移和实际并集不变。若本轮没有实际候选，则本轮贡献取 0。在实际坐标上取
$$
 W_\ell=\max_{(u,v)\in\mathcal V_{q,\ell}}
        \min\{m_\ell,v_\ell(vA+uZ)\},\qquad
                         L=\prod_{\ell<q}\ell^{W_\ell} .
$$
空集取 0，缺失的块深度取 0。每一条线在 Haar 下模 $\ell^j$ 的质量恰为 $\ell^{-j}$，因为 $(u,v)=1$。按原 kernel 的密度上界，对任意前史、$j\ge1$ 和 $\ell<q$ 有
$\Pr(W_\ell\ge j\mid{\rm past})\le\gamma_\ell t/\ell^j$。对于 $0<z<1$，条件分部求和再顺推给
$$
 {\bf E} L^z\le
 \prod_{3\le\ell<q,\ \ell\ {\rm prime}}
 \left(1+\frac{\gamma_\ell t}{\ell}\cdot
            \frac{\ell^z-1}{1-\ell^{z-1}}\right)=P_t(q,z).
                                                                    \tag{761}
$$
并未把早期块之间宣称为独立。

将 (759) 的两批分开。用 $Y$ 表示该批门槛。设 $a_q$ 为给定低位后该批本轮命中的实际并集比例。在第二批，由 (760) 必有 $L\ge Y$ 才可能非空。在第一批，如有命中，则 $q^{W_q}\ge \max(q,Y/L)$。本轮尚按 Haar 计，所有标号用的是**同一组**至多 $t$ 条直线，所以
$$
        a_q\le\frac t q \min(1,qL/Y) .
$$
因 $\min(1,x)^2\le x^z$ 对 $x\ge0$ 成立，
$$
 \begin{array}{ll}
 q\mid K_p:&{\bf E}a_q^2
       \le(t/q)^2\min\{1,(q/Y)^zP_t(q,z)\},\\
 q\nmid K_p:&{\bf E}a_q^2\le Y^{-z}P_t(q,z).
 \end{array}                                                       \tag{762}
$$
两批若在同一轮同时启用，最后用范数三角不等式。本式的两条都没有逐阶人数因子。

## 3. 可核算的阈值

定义 $\Lambda_b(i,z)$ 为下式的任一非负上界：
$$
  \frac{1000t}{693}\sum_{j=1}^i
        s_j\,\frac{2^{(j+1)z}-1}{1-2^{-j(1-z)}},\quad
 s_j=\begin{cases}
     \sum_{2^j<\ell<2^{j+1},\ \ell\ {\rm prime}}\gamma_\ell/\ell,
                  &j<16,\\
     4/j,&j\ge16.
     \end{cases}                                                  \tag{763}
$$
这是 (761) 的二进对数上界。对后段用每个素数都整除 $\binom{2^{j+1}}{2^j}\le2^{2^{j+1}}$ 得人数界，故倒数加权和至多 $4/j$。$\log2>.693$ 用 $\log2=2\sum_{r\ge0}3^{-2r-1}/(2r+1)$ 的前三项。置
$$
 \begin{split}
 g_i&=87+2\lceil\lg(i+1)\rceil,\qquad
 F_i(y)=\left\lceil\min_z\frac{y+\Lambda_b(i,z)}{z}\right\rceil,\\
 \Theta^+_b(i)&=\begin{cases}
       i+1+F_i(g_i+2b-i),& i<86+2b,\\
       0,& i\ge86+2b,
       \end{cases}\qquad
 \Theta^-_b(i)=F_i(g_i+i).
 \end{split}                                                       \tag{764}
$$
在 $F_i$ 中最小化整个商，$z$ 可任选非空有限子集于 $(0,1)$。§4 用 $d/512,\ 1\le d<512$。也可使用下面 §5 的一个值以避免任何网格计算。

先把全部 $q^{d_{q,p}}>2^{86+2b}$ 的零型归作第一批的直接分支。对 $i<86+2b$，第一批其余部分按 (762) 在整个 $(2^i,2^{i+1})$ 的平方费用和至多
$$
 2^{2b-i+(i+1-\Theta^+_b(i))z+\Lambda_b(i,z)}
 \le 2^{-87}/(i+1)^2
$$
（用最优 $z$）。因为 $\kappa_q<2$ 且最多 $2^{i-1}$ 个奇数。第二批逐段同样用 $2^{i-\Theta^-_b(i)z+\Lambda_b(i,z)}\le2^{-87}/(i+1)^2$。又 $\sum_{i\ge1}(i+1)^{-2}<2/3$，取到 5 再加 $1/5$ 即可。

对直接分支置 $N=2^{86+2b}$，$n_q$ 为严格大于 $N$ 的最小正 $q$ 幂。给定低位，(760) 给并集比例上界 $t/n_q$。不同 $q$ 给不同奇数。由凸性在每个奇数中心左右各一单位积分得 $\sum_{n>N,\ n\ {\rm odd}} n^{-2}\le1/(2N)$。故单独计的平方费用不超过 $\tfrac43t^2/(2N)=\tfrac23\,2^{-86}$。直接分支与第一批其余部分在同一轮可能同时出现。此时对给定低位两者仍由同一组 $t$ 条线控制，前者要求 $q^{W_q}\ge n_q$，后者要求 $q^{W_q}\ge\max(q,Y/L)$。用两门槛中较小的一个控制并集，相应平方至多为两平方上界之和。因此第一批范数小于 $2^{-43}$，第二批小于 $2^{-43}/\sqrt3$，合计小于 $2^{-42}$。

## 4. 数值表和重放（FINITE COMPUTATION）

令 $N=2^{32},\ A_0=1024$。$s_j$ 在小段每个分项、大段总项向上取到 $1/N$。在 (763) 的分子正幂和分母被减项中将 $2^{d/512}$ 向上取到 $1/N$，先在 $0\le d<512$ 精确作整数幂比较，移位后再上取。每个 $j$ 的整项去掉 $t$ 后向上取到 $1/A_0$，最后乘 $t$。以下是所有需要矩的 $i$ 中最大 $\Theta^+$ 及其最后一行，和部分 $\Theta^-$。列标题 $i$ 指 $2^i<q<2^{i+1}$。

|$b$|$\max\Theta^+$|最后取到的 $i$|$i=6$|12|24|48|96|144|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1889|73|262|471|1165|2701|6449|11109|
|2|2925|80|336|621|1564|3646|8603|14642|
|3|4829|87|452|855|2197|5159|12028|20222|
|4|8484|93|637|1235|3240|7667|17664|29277|
|5|15548|95|945|1875|5021|11981|27311|44664|
|6|29432|97|1475|2988|8160|19627|44381|71675|
|7|57316|99|2412|4983|13854|33595|75371|120487|
|8|113062|101|4115|8648|24400|59577|132916|211168|

~~~sh
python3 -I -B -S code/toplines.py >.work/toplines.csv
cmp .work/toplines.csv code/receipts/toplines.csv
node code/topcert.cjs
node code/topverify.js
~~~

第一项还由 fibrekit 在 $7\le p\le25000$ 的两轴各前 50 个指数内直接核 (760) 的 27264 个特例。最后一项独立计算 $7\le p\le4200$ 的 291 颗惰性素数的阶，枚举模 $D$ 全部 272253 个满足 $9^A=25^Z$ 的点，各核 16 个本原方向，共 4356048 个同余。两个 Node.js 程序只需内置 BigInt 和 fs。第三项独立试除列出 6542 个素数，用 $2^{-36}$ 及 $2^{-30}$ 的上整代替本节的两套格距，检测收据中 1904 个有效 $(i,b,\pm)$ 的所选 $d$ 是否足以证明所列门槛。最小富余为 $194874880/(512\cdot2^{30})$，此处富余指 $z(\Theta^+-i-1)$ 或 $z\Theta^-$ 减去相应的 $y+\Lambda$。

## 5. 任意 top 的解析门槛

本节也可单独使用，不依赖 §4 的有限表。记自然对数
$$
 L=\max(e^{32},\log q),\qquad \omega=\log L-\log(2t).
$$
对于每个 $b$ 的同一组 (758)，还可加上所有满足
$$
 \boxed{\qquad \log K_p\ge\frac{L^2}{\omega-1-4/\omega}.\qquad}    \tag{765}
$$
的新零型，合起来仍不超过 §1 的费用。此处不要求 $q\mid K_p$。特别地，写 $u=\log K_p,\ x=\log u$。当 $x\ge1000$，(765) 的充分条件是
$$
 \boxed{\quad \log q\le
 \sqrt{\tfrac12 u(x+\log x-2-\log 2-2\log(2t)-64/x)}.\quad}        \tag{766}
$$
若 $x\ge e^{50}$ 可把 $64/x$ 去掉。这里的 $K_p$ 不等于 [FIRSTFACTORS (380)](FIRSTFACTORS.md) 中的整个阶，一般也不等于 $D_p$。

**证明。** 对 $y\ge0$，置 $A(y)=\sum_{\ell\le e^y}(\log\ell)/\ell$，含 2。初等地有 $|A(y)-y|\le4$。取 $n=\lfloor e^y\rfloor$。用 $\log n!$ 的各素数指数至少 $\lfloor n/\ell\rfloor$，再按对折段用二项式系数给 $\sum_{\ell\le n}\log\ell\le4n\log2$，即得上限。下限用
$$
 \log n-1+1/n\le\frac{\log n!}n
    \le A(y)+\sum_{h=2}^\infty\frac{\log h}{h(h-1)}
    \le A(y)+3 .
$$
确实末和 $\le2\sum_{h\ge2}(\log h)/h^2$，取第一项随后用积分，且 $y\le\log n+1/n$。

取 $z=\omega/L$，则 $\omega>25,\ 0<z<1/4$。用递增函数 $f(y)=(e^{zy}-1)/y$ 在 0 的连续延拓，分部求和给
$$
 \sum_{\ell\le e^L}\frac{\ell^z-1}{\ell}
    \le \int_0^\omega\frac{e^v-1}v\,dv+8 f(L).
$$
在 (761) 额外分母的增量不超过
$\sum_{h\ge2}(h^z-1)h^{z-2}/(1-h^{z-1})\le4\sum_{h\ge2}h^{-3/2}\le8$。
积分在 $\omega/2$ 前用 $e^v$ 控制，被积函数在后半用
$e^v\omega^{-1}(1+2(\omega-v)/\omega)$ 控制。由 $\omega^2\le e^{\omega/2}$ 得全积分至多 $e^\omega(1+3/\omega)/\omega$。于是
$$
 \log P_t(q,z)\le2t\left(\frac{e^\omega}\omega(1+3/\omega)+8f(L)+8\right)
       \le\frac L\omega(1+4/\omega).
$$
最后一步用 $8+16t\le L/\omega^2$，因 $L=2te^\omega,\ \omega>25$。

把 (761) 的乘积扩至 $\ell\le q$，其中 $q$ 按 Haar 取样，密度 $1\le\gamma_q$。在上面分部求和取到 $\ell\le e^L$ 时已包括 $q$，故 $\prod_{\ell\le q}\ell^{W_\ell}$ 的 $z$ 阶矩也有同一个对数上界。对本节同一 $q$ 的全部零型，(760) 给出
$$
   {\bf E}a_q^2\le{\bf E}a_q
   \le \exp\left(\frac{L}\omega(1+4/\omega)
                      -z\frac{L^2}{\omega-1-4/\omega}\right).
$$
由
$$
 \frac1{1-1/\omega-4/\omega^2}\ge1+\frac1\omega+\frac5{\omega^2},
 \qquad
 \frac L{\omega^2}\ge 2\log L+95\log 2
$$
得到 $\kappa_q{\bf E}a_q^2\le 2^{-94}e^{-L}L^{-2}$。第二个不等式可用 $\omega\le\log L,\ \log L\ge32$，在 32 代入后单调。对 $\log q\le e^{32}$ 的各轮直接用个数不超过 $\exp(e^{32})$。其余用全整数积分 $\int_{x_0}^\infty dx/(x\log^2x)=1/\log x_0$，$x_0=\lfloor\exp(e^{32})\rfloor$。因此本节范数小于 $2^{-47}$。与 §3 合计为 $(1+1/\sqrt3+1/16)2^{-43}<2^{-42}$。

为证 (766)，写 $R=x+\log x-2-\log2-2\log(2t)-64/x$ 及 $L_*=\sqrt{uR/2}$。右侧门槛函数 $L^2/(\omega-1-4/\omega)$ 在 $L\ge e^{32}$ 上递增，且 $L_*\ge e^{32}$。只需在 $L_*$ 检验。设 $\omega_*=\log L_*-\log(2t)$，有 $R\ge x-20,\ \omega_*\ge x/3$ 及
$$
       2(\omega_*-1-4/\omega_*)-R
          =\log(R/x)+64/x-8/\omega_*>0
$$
（$\log(1-20/x)\ge-21/x$）。若 $x\ge e^{50}$，去掉 $64/x$ 后 $R\ge x+30$，而 $\log(1+30/x)>24/x$，仍得结论。

## 6. 使用先前的实际平方费用

限制到原 (12) 的**首次越线轮及之前**，即 $\sum\kappa_q{\bf E}\alpha_{V,q}^2$ 首次达到 $1/25$ 的整轮。下述估计只需对处理的每个 $q$ 有
$$
        \sum_{\ell<q}{\bf E}\alpha_\ell^2\le1                    \tag{767}
$$
其中 $\alpha_\ell$ 是新旧全部先前目标的实际并集条件比例。确实，旧面板平方价至多 $.626804$，取 D-CRIT §9.9 的 schedule C 旧表（§10 在新旧合并时的用法）而非在给定坐标后重新启动。新面板的严格前缀平方价小于 $.04$。由 $\kappa_\ell\ge1$ 和 $\sqrt{.626804}<.8$ 即得 (767)。

任取 $1\le t\le256$，允许每个 $q,\ell$ 选至多 $t$ 个方向。本节 $L,\omega$ 单独记作
$$
       L=\max(e^{512},\log q),\qquad \omega=\log L-\log t .
$$
则 (765) 可以换成
$$
 \boxed{\qquad
       u=\log K_p\ge\frac{L^2}{\omega-1-18/\omega}.
       \qquad}                                                     \tag{768}
$$
本节新增范数小于 $2^{-47}$。相应地，取 $x=\log u\ge2000$，(768) 的一个充分条件是
$$
 \boxed{\quad \log q\le\sqrt{\tfrac12 u
   (x+\log x-2-\log2-2\log t-144/x)}.\quad}                        \tag{769}
$$
$x\ge e^{150}$ 时可以去掉 $144/x$。与 (766) 相比，常数增大 $2\log2$。用一次 $t=1$，以及分别对 §1 中的八个 $t$ 各用一次 (768)，再加上 §3 和 §5，合计范数仍小于 $2^{-39}$，因为
$8(1+1/\sqrt3+2/16)+1/16<16$（以 $2^{-43}$ 为单位）。

### 6.1 四组参数

取
$$
 z=\omega/L,\quad z'=(\omega-2)/L,\quad
 \lambda=2/\omega,\quad
 T_0=(1-3\log\omega/\omega)L,\quad
 T_1=(1-2/\omega)L,\quad
 B_0=e^{2T_0-L},\quad B_1=e^{(1-3/\omega)L}.
$$
这些只用于证明。$\omega>500$。对 $\rho=z,z'$ 记
$$
     a_\ell(\rho)=t\,\frac{\ell^\rho-1}{\ell-\ell^\rho},
 \qquad S(T,\rho)=\sum_{3\le\ell\le e^T,\ \ell\ {\rm prime}} a_\ell(\rho).
$$
沿 §5 的初等分部求和，不再含 2 倍密度。即 $w=\rho T$，当 $T_0\le T\le L$ 时，
$$
 S(T,\rho)\le (te^w/w)(1+4/w)
$$
因 $w\ge.95\omega,\ 8/T+8e^{-w}\le1/w^2$。所以
$$
 \begin{split}
   S(L,z)&\le (L/\omega)(1+4/\omega),&
   S(T_0,z)&\le 2L/\omega^4,\\
   2 S(T_1,z)&\le .28L/\omega,&
   2 S(L,z')&\le .28L/\omega .
 \end{split}                                                       \tag{770}
$$
后两项用 $2e^{-2}\tfrac{\omega}{\omega-2}(1+\tfrac4{\omega-2})<.28$。

记 $Y$ 为逐块把 $\ell^{zW_\ell}$ 相乘的过程，含当前 $q$，此前各块服从原历史，本轮取 Haar。若本节标签命中，则
$$
 \log Y_{\rm final}
   \ \ge\ z u\ \ge\ L+(1+18/\omega)L/\omega =:U.                  \tag{771}
$$
在每个 $\ell<q$ 有
$$
 {\bf E}(\ell^{\rho W_\ell}\mid{\rm past})
   \le 1+(1+2\alpha_\ell)a_\ell(\rho),\qquad
 {\bf E}(\ell^{\rho W_\ell}\mid{\rm past})\le 1+2a_\ell(\rho).
$$
因为原转移密度至多 $1/(1-\min(\delta_\ell,\alpha_\ell))\le1+2\alpha_\ell$，同时至多 2。对 $\ell=q$ 两式中均可置 $\alpha_\ell=0$。

### 6.2 先超过较小门槛的路径

用 $Y(T)$ 表示到 $\log\ell\le T$ 的乘积。先估 (771) 且 $Y(T_1)\ge B_0$。在 $\log\ell\le T_1$ 用 $z$，此后用 $z'$。改用此乘积，其对数至少为
$$
 (1-\lambda)U+\lambda\log B_0
 \ge L+(1-2/\omega-12\log\omega/\omega)L/\omega
 \ge L+.8L/\omega .
$$
最后用 $\log\omega/\omega$ 递减。按 (770)，新乘积期望的对数至多 $.56 L/\omega$，故本事件概率小于 $\exp(-L-L/\omega^2)$。这一步没有使用 (767)。

### 6.3 其余路径

从 1 开始定义另一个非减过程 $Z$，按下列规则选择本块乘数。选择只看**进入本轮前**的值，仍用真实转移。

|范围|乘数|
|---|---|
|$\log\ell\le T_0$|$\ell^{zW_\ell}$|
|$T_0<\log\ell\le T_1$|若 $Z<B_0$ 用 $\ell^{zW_\ell}$，否则用 1|
|$\log\ell>T_1$|若 $Z<B_1$ 用 $\ell^{zW_\ell}$，否则用 $\ell^{z'W_\ell}$|

在最后一段 $2a_\ell(z')\le a_\ell(z)$，因为 $(\ell^{z'}-1)/(\ell^z-1)\le \ell^{-2/L}$ 且 $\ell-\ell^{z'}\ge\ell-\ell^z$。中、末段在 $Z\ge B_j$ 时，条件乘数期望至多 $1+a_\ell(z)$。记 $E_\ell={\bf E}\alpha_\ell^2$，本轮 $E_q=0$。在 $Z<B_j$ 的分支，额外一项用
$$
 {\bf E}(Z\mathbf1_{Z<B_j}\alpha_\ell)
       \le \sqrt{B_j{\bf E}Z\, E_\ell}
       \le {\bf E}Z\sqrt{B_j E_\ell}.
$$
最后一步用 $Z\ge1$。因此中、末段相对 $\sum a_\ell(z)$ 各自的对数误差至多
$$
       2\sqrt{B_j}\sum_{\ell>e^{T_j}} a_\ell(z)\sqrt{E_\ell}
       \ \le\ 6 L\sqrt{B_j/e^{T_j}}
       \ <\ L/\omega^2\qquad(j=0,1),                              \tag{772}
$$
求和到 $q$ 为止。用 (767)、$a_\ell(z)\le2L/\ell$ 和整数平方倒数尾和 $\le2e^{-T_j}$。最后因 $T_j-\log B_j\ge L/\omega$，代 $\omega>500$。连同首段的额外 $S(T_0,z)$，(770) 给
$\log{\bf E}Z_{\rm final}\le (1+7/\omega)L/\omega$。

若 $Y(T_1)<B_0$，中段的冻结不会发生。若最终有 (771)，末段第一次降低幂次前已达到 $B_1$，或者从未降低，均有
$$
 \log Z_{\rm final}\ge (1-\lambda)U+\lambda\log B_1
      \ge L+(1+9/\omega)L/\omega .
$$
这里 $18-2(1+18/\omega)-6>9$。所以其余路径的命中概率也小于 $\exp(-L-L/\omega^2)$。两者相加再乘 $\kappa_q<2$，因 $L/\omega^2>2\log L+96\log2$，得到 $\kappa_q{\bf E}a_q^2\le 2^{-94}e^{-L}L^{-2}$。如 §5 求和即得范数界。

**反解。** 如 (766) 后的证明，取 $R=x+\log x-2-\log2-2\log t-144/x$，$L_*=\sqrt{uR/2}$，$\omega_*=\log L_*-\log t$。$R\ge x-20,\ L_*\ge e^{512},\ \omega_*\ge x/3$。对 $L\ge e^{512}$，(768) 右端递增。比较
$$
       2(\omega_*-1-18/\omega_*)-R
        =\log(R/x)+144/x-36/\omega_*
        \ge(-21+144-108)/x>0.
$$
若 $x\ge e^{150}$，去掉 $144/x$ 后 $R\ge x+130$，$\log(1+130/x)>108/x$，得最后一句。

## 7. 额度

[ORDERLOAD §2](ORDERLOAD.md) 末式在同时使用本篇各条后为
$$
   \frac{1.415}{2\cdot2047^2}+8\cdot2^{-27}+7\cdot2^{-80}
     +2^{-167}+.00000000654+2^{-39}<2^{-22}-.000000003426 .
$$
其中 (758)–(769) 仅对真实命中的未付零型按三角不等式新增最后一项。即使该颗的非零型仍在 (336)，也可把 $\chi_{0p}$ 置 0。每个截断和固定 parity 的方向表可先选定，(767) 只需对原有历史在首次越线处截断，**不**在删项后的面板重新生成历史。所有低位模数、阶、幂和 (764) 的比较均只须整数。§§5–6 作为另选的显式充分条件，遇到实数等号也允许保留该项。只有并用 (542)、(606)、(727) 或其它 GRH 付款时才使用各自的 GRH，依 [REPORT §4.1](REPORT.md) 逐条取用。
