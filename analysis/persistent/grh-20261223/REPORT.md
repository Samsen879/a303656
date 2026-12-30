# A303656 · GRH 条件下的 almost-all 研究

## 1. 一句话结论

**C 档。** 在 P212 的 GRH 下，原 schedule C 的 (12) 已归约为下文 (2743a) 一条只看素数和两个真阶的不等式，仍缺有限桥段和远处大指标的联合上界，尚未得到 $\mathrm{GRH}\Rightarrow(N)$。

## 2. GRH 假设原文

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

记为 $\mathrm{GRH}_{9,25}$，沿用 [P212](../n-tail-20261213/WEIGHTED.md)，没有扩充。基线为 746e4ff051208df29c8ecaf2069cc1875ced14c8。A303656、T、(N) 均为 OPEN。项目审阅记录指 AI 审阅，本稿未经人工核准。

下称第一族为不带 $i$ 的域，两族为相应的两个域，都只对上述 Dedekind zeta 作假设。每一笔继承调用按 [USEFIELDS](USEFIELDS.md) 的清单，加 [MIXPLAN §1](MIXPLAN.md) 和 [TOPCUT §1](TOPCUT.md)。特别包括第一族 $(f,1,1)$ 的圆分域。未能核对原文的外部有效 Chebotarev 估计一律 **UNVERIFIED**，没有拿来填常数。

## 3. 最终定理与单一待证命题

### 3.1 CONDITIONAL（P-GRH-100 续）

在 $\mathrm{GRH}_{9,25}$ 下，**另假设 §3.1.2 的 (2743a)**，则 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 在原 schedule C 和同一个新旧全体历史下，对每个有限面板的新集给出严格小于 $1/25$ 的平方费用上界。因而得到 **(N)**。即对每个 $c=(c_1,c_2)\in\{0,1\}^2$、每个有限互异惰性素数集 $P$（$p>3,\ p\equiv3\bmod4$）和所有一次选定的 $z_p\in\mathbb F_p$，有
$$
 \exists(a,b)\in\mathbb Z^2\quad\forall p\in P,\qquad
       3^{c_1}9^a+5^{c_2}25^b\ne z_p\pmod p .
$$
可取两轴周期内的非负代表。再用 P1 正向得 LP，另加 A2、V 得
$$
 E=\{n>1:n\ne u^2+v^2+3^s+5^t\ \text{对所有非负整数 }u,v,s,t\},
 \qquad \#(E\cap[2,x])=o(x).
$$
这里有一条未证的附加假设。**没有得出单独的 $\mathrm{GRH}_{9,25}\Rightarrow(N)$，也没有得出 T。**

### 3.1.1 $\mathbf S_{\rm GRH}$ 的完整定义

以下 $p$ 全取 $p>2^{41},\ p\equiv3\bmod4$ 的素数，带撇表示另一颗。约定 $(a,b)$ 是 gcd，$[a,b]$ 是 lcm，$\lg$ 以 2 为底。
$$
\begin{gathered}
 M=(p-1)/2,\qquad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad
 D=[h,g],\quad k=D/(h,g),\quad t=D/\max(h,g),\\
 q=P^+(D),\quad a=v_q(D),\quad r=D/q^a,\quad
 A=M/\max(h,g),\quad B=M/\min(h,g),\quad C=M/D,\quad P=AB,\\
 \delta_\ell=\begin{cases}1/4&\ell\le31,\\1/2&\ell>31,\end{cases}
 \quad I(v)=\prod_{\ell\mid v,\ \ell\ {\rm prime}}(1-\delta_\ell)^{-1},
 \quad \kappa_q=(4\delta_q(1-\delta_q))^{-1},\\
 \Gamma_p=\begin{cases}1&16k^2\le D,\\
 \min\{t,\ \lceil(41^3k^2/D)^{1/3}\rceil/16\}&16k^2>D,\end{cases}
 \quad Z_p(e)=\min\left(1,
 \frac{D}{e\Gamma_p\max(h/(h,e),g/(g,e))}\right).
\end{gathered}
$$
这里 $P$ 表示指标乘积，$C$ 是共同指标，$q$ 是 top。令 $j=\lfloor\lg p\rfloor,\ X=2^j$。对 $j\ge256$，取首行不超过 $j$ 的最大分界所给的 $z$。

|分界|256|288|352|512|768|1024|2048|4096|8192|16384|32768|65536|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$1000z$|8|15|28|55|75|85|105|117|122|125|128|130|

置
$$
 \begin{split}
 \mathfrak G_{\rm ax}&=\sum_{\substack{2^{41}<p,p'\le 2^{256}\\q=q'}}
 \frac{\kappa_q I([r,r'])\Gamma_p\Gamma_{p'}}{q^{a+a'}[r,r']}
             \min\{Z_p((r,r')),Z_{p'}((r,r'))\},\\
 \mathfrak R_{\rm cut}&=5\sum_{p>2^{256}}\kappa_q I(r)
  \max\left\{\frac{\mathbf1_{C^6>X}}{D},\
       \frac{21\,\mathbf1_{P^2>MX^{3z},\,A>2.1X^z}}{10(hg)^{2/3}}\right\}.
 \end{split}
$$
第一和是全部有序对，含对角。第二和取有限部分和的上确界，允许 $+\infty$。唯一另需的输入为
$$
 \boxed{\qquad\mathbf S_{\rm GRH}\colon\qquad
       \sqrt{\mathfrak G_{\rm ax}}+\mathfrak R_{\rm cut}
                            \le .101267939787 .\qquad}                 \tag{2664}
$$
**UNRESOLVED。** 两项分别是 [AXISCOUPON (1875)](AXISCOUPON.md) 和 [GAPCOVER (2493)](GAPCOVER.md)。该版不需目标、方向、历史或分配变量。左边至多 [BARE (1610)](BARE.md) 的左边。事实上 $P\ge C^2$，以上两个保留条件都推出 $P^3>M$，即 $(hg)^3<M^5$。

### 3.1.2 按共同指标扣除已能证明的部分

用 [ENVELOPE §3 表](ENVELOPE.md) 第 5 列除以 $10^5$，取 $J\le j$ 各行与 $1/6$ 的最大值为 $\beta(j)$。令 $L_j(C)=C\mathbf1_{X^{1/6}<C\le X^{\beta(j)}}$。本报告选用的单一算术命题是 [ENVELOPE (2743)](ENVELOPE.md) 的 $v=0$ 版。等价的完整价格为
$$
  \boxed{\quad
   \sqrt{\mathfrak G_{\rm ax}}+
   \left(\mathfrak R_{\rm cut}
    -5\sum_{p>2^{256}}\frac{\kappa_q I(r)L_j(C)}M\right)
                               \le .101304189611 .
  \quad}                                                            \tag{2743a}
$$
括号逐颗非负，减去的和已经证明至多 $.000037002502$，不可能出现两个无穷大相减。例如从 $j=512$ 起，零型只留 $C>X^{.183}$，从 $j=1024$ 起只留 $C>X^{.202}$，从 $j=65536$ 起只留 $C>X^{.2341}$。原 (2664) 蕴涵 (2743a)。还可取 $v=1$ 的 (2743)，在 $C$ 接近 $X^{1/6}$ 时对两种类型按 (2748) 再扣，右端换成 $.101285807258$。两项改进所用的均为原 (12) 的同一份预算。**(2743a) 仍未证。**

[SOFTMOMENT (2755)–(2756)](SOFTMOMENT.md) 还能在 $v=1$ 的版本对所有 $d\mid C$ 同时扣除 $L_j(d)+U_j^+(d)$，逐颗取正部，右端仍为 $.101285807258$。这是因为固定 $d$ 后 $D\mid M/d$ 且 $M/d$ 互异。例如 $j\ge2^{23}$ 且 $C$ 有一个落在 $[X^{1/6-.01},X^{1/6+.02}]$ 内的约数时，即使 $C>X^{1/4}$，也可扣到 $X^{.292295003}$。

[ALLINDICES (2765)–(2766)](ALLINDICES.md) 进一步使用两个指标的所有约数对，其最小公倍数不超过 $\sqrt X$。新增总费用至多 $5/(4096\cdot255)$。在 $j\ge4096$、$P^+([A,B])\le X^{.02}$ 时，非零型有正费还须 $9.261P^2>MX^{.521737251}$。这两种条件仍缺完整的尾界。

[ROUGHDIVISOR (2796)–(2804)](ROUGHDIVISOR.md) 对每个共同约数 $d$ 一次估计整个素数区间。用 13_cut 的新增余量支付 $.00008125$，同时在 (2765) 的正部内减去 $Z_p$（与桥段 $Z_p(e)$ 无关），右端可放宽至 $.101281863641$。具体见未证的 (2798)。在 $j\ge4096,\ K\le j^2$，它使 $C\le p^{1/4}/(R_j\sqrt K)$ 的零型不再有费用。其中 $b=\lfloor\lg((j+1)/4)\rfloor,\ c=\lfloor\lg b\rfloor$，$R_j=\sqrt{180000/(16/(3b(b-1))+1/(bc(c+1)))}$。本步只另用第一族 $(1,1,1)$ 和 $(d,d,d)$。

[EDGEKERNEL (2805)–(2819)](EDGEKERNEL.md) 用两个指标的任意约数对再扣 $W_p^*$，总价 $.000006$，得到未证的 (2809)。$j\ge4096,\ K\le j^2$ 且 $P$ 有约数落在 $[p^{.24},p^{.26}]$ 时，非零型有正费还必须 $9.261 P^2> M X^{.655225317}$。这里 $m=[u,v]$，$u\mid M/h,\ v\mid M/g$，另用两族 $(m,u,v)$ 和第一族 $(1,1,1)$。同一颗的两个类型取大后只扣一次。

[FACTORINTEGRAL (2845)](FACTORINTEGRAL.md) 将 $Z_p$ 降至 $.0000544$，故 (2809) 可用 $.101302713641$。也可将这笔节省用于 [STAIRCREDIT (2851)–(2858)](STAIRCREDIT.md) 的同阶分配。仍取 $(2^{41},2^{256}]$ 的有序桥段，按共同阶 $D$ 给每颗分配额度后，另一条未证的充分条件为
$$
          \sqrt{\mathfrak G_{\rm ax}}+5\sum_D \frac{K R_D}{D}
              \le .101275996229 .                                     \tag{2854}
$$
对每个 $D$ 只须在 (2853) 取有限个最大值。当 $16k^2\le D$ 且 $\max(D/2^{376},Q/2^{240})\ge1$ 时没有单颗超额，仍须控制同阶异对或更高重数。附加的高 top 估计只用第一族 $(1,1,1)$。

[POWERDUAL (2867)–(2875)](POWERDUAL.md) 按 $D=q^a r$ 对所有幂次共用一个变量。(2854) 蕴涵 (2869)，取 $\epsilon=0$ 时右端为 $.101276918729$。另有不含最大化的 (2874)，只需 (2873) 的真阶超额 $U_{qr}$，每轮桥段开根与超额平方和开根相加，再对各轮平方相加。[LOWDIAGONAL (2859)–(2866)](LOWDIAGONAL.md) 所用权重同时适用于无界的 $r$，对任意非负列达到 (968) 相同的最坏情形首项常数 $2\sqrt2$。新增低位估计不用 GRH，已付项沿用 (2854) 的全部调用。**这几条算术输入仍未证。**

[NETDUAL (2920)–(2938)](NETDUAL.md) 以相同右端把 (2869) 的单颗付款改为三份合计后再扣，得到较弱的充分输入 (2924)。在原 $.0000544$ 内把判别用的 $d\mid C$ 扩展至 (2933)，先在固定 $d$ 上用两族 $(d,d,d)$ 的 GRH，再按固定 $D$ 筛 $2DC+1$。合计上界 $.000054398815413940$，另在 (2848) 用第一族 $(1,1,1)$。当 $p>2^{4096},\ D=q$ 为素数、$B\ge1/16$ 时，取 $b=\lfloor\lg\lg C\rfloor$。下表每个范围可单独用于零型和 $G_i\le1$ 的非零型。记 $\mathcal B(t)$ 为 $t>1,\ P^-(t)^4>t$。表中后两行要求 $d\mid C,\ p^{1/6}/2\le d\le 2p^{1/6}$。

|条件|已覆盖的指标范围|所占 (2926) 行额度至多|
|---|---|---:|
|$\mathcal B(C),\ b\ge30$|$p^{.18}\le C\le p^{3/8}$|全部|
|$\mathcal B(d),\ b\ge42$|$p^{1/3}\le C\le p^{4/9}$|一半|
|$\mathcal B(d),\ \mathcal B(C/d),\ b\ge29$|$p^{1/3}\le C\le p^{4/9}$|一半|

后两行可同时用；若再并用第一行，按 (2927) 右端减半重验。该筛不支付每行剩下的指标、也不控制全部较小 top。

[BRIDGESHIFT (2941)、(2949)](BRIDGESHIFT.md) 还可在桥段与远段同一轮时扣去一项平方。(2924) 蕴涵 (2941)。若只读 (2873) 的超额 $U$，可另验 $\sum_q(g_q^2+E_q+2\min\{g_q\sqrt{E_q},J_q\})\le.101276918729^2$。此处 $E_q$ 是超额本身的共同约数二次型，$J_q$ 用 (2939) 的桥段交叉和。两种输入都尚缺全段上界。

由 [BRIDGEGAP (2950)–(2958)](BRIDGEGAP.md)，在 $q<2^{255}$ 的同轮，$r\ge2^{6594}$ 时交叉和至多 $2^{-20}g_q\sqrt{E_q}$（只取这些行的超额）。故 (2924) 的低轮二次系数可按 (2956) 增大，不必预先知道桥段各轮分布，(2934) 加 (2958) 仍小于 $.0000544$。该结论以 $r$ 为门槛，不足以覆盖 $r$ 小而 $p$ 大的情形。

若可读模 $r$ 的实际零线，[ANGLEDIAGONAL (2967)](ANGLEDIAGONAL.md) 还可分别按 (2963) 取下各零型的部分或全部二次项。每对方向只在相合约数上有交叉，完整零线重复时只读该线最大权。(2957) 蕴涵 (2967)，后者仍未证明。

[SPARSEDIRECTIONS (2971)–(2980)](SPARSEDIRECTIONS.md) 用两族 $(m,v,v),v\mid t\mid m$ 的 GRH 给桥段和远段一份共同扣款。满足 §2 清单的五类可同时移走。比如 $j\ge2^{512}$，若共同指标 $C$ 中至多 $j^{1.35}$ 的素因子连重数乘积达到 $X^{1/6}$，则 $Cb_i\le X^{.445}$ 的类型已付。第五类在方向条件下达到 $Cb_i\le X^{1/2-2\lg L/L}$，$L=\lg j$。表外的 (2967) 仍未证。

[MIXEDLAYERS (2981)–(2987)](MIXEDLAYERS.md) 把整除、某条线分裂、两轴共同分裂逐素因子合用。除上述两族的 $t=m$ 情形还用第一族 $(1,1,1)$。例如 $L\ge256$，若 $M$ 的 $j$ 光滑部分达到 $\sqrt X$，即移走 $Cb_i\le X^{1/2-3/L}$ 的所有类型，在 $C$ 本身没有适中大小约数时也可用。

### 3.2 可以独立代替 (2664) 的其他输入

还有一个按列逐颗分配的条件 [CONE (2660)](CONE.md)。对每个 $c$，先固定 [MIXPLAN §3](MIXPLAN.md) 的一整行。之后对每张有限的真阶表和每套允许类型，按 (2657)–(2659) 可把每颗拆为三份，分别用相同 top 的二阶矩、单颗的均值与二阶折扣、相同 $D$ 的总额度，使剩余费用至多本列的 $b'_{mc}$。远段允许类型必须按 (2532)–(2533) 精确筛选。可用 (2543a) 逐精度消掉对数指数项。**同一行须适用于所有表。** (2660) 仍未证。

|前缀上端|方案|00|01|10|11|
|---|---|---:|---:|---:|---:|
|$2^{41}$|12_cut，$m=0$|.113574246484|.127418168149|.101267939787|.108852725096|
|$2^{41}$|12_cut，$m=1$|.113331115459|.127228724724|.101072611534|.108649591158|
|$2^{41}$|13_cut，$m=0$|.113575243185|.127490916063|.101350033242|.108922536336|
|$9\cdot2^{40}$|12_cut_8-9-10-11-12-13，$m=1$|.105901697726|.115867963530|.090158223496|.098209098353|
|$9\cdot2^{40}$|12_cut_8-9-10-11-12-13-14，$m=1$|.106608150019|.116743298855|.090894098388|.098964651330|
|$9\cdot2^{40}$|12_cut_8-9-10-11-12-13-14-15，$m=1$|.106993361396|.117219856130|.091290990032|.099372491368|
|$9\cdot2^{40}$|12_cut_8-9-10-11-12-13-14-15-16，$m=1$|.107633355384|.117903289409|.091837455925|.099945908224|
|$9\cdot2^{40}$|13_cut_8-9-10-11-12-13-14-15-16，$m=1$|.107635848704|.118011276283|.091950694227|.100049697233|
|$9\cdot2^{40}$|13_cut_8-9-10-11-12-13-14-15-16-17，$m=1$|.108186589001|.118594705722|.092413452802|.100535324428|
|$9\cdot2^{40}$|13_cut_8-9-10-11-12-13-14-15-16-17-18，$m=1$|.108430446851|.118851798745|.092616224389|.100748313580|
|$9\cdot2^{40}$|13_cut_8-9-10-11-12-13-14-15-16-17-18-19，$m=1$|.108620107364|.119050601581|.092772591904|.100912446746|

$m=0$ 不给同阶额度，$m=1$ 从 $D\ge2^{304}$ 开始给首个整单位。换前缀须一起改桥段左端点及余额。另一个独立的充分条件 (336) 和此前各方案的推导及重放见 [技术附录 §§3.2、4.1、5](DETAILS.md)。上述条件只须证成其一。

另一种输入是 [CYCLICPRIMES (2895)](CYCLICPRIMES.md)。保留 $\sqrt{\mathfrak G_{\rm ax}}\le.0981$，远段改在每窗对两根分母求一次均方。只用两族 $([u,v],u,v)$，由循环扩张的零点包含推出所需子域的 GRH。母域零点还须标出子域重数。截取高度 $16384j(j+1)$，除去整除 $30[u,v]$ 的局部项后，所有其它素数的高次幂都能严格消去。这避免了 (1937) 中真立方项单独造成的超支。跨域的均方估计仍缺。

[FIELDMOMENT (2896)–(2905)](FIELDMOMENT.md) 只留共同指标对角行及非零型可能有用的异轴行。若 $\sqrt{\mathfrak G_{\rm ax}}\le.0946$，则每窗 $\sum uv[Z^{\rm prim}_{uv}]_+^2\le.99 X^{\gamma(j)}$ 足够。这里 $\gamma(j)$ 从 $1/3$ 起，$j\ge65536$ 时为 $1/2-(3/4+4/\lg j)/(\lg j-2\lg\lg j)$。还可将大值截成线性价。满足该假设时 (2743a) 的远段部分至多 $.006534135809796$。**这是附加均方假设下的上界。**

### 3.3 一条与 T 等价的独立检验

若要直接对原价 T 下手，只取 §2 两族中 $m$ 为奇数，$(u,v)=(t,1),(1,t)$，$t=1$ 或 $t$ 为整除 $m$ 的素数正次幂。在此子假设下，T 分别等价于 [TOEPLITZ (2668)](TOEPLITZ.md) 的行列式比较、[ANGULAR (2678)](ANGULAR.md) 的有理数乘积比较。两者只读远区间中惰性素数上的单轴分裂位。后者用同一角度重建所有候选的信号，例外角比例至多 $1/(4b^4)$，对数平均误差小于 $18/b^2$。这给出了另一种定位所缺相消的方法，规模远超可行计算，两个比较均未证。与 (2664) 不需合用。

更便于检查一次选权的是 [WITNESS (2690)–(2691)](WITNESS.md)。它在上段子假设中再只取不添 $i$ 的第一族。允许读取两种模 4 剩余类的素数、相应幂次条件及域判别式。首次移位中心为 $256Y^2$，全部底素数 $p>Y$。任意一份有理权若通过每域 $V_E\le1/32$，就能以小于 $.484$ 的误差恢复全部分裂位。已经证明存在通过的公共权，仍缺所得价格至多 1 的上界。在 $b\ge128$ 还可按 [PRIMEBANDS (2714)–(2716)](PRIMEBANDS.md) 只用 $p>255Y$ 的一次素数，误差小于 $.49$。其中用 [POWERCLASS (2706)](POWERCLASS.md) 合并平方项主项。

最后只取 §2 的 $(t,1,1),(t,t,1),(t,1,t)$，$t=1$ 或奇素数正次幂，且均不添 $i$。[MAJORITY (2722)–(2723)](MAJORITY.md) 按各 $t$ 分别取多数，完全去掉判别式及中央校准带，只读 $p>255Y$ 一次素数。移位数至多 $2^{34}b^5Y$。这在位长上仍是指数规模。

## 4. 证明

### 4.1 (2664) 到 (12) 和 (N)

**原历史。** 取任意有限面板，令 $O$ 是 $p\le10^7$ 部分，$V$ 是其余部分。按素数递增同时揭示两轴完整 prime-primary 坐标，$\ell$ 轮到期的是 $q=\ell$ 的标签。用 D-CRIT §§2–4 的扭曲测度 $P_{<\ell}$，令 $\alpha_{V,\ell}$ 为固定较低位后新坏并集在该轮的比例。把每轮视为一个实函数空间，内积和范数取
$$
  \langle U,W\rangle=\sum_\ell\kappa_\ell\,
       \mathbb E_{P_{<\ell}} U_\ell W_\ell,\qquad
        \|U\|^2=\langle U,U\rangle .
$$
这里 $P_{<\ell}$ 由**全部先前新旧目标**共同决定。要证的是 $\|\alpha_V\|^2<1/25$。D-CRIT (12) 在此处可直接用这个量的上界作 $B_V$。不声称 (5) 或 (9) 的某个预定松上界也小于 $1/25$。

若不成立，取累计平方和首次达到 $1/25$ 的完整轮，连同前面诸轮截取 $\alpha=\alpha_V$。令 $F=\alpha/\|\alpha\|$。则 $0\le F\le5,\ \|F\|=1$，且 $\langle F,\alpha\rangle\ge1/5$。为每个新坏点指定一个见证标签，各颗比例之和即 $\alpha$，每项至多其单颗比例。以下所有分组、取小和交叉都在**同一** $F$ 上，先前的轮不重启。

**GRH 在哪里进入。** [SPLIT §§2–4](SPLIT.md) 对奇 $m,\ u,v\mid m$，令 $d=uv\varphi(m),\ c_*=3^{1-1/u}5^{1-1/v}$。两域次数 $d,2d$，根判别式至多 $dc_*,2dc_*$。其 (3) 用这两域的 Dedekind zeta 的零点，给所有实数 $X\ge2$ 上 $X<p\le2X$ 中惰性且 $m\mid M,\ u\mid M/h,\ v\mid M/g$ 的 $\log p$ 总和上界
$$
 \frac1{2d}+\min\left\{\frac{29X}{40d}+\frac92\sqrt X\log(4dc_*),\
             \frac{59X}{100d}+\frac{32}5\sqrt X\log(4dc_*)\right\}.
$$
这里 $u,v$ 按轴，不能先按大小交换指标。符号和中间域只在 [USEFIELDS](USEFIELDS.md) 所列条件下使用，特别是含 $[60,m]$ 的第一族。用于实际付款的是该文逐行所列的分裂、带权筛和素数和估计，含 [LOGSPLIT (1144)](LOGSPLIT.md)。参数选择另用 [MIXPLAN §1](MIXPLAN.md) 所列第一族 $(f,1,1)$，缺一轴时两族 $(qd,q,1),(qd,1,q)$，以及 [QPIN §§1–3](QPIN.md)、[TOPCUT §1](TOPCUT.md) 的两族 $(Cw,C,C)$ 和 $qw\le2^u$ 时的 $(Cqw,C,C)$。这里 $u$ 是相应行给出的截点指数。所有单纯 RH 调用均为第一族 $(1,1,1)$。

**只剩哪两项。** 固定 12_cut 的 $m=0$。在 [MIXPLAN §§1–2](MIXPLAN.md) 的 (2614)–(2617) 中，除明确支付的部分外，内积至多
$$
      \sqrt{\mathfrak G_{\rm ax}}+\sum_{D>1\ {\rm odd}} R^{(0)}_{D,c}.
$$
以下说明这个使用方式。

1. 桥段可放到全段。给定 $e=(r,r')$ 的两个低位，Haar 下两端其余已读位条件独立。记单端的 Haar 条件命中率为 $\eta_{p,e}$。固定短轴后长轴至多一解，故 $D\eta_{p,e}\le D/\max(h/(h,e),g/(g,e))$。[UNIFORM (173)](UNIFORM.md) 给 $\int D\eta_{p,e}\le\Gamma_p$ 和 $\int(D\eta_{p,e})^2\le e\Gamma_p^2$。异对把 Cauchy 与任一端取上确界的估计取小，自对直接平方。D-CRIT (4) 对所读并集给 $I([r,r'])$。按 [AXISCOUPON §2](AXISCOUPON.md) 乘 $\kappa_q/(DD')$ 后正是 (1875)，不同轮正交。这一步也包含完整的零目标线。
2. 远段先用 [ORDSCALE §2.1](ORDSCALE.md) 的 $a_{256}$，然后用 [RESIDUALPRICE (2511)](RESIDUALPRICE.md) 和 [LOGGRID (2522)](LOGGRID.md)。第二步中 $C^6>X$ 的非零目标也在 (2511) 的筛选范围。因而零目标仅在 $C^6>X$ 仍可保留，非零目标仅在 $P^2>MX^{3z}$ 且 $A>2.1X^z$ 仍可保留。前者的均值为 0 或 $1/D$，后者用 [GAPCOVER (2494)](GAPCOVER.md) 的 $2.1/(hg)^{2/3}$。
3. 用 [DUALORDER (2539)–(2544)](DUALORDER.md) 且 (2548) 的 $H^{(0)}=0$，逐颗令 $s=1$。因 $0\le\chi\le1,\ W_p\ge0$，(2541) 的每项至多 $5\kappa_q I(r)\max_i f_i/M$。由 (2505)，$f_0/M=\mathbf1_{C^6>X}/D$，$f_1/M=2.1\mathbf1_{P^2>MX^{3z},A>2.1X^z}/(hg)^{2/3}$。每颗只需其实际类型，故求和不超过 $\mathfrak R_{\rm cut}$。改用 (2660) 时，直接按 [CONE §2.1](CONE.md) 取同一个 $F$ 的三份额，桥段和远段一起计价。

**严格比较。** [PAIDMIX §§2–2.1](PAIDMIX.md) 给前缀、已覆盖的各段和各类平方上界的支撑，按 (2615)–(2616) 用有理权重合并条带选择。令 $D'_c$ 为已付一次项，$B'_c$ 为已付各类合并后的范数上界。对 12_cut 的 $m=0$，
$$
\begin{split}
 D'_c={}&.000369633+.00005277+.0000011+.00000141+2^{-22}+2^{-90}\\
        &+.000652790895+.000192225784+10^{-15}+10^{-24}
                        +L_c+\sum_s\lambda_s d_c(s),\\
 (B'_c)^2={}&\sum_{(d,S,Y)}Y\max_{\nu\in S}
                     \frac{\sum_{d'}v_{d'\nu}}{v_{d\nu}} .
\end{split}
$$
$L_c,d_c(s)$ 用 (2614)–(2615)，$v$ 是 [整数证书](code/receipts/mixplan12_cut.txt) 的各类权。相同 top 先三角后加权 Cauchy，一行若能跨段就使用支撑上最大比值。前缀至 $2^{41}$，高端用 (2613a) 的 $.008146564760$。严格差值按 [独立核验](code/receipts/mixcheck12_cut.txt) 为

|$c$|取 $b'_c$|$10^{18}(.2-D'_c-B'_c-b'_c)$ 下界|
|---|---:|---:|
|00|.113574246484|95350|
|01|.127418168149|531226|
|10|.101267939787|815305|
|11|.108852725096|2279|

核验先判 $.2-D'_c-b'_c>0$，然后平方做有理比较。不要把两项分别上整至 12 位后再判严格性。由 (2664)，$\langle F,\alpha\rangle\le D'_c+B'_c+.101267939787<1/5$，矛盾。于是 $\|\alpha_V\|^2<1/25$。

D-CRIT §9.9 给旧部分 $B_O\le.626804<.64$，该界用 (4) 对全体低位历史有效。由 (12) 的两次 Cauchy 得总费用 $<(.8+.2)^2=1$。D-CRIT (3) 给出同一避点，证得 (N)。

**由 (2743a) 作同一证明。** 上面固定付款中的 $.000192225784$ 可重新分配。(2512) 取 $x_p=0$，于是这一项中的两类只花 $.000057489457350+.000061484$。对每个实际共同指标 $C\le X^{1/4}$，在 (2507) 只用两族 $(C,C,C)$，得 (2745)。固定 $C$ 时全部 $D$ 互异，故其 $I(D)^R$ 矩可用 (2746) 有限积上界，在 $\sum 1/M$ 的权上做一次 Hölder 得 (2747)。对 $X^{1/6}<C\le X^{\beta(j)}$ 求和时，每行的整窗几何比是 (2750) 的 $2^{-\nu}<1$。27 行总费用至多 $.000037002502$。由 (2752) 在同一严格比较中将剩余额度换成 $.101304189611$，得到 (2743a) 的蕴涵。详见 [ENVELOPE §§2–4](ENVELOPE.md)。无需同时假设 (2664)。

### 4.2 后续蕴涵的精确范围

采用 Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 [W 模型](../../wave3/W/A303656-Wave3.tex)。在 $\widehat{\mathbb Z}$ 上取独立 Haar 变量 $\alpha,\beta,U_0,V_0$，令 $T_b(\gamma)$ 在 $p\ne b$ 的 $p^k$ 坐标为 $b^{\gamma\bmod\operatorname{ord}_{p^k} b}$，在 $b$ 坐标为 0。令 $\rho$ 为 $T_3(\alpha)+T_5(\beta)+U_0^2+V_0^2$ 的分布，$f_m(a)=\pi m\rho(a+m\widehat{\mathbb Z}),\ f_\infty=\pi\,d\rho/dH$，$H$ 为 Haar 概率。所有素数共用这两个指数。

* [P1 正向](../../wave3/R4/card.md) 说一次有限零 $f_m(a)=0$ 导致某个未被 2、3 杀死的 parity 上有惰性覆盖，与 (N) 矛盾，故 $\forall m\ge1,\forall a\bmod m,\ f_m(a)>0$，即 LP。
* [A2](../../wave3/R2/card.md) 为 $\{f_\infty=0\}=\bigcup_{m\ge1}\{f_m=0\}$ Haar-a.e.，故 LP 推 $H(f_\infty=0)=0$。引用范围包括原审阅对 smooth orders 文献范围的修正。
* [V](../../wave3/R1/card.md) 给 $\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le H(f_\infty=0)$。由此每个充分大二进区间的比例可任意小。对 $[2,x]$ 逐次对半求和，剩下固定长度的首段除以 $x$ 趋零，得到所述密度。

这里把这三条作为给定输入，见 [dossier §1.2](../../wave4/_seed/01_PROBLEM_DOSSIER.md)。不使用单一 parity 上的反向命题。

## 5. 数值与重放命令

**FINITE COMPUTATION。** [GRH §§5–5.1](GRH.md) 把 $(10^7,4\cdot10^9]$ 的 94,650,316 颗按较大端所在二进窗、六个 top 段列出。第 24 至 30 个完整窗，窗内原价从 $.000275789$ 降到 $.000104805$，两方向跨窗却从 $.000132986$ 升到 $.000621680$（按 $10^{-9}$ 显示）。P211 的 $F$ 还含 $5415470351,8705089891$ 两颗，重核总价至多 $.005181480011638148$。仍用 **(W5) 原余额 $.038818519988250877$**。原价和本报告的 (12) 费用不能混加。

[FOLD §§1–4](FOLD.md)、[FRONT §§5–6](FRONT.md) 对 $(10^7,2^{41}]$ 和 $(10^7,9\cdot2^{40}]$ 分别完整计过 40,157,995,052 和 171,288,382,277 颗。最大的完整计价上端已到 $10\cdot2^{40}$，[FRONT §6.16](FRONT.md) 对 189,627,829,046 颗给原 (336) 的四个平方上界，最大 $.004440209877627$。使用掩码的较长前缀见 [DISJOINT §§7–8](DISJOINT.md)，不必为重放 (2664) 先做较长前缀。进一步只核过人数和保留流的端点不计入上表。

**HEURISTIC。** Phase 0.5 的 [原价模型](GRH.md) 给 (W5) 约 $.01279$，含两方向前缀交叉 $.00566$、尾内 $.00713$，故继续。之后用真实两阶测 [BARE (1609)](BARE.md) 桥段，在 $C\le4095,\ q\le99999989$ 取样得 $.00363345410$，开根约 $.06028$。其中 $101\le q\le99991$ 约占 $92.68\%$。这是一项截断的、比 (1875) 较松的估值。大权重稀有事件、超出截断的素数和远段未受此估计控制。不能将余额减去样本值宣布剩余可用，也不能用批间标准差给无穷尾置信界。见 [GRH §§6、12](GRH.md) 及 [RANGESQUARE §4](RANGESQUARE.md) 的回测。

[GRH §13](GRH.md) 在同一组 1.8576 亿次抽取上换成 [ORDERGRID (2651)](ORDERGRID.md)，$Y=2^{41}$ 最贵的 10 列只用两阶时范数约 $.02913$，加上不超过 4096 的局部方向约 $.00813$。抽样对 (1609) 减 (1875) 的对角差估计偏低，已知低段真差超过全截断样本估值的 5.64 倍。**这只是差额的反例**，不能从它推出整体价格或方向价格的误差倍数。

从仓库根目录执行以下短核验。先检查 fibrekit 和报告转录，再核验已提交的整数证书、同阶分配、局部拆分和形式表的小例。不会启动前缀的长计算。

~~~sh
set -euo pipefail
python3 -I -B analysis/wave4/tools/test_fibrekit.py
cd analysis/persistent/grh-20261223
r=code/receipts
python3 -I -B -S code/statement.py | cmp - "$r/statement.txt"
python3 -I -B -S code/mixplancheck.py 12 cut "$r/mixplan12_cut.txt" | cmp - "$r/mixcheck12_cut.txt"
python3 -I -B -S code/dualorder.py 12 | cmp - "$r/dualorder12.txt"
python3 -I -B -S code/conecheck.py | cmp - "$r/conecheck.txt"
python3 -I -B -S code/jointtrace.py | cmp - "$r/jointtrace.txt"
python3 -I -B -S code/tdet.py | cmp - "$r/tdet.txt"
python3 -I -B -S code/angular.py | cmp - "$r/angular.txt"
python3 -I -B -S code/witness.py | cmp - "$r/witness.txt"
python3 -I -B -S code/powerclass.py | cmp - "$r/powerclass.txt"
python3 -I -B -S code/primebands.py | cmp - "$r/primebands.txt"
python3 -I -B -S code/majority.py | cmp - "$r/majority.txt"
python3 -I -B -S code/rigidity.py | cmp - "$r/rigidity.txt"
python3 -I -B -S code/envelope.py | cmp - "$r/envelope.txt"
python3 -I -B -S code/checkenvelope.py | cmp - "$r/checkenvelope.txt"
python3 -I -B -S code/softmoment.py | cmp - "$r/softmoment.txt"
python3 -I -B -S code/allindices.py | cmp - "$r/allindices.txt"
python3 -I -B -S code/atomround.py | cmp - "$r/atomround.txt"
python3 -I -B -S code/bandmass.py | cmp - "$r/bandmass.txt"
python3 -I -B -S code/thinband.py | cmp - "$r/thinband.txt"
~~~

上游完整生成命令分别见 [GRH §5.1、§12](GRH.md)、[FOLD](FOLD.md)、[FRONT §6.12](FRONT.md)、[PAIDMIX §§6–7](PAIDMIX.md)、[TOPCUT §4](TOPCUT.md)、[MIXPLAN §4](MIXPLAN.md)。使用 Python 3 标准库、C++17，部分程序需 OpenMP 或 GMP。大文件只保留生成说明和 SHA-256，见 [LOG](LOG.md) 和 [收据目录](code/receipts/)。

[FIELDMOMENT §7](FIELDMOMENT.md) 在第 38–42 窗用 $\beta=1/6,\ z=0,\ \gamma=1/3$ 的缩小计数检验。共 147447733437 颗，1658485 个非空行。各窗截断后相对 (2897) 的 $E$ 依次至多 $.113829290,\ .106587452,\ .093092713,\ .079806834,\ .064033785$。第二套整数程序重新读取原始压缩表并核上下界。重放见该节。没有把这五个窗代入 $j\ge256$ 的结论。

## 6. 走不通的路线及原因

1. **从几乎所有素数的大阶跳到加权尾。** [GRH §4](GRH.md) 按 P207 (F9) 的全范围、第一族 $(n,n,1),(n,1,n)$ 的奇模数 GRH，说明 P196 平滑面板上的必要条件已满足。但是即使数量少，共同阶和相同低位方向会在平方中成对累积。P212 从窗号 $2^{10017}$ 开始的长轴界也不控制全部交叉。
2. **逐域、逐表示的分裂误差。** [JOINTTRACE (2229)–(2231)](JOINTTRACE.md) 在其 §1、§§3、5–6 所列真域 GRH 下构造两窗局部替换。改变后双阶仍大于 $p^{.554}$，每个模数、每个有限维复表示的归一化迹，在每颗可任取幂次 $t\ge1$ 并除以 $t$ 后，绝对改变量的逐窗和小于 $X^{.4995}$。但 parity 10 全零目标在改表上就能使真实并集超支。[CONE (2665)](CONE.md) 进一步允许用分配后真实 Gram 矩阵和全部 (1996) 额度，仍失败。故这些迹误差区间和局部计算不能单独补上缺口。**没有证明真正的 GRH 在逻辑上不蕴涵 (2664)**。替换表不来自同一对整数 $3,5$。更精确地，[RIGIDITY (2730)–(2732)](RIGIDITY.md) 只用发生改变的一轴、一个奇素数幂 $t$ 的第一族 $(t,t,1)$ 或 $(t,1,t)$。若保留次数和判别式，要求对称非负整数零点重数和 (2729) 的全部支撑，则改一位迫使无穷多段上双向各有显式常数乘 $\sqrt X/\sqrt{\log X}$ 颗改变。因此无法用 (2231) 规模的远端修补来满足完整公式。这个强唯一性界仍缺一张能独立估价的比较表。
3. **能直接读到改动位置的有限支撑。** [THINBAND (2783)–(2785)](THINBAND.md) 保留上面的同历史超支，且每个实际涉及的域可检验到 $\log(4X_i)$，特别包含 $n=\ell$ 的两个单根域。真实材料按该文 §1 用第一族规范模数、奇根分母和 (2229) 的域清单。允许在两块有限区间增加局部修正，每块总数 $<X_i^{.559}$，对每个固定根分母保留圆分模数之间的重数包含。[RAYTRACE (2820)](RAYTRACE.md) 进一步证明真零点对两个奇根分母和圆分模数同时反演后重数非负，并有 $\varphi([a,b])$ 的整除性。[JOINTBAND (2828)–(2835)](JOINTBAND.md) 在同一张反例表上实现了这些层的共同点列，保留整窗支撑和高度 32 检验的超支。有限支撑使用的点列不属于有限改动的 Euler 乘积，故没有给出真 GRH 或真底数的反例。

   [PAIRRAY (2837)–(2844)](PAIRRAY.md) 找到另一项能排除这张表的必要条件。每处给一组整系数同余，两处合用一个平方长度界。对 $a=3,5$，在 $m=\ell^e,\ \ell\ne a$ 上若满足 (2842) 和有限支撑检验，则这一轴的分裂位必须还原。这里额外只用两族 $(m,1,1)$ 和第一族中该轴为 $\ell$、另一轴为 1 的域。两窗中所需的辅助素数小于 $X_i^{.891}$。[RAMIFIEDPAIR (2876)–(2880)](RAMIFIEDPAIR.md) 还补足 $\ell=a$，保留同样形式的三域假设。用另一底数的同一 Jacobi 和，在模 $a^{k+1}$ 时才保证看全模 $a^k$ 的条件。此条件有效区分了真表，尚不能把真值的聚集程度估到 (2809) 所需的范围。

   [STABLEPAIR (2883)–(2888)](STABLEPAIR.md) 另用该单根域加 $i$ 的第二族和相对谱的非负性。若单轴分裂位错了，该位置对辅助区间的三角权失败率必超过 $.1616$。对两窗例子，每个 $\ell\in\Delta_i$ 所删的各位置均超过 $.983$，整窗全体候选对的失败率却小于 $X_i^{-.4429}$。所以平均估计还要适用于足以支付相应费用的权。
   [HISTORYMATCH (2992)–(2997)](HISTORYMATCH.md) 在每个 $\ell$ 的最高幂统一选辅助位置，同样的两族 $(m,1,1),(m,\ell,1),(m,1,\ell)$ 即够。每行在 (2990) 的加权失败率至多 $.0808$ 时，两个轴的单位即使不同也保留整个历史的真实平方价格。有例外时，(2996) 还计入旧颗对后续轮的影响。仍须独立证明一张可用表的 (2997)。
   [CYCLICGAP (2906)](CYCLICGAP.md) 使 (2890) 在 $\ell\in\Delta_1$ 的对角行所用的全部循环子域都具有相容的非负整数重数，保留真圆分部分。每个分母先免 $X^{.109}$ 颗后，(2898) i 的左边仍大于 $EX^{\sigma/2}$。这里 $E$ 指该式预算。进一步 [ALLFIXED (2912)–(2919)](ALLFIXED.md) 在每个 $\ell\in\Delta_i$ 加入双根域添 $i$ 的**所有子域**，各条混合直线和符号分别有非负重数，仍有 (2906)。新增检查只用两族 $(\ell,1,1),(\ell,\ell,\ell)$。改阶数仍 $<X^{.559}$，连只改比值的位置也计入时改用 $<X^{.614}$。该构造检验的是有限支撑和重数的推理能力，不能作为真 GRH 的反例。

4. **有限筛和外推。** 即便将前缀再翻一倍也不能直接枚举至 $2^{256}$，远段大共同指标的无穷和更无法这样核实。现有估计不足以报告 B 档，也没有 D 档所需的超支证据。

**复核中修正的本分支问题。** [TWOANCHORS (1480)](TWOANCHORS.md) 的辅助参数改为 $\lceil V_0^{9950}\rceil$。[USEFIELDS](USEFIELDS.md) 补齐此前摘录遗漏的继承用域。[DUALORDER (2543a)](DUALORDER.md) 对含对数指数的阶额度给出单边逼近。[ORDERGRID §5](ORDERGRID.md) 的抽样方差改用整数消去，381888 个系数与高精度实现复查。早期核验脚本重名已恢复原文件并分名重放，见 LOG。以上均未更改冻结结果。

## 7. 人工最该先查的三处

1. [SPLIT §§2–4](SPLIT.md) 的 Kummer 次数、两域零点重数与正权误差，以及 [USEFIELDS](USEFIELDS.md) 在含 $[60,m]$ 的调用中是否完全覆盖。
2. [RESIDUALPRICE §3](RESIDUALPRICE.md) 的 (2511) 与 [LOGGRID §4](LOGGRID.md) 的非零型覆盖。核对 $C^6>X$ 且 $10000P^2\le M$ 的端点及 (2537) 与同一切线的合用。再查 [ENVELOPE §§2–4](ENVELOPE.md) 将 $C$ 整除放宽用于人数后恢复准确指标去重，及 (2752) 的预算替换。
3. [MIXPLAN §§1–3](MIXPLAN.md) 的 241 个三角格、支撑跨界、混合方案的 $\lambda_s^2$ 和 [程序](code/mixplancheck.py) 的严格比较，特别检查不同前缀未互借额度。

## 8. 唯一最好的下一步

用 (2842) 的**固定整数底数**两处约束，估计 (2873) 中同一 $q,r$ 上 $D=q^a r$ 的真重数，按 $q^{1-a}$ 加权。先检验多颗素数同时满足时能否控制超出 (2868) 的次数。单域绝对误差的常数改进不能排除 (2665)。

=== RESULT CARD ===
Claim ID: P-GRH-100
Lane / sub-task / target: A / (12) 前缀与未付方向 / N-COND
Headline (one sentence): (12) 可从 (2664) 的真阶门槛 .101267939787 或 (336) 的四列输入分别推出。
Claim type: CONDITIONAL
Polarity: POSITIVE (toward (N))
Exact statement(s): 在下列两条假设下，原 (12) 所有有限新集在全体历史上平方价格 <1/25，从而 (N) 成立。前缀平方价本身 ≤.001387453491079992，无须两条假设。只在第一条假设下有形式表的方法障碍 (338)。另加 (463)–(464)、(473) 仍有相同 $t_c$ 及 (338)。非零型允许 RATIOPRICE §3 的全 $C$ 区间。 另一独立充分条件为 REPORT (2664)。在同一 GRH 加该条件下，(12) 中新并集的实际加权平方和在任意有限面板上小于 1/25，故有 (N)。 在同一逐字 GRH 下可将 (2664) 放宽为 REPORT (2743a)。
Hypotheses / conditions (verbatim): 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。 另需对每个 $c=00,01,10,11$ 和每个整数 $n\ge39$，按 BLEND §1 的 (334)–(335) 对 $2^{39}<p\le2^n$ 的全部惰性素数，存在有理数 $0\le u_{ip}\le\chi_{ip}$ 使 $5L+\sqrt{\sum_q\min\{G_q,M_{0q}+Z'_q+2\sqrt{Z_qB_{0q}}+B_{0q}\}}\le t_c$，按上述顺序取 $\mathbf t=(.1829,.1700,.1608,.1647)$。允许将 (463)–(464) 的类型也置为 0，参数逐行用 KERNELPRICE §1，其中 $j\ge39$ 且 $D>300001$。还可同时取 RATIOPRICE §1 中 $\lfloor\lg D\rfloor\ge128$ 且每个 $(D,t)$ 组满足 (473) 的任一额外集合，置相应标志为 0。 对这一替代版只取前述逐字 GRH，另要求对 p≡3 mod 4 的全部素数，按 REPORT §3.1.1 逐项定义的 $\sqrt{\mathfrak G_{\rm ax}}+\mathfrak R_{\rm cut}\le.101267939787$，即 (1875) 在 $(2^{41},2^{256}]$ 全部有序对的和开根，加 (2493) 在 $p>2^{256}$ 的非负单和。无需同时假设 (336)。 放宽版只另需 (2743a)，即 √G_ax+R_cut−5∑_{p>2^256}κ_q I(r)L_j(C)/M≤.101304189611，L_j(C)=C·1_{X^{1/6}<C≤X^{β(j)}}，β(j) 取 1/6 与 ENVELOPE §3 第五列除以 10^5 的所有 J≤j 值之最大者。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 D-CRIT §§2–4、10、P208 及 P-NTAIL-360，P-GRH-03、13、25、30、43、47、55、65、81、85、89、91–98。 替代版另用 P-GRH-126 (2493)、(2511)–(2512)、(2522)、(2541)、(2617)，P-GRH-32 (2613a)，P-GRH-127 FRONT §6.12。 P-GRH-126 (2744)–(2752)。
Proof location (section numbers of this report): BLEND.md §§1–4，KERNELPRICE.md §§1–5，RATIOPRICE.md §§1–4。 REPORT.md §§3.1–4.1，旧 (336) 的详细链见 DETAILS.md §§3.2、4.1。 REPORT §3.1.2、§4.1 及 ENVELOPE §§1–4。
Most fragile step: 先固定同一实际目标和全体历史，逐轮取两种上界的较小值。前缀的分组上界可以重叠，平方总价只能用一次。
Numerical checks done (what, code location, result): code/orient.py、code/blend.py，9581 轮 2118791260 颗的 G 分子一致，前缀 10575634156 颗四种 parity 全部通过 (337) 与本表 $t_c$ 的比较。code/kernelprice.py 核 32 行乘积，kernelcheck.py 核 10208 个主子式和 10438 个共同阶项。ratioprice.py 核 333 个阶比窗与 42 个端点。 code/mixplancheck.py 12 cut 核四列四种方案，m=0 的最小严格余量 ≥2279·10^-18。 envelope.py 及 checkenvelope.py 复核 27 行有效起点及另外 3 行临界参数。
What this does NOT show: (336) 尚未在全部真素数上证明。(338) 只涉及形式底数，不能推出 GRH 对真底数不蕴涵 (336)。 (2664) 的两项没有完成上界，不能推出 T。
Inputs still missing for the target: 证明 $\mathbf S_{\rm GRH}(\mathbf t)$ 或给出更强的目标费用估计。 替代版缺 (2664)，或可改证 (2660)。 可改证 (2743a)。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对未付共同指标和方向控制联合分裂的加权和，特别检查大 C 上多重同向集中。
=== END CARD ===
