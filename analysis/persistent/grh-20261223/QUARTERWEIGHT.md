# 逐窗平均可允许接近四次根的主项放大

## 1. 一条有限段和一条高次数分裂平均（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [THREECOLORS §1](THREECOLORS.md) 的 $j\ge256,\ X=2^j,\ V=\log X,\ T=Xj/16,\ B_j,\ K_j$ 及两族的 $S_j(s;u,v)$，特别是第一族次数 $b=uv\varphi(s)>X$。端点、奇数限定、parity、每颗一次固定的目标、新旧同一份历史和 schedule C 都不变。有限和 $\mathfrak G$ 照 [BARE (1608)–(1609)](BARE.md)。本篇**替换** (1824) 的无穷段。记
$$
 \begin{gathered}
    \theta=12/19,\qquad
    U=\begin{cases}X^{1/5}&j<512,\\ X^{1/4}/j&j\ge512,\end{cases}
    \qquad
    Z_j=\begin{cases}X^{1/8}&j<512,\\
                    X^{1/4}/(2^{29}j^{5/2})&j\ge512 .
           \end{cases}                                             \tag{1845}
 \end{gathered}
$$
有 $X^{1/6}<U\le X^{1/4}$ 且 $Z_j\ge X^{1/8}$：对第二段只须 $X>j^{12},\ X\ge 2^{232}j^{20}$，验 $j=512$ 及对数增长率。$Z_j$ 逐窗允许的是**相对于同一套加权主项的倍数**；新旧权不同，未声称对任意数据有假设之间的蕴涵。

### 1.1 三个显式的正和

* $\mathcal B_j$ 取 (1822) 的 $\mathcal A_j$，只保留 $u>U$，权不变。
* $\mathcal F'_j$ 取 (1823) 的 $\mathcal F_j$，只把系数 $1.664$ 在每个 $P=uv$ 处换为
$$
                 \min(1.664,\ 14(P/X^2)^{1/42}).
$$
* 对 $X^{1/6}<u\le U$ 取
$$
 \begin{gathered}
  w_*(e)=1.06^{\omega_{\le31}(e)}\,2^{\omega_{>31}(e)},\qquad
  K_*=\begin{cases}9/2&j<4096,\\12&j\ge4096,\end{cases}\\
  \mathcal D_j =
    K_* X^{-7/24} U^{1/12}
     \sum_{X^{1/6}<u\le U}u^{25/12}
         \sum_{\substack{u^3e>T\\ue\le B_j}}
                        w_*(e) S_j(ue;u,u).                        \tag{1846}
 \end{gathered}
$$
$\omega$ 均只数不同素因子。这里 $U\le X/300001$ 且 $\sqrt{Xu}\le B_j$，所以完全分裂和的范围正是 (1822) 的另一段。三种和只在奇分母上取，均保留 (1825) 的次数下界。

设 $\overline{\mathcal B}_j,\overline{\mathcal F}'_j,\overline{\mathcal D}_j$ 是把各项 $S_j(s;u,v)$ 换成 $1/(2jb)$ 后的和。取
$$
 \begin{array}{c|cc}
    &256\le j<512& j\ge512\\ \hline
    W_j& .0245j&7.4\\
    D_j^*& .00092 j^2 X^{-31/120}&1.27j^{5/6}X^{-1/4}\\
    B_j^*& .238 j^{1/3}X^{-1/5}&.952j^{4/3}X^{-1/4}\\
    F_j^*&275000 X^{-229/840}&275000 X^{-229/840}
 \end{array}                                                       \tag{1847}
$$
其中 $B_j^*$ 只是本篇的主项界，与 (1784) 无关。取
$$
      \lambda_j=\theta\left(\frac{W_j}{Z_jD_j^*}\right)^{1-\theta}.
$$

**定理。** 在开头 GRH 下，下列条件足以推出原 (12)：
$$
 \boxed{\quad
 \sqrt{\mathfrak G}+10\sum_{j\ge256}\frac X{X-1}
    \big(W_j^{1-\theta}\mathcal D_j^\theta+\mathcal B_j+\mathcal F'_j\big)
                          \le .09389 .
       \quad}                                                       \tag{1848}
$$
另一组足够的算术条件是
$$
 \boxed{\begin{gathered}
     \mathfrak G\le .0081,\\
     \lambda_j\mathcal D_j+\mathcal B_j+\mathcal F'_j
      \le Z_j\big(\lambda_j\overline{\mathcal D}_j
                  +\overline{\mathcal B}_j+\overline{\mathcal F}'_j\big)
                            \qquad(j=256,257,\ldots).
 \end{gathered}}                                                   \tag{1849}
$$
只比较整窗合计一次，各分母对、两族、三个正和内部都不作逐项相对误差假设。**(1848)、(1849) 均未证**。它们任一成立则由 [REPORT §§3.1、4.2](REPORT.md) 得 (N)、LP，再加 A2 和 V 得零密度结论。

### 1.2 GRH 调用

沿用 [THREECOLORS §1.2](THREECOLORS.md) 的原价和 (1831) 的四项另付。故真指标使用 [EXACTSIEVE §§1、6](EXACTSIEVE.md) 的两族 $(m_a,Ca,Ca)$ 和第一族 $([60,m_a],Ca,Ca)$，$m_a,a$ 按该文。$a_{256}$ 用 [PLAINPOWER §§2、5–7](PLAINPOWER.md) 的两族 $(C,C,C),(Ca,C,C)$ 和第一族 $([60,Ca],C,C)$，$a$ 按 (1526)。高幂和补偿用第一族 $(1,1,1)$。四项另付的 (1790) 以及本篇 §2 的低段实素数倒数和 (1762) 只需两族 $(u,u,u)$。无穷段所提的分裂条件 (1849) **不属于**零点假设。下面的主项及几何级数运算本身均不用 GRH。

## 2. 先付一个真实指标的边际，再对余权插值

按 THREECOLORS §§2–4 相同的分组。写 $M=(p-1)/2,\ h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25,\ A=M/h,\ B=M/g,\ P=AB,\ C=(A,B),\ D=M/C,\ q=P^+(D),\ Q=q^{v_q(D)},\ r=D/Q$。首类为 $C>X^{1/6}$ 的零型及其中 $16(D/(h,g))^2\le D$ 的非零型。对每颗该型真实目标，$\kappa_q P_p\le CI(D)/M$，$P_p$ 为低位按同一历史、新块按 Haar 的命中均值。第二类只余 $10000P^2>M$ 的非零型。同一颗按实际目标只归在一处；额外正项可放大。

对首类 $X^{1/6}<u=C\le U$，保留原文 §3 的三组投影付款。因 $U^3<T$，扣掉它们的其余位置都有
$$
            I(D)^{19/12}
                \le K_*\!\!\sum_{\substack{e\mid D,\ u^3e>T\\ue\le B_j}}
                                     w_*(e).                        \tag{1850}
$$
验证如下。在 (1830) 用每个素因子各自的 $I(\ell)^{19/12}$ 取代 $I(\ell)$。$2^{19/12}<3$，$(2/3)(4/3)^{19/12}<1.06$。因此某个素因子的指数完全漏掉时，乘概率后至多为 1；全部保留或部分保留时，分别用 $2/3,4/9$，乘概率后至多 $w_*(\ell)$。全体乘积满足 $I(D)^{19/12}\Pr(e=f)\le w_*(f)$。$j\ge4096$ 的 (1830) 后三组概率计算给可用概率 $>1/12$，较小 $j$ 且 $\Omega(D)\ge6$ 时可用概率 $>2/9$。余下的 $2\le\Omega(D)\le5$、至多一个过大因子时，同 §2.1，记 $l=\omega(D)$。每个可用 $D/\ell$ 的权与 $I(D)^{19/12}$ 之比至少为 $(1/3)(2/3)^{l-1}$，乘 $\max(1,l-1)$ 后至少 $2/9$。这证明 (1850)。

置 $w_u=(\sqrt X/u)(u/U)^{1/7}$，只在低段使用。把 [DUALDIV (1762)](DUALDIV.md) 的证明用到 $X^{1/6}<u\le X^{1/4}$。在 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行取 $(u,u,u)$ 两族，$d=u^2\varphi(u)\le X^{3/4}$，$u/\varphi(u)<V$ 由 (1708)，$\log(64c)<7$。除以 $XV$ 后有
$$
 \sum_{p:u\mid C}\frac1p\le\frac{.351}{u^3}
             +\frac{2.221(.75+7/177)}{\sqrt X}\le\frac{2.11}{\sqrt X}.
$$于是
$$
  \sum_{p:X^{1/6}<C\le U}\frac{w_C}p
    \le 2.11 \sum_{X^{1/6}<u\le U}(u/U)^{1/7}/u
    \le 2.11\left(X^{-1/6}+\tfrac12
                \min\big\{\log(U/X^{1/6}),7\big\}\right)\le W_j .    \tag{1851}
$$
用第一个点加间距 2 的递减积分。现在只对 (1850) 中确实要付的真实位置作 Hölder：
$$
 \begin{split}
   \sum_p \frac{C I(D)}p
    &\le W_j^{1-\theta}
      \left(\sum_p\frac{C^{19/12}I(D)^{19/12}}{p\,w_C^{7/12}}\right)^\theta\\
    &\le W_j^{1-\theta}\mathcal D_j^\theta .                        \tag{1852}
 \end{split}
$$
因为 $u^{19/12}w_u^{-7/12}=X^{-7/24}U^{1/12}u^{25/12}$。先按真值 $C=u$ 应用 (1850)，再把同一个 $u$ 放宽到 $u\mid C$、$(ue)\mid M$，正好得到 (1846)。先放宽再对重复项用 (1851) 会有重复计费的风险。首类较大 $u$ 的付款照 (1822)，即为 $\mathcal B_j$。

## 3. 非零型的另一种单颗上界

在第二类 $P>\sqrt X/142$。令 $H=hg=M^2/P$。有
$$
    \kappa_q I(r)\le I(D)\le6 D^{1/7}.
$$
因 $\prod_{2<\ell<128,\ \ell\ {\rm prime}}\max(1,I(\ell)^7/\ell)<6^7$，代码逐一作有理数比较。用 [UNIFORM (165)](UNIFORM.md)、$P_p\le I(r)\mu_p$ 及 $H\ge D>300001>64^3$ 得
$$
 \begin{split}
  \kappa_q P_p\sqrt H
  &\le 6D^{1/7}\left((1/64+2.08)H^{-1/6}+4\sqrt H/p\right)\\
  &\le 6(1/64+2.08)(4P/X^2)^{1/42}
                         + 12 X^{1/7}/\sqrt P
        < 14(P/X^2)^{1/42}.                                      \tag{1853}
 \end{split}
$$
第二步先用 $D\le H$，后用 $D\le M<X$。末项除以 $(P/X^2)^{1/42}$ 至多 $12\cdot142^{11/21} X^{-1/14}<.001$，第一项系数小于 13。与 (1692) 取小得到 $\mathcal F'_j$ 的系数。由 (1823) 的同一个 $m=[A,B]$ 及对应 $d$ 提升，无法提升者沿用 (1831) 的第四项付款。故仍可用共同检验上界 5 和 $1/M\le2X/((X-1)p)$，从 (1848)、(1831) 得到 (12)。

## 4. 主项逐笔上界

本节所有和、积的自变量都只取奇数，$\ell$ 只取素数。对 $t\ge1$ 定义
$$
 R(t)=\sum_{\substack{n\le t\\(n,30030)=1}}\frac1n
                         \le 1+.192\log t .
$$
当 $1\le n\le30030$ 为整数时直接以 $2^{-64}$ 格上整每项，用 $.69\lfloor\lg n\rfloor$ 下估 $\log n$，见 quarterweight.py。第一周期 $R(30030)\le2.552934878042$。以后每个从 $30030k+1$ 开始的周期至多加 $5760/(30030k)$。用 $5760/30030<.192$ 及 $\sum_{k\le t/30030}1/k\le1+\log(t/30030)$、$2.552934878042+.192(1-\log30030)<1$ 即得。

写 $J(n)=n/\varphi(n)$，$w_*=1*\eta$（约数卷积），$\eta$ 乘性、只支撑平方自由数，在 $\ell\le31$ 上取 $.06$，其余取 1。把 $d$ 分成至多 31 的素因子部分及全由较大素数组成的部分；后者用 $J(n)=\sum_{a\mid n}\mu_{\rm ar}^2(a)/\varphi(a)$。由于
$\sum_{\ell>31}1/(\ell(\ell-1))\le1/31$，有
$$
  \sum_{d\le t}\frac{\eta(d)}{\varphi(d)}
     \le\prod_{\ell\le31}\left(1+\frac{.06}{\ell-1}\right)
            \exp(1/31)R(t)\le1.13(1+.192\log t).
$$
具体地，展开后的内和是对 $(n,30030)=1$ 的 $1/n$ 求和，放宽上限到 $t$。用 $\varphi(ab)\ge\varphi(a)\varphi(b)$ 及 [HIGHDEGREE (1708)](HIGHDEGREE.md) 证明中的 $\sum_{m\le t}1/\varphi(m)\le1.296(1+\tfrac12\log t)$，对 $Y=X^{5/6}$ 有
$$
 \begin{split}
 \sum_{e\le Y}\frac{w_*(e)}{\varphi(e)}
 &\le 1.296\sum_{d\le Y}\frac{\eta(d)}{\varphi(d)}
                                 (1+\tfrac12\log(Y/d))\\
 &\le1.296\cdot1.13(1+.692\log Y+.048\log^2Y)
                      \le .027j^2 .                                \tag{1854}
 \end{split}
$$
第二步把 $\log(Y/d)$ 写作 $\int_d^Y dt/t$，末步除以 $j^2$ 用 $j\ge256$。

再取 $R_0=X^{1/6}$。按 [NEARDEGREE (1729)](NEARDEGREE.md) 的有限区间证明，任意 $z>0$ 有
$$
 \sum_{R_0<u\le U} J(u)u^{-z}\le
 .648\int_{R_0}^U t^{-z}\,dt+1.296(1+\tfrac12\log U)R_0^{-z} .
$$
实际只用将 $J$ 展开后每个 $a$ 的倍数以间距 $2a$ 取一个首项加递减积分，因此有限上端时不需 $z>1$。早段用 $z=1$ 再乘 $U^{1/12}$，晚段直接用 $z=11/12$，得
$$
 \sum_{R_0<u\le U}J(u)u^{-11/12}
 \le U^{1/12}
 \begin{cases}.0151j& j<512,\\ 7.78&j\ge512.\end{cases}
$$
两次首项误差除以 $U^{1/12}$ 均不超过 $1.296(1+V/8)2^{-j/6}$，随 $j\ge256$ 递减。于是
$$
 \overline{\mathcal D}_j
  \le \frac{K_*}{2j}X^{-7/24}U^{1/12}\cdot .027j^2
                \sum_{R_0<u\le U}J(u)u^{-11/12}\le D_j^* .
$$
这里 $e\le Y$，早段 $K_*=9/2$，晚段统一上估 12。

[THREECOLORS §5.1](THREECOLORS.md) 的积分下端由 $R_0$ 换成 $U$，得
$\overline{\mathcal B}_j\le.238(K_j/3)j^{1/3}/U\le B_j^*$。该文 §5.2 使用的 $1.664$ 换成 $14P^{1/42}X^{-1/21}$，取 $\rho=9/40,\ \sigma=2\rho+1/42<1/2$，得到
$$
 \overline{\mathcal F}'_j\le
    .455\cdot7\cdot20000^\rho X^{-\rho-1/21}
    \sum_c\frac{J(c)}{c^{2-2\sigma}}
    \sum_k\frac{2^{\omega(k)}J(k)}{k^{3/2-\sigma}}.
$$
右侧两和的积至多
$1.296^3(1+1/(2(1-2\sigma)))(1+1/(2(1/2-\sigma)))^2$，从而 $X^{-229/840}$ 系数小于 $273982$，即得 $F_j^*$。这也解释为何 (1853) 只需节省一个小正幂。

## 5. 合并为一次逐窗比较

在 $Z_jD_j^*$ 对 $x\mapsto W_j^{1-\theta}x^\theta$ 作切线。函数为凹函数，切线斜率恰为 $\lambda_j$。按 (1849) 再代 §4 三个主项界，先保留截距，后合并，得到
$$
 W_j^{1-\theta}\mathcal D_j^\theta+\mathcal B_j+\mathcal F'_j
 \le W_j^{1-\theta}(Z_jD_j^*)^\theta+Z_j(B_j^*+F_j^*).
                                                                    \tag{1855}
$$
这一步不能把 $\mathcal D_j\le Z_jD_j^*$ 单独当成已知。

乘 $10X/(X-1)\le10.01$，早段三项各自为常数乘 $j^h2^{-zj}$，其中
$$
 (h,z)=(31/19,8/95),\quad(1/3,3/40),\quad(0,124/840).
$$
各自从 256 起延长到无穷，上取首个相邻比作几何和。晚段去掉常数后为 $j^{-20/19}, j^{-7/6}, j^{-5/2}2^{-19j/840}$。前两项从 511 作积分，最后一项用 $512^{-5/2}$ 乘几何和。从早段到晚段每项以 $10^{-15}$ 为单位向上取整，依次为
$$
 1675657485171,\quad508217345350,\quad119058791068,\quad
 1020565056156,\quad37665950,\quad18139 .
$$
合计小于 $.0034$。加 $\sqrt{.0081}=.09$ 即比 (1848) 的右端小。各式与算术见 [quarterweight.py](code/quarterweight.py) 及 [收据](code/receipts/quarterweight.txt)。

### 5.1 哪些假设仍缺

(1849) 允许远端相对于主项有 $X^{1/4}/(2^{29}j^{5/2})$ 的增长。这里没有将“一般 GRH 推不出它”断为逻辑定理。按 [ALLPOWERS (1833)–(1835)](ALLPOWERS.md) 的形式改表，即便逐个取幂、逐个域或表示的全部测试及该文的投影、次数和高度限制都通过，两窗也可在全零目标下越线。理由同 [THREECOLORS §5.3](THREECOLORS.md)，改动处 $C>X^{5/8}/2>U,\ C^3>T$、$D>300001$，(1829) 的互补约数已在 $\mathcal B_j$ 收入这些位置的全价。它们自己构成的面板在越线时的检验已超过 (1848) 允许的无穷段。因此那些测试的**数值结论**无法导出 (1848)，甚至无法只给出 (1849) 第二行；模型的局部底数已改变，不能据此证明真底数的反例。

在 [BRIDGEMODEL §1.1](BRIDGEMODEL.md) 的随机表里，按 (1816) 对 (1849) 中每个正项用 $E S_j^*\le 7.5/(2jb)$。该式第一条的证明只需 $u,v\mid s,\ s\le X$，对本篇各项直接适用。于是第二行至少一次失败的概率至多 $7.5\sum_{j\ge256}2^{-j/8}<.000000022$。合并 (1817) 有限段的 $.000252329$ 得模型内失败概率 $<.000252351$（P-GRH-70 续，CONDITIONAL）。这里只在 (1817) 矩界处用开头第一族 $(1,1,1)$。不赋予真表任何概率。

## 6. 小窗的整窗比值（P-GRH-84 续，FINITE COMPUTATION）

和 [THREECOLORS §6](THREECOLORS.md) 相同的 $23\le j\le38$，第一窗只取 $p>10^7$，主项仍整窗；只试算 (1849) 的第二行。保留 $u\le X/300001$，照用 (1845)–(1847) 的早段，忽略解析证明的起点。此处 $\sqrt{Xu}\le X/3$ 自动满足，且 $14 X^{-1/21}>1.664$，所以 $\mathcal F'_j$ 直接复用原表。枚举 $u\mid C$、$e\mid M/u$，排除 $ue=M$ 等价于 $ue\le X/3$。每个 $u$ 的 $50^{10}w_*(e)$ 用整数累加，乘 $\lfloor 2^{32}X/p\rfloor$ 的上下格。按原权合回两类 $u$，人数、项数、两端整数分子逐窗核对。在最大窗仍有 $u^3e\le X^3<2^{128}$，逐步检查除尽与进位。总计 10575634156 颗，低 $u$、高 $u$ 和双分母三类分别为 2537665、753329 和 143335005 项。

三处分母均**只计部分主项**，沿用 THREECOLORS §6 的 $u\le4000,\ c\le7,\ k\le65535$ 和奇数调和和下界。低 $u$ 用 $w_*(e)\ge1$，逐项乘 $u^{1/12}/\varphi(u)$，外乘 $(9/2)X^{-11/40}/(2j)$；其余同原表。对 $u^{25/12},u^{1/12},X^{-11/40}$ 及 $\lambda_j=(12/19)(.0245/(.00092j))^{7/19}X^{14/285}$ 的各个幂用 $2^{-160}$ 格整数幂比较取端点。以下均为上端实际和除以下端部分主项，最后一列是给定 $\lambda_j$ 的加权**整窗**比较。非严格不等式用向外舍入。

|$j$|低 $u$|高 $u$|双分母|整窗|$X^{1/8}$ 下界|
|---:|---:|---:|---:|---:|---:|
|23|2.192451|1.138684|1.268469|1.286602|7.336032|
|26|3.265470|1.702183|1.730858|1.757246|9.513656|
|30|3.619489|1.692251|1.853065|1.876281|13.454342|
|34|3.989923|1.753582|2.056049|2.077514|19.027313|
|36|4.141398|1.883926|2.241145|2.260880|22.627416|
|38|4.331286|2.010966|2.511618|2.525219|26.908685|

全部 16 窗整窗比值上端的最大值为 2.525219。固定 $u,k,c$ 上限和压小的 Euler 权都会使上界偏大，不能据此判断完整比值增速。以模幂和 fibrekit 独立检查 $(10^7,10500000]$ 的 15546 颗，低、高 $u$ 各 52、3 项，分子两端全同。没有检验到 (1849) 中的任何正式窗口。

### 6.1 重放

按 [THREECOLORS §6.1](THREECOLORS.md) 先备好最初 256 块及原表。在本目录重放，三个 C++ 批的计算本体 CPU 依次 $.59823,28.8353,208.871$ 秒，墙钟 $2.42262,105.4,727.36$ 秒，峰值不超过 2912 KiB。Python 两次另计 CPU 共约 7 秒。

~~~sh
set -euo pipefail
python3 -I -B -S code/quarterweight.py | cmp - code/receipts/quarterweight.txt
for job in 0_1_10500000 0_32_0 32_256_0; do
   IFS=_ read -r a b c <<<"$job"
   bash code/quarterrows.sh "$a" "$b" "$c"
   cmp ".work/quarterrows_$job.txt" "code/receipts/quarterrows_$job.txt"
done
python3 -I -B -S code/quartercheck.py small | cmp - code/receipts/quartersmall.txt
python3 -I -B -S code/quartercheck.py full | cmp - code/receipts/quarterfull.txt
~~~
