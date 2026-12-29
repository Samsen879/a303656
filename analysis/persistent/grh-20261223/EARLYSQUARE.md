# 从共同低位的平均平方和取回一重对数

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 命题及预算（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用原 schedule C、原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 和真实新旧共同历史，每颗一次固定目标，任一 parity。用 [BARE (1608)–(1609)](BARE.md) 的有限段 $\mathfrak G$，起点 $2^{41}$、终点 $2^{256}$ 均不改。下文给出**直接到 (12)** 的另一条路，不经 (1610) 的无穷和。按 [MARGINAL §1](MARGINAL.md) 的早期轮次计价，加入零目标的轴向信息和一次 Hölder 插值。以下比较没有用新文献输入。

每个整数 $j\ge256$，用 $X=2^j,\ V=\log X$，自然对数。素数限 $X<p\le2X,\ p\equiv3\bmod4$，置
$$
 \begin{gathered}
 h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,\quad H=hg,
 \quad D=[h,g],\quad n=(h,g),\quad k=D/n,\quad M=(p-1)/2,\quad C=M/D,\\
 q=P^+(D),\qquad r=D/q^{v_q(D)},\qquad N=(n,r),\qquad
 \mathcal P_j=\{p:H^3<M^5\},\quad \mathcal C_j=\{p:C^6>X\}\subseteq\mathcal P_j .
                                                                          \tag{1680}
 \end{gathered}
$$
确有 $C^6>X\Rightarrow H\le D^2=M^2/C^2<M^{5/3}$。$\ell$ 取奇素数，$N_{<\ell}$ 是 $N$ 中素底小于 $\ell$ 的完整幂之积。$I(A)$ 对奇数只乘不同素数，$\ell\le31$ 取 $4/3$，$\ell>31$ 取 2。记 $c_\ell=8/9$ 对 $\ell\le31$、其余为 1，定义
$$
 \begin{split}
 L_j&=\sum_{p\in\mathcal P_j}1/\sqrt H,\\
 E_{j,\ell}&=\sum_{\substack{p,p'\in\mathcal C_j\\ \ell\mid(N,N')}}
         \frac{I([N_{<\ell},N'_{<\ell}]) (N_{<\ell},N'_{<\ell})}
                   {\sqrt{H H'}},\\
 Z_j&=\left(1.071\sum_\ell c_\ell^{8/5} E_{j,\ell}^{4/5}\right)^{5/8},
       \qquad U_j=\frac{208 L_j+250 Z_j}{645}.                         \tag{1681}
 \end{split}
$$
二重和取有序对，含对角。这里的早期轮次 $\ell$ 可以服务于**不同**的最终 $q,q'$。测试只读真阶，不必算离散对数、方向、目标或历史。

**定理。** 开头的 GRH 加上下面一个算术条件即可推出原 (12)、(N)、LP，再加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论：
$$
   \boxed{\qquad
       \mathfrak G+115\sum_{j\ge256} V^2 U_j^2\le .00849 .\qquad}           \tag{1682}
$$
较强的逐窗条件为
$$
        \mathfrak G\le.0081,\qquad U_j\le 1/(50 V^2)\quad(j\ge256).
                                                                         \tag{1683}
$$
再给一条便于单个约数估计的充分条件。除 $\mathfrak G\le.0081$ 外，逐窗只要
$$
 \boxed{\quad
  L_j\le\frac1{50V^2},\qquad
  \varphi(a)\sum_{\substack{p\in\mathcal C_j\\a\mid N}}\frac1{\sqrt H}
                \le\frac1{50V^2}\quad
    (a>1\text{ 奇},\ P^+(a)\Vert a).\quad}                             \tag{1684}
$$
小于最大素因子的素数幂没有截在一次。与 [LOGCASH (1658)、(1664)](LOGCASH.md) 相比，(1684) 降了一重对数，$a>1$ 只查共同指标大的素数，但要读更长约数，不再要求 $a^2\le n$。这里既不声称两个逐格条件互相蕴涵，也不建议把每个 $a$ 的最大值当必要条件。有单颗特别大时仍可用 (1682) 计总量。三个算术输入均未证。

**GRH 使用。** 如 [BARE §2.3](BARE.md)、[FIRSTCAP §1](FIRSTCAP.md)，真指标项用两族 $(m_b,Cb,Cb)$ 及第一族 $([60,m_b],Cb,Cb)$，其中 $b,m_b$ 按 EXACTSIEVE 的 $a,m_a$。$a_{256}$ 用两族 $(C,C,C),(Cb,C,C)$，第一族 $([60,Cb],C,C)$，其中 $b$ 按 PLAINPOWER (1526)。虚质量、高幂及补偿用第一族 $(1,1,1)$。下面对剩余项的全部处理不用 GRH。

## 2. 局部直线及不能删去的因子

### 2.1 零目标的投影

在假想的 (12) 首次越线轮 $q_*$ 及以前，记 $P$ 为整个真实历史，$\alpha_\ell$ 为第 $\ell$ 轮实际新旧并集在给定低位后的比例。按 [SPENT (933)](SPENT.md)，
$$
     0\le\alpha_\ell\le1,\quad \nu_\ell^2=\mathbf E_P\alpha_\ell^2,\quad
                         \sum_{\ell<q_*}\nu_\ell^2\le1 .
$$
只用 $q\le q_*$ 的素数。实际零目标无解可丢去，有解时
$f_p=D\,\mathbf1_{\{\text{命中}\}}$ 在均匀全环面上均值为 1。因为乘法群中两底数生成的群阶为 $D$，可解零条件是模 $D$ 的一个原始仿射线性同余式，其两个系数的加法阶分别为 $h,g$。给定两个坐标模 $A\mid D$，其均匀条件均值 $f_{p,A}$ 是 $A$ 乘该同余式模 $A$ 的指示函数。即使上层位数补齐，也有每低位解恰好等多的提升。

固定 $\ell\mid N$，置 $A=r_{<\ell},\ R=N_{<\ell},\ b=A/R$。对另一颗也有 $\ell\mid N'$，取同样的带撇记号。关键是
$$
 \begin{split}
 \mathbf E_P f_{p,A}&\le I(R)I(b),\\
 \mathbf E_P f_{p,A}f_{p',A'}&
       \le I([R,R'])(R,R')\,\sqrt{bb'I(b)I(b')}.                    \tag{1685}
 \end{split}
$$
第一式来自 [D-CRIT (4)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 和 $I(A)\le I(R)I(b)$。第二式先用 (4) 对支撑并付 $I([A,A'])$。余下在均匀分布下按 CRT 逐素数比较。

### 2.2 两颗在一个素底的比较

取 $t<\ell$，$u=v_t(A),\ x=v_t(R),\ z=u-x$，另有 $u',x',z'$。模 $t^u$ 的两系数的 $t$ 赋值截在 $u$ 后为 0 和 $z$，次序可交换。两线均匀内积至多
$$
       t^\xi,\qquad
       \xi=\min\{u,u',v_t(\alpha\beta'-\alpha'\beta)\}
           \le\min(x,x')+(z+z')/2 .                                \tag{1686}
$$
这里 $(\alpha,\beta)$ 是线系数，不是轮次比例。某个 $u=0$ 时取 $\xi=0$。否则先投影到共同幂 $t^{\min(u,u')}$，较高位取均匀。第一行有单位系数，可解出一个变量，代入第二行后剩一个线性同余，解数至多 $t^\xi$。每条线归一后恰得这个内积上界。若 $z=z'$，直接用 $\min(u,u')$。若两者不等，同一侧缺失时行列式赋值截后至多 $\min(z,z')$，不同侧缺失时它是单位。一个 $z=0$ 而另一个正也给单位。系数为 0 的情形只需上述截至共同位数的陈述。

$t$ 已出现于 $[R,R']$ 时，(1686) 足够。若 $x=x'=0$ 而 $u,u'$ 都正，$I(t)$ 须由 $\sqrt{I(b)I(b')}$ 支付。若只有 $u>0$，$\xi=0$，用 $I(t)\le t^u$ 得 $I(t)\le\sqrt{t^u I(t)}$。乘回得 (1685)。**这里不能直接去掉** $\sqrt{I(b)I(b')}$。例如两行相同，模 3 均为第一坐标等于 0，均匀内积是 3，乘支撑并的上界要 $4$，而单用 $\sqrt{bb'}$ 只付 3。这个检查针对该估计步骤，不声称所有真实核都达到 4。
## 3. 先取历史再插值

### 3.1 按实际历史逐轮展开

令 $P_p$ 是用真实历史给出低位、只在本轮 $q$ 取 Haar 的该零目标平均命中率。对 $\ell\mid N$，从 D-CRIT §3 的原转移核逐点用 $1+I(\ell)\alpha_\ell$ 支付。事实上若 $\alpha_\ell\le\delta_\ell$，转移权至多 $1/(1-\alpha_\ell)\le1+I(\ell)\alpha_\ell$，否则至多 $I(\ell)=1+I(\ell)\delta_\ell$。对 $t\mid r,\ t\nmid N$ 则逐点用 $I(t)$。从最后读取的低位往前，将每个用 $1+I(\ell)\alpha_\ell$ 的步骤分成继续取均匀的第一项，和在 $\ell$ 以前停下、保留原历史的第二项。于是
$$
  D P_p\le \prod_{t\mid r,\ t\nmid N} I(t)
     +\sum_{\ell\mid N}I(\ell)\,
      \prod_{\substack{t\mid r,\ t\nmid N\\t>\ell}}I(t)
                   \mathbf E_P\alpha_\ell f_{p,r_{<\ell}} .           \tag{1687}
$$
连乘及轮次求和只过素数。第一次乘积至多 $\sqrt k$，因为所含完整幂都除 $k$ 且 $I(t)\le\sqrt t$。第二次乘积只用到 $k/b$ 中的因子，至多 $\sqrt{k/b}$。这一步若把已经进入 $r_{<\ell}$ 的因子再收一次，会损失 (1685) 要用的余量。

由 $D=\sqrt{kH}$ 及 $\kappa_q I(\ell)\le2c_\ell$（当 $\ell\le31$ 有 $(4/3)^2=16/9$，其余必有 $q>31$），有
$$
       \kappa_q P_p
        \le \frac{4}{3\sqrt H}
          +2\sum_{\ell\mid N}\frac{c_\ell}{\sqrt{H b}}\,
              \mathbf E_P\alpha_\ell f_{p,A}.                        \tag{1688}
$$

### 3.2 正好抵消 $b$ 的幂次

固定 $j,\ell$，求和只限 $\mathcal C_j$ 内实际所需且 $\ell\mid N$ 的可解零型。令 $w=H^{-1/2}$，$Y_p=f_{p,A}/\sqrt b$。全部正奇数上
$$
      I(b)\le 1.071 b^{1/5}.                                         \tag{1689}
$$
逐素数只在 3 处有 $(4/3)^5>3$，且 $(4/3)^5<3\cdot1.071^5$，$2^5<37$。据 (1685)，
$$
 \begin{split}
   \sum_p w b^{3/10}\mathbf E_P Y_p
       &\le1.071\sum_p w I(R)\le1.071\sqrt{E_{j,\ell}},\\
   \mathbf E_P\left(\sum_p w b^{-1/10}Y_p\right)^2
       &\le 1.071 E_{j,\ell}.                                      \tag{1690}
 \end{split}
$$
第一行的最后一步因 $I(R)I(R')=I([R,R'])I((R,R'))\le I([R,R'])(R,R')$。第二行两两展开，(1685) 的多余乘数 $\sqrt{I(b)I(b')}$ 正好可由 $(bb')^{1/10}$ 和常数 1.071 吸收。只扩大非负的双重和。

用带权 $w$ 的素数表与历史的乘积空间。对 $b^{3/10}Y_p$ 与 $\alpha_\ell^{4/3}b^{-1/10}Y_p$ 用 Hölder，指数为 $4,4/3$。第二项的历史均值再用 Cauchy，$\mathbf E_P\alpha_\ell^{8/3}\le\nu_\ell^2$。于是
$$
 \begin{split}
 \sum_p w\,\mathbf E_P\alpha_\ell Y_p
   &\le (1.071\sqrt{E_{j,\ell}})^{1/4}
           (\nu_\ell\sqrt{1.071 E_{j,\ell}})^{3/4}\\
   &=1.071^{5/8}\nu_\ell^{3/4}\sqrt{E_{j,\ell}} .                    \tag{1691}
 \end{split}
$$
乘 $c_\ell$ 后沿 $\ell$ 用指数 $8/3,8/5$ 的 Hölder，由 (933) 得右边总和至多 $Z_j$。这里每轮只使用同一个 $\alpha_\ell$，与 (1681) 中允许不同最终 $q$ 一致。

### 3.3 非零型与同一预算

依 [ORDSCALE §2.1](ORDSCALE.md)，付过 $a_{256}$ 以后，所余零型必在 $\mathcal C_j$，非零型必在 $\mathcal P_j$。非零型令 $\mu_p$ 为均匀整周期命中率。因 $D>300001$（基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P208），由 [UNIFORM (165)](UNIFORM.md) 和 [LOGCASH (1665)](LOGCASH.md)，
$$
 \begin{split}
  \kappa_q P_p\sqrt H
   &\le \kappa_q I(r)\left(H^{-1/2}+\max\{2.08H^{-1/6},4\sqrt H/p\}\right)\\
   &\le .79227139(1/64+2.08)<1.664 .                              \tag{1692}
 \end{split}
$$
此处 $P_p$ 取该非零型的真实历史均值，$P_p\le I(r)\mu_p$。第二步中 $D^{1/6}H^{-1/2}\le D^{-1/3}<1/64$。因 $H^3<M^5,\ p>2M,\ D\le M$，有 $4D^{1/6}\sqrt H/p<2$。同一颗只需一种目标，故 (1688) 首项与 (1692) 的系数可取最大值 1.664。用 [WINDOWCLIP (1543)](WINDOWCLIP.md) 放大到 $J_0(D)$ 以前的非负检验函数（上界 5），本窗所有余项的内积之和至多
$$
             5(1.664 L_j+2 Z_j)=25.8 U_j .                         \tag{1693}
$$
这个上界允许在 $L_j$ 中仅取 $C^6>X$ 或 $10000(M^2/H)^2>M$，因为这已经覆盖本步之前的所有余项。

按 (1612)，$a_{256}$ 及其它已付项之外仍可用 .0943。由 (1693) 和 Cauchy，
$$
 \begin{gathered}
  W=\sum_{j\ge256} V^{-2}\le1/(255\cdot .693^2)<.008166,\\
  \left(\sqrt{\mathfrak G}+25.8\sum_{j\ge256} U_j\right)^2
   \le(1+25.8^2 W/115)
          \left(\mathfrak G+115\sum_{j\ge256} V^2 U_j^2\right).
                                                                         \tag{1694}
 \end{gathered}
$$
(1682) 给出右端至多 .008891290277197，严格小于 $.0943^2$，故同 (1612) 的首次越线反证给出所述结论。(1683) 下第二括号至多 $.0081+115W/2500<.00849$，且单独无穷段至多 $25.8\cdot.008166/50=.004213656$。
## 4. 从约数表推出逐窗估计

令 $J(d)=\sum_{a\mid d}\mu_{\rm ar}(a)(d/a)/I(d/a)$，$\mu_{\rm ar}$ 是 Möbius 函数。按 [MARGINAL (1039)](MARGINAL.md) 逐项展开，
$$
    E_{j,\ell}
       =\sum_{P^+(d)<\ell} J(d)
          \left(\sum_{\substack{p\in\mathcal C_j\\\ell d\mid N}}
                    \frac{I(N_{<\ell})}{\sqrt H}\right)^2 .           \tag{1695}
$$
用 $P^+(1)=1$。这里 $J(t)=t/I(t)-1>0$，$J(t^v)=\varphi(t^v)/I(t)$ 对 $v\ge2$。若有 (1684)，则同文 §1.1 中对 $I(N_{<\ell})$ 作外层平方自由展开的步子给出
$$
 E_{j,\ell}\le \frac{s_\ell}{(50V^2)^2},\qquad
 s_\ell=\frac1{(\ell-1)^2}\prod_{3\le t<\ell\ {\rm prime}}
      \left(1+\frac{I(t)-1}{t-1}\right)^2
      \left(1+\frac{I(t)(t+1-I(t))}{(t-1)^2}\right).                \tag{1696}
$$
确切地，内和至多
$I(d)\prod_{t<\ell}(1+(I(t)-1)/(t-1))/(50V^2(\ell-1)\varphi(d))$。
只要在 (1684) 中取 $a=\ell d e$，$e$ 平方自由，$(e,d)=1,\ P^+(e)<\ell$。素数幂指数约束吻合。

需要的数值界为
$$
                \sum_\ell (c_\ell^2 s_\ell)^{4/5}<2.28 .            \tag{1697}
$$
令 $m=2^{20}$，先按 (1696) 对不超过 $m$ 的 82024 个奇素数依次累积两个乘积（第一个暂不平方），每次均向上舍入至 $2^{-96}$ 的倍数。当前 $\ell$ 先累加再更新。对 $c_\ell^2s_\ell$ 和四次方后的五次根也向上舍入，首段小于 2.003。尾段由 MARGINAL §1.2 已证的首段乘积比和 [EARLY (66)](EARLY.md) 后的奇数 Mertens 积界，
$$
  s_\ell\le w\,(\log\ell)^4/\ell^2,\quad
  w=.117\cdot1.19^4(1+1/m)^2\quad(\ell>m).
$$
对 $y\ge m$，有 $13<\log m<14$ 和
$(\log y/\log m)^{16/5}\le(y/m)^{16/65}$。对模 30 的八个可逆剩余类各留首项再按间距 30 积分，尾段至多
$$
       8 w^{4/5}14^{16/5}m^{-3/5}
             \left(\frac1m+\frac{1/30}{3/5-16/65}\right)<.27 .
$$
故 (1697) 成立。于是 $Z_j\le (1.071\cdot2.28)^{5/8}/(50V^2)<1.748/(50V^2)$。因 $208+250\cdot1.748=645$，代入 (1681) 得 (1683)。

## 5. 适用边界和独立复核

在 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 的同一张两窗表上，仍保留该处列出的 GRH 数值约束，约束的用域按该文 §1、[FIRSTCAP §4](FIRSTCAP.md)。只取改动的素数构成新面板。其新阶均为 $D<X^{3/8}$，所以 $C^6>X$，无需在表上重用 $a_{256}$。在这个面板的首次越线轮，旧集为空，更有 (933)。改动后的底数仍给出原始直线，(1685)–(1693) 仍成立。若仅靠保留的约束能保证 (1682)，则 (1694) 至多给新集首次越线的单位检验函数内积 .0943，达不到 $1/5$。这与 (1503) 矛盾。因而已有各域区间、混合高度、真投影等约束的合取没有给出这条总量估计。没有构造满足真数域函数方程和全部 Euler 因子的反例。

[earlycaps.py](code/earlycaps.py) 以整数幂核各个根号的上下界，(1697) 两段上界分别为 2.002179582536 和 .268353982153。对素数 3 的 0 至 3 次幂，5、7 的 0 至 2 次幂，以及 11、31、37、41 的 0 至 1 次幂，逐个模数取全部原始方向（同时乘单位视为相同）。用过原点的线直接枚举交点，因非空仿射交集是线性交集的平移，这就检查了最坏的内积。较大幂在前，共 11503 对。(1686)、(1685) 的局部不等式全通过，若去掉 (1685) 的 $I(b)I(b')$ 的平方根，局部比较有 22 对失败。

~~~sh
set -euo pipefail
bash code/earlysquare.sh 0 1 10500000
cmp .work/earlysquare_0_1_10500000.txt code/receipts/earlysquare_0_1_10500000.txt
python3 -I -B -S code/earlycaps.py | cmp - code/receipts/earlycaps.txt
~~~

小窗 $10^7<p\le10500000$ 用 $j=23$ 的算术定义，15546 颗中 197 颗在 $\mathcal P_j$，20 颗在 $\mathcal C_j$。分别用全部 197 颗、只用 20 颗计算 (1681) 中的早期平方和。以 fibrekit 取阶，直接数得 6263、65 个 $(\ell,p,p')$，与 (1695) 的 431、44 个 $(\ell,d,p)$ 正项先累积再平方的结果相同。该核对对 $1/\sqrt H$ 取分母 $2^{62}$，下整和每项多加一个单位两列均相同。小窗没有调用正式范围的解析估计。

## 6. 保留共同低位的配对实测（P-GRH-84 续，FINITE COMPUTATION）

早窗 $23\le j\le38$，总表限 $10^7<p\le2^{39}$。共 10575634156 颗，$\mathcal P_j$ 合计 10319240 颗，$\mathcal C_j$ 合计 683352 颗。对 (1681) 的 $E_{j,\ell}$，分别以定义中的 $\mathcal C_j$ 和将它放宽到 $\mathcal P_j$ 两种口径，按 (1695) 逐格计价。前者共 2383469 个 $(p,\ell,d)$ 项、235077 个不同的 $(j,\ell,d)$，后者 34793654 项、1440893 个不同的 $(j,\ell,d)$。均为有序平方，包含对角。

下表第一列 $j=23$ 起点截在 $10^7$。最后一列是把 (1681) 的配对部分也扩大到 $\mathcal P_j$ 后的 $50V^2 U_j$。$Z_j,U_j$ 与 $50V^2 U_j$ 使用原定义，均向上取整。

|$j$|$\#\mathcal P_j$|$\#\mathcal C_j$|$Z_j$|$U_j$|$50V^2 U_j$|放宽后|
|---:|---:|---:|---:|---:|---:|---:|
|23|2736|331|.001132242|.005070786|64.440|98.439|
|24|5651|575|.001743840|.006219838|86.065|128.499|
|26|14366|1371|.001605494|.005121200|83.165|124.017|
|28|35977|3063|.001006033|.003866102|72.814|113.028|
|30|91902|7729|.000778927|.003098135|66.983|104.631|
|32|234445|17934|.000522041|.002404299|59.144|94.235|
|34|595293|44001|.000414584|.001912746|53.118|85.687|
|35|945962|61972|.000349417|.001695644|49.899|81.063|
|36|1513893|100189|.000319870|.001526228|47.517|77.447|
|37|2416226|155370|.000273504|.001355187|44.569|73.171|
|38|3855425|245411|.000250893|.001214470|42.129|69.378|

例如第 38 窗原口径 $50V^2 U_j\in[42.128378519330,42.128378529138]$，其中 $50V^2 L_j\ge120.177975920095$。所以小窗把所有配对项都丢去后，(1683) 的同样数值门槛仍不足。正式起点为第 256 窗，不能将此现象当作对 (1683) 的反例。第 24 窗以上的整体下降也没有提供无穷余项的上界。

### 6.1 生成与整数复核

[earlysquare.cpp](code/earlysquare.cpp) 用 $d\ell$ 作键，因 $P^+(d)<\ell$ 可恢复两数。把 $J(d)$ 乘 $2^{32}$，$I(N_{<\ell})$ 乘 $3^{10}$。$N<2^{32}$，不同奇素因子个数不超过 16，因分母分别只取 4 或 2，故 $J$ 逐素数幂递推一直为整数。程序又逐步核了整除。每颗的 $H^{-1/2}$ 按 LOGCASH §6.1 乘 $2^{62}$ 取两端。按键累积后用任意精度平方，因此平方和两端的共同分母是 $2^{156}3^{20}$。按 $\lfloor\log_2(d\ell)\rfloor$ 和按 $\ell$ 分组两种输出的总数和总平方均相同。后者仅需 $\ell<2^{19}$，因为 $\ell<q$ 且 $\ell q\mid M<2^{38}$。单从 $N<2^{32}$ 不能把 $\ell$ 限在 $2^{16}$ 内，$q$ 未必整除 $n$。

[earlyread.py](code/earlyread.py) 对早期素数分组列按 (1681) 逐项开五次根再开八次根，用 $2^{-96}$ 两侧包住各个根，整数幂反查，$\log 2$ 的区间同 LOGCASH。$\mathcal P_j$ 人数和一次和与 logcash 比，$\mathcal C_j$ 人数与 firsttest 比。[earlycaps.py](code/earlycaps.py) 的小窗再对 (1681) 逐对算共同前段的内积。两种分组在小窗有 14、37 行数据。

~~~sh
set -euo pipefail
for prog in earlysquare earlygroup; do
  for part in '0 1 10500000' '0 32 0' '32 256 0'; do
    read -r a b limit <<< "$part"
    bash "code/$prog.sh" "$a" "$b" "$limit"
    f="${prog}_${a}_${b}_${limit}.txt"
    cmp ".work/$f" "code/receipts/$f"
  done
done
python3 -I -B -S code/earlycaps.py group | cmp - code/receipts/capsgroup.txt
python3 -I -B -S code/earlyread.py | cmp - code/receipts/earlyread.txt
~~~

输入为 [BRIDGE](BRIDGE.md) 的 256 个完整压缩块。两种分组在 0–32 和 32–256 两段的墙钟依次为 112.922、747.877 秒和 104.599、783.765 秒，CPU 分别 27.3065、192.795 秒和 27.5999、199.265 秒，最高 RSS 178596 KiB。所有试算不使用 GRH。
