# 按共同阶合并跨窗的首次命中，再向超额收一次价

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 一个只用真实阶的充分条件（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)、原 schedule C、固定 parity、每颗一次指定的目标和贯穿新旧素数的同一份历史。沿用 [BARE (1608)](BARE.md)，特别是
$$
 \begin{gathered}
 M=(p-1)/2,\quad h=\operatorname{ord}_p 9,\quad g=\operatorname{ord}_p25,
 \quad D=[h,g],\quad q=P^+(D),\quad Q=q^a,\quad a=v_q(D),\quad r=D/Q,\\
 u=M/h,\quad v=M/g,\quad c=(u,v)=M/D,\quad m=[u,v],\quad
 k=m/c=D/(h,g),\quad P=uv=c^2 k .
 \end{gathered}
$$
有限段 $2^{41}<p\le 2^{256}$ 仍取 [AXISCOUPON (1875)](AXISCOUPON.md) 的 $\mathfrak G_{\rm ax}$。无穷段在整数 $j\ge256$，$X=2^j$，只计下列集合 $\mathcal P$，
$$
   X<p\le 2X,\quad p\equiv 3\bmod4\text{ 的素数},\qquad
              c^6>X\quad\text{或}\quad 10000P^2>M .                  \tag{1988}
$$
如 (1611) 前所述，这些都满足 $P^3>M$。无穷段中不属该集合的标签已在 (1612) 中计费。取 (1608) 的 $\Gamma_p,\kappa_q,I$，定义
$$
 \begin{split}
 \gamma_p&=\min\{\Gamma_p,\ \max(1,2.1(k^2/D)^{1/3})\},\\
 b_p&=a_D\gamma_p,\qquad a_D=5\kappa_q I(r)/D,\\
 U_p&=\frac{10}{X}\left(\frac{u^2+v^2}{Xj^3}+\frac{G(u,v)}{200j^5}\right),
   \qquad G\ \text{取自 (1939)}.
 \end{split}                                                          \tag{1989}
$$
$U_p$ 只在取 $z>0$ 时需要计算。下文 $H(D)$ 是正实数，定义见 §2，与长轴长度无关。对每个奇数 $D>1$，每一处下标 $p:D$ **同时取** $\mathcal P$ 全部窗中共同阶等于 $D$ 的素数。每组有限，因为 $p\mid9^D-1$。给定全局的实数 $s,z\ge0$，置
$$
 \begin{split}
   R_D(s,z)&=\max_{y\ge0}\left\{\sum_{p:D}\min\{(b_p-zU_p)_+,y\Gamma_p\}
                                -ys H(D)\right\},\\
   u_0&=\frac{55}{4\cdot255^2}+\frac1{20\cdot255}.
 \end{split}                                                          \tag{1990}
$$
这是显式分段线性式，只须试 $y=0$ 和每颗的 $(b_p-zU_p)_+/\Gamma_p$。无穷和按非负有限部分和的上确界定义。

**定理。** 在开头逐字 GRH 下，下列算术命题蕴涵原 (12)，故由既有蕴涵得 (N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论，
$$
 \boxed{\quad\exists s,z\ge0,\qquad
   \sqrt{\mathfrak G_{\rm ax}}+.003376s+u_0z+
                        \sum_D R_D(s,z)\le .0943 .\quad}             \tag{1991}
$$
例如 $(s,z)=(1,0)$ 时只须 $\sqrt{\mathfrak G_{\rm ax}}+\sum R_D(1,0)\le .09092$，$(1,1)$ 时对应右端可取 $.09051$。第一例实际上只有每个共同阶的加权**超额**需要估计，
$$
 \frac79 a_D\left(\sum_{p:D}\Gamma_p-sH(D)\right)_+
 \le R_D(s,0)\le a_D\left(\sum_{p:D}\Gamma_p-sH(D)\right)_+.        \tag{1992}
$$
取 $s=z=0$ 则由 (1877) 已可推出 (1991)。更重要的是 [ROWCLIP (1940)](ROWCLIP.md) 也能推出这里**两例**所需的不等式，见 §4。没有证明 (1991)，也未反推 T。

**GRH 使用清单。** (1612) 继承 [BARE §2.3](BARE.md) 的两族 $(m_a,Ca,Ca)$ 或第一族 $([60,m_a],Ca,Ca)$，$a,m_a$ 按 EXACTSIEVE 的真指标项；$a_{256}$ 取 PLAINPOWER (1526) 的 $a$，用两族 $(C,C,C),(Ca,C,C)$ 和第一族 $([60,Ca],C,C)$。较高幂、虚质量与补偿用第一族 $(1,1,1)$。§2 只在 (370)、(648) 所引 (121) 用第一族 $(1,1,1)$。§3 的 $z>0$ 以及 §4 的全部 $U_p$ 价格，在 (1943) 用两族 $([d,e],d,e)$ 的 (1144)，$d\mid u,e\mid v$ 可为 1。其余代数和正权估计均不用零点信息。

## 2. 每个阶上的总额与平方价

给非负函数 $W$ 定义
$$
 \mathcal E(W)=\sum_{\substack{D,D'>1\ \text{奇}\\ q=q'}}
       \frac{\kappa_q I([r,r'])W(D) W(D')}{QQ'[r,r']} .              \tag{1993}
$$
这是 (G2) 原式。由 (1878) 的非负展开或 [ORDCAP §§1–2](ORDCAP.md) 的 $T$ 表示，开根后可用三角不等式。无穷和由有限截断递增。这里对所有奇数取价，包括从未出现的阶。

### 2.1 依 $D$ 的部分

以下有序对分别表示下限的指数和增量的指数，
$$
 \mathcal A=\{(216,0),(352,0)\}
   \cup\{(416+64i,2i):0\le i\le9\}
   \cup\{(1088+128i,22+3i):0\le i\le7\}.
$$
$\mathcal B$ 取 [caprange.txt](code/receipts/caprange.txt) 从 $l=2048$ 到 $65536$ 的 29 行，$h_l$ 为第二列。置
$$
 \begin{split}
 H_0(D)&=\sum_{(l,e)\in\mathcal A} 2^e\mathbf1_{D\ge2^l},\\
 H_1(D)&=\sum_{l\in\mathcal B}2^{\lfloor h_l/2\rfloor-20}\mathbf1_{D\ge2^l}
      +2^{58+\sqrt{\lg D\lg\lg D}/2}\mathbf1_{D\ge2^{65536}}.
 \end{split}                                                          \tag{1994}
$$
由 ORDCAP §6 (853) 方法 2，取 $u=32$，[平方表](code/receipts/couple2_32.csv) 末片含 (850) 的尾价（在读表后另加），聚合成 35 片。每片开根向上到 $2^{-176}$，用平方和再开根向上到 $2^{-176}$，各 $l$ 向上到 $10^{-18}$，与 [原表](code/receipts/couple2_32.txt) 的 20 项逐个比对后再乘增量相加。由 (851) 的末两项同时放大 $2^8$ 得第二个数，
$$
       \sqrt{\mathcal E(H_0)}\le .003286315050336707,\qquad
       \sqrt{\mathcal E(H_1)}\le117/2^{22}.                           \tag{1995}
$$

### 2.2 依 top 的部分

另取以下只涉及奇素数的有限和积，
$$
 \begin{gathered}
    L_q=\prod_{3\le t<q}\left(1+ I(t)\frac{3t-1}{(t-1)^2}\right),
       \qquad Z_q=1+\sum_{3\le t\le q}t^{-1},\\
    H_2(D)=\frac{Q}{2^{14}a(a+1)Z_q\sqrt{q\kappa_q L_q}},
       \qquad H(D)=H_0(D)+H_1(D)+H_2(D).
 \end{gathered}                                                       \tag{1996}
$$
对固定 $q$，(1993) 下方两端的 $r,r'$ 全部放开，余因子的和恰为 $L_q$，因为最大指数 $i\ge1$ 的有序选法有 $2i+1$，$\sum_{i\ge1}(2i+1)t^{-i}=(3t-1)/(t-1)^2$。两端 $\sum_{a\ge1}1/(a(a+1))=1$。把 $Z_q$ 看作以 $1/q$ 递增的右端点，用 $x^{-2}$ 积分，
$$
     \mathcal E(H_2)=2^{-28}\sum_{q\ge3}\frac1{q Z_q^2}\le 2^{-28},
     \qquad\sqrt{\mathcal E(H)}\le .003375245180341590<.003376 .      \tag{1997}
$$
此计算没有用 Mertens 估计，也没有把 (853) 的尾和比较用于非单调的 $H_2$。

所以 $D\ge 2^{216}$ 时至少有一单位，$D\ge2^{352}$ 时至少有两单位。$D\ge2^{800}$ 时 $H(D)\ge4\lg D$，到 $2^{65536}$ 的逐段右端检查见 §5，更高时取 $t=\lg D\ge65536$，$t\ge4\lg t$ 即可。例如，对这样的一个 $D$，只在满足 $D\ge X^{1/4}$ 的窗中每窗选至多一颗 $\Gamma_p=1$ 的素数，能把这些同时全付。其余命中仍要看总额。

## 3. 分配和证明

由 [UNIFORM (173)](UNIFORM.md) 在 $d=1$ 的投影，或 [AXISCOUPON §2](AXISCOUPON.md)，$D\mu_p\le\Gamma_p$。与 (1611) 取小得 $5\kappa_q I(r)\mu_p\le b_p$。因此首次越线时对上界为 5 的同一非负单位检验函数，单颗内积可用 $b_p$。另有
$$
          7\Gamma_p/9\le\gamma_p\le\Gamma_p .                         \tag{1998}
$$
$\Gamma_p=1$ 时直接成立，其余时令 $w=(k^2/D)^{1/3}$，有 $\Gamma_p\le41w/16+1/16$，而 $(41/16)/2.1+1/16\le9/7$。取小不会破坏该界。

固定 $D$，记 $d_p=(b_p-zU_p)_+$。式 (1990) 正是下式最小值，
$$
 \min\left\{\sum_{p:D}(1-v_p)d_p:
               0\le v_p\le1,\ \sum_{p:D}v_p\Gamma_p\le sH(D)\right\}.
                                                                        \tag{1999}
$$
对任意 $y\ge0$，有 $\min(d_p,y\Gamma_p)\le(1-v_p)d_p+v_p y\Gamma_p$。反向按 $d_p/\Gamma_p$ 降序用完额度或付完所有颗，最后一颗可付一部分。若全付取 $y=0$，否则取第一颗未付完的比值，逐项及额度项均取等，包括并列和空组情形。由 (1998) 和 (1999) 得 (1992)。

在任一有限面板上限制上述分配，实际目标取 $v_p$ 份。两投影用 (173) 和共同历史的上界，照 [ORDCAP (846)](ORDCAP.md) 的证明，所取份额的平方价至多 $\mathcal E(sH)$。实份额可直接代入有限和，或从下方有理逼近。剩余份额总价至多 $\sum R_D(s,z)+z\sum U_p$，由 [ROWCLIP (1942)–(1944)](ROWCLIP.md) 末项至多 $zu_0$。有限段按 (1875) 收取。合并 (1991)、(1997)，用 (1612) 的严格额度 $.094337679105>.0943$ 排除第一次达到 $1/25$ 的整轮。这证明 §1。

## 4. 与逐窗行上界的关系

**加强的价格。** 取完整的 (1940) 和 §1 的 GRH，则有
$$
  \sum_{\mathcal P}(b_p-U_p)_+\le .000463154562624,\qquad
  \sum_{\mathcal P} b_p\le .000870690125869 .                         \tag{2000}
$$
故不扣 $H$ 已足以得到 (1991) 及其两例。以下证明只用 (1940) 的第二部分。没有用共同阶至多出现一次之类的假设。

固定 $j$。沿用 [ROWCLIP (1938)–(1939)](ROWCLIP.md) 的全部有序约数行以及 $N,B,f,l,R$。实际计费时，$n$ 只指 $\mathcal P$ 中真实指标恰为 $(u,v)$ 的颗数，故 $n\le N$。因为 (1989) 仍取了 $t$ 和 (1611) 的较小值，(1941) 中 $5\kappa_q I(r)\mu_p$ 的两条上界都可用于 $b_p$，
$$
  b_p\le28 X^{-6/7}c^{6/7}+80 X^{-25/21}P^{2/3},
        \qquad (b_p-U_p)_+\le10R/X .                                \tag{2001}
$$
每行先给至多 $f$ 颗按第一式付款，(1945)–(1946) 合计 $7j^2 X^{-38/175}+120j X^{-13/105}$。再给至多 $2B$ 个单位按中心价付款，可分数。其余待付颗数为
$$
   e=(n-f-2B)_+,\qquad e\le l,\qquad e\le l^2 .                     \tag{2002}
$$
关键是 $w=n-f$ 为整数。当 $e>0$ 时 $w\ge1$，故 $(w-B)^2-(w-2B)=(B-(w-1))^2+w-1\ge0$。这里不用把所有 $N$ 取成真实值。

### 4.1 向实颗分配中心

令 $J(t)=t/\varphi(t), H_*=(X/2)^{1/3}$。先证
$$
                          \sum c B\le4X^{5/6}/j .                   \tag{2003}
$$
由 $P=c^2 k> H_*$，$m=ck$，固定 $c,k$ 的有序选法数为 $2^{\omega(k)}$。在 $m\le2^{\lfloor2j/5\rfloor}$ 的部分，照 [SPLITVARIANCE (1922)](SPLITVARIANCE.md) 取恰好 $c$ 的一次幂得
$$
      \frac{4X}{5j}\sum_k\frac{2^{\omega(k)}J(k)}{k^2}
                 \sum_{c>\sqrt{H_*/k}}\frac{J(c)}{c^2}.
$$
内和在下限 $y>0$ 时用 $2.592/y$（$\sum_{c\le t}J(c)\le1.296t$ 的分部求和）；$y\ge4096$ 用 [NEARDEGREE (1729)](NEARDEGREE.md) 的无穷尾，得
$1.296(1/2+(1+\tfrac12\log y+\tfrac14)/y)/y<.66/y$。由 (1923) 把 $k^{-10/7}$ 换成更小的 $k^{-3/2}$，系数不超过
$.8\cdot2^{1/6}(.66\cdot4.6+2.592\cdot.015)<2.762$。
大端 $m>X^{2/5}/2$ 用 $cB=5X/(4m^2)$，每个 $m$ 至多 $\tau_3(m)$ 行。乘 $(2m/X^{2/5})^{3/4}$ 并用 $\sum_{m\ \rm odd}\tau_3(m)m^{-5/4}\le27$，得 $57 X^{7/10}$。合并即 (2003)，因 $j X^{-2/15}$ 在本范围逐窗递减。

设中心实际份额为 $\alpha_p\in[0,1]$，每行 $\sum\alpha_p\le2B$。在 (2001) 第一式的第一项放大**以前**用 $5\kappa_q I(r)/D$，则
$$
 \sum_{\mathcal P_j}\frac{\alpha_p}D\le\frac4X\sum cB\le16X^{-1/6}/j,
 \qquad
 \sum_{\mathcal P_j}\frac{\alpha_p I(D)^{14}}D
       \le X\sum_{D\ \rm odd}\frac{I(D)^{14}}{D^2}<2^{77}X .         \tag{2004}
$$
固定 $D$ 至多 $X/D$ 个真实 $c$，这也是中心要按实颗分配的原因。末式用 [JOINTCASH §2](JOINTCASH.md) 从 3 开始的 Euler 积 $\prod_{t\ge3}(1+I(t)^{14}/(t^2-1))$，计算到 $2^{17}$ 后乘 $8/7$，**撤去**该文的 $1025/4096$。用 $\kappa_q I(r)\le I(D)/2+18$ 及 Hölder，第二项用 (1921) 和 $2B$，得到全部中心价
$$
   \frac52 2^{77/14}(16/j)^{13/14}X^{-1/12}
         +90(16/j)X^{-1/6}+2240X^{-4/21}.                           \tag{2005}
$$

### 4.2 两列取相同的单位费用

按 (1940) 选中平方列和一次列的行记为 $\mathcal Q,\mathcal L$，平局任取。置
$$
   A=\sum_{\mathcal Q} P l^2,\qquad
   A'=\sum_{\mathcal L}2^{\lceil j/3\rceil}R l,\qquad A+A'\le X^{5/4}.
$$
对平方列取 $\lambda=X^{-10/21}$。由 (2002)，
$$
  c^{6/7} e\le\lambda P l^2+
   \mathbf1_{c^{8/7}k<1/\lambda}\frac{c^{-2/7}}{4\lambda k} .          \tag{2006}
$$
指示项为零时用 $e\le l^2$，否则用 $e\le l$ 完全平方。对奇 $c\le T$，有 $\sum c^{-2/7}\le T^{5/7}$，因 $T\ge1$ 时上界为 $1+7(T^{5/7}-1)/10$，$T<1$ 时和为空。取 $T=(1/(\lambda k))^{7/8}$，余和至多
$$
 \frac{\lambda^{-13/8}}4\sum_{k\ \rm odd}\frac{2^{\omega(k)}}{k^{13/8}}
        \le .55\lambda^{-13/8}.
$$
Euler 因子 $1+2/(t^{13/8}-1)$，到 $2^{14}$ 的积小于 $2.17$，余积对数至多 $2.01(8/5)2^{-70/8}$，故和小于 $2.2$。一次列对余额用 (2001) 右式，全部一次列及平方列第一项的合价至多
$$
    X^{-4/3}(28 A+10 A')+28\cdot .55 X^{-1/12}
         \le 28\cdot1.55 X^{-1/12}.                                 \tag{2007}
$$
平方列第二项再按 $P\le X^{5/8}$ 用 Cauchy，其余用 $e\le l^2$。同 (1919)，
$$
 \sum_{\mathcal Q}P^{2/3} e\le
       \sqrt{A\cdot j X^{5/6}}+A X^{-5/24}
            \le(\sqrt j+1) X^{25/24} .
$$
故该项价格至多 $80(\sqrt j+1)X^{-25/168}$。合并 (2005)、(2007)、本项及 (1946) 共七项。把负的 $j$ 幂固定在 256，正幂 $j^\nu$ 用几何比 $(257/256)^\nu$（平方根项也可取 $\nu=1$）。从 256 起求和给 (2000) 第一式，再加 (1944) 给第二式。与有限段 $.09$ 相加时两个例子均严格足够。

## 5. 数值核查

在本目录重放，输入及生成方法另见 ORDCAP §§5–6、CAPRANGE 和 JOINTCASH。所有上整用整数根或有理数。

~~~sh
python3 -I -B -S code/ordtrim.py | cmp - code/receipts/ordtrim.txt
~~~

[收据](code/receipts/ordtrim.txt) 中的七项依 (2005)、(2007)、平方次项、(1946) 的顺序，逐项上整与总和上整独立进行。另核对 65450 组 (2002)、(2006) 归一化后的比较，8640 组 (1999) 与直接枚举折点，以及 $q\le1000$ 的 (1997) 部分和。没有在 $j\ge256$ 数过真实素数，也没有把这些代数核对当作 (1991) 的实测。

## 6. 已用的 GRH 计数为什么还不够（P-GRH-142 续，CONDITIONAL）

沿用 [ORDERBINS §1](ORDERBINS.md)、[EMPIRICAL (1889)–(1892)](EMPIRICAL.md) 的同一张改表。这里只看第 1 窗中改动过的 $E_1$，按该窗改后两个阶计算 (1988)–(1990)，其余素数不计。记 $X=X_1,\ V=V_1,\ Y=X^{.545},\ K_*=\lceil V_0^{5000}\rceil$。$K_*$ 是先行 top 的个数。则在开头的 GRH **仅施于真域**的条件下可同时有
$$
 \boxed{\begin{gathered}
      \Gamma_p=1\quad(p\in E_1),\qquad \sum_{p\in E_1}D^{-1}<V_0^{-800},\\
      \inf_{s,z\ge0}\left(.003376s+u_0z+\sum_D R_D(s,z)\right)
                                           >\exp(V_0^{4900}).
 \end{gathered}}                                                    \tag{2008}
$$
特别是这笔余价在**全部权都为 1** 时已不能由所保留的估计排除。对于任意扩表可用 (1990) 的单调性。(2008) 的第二行没有借用改表上的历史或改变 GRH 的内容。

### 6.1 每组比可用额度大多少

按 (1882)，每颗有 $M=\ell F$，$X^{.455}<\ell\le(1+10^{-6})X^{.455}$。$A,B$ 是两真指标，全窗各自不变且不超过 $V^{100}$。写 $c_*=(A,B)$。改后
$$
  u=\ell A,\quad v=\ell B,\quad c=\ell c_*,\qquad
  D=F/c_*,\quad X^{.544}<D\le Y,\quad k=AB/c_*^2 .
$$
于是 $c^6>X,\ 16k^2\le D$，(1989) 有 $\Gamma_p=\gamma_p=1$。均匀质量仍用 (1892)。较小量级的比较均由 ORDERBINS §1.1 的 $V^{10^{10}}<\exp(V^{.001})$ 及 $\log V>2^{1999}$ 得到，特别 $4 V^{1000}<X^{.000001}$。

每个非空 $D$ 组只有一份，恰有
$$
   n_q=\lfloor q/V^{1000}\rfloor\ge q/(2V^{1000}),\qquad
        q>X^{.0452},\qquad Q=q .
$$
$r$ 同时被全部 $K_*$ 个不同先行 top 整除，都大于 31，故 $I(r)\ge2^{K_*}$。对 $t=\lg D>2^{80}$，$(\lg t)/t<10^{-12}$。由收据 (1994) 所有离散增量合计小于 $2^{573}$，故
$$
 H_0(D)+H_1(D)\le 2^{.000003t}<\sqrt q,\qquad H_2(D)\le\sqrt q .
$$
对 $s\le X^{.022}$ 得
$$
                 sH(D)/n_q\le4 V^{1000} X^{.022}q^{-1/2}
                                      < X^{-.0005} .                \tag{2009}
$$

### 6.2 一次式中的减项

在 $G$ 的每个 $d\mid u,e\mid v$ 上，若 $\ell\nmid de$ 则 $de\le AB$；否则 $\sqrt X/[d,e]\le X^{.045}$。由 (514) 至多 $X^{.00002}$ 项，且 $u,v\le X^{.455001}$。因此
$$
       U_p\le X^{-.954},\qquad z U_p/a_D<X^{-.0005}
                    \quad(0\le z\le X^{.400}) .                      \tag{2010}
$$
用了 $a_D\ge5/Y$。在 (2009)–(2010) 的范围，令 (1990) 的 $y=(1-X^{-.0005})a_D$，得
$$
    \sum_D R_D(s,z)\ge (1-X^{-.0005})^2\,
                 \frac{5\cdot 2^{K_*}|E_1|}{Y}
               \ge(3/4)^2\,\frac{5\cdot2^{K_*}}{2 V^{1000}} .
$$
此量大于 $\exp(V_0^{4900})$，因为 $\log V\le1000001\log V_0$ 且 $K_*\ge V_0^{5000}$。范围之外，仅两个参数的价格已大于 $X^{.022}/3000$，仍然足够。各下界在参数上一致，得到 (2008)。这也指出了低窗实测的局限，[CENSUS §4](CENSUS.md) 中 $\Gamma>1$ 的项主导实测余价，改表里同阶重数本身即可成为全部障碍。

**使用点与边界。** 本节取 EMPIRICAL 的存在结论。构造位置用 ORDERBINS §§1、4 的两族 $(m,1,1)$、第一族 $(1,1,1),(b,1,1)$、两族 $(m,i,i)$（$i\mid t$），以及两族 $(K,s,1),([K,\nu],\nu,1)$ 与交换根分母的形式，参数按 (1881)–(1888)。全次数和混合检验用 EMPIRICAL §§4–5 的两族 $(eb,i,i)$（$i\mid b$）、$(m,i,i)$（$i\mid t$）；保留的分裂及留数区间用该文两真族 $(m,u,v)$ 和第一族 $([60,m],u,v)$，范围照 (1900)–(1905)。本节没有在改后再调用这些 zeta 估计。改表舍弃了 $p\mid9^{F/A}-1$、$p\mid25^{F/B}-1$ 的实际要求，亦未保留原函数方程。结论是 (1891)、(261) 及 EMPIRICAL §5 所保留的那些数值条件不足以证明 (1991)。它**没有**给出 GRH 本身与 (1991) 的逻辑独立性或真底数上的障碍下界。

**核查。** 在本目录重放。除有理指数和 (1994) 的增量外，对 EMPIRICAL §8 的 36 个缩小位置核两阶、改后 $\Gamma$ 及 504 个约数对的分支。没有把缩小参数的指标大小当作 (1882) 的输入。

~~~sh
python3 -I -B -S code/trimbarrier.py | cmp - code/receipts/trimbarrier.txt
~~~
