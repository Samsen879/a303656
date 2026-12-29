# 在四次根以外允许一个增长因子

## 1. 输入和结论（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，同一份新旧历史、同一 schedule C、任意固定 parity、每颗一次给定目标。先固定 [BARE (1608)–(1609)](BARE.md) 的有限段 $\mathfrak G$，只替换 [QUARTERWEIGHT (1849)](QUARTERWEIGHT.md) 从 $j=2^{18}$ 起的部分。新条件有两个平方范数项，整窗仍只作一次比较。它和纯一次平均的要求不同，未主张有互推关系。

对整数 $j\ge2^{18}$ 令
$$
 \begin{gathered}
 X=2^j,\quad V=\log X,\quad l=\lg j=\log_2 j,\quad N=\sqrt{jl},
 \qquad T=Xj/16,\quad R=2^{\lfloor5N/8\rfloor},\\
 U=X^{1/4}2^{-N/12},\qquad U_+=X^{27/100},\qquad
 Z=X^{1/4}2^{N/8}.                                                 \tag{1856}
 \end{gathered}
$$
有 $N/l=j/N\ge120,\ X^{.24}<U<U_+$。在 [THREECOLORS (1821)](THREECOLORS.md) 中的 $S_j(s;u,v)$，仍取 $X<p\le2X,\ p\equiv3\bmod4,\ s\mid M=(p-1)/2,\ 9^{M/u}\equiv25^{M/v}\equiv1\bmod p$ 的素数倒数和。$u,v\mid s$，$s,u,v$ 及下文的 $e,d$ 都只取正奇数。每项的第一族次数 $b=uv\varphi(s)>X$，见 (1825)。所有权均非负。记 $\tau$ 为正约数个数。

### 1.1 四个一次和

* $\mathcal B$ 是 (1822) 中 $u>U_+$ 的部分，$\mathcal F'$ 逐字取 QUARTERWEIGHT §1.1。
* 以下两式及 §1.2 的新和统一要求 $u^3e>T,\ ue\le X/3$。取
$$
 \begin{split}
 \mathcal D^{(3)}
    &=\frac{8U^2}X\sum_{X^{1/6}<u\le U}u^3
             \sum_e 8^{\omega(e)} S_j(ue;u,u),\\
 \mathcal P&=2\sum_{U<u\le U_+}u
          \sum_{\substack{e>X^{.72}\\P^+(e)\le R}}\tau(e) S_j(ue;u,u).
 \end{split}                                                       \tag{1857}
$$
$\omega$ 只数不同素因子。用于对照的上横线量以 $1/(2jb)$ 替换 $S_j$，本节的 $Z$ 作用于使用同一权的对照量。

### 1.2 分箱的两组范数

$c=1,2,\ldots$，把整数区间 $[2^c,2^{c+1})$ 按从左起的宽度 $\max(1,2^c/R)$ 等分，左闭右开。所有这些箱记为 $\mathcal H$，$H$ 表示其中一个，$h_H$ 是其中最大整数。只在此处用 $h_H$ 记箱的右端，与阶无关。$q>R$ 为奇素数。$S_{j,H}^q(s;u,u)$ 在 $S_j(s;u,u)$ 上再加一项限制
$$
       w=M/s\in H,\quad 3\le w\le q.
$$
其对照量为
$$
 \frac{\pi_{s,H}^q}{2jb},\quad
 \pi_{s,H}^q=\frac{4s}X
   \#\{w\in H:\ w\text{ 奇},\ 3\le w\le q,\ X\le2s w<2X\}.            \tag{1858}
$$
用奇整数格的实际数目，避免把只容一个商的区间按任意短的实数长度计价。没有提前筛 $2sw+1$ 为素数。取
$$
 \begin{split}
 A_{q,d,H}
   &=\sum_{U<u\le U_+} u\!\!\!
        \sum_{\substack{qd\mid e,\ P^+(e)=q\\u^3e>T,\ ue\le X/3}}
             \tau(e)\,S_{j,H}^q(ue;u,u),\\
 \mathcal T_0^2&=\sum_{q>R,\,d} d\left(\sum_{H\in\mathcal H} A_{q,d,H}\right)^2,
 \qquad
 \mathcal T_1^2=\sum_{\substack{q>R,\,d\\H\in\mathcal H}} d\,h_H A_{q,d,H}^2 .       \tag{1859}
 \end{split}
$$
末式的求和下标意为 $q>R$、$d$ 正奇数、$H\in\mathcal H$。均取非负根，含对角、同一素数的多重贡献。用 (1858) **先换每个分裂和再取范数**，得到 $\overline{\mathcal T}_0,\overline{\mathcal T}_1$。并非断言平均的平方等于平方的平均。

### 1.3 充分条件

令
$$
 D^\sharp=.01 j^7 U^3/X,\quad
 \lambda=\tfrac13(1.1/(Z D^\sharp))^{2/3},\quad
 \mathcal V=\mathcal B+\mathcal F'+\mathcal P+\mathcal T_0+\mathcal T_1 .
$$
**定理。** 在开头的 GRH 之下，以下算术输入足以推出原 (12)、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。
$$
 \boxed{\begin{gathered}
       \mathfrak G\le .0081,\\
       \text{(1849) 第二行}\qquad(256\le j<2^{18}),\\
       \lambda\mathcal D^{(3)}+\mathcal V
          \le Z\big(\lambda\overline{\mathcal D^{(3)}}+
                              \overline{\mathcal V}\big)
                                  \qquad (j\ge 2^{18}).
 \end{gathered}}                                                   \tag{1860}
$$
这里 $\overline{\mathcal V}$ 逐项按 §§1.1、1.2 定义。真数据上的 (1860) **尚未证明**。整窗内的分裂域和粗细不同的箱可以有很不相同的比值。本判据的难处从一次和部分转向两个含 $q>R$ 的平方和。

**GRH 使用清单。** 继承 [QUARTERWEIGHT §1.2](QUARTERWEIGHT.md) 的真指标分裂，按 EXACTSIEVE 的 $m_a,a$ 用两族 $(m_a,Ca,Ca)$ 和第一族 $([60,m_a],Ca,Ca)$。$a_{256}$ 按 PLAINPOWER (1526) 的 $a$ 用两族 $(C,C,C),(Ca,C,C)$ 及第一族 $([60,Ca],C,C)$，补偿和高幂用第一族 $(1,1,1)$。四个另付组及下面的 (1861) 只另用两族 $(u,u,u)$。改写分裂条件和计算对照量时均不用零点假设。这里用到的 Rankin 不等式由直接相乘给出，素数和沿用 EARLY §1.2 本地证明。

## 2. 删去最小的素因子

沿用 [THREECOLORS §§1–4](THREECOLORS.md) 的分组、收费与 (1831) 中的四个另付组，第二类的非零目标用 QUARTERWEIGHT §3 的 $\mathcal F'$。因此这里只看第一类。写
$$
      C=M/D,\quad D=[\operatorname{ord}_p 9,\operatorname{ord}_p25],
      \quad q=P^+(D),\quad r=D/q^{v_q(D)},\quad a=P^-(D).
$$
本篇 $a$ 是最小素因子，允许 $a=q$。第一类为 $C>X^{1/6}$ 的零目标及其中 $16k^2\le D$ 的非零目标，$k=D/(\operatorname{ord}_p9,\operatorname{ord}_p25)$。这些目标的整周期比例至多 $1/D$，故可按 $5 I(D)/D$ 付一次均值；在 (335) 中只需 $\gamma=1$ 的投影界。这里 $I$ 按 (1608)。所有分组均按真值，一颗只取其实际目标所属组。检验函数与历史不变。

### 2.1 两侧的共同指标

$C>U_+$ 仍按 THREECOLORS §§2–3 付 $\mathcal B$ 及须另付的组。$C\le U_+$ 时 $C^3<T$。若 $D$ 是素数，直接按该文 §3 第一组。若 $D$ 合成，取
$$
                     e=D/a,\qquad Ce=M/a<X/3.
$$
当 $C^3e\le T$，令 $Y=T/C^3$，则 $a\ge D/Y$。因为 $a$ 最小，至少两个按重数计的素因子过大，按该文 §3 第二组另付。两处均与 $C>U_+$ 的相应组**合并后**用一次 (1831) 的界。其余位置 $u=C$、此 $e$ 有 $u^3e>T$。注意 $I(D)\le 2 I(e)\le2\cdot 2^{\omega(e)}$。

先收 $X^{1/6}<C\le U$。由 QUARTERWEIGHT §2 在这一区间对两族 $(u,u,u)$ 使用 (1144) 的证明，取 $w=\sqrt X/U$ 有
$$
       \sum_{p:X^{1/6}<C\le U}\frac{w}p
           \le\frac{2.11}U\sum_{u\le U}1\le1.1.                    \tag{1861}
$$
只对须收的位置作 Hölder，之后放宽 $u=C$ 到 $u\mid C$，再把唯一选出的 $e$ 放宽到 (1857) 的全部 $e$。于是
$$
     \sum_p\frac{C I(D)}p
       \le 1.1^{2/3}
          \left(\sum_p\frac{C^3 I(D)^3}{p\,w^2}\right)^{1/3}
       \le 1.1^{2/3}(\mathcal D^{(3)})^{1/3}.                       \tag{1862}
$$
$u e\mid M$，故分裂条件确实成立。均值乘子由 $1/M\le2X/((X-1)p)$ 统一给出。

### 2.2 中段 $U<C\le U_+$

此处有 $D\ge X/(2U_+)$，$e\ge\sqrt D>X^{.36}$，故 $C^3e>X^{1.08}>T$。若 $q\le R$，则 $e\ge X/(2U_+R)>X^{.72}$，且 $P^+(e)\le R$。单一 $e$ 用 $I(D)\le2\tau(e)$ 就能由 $\mathcal P$ 收回。

余下 $q>R$。因 $D$ 合成，$q\mid e,\ P^+(e)=q$，即便只有一个不同素因子也成立。由 [BLEND (335)](BLEND.md) 或 [BARE §2.1](BARE.md)，$\kappa_q=1$，$j(d)=\sum_{f\mid d}\mu(d/f) f/I(f)$ 非负且 $\le d$。这部分贡献的范数至多以下向量的欧氏范数：
$$
           \left(\sqrt d\sum_{p:q_p=q,\ d\mid r_p} I(r_p)/D_p
                                              \right)_{q,d}.       \tag{1863}
$$
用于 (1863) 的 $p$ 仍仅是此组真位置，含对角。对每个位置 $I(r)\le 2\tau(e)$，$1/D\le(2X/(X-1))C/p$。把 (1863) 的每项按 $d\mid r$ 分两次处理。

1. $qd\mid e$。取 $u=C$，商 $w=M/(ue)=a$ 落在某一箱，$3\le a\le q$。去掉公共因子 $4X/(X-1)$ 后，上界为 $\sqrt d\sum_H A_{q,d,H}$，整向量由 $\mathcal T_0$ 控制。
2. $qd\nmid e$。必有 $a\mid d$、$a=P^-(d)$，且 $d'=d/a$ 有 $qd'\mid e$。因为 $qd\mid D$ 而 $e=D/a$，只能是满 $a$ 次幂被截去；若 $a=q$，则 $r=1$，本情形为空。映射 $(q,d)\mapsto(q,d',a)$ 在这一部分**不依赖于具体素数**，且为单射。对固定 $q,d',H$，先把 $a\in H$ 的各行作平方和。去掉同一因子 $4X/(X-1)$ 后，它至多
$$
     \sum_{a\in H} a d'
       \left(\sum_{p\ {\rm 对应于}\ (q,d',a)}
                                  C\tau(e)/p\right)^2
          \le h_H d' A_{q,d',H}^2 .                                \tag{1864}
$$
事实上每个位置在本组有唯一 $a$，先用 $a\le h_H$，再把非负和移进平方。按 $q,d',H$ 相加得 $\mathcal T_1^2$。

两部分投回相同 $(q,d)$ 时用三角不等式。故 (1863) 的范数至多 $4X(\mathcal T_0+\mathcal T_1)/(X-1)$。这一步在改变内层分组以前保留了外层 $d$ 的整次幂。若不分箱就以 $q$ 代替 $a$，(1864) 的系数会抵消大 $q$ 的收益。

综上，对 $j\ge2^{18}$，除 (1831) 那四组之外仍须收取的部分至多
$$
           \frac{10X}{X-1}
             \left(1.1^{2/3}(\mathcal D^{(3)})^{1/3}+\mathcal V\right).
                                                                    \tag{1865}
$$
这里把 4 统一放大到 10。没有重启历史，也没有把同一面板的不同目标假设同时成立。

## 3. 对照量，不用素数分裂误差

以下各和只过奇数。写 $J_1(a)=a/\varphi(a)$，按 (1708) 和 (1729)，$a\le X$ 有 $J_1(a)<j$，且
$$
 \sum_{a\le X}\frac1{\varphi(a)}<.455j,\quad
 \sum_{a\le U}J_1(a)\le1.296U,\quad
 \sum_{a>U}J_1(a)/a^2\le.65/U .
$$
中式可直接展开 $J_1$ 并用 (1708) 中的 Euler 积。对照量并非由真表的舍入产生。

### 3.1 四个一次和

$\tau_b(n)$ 表示有序 $b$ 因子分解数。每个素幂至少有 $b$ 种分配，故 $b^{\omega(n)}\le\tau_b(n)$，又 $\varphi(st)\ge\varphi(s)\varphi(t)$。因此
$$
 \overline{\mathcal D^{(3)}}\le
       \frac{4U^2}{Xj}\sum_{u\le U}J_1(u)
                      \sum_{e\le X}\frac{\tau_8(e)}{\varphi(e)}
      \le 4\cdot1.296\cdot .455^8\frac{U^3 j^7}X\le D^\sharp .
                                                                    \tag{1866}
$$
其余两端照 [QUARTERWEIGHT §4](QUARTERWEIGHT.md)，得
$\overline{\mathcal B}\le.952j^{1/3} X^{-.27}$，$\overline{\mathcal F}'\le275000 X^{-229/840}$。

对中段小 $q$ 取 $\sigma=2l/(5N)<1/4$，则 $R^\sigma\le j^{1/4}$。用 $J_1(e)\le j$、$1<(e/X^{.72})^\sigma$，有
$$
 \overline{\mathcal P}
   \le \frac{.65}U 2^{-.288N}
        \prod_{3\le t\le R,\ t\ {\rm prime}}
                             (1-t^{-1+\sigma})^{-2}
   \le \frac1U\, 2^{-.288N+2l+6+3j^{1/4}}.                          \tag{1867}
$$
验证乘积时令 $y=t^{-1+\sigma}\le t^{-3/4}<1/2$。在 $[0,\log R]$ 用指数函数的割线，上估 $t^\sigma$。按 [EARLY (65)–(66) 及其后](EARLY.md) 有
$$
  \sum_{3\le t\le R,\ t\ {\rm prime}} y
 \le \log\log R+.30+
        (j^{1/4}-1)(1+.61/\log R)
 \le \log j+.30+j^{1/4}.
$$
最后一步用 $\log R\ge(5N/8-1)\log2>j^{1/4}$。因为 $2(-\log(1-y)-y)\le y^2/(1-y)$，余项至多 $2\sum_{n\ge3}n^{-3/2}\le 2\sqrt2<3$。再用 $\exp(4)<64,\ 2/\log 2<3$ 即得第二式。

### 3.2 商所在的箱

对 $s\le X/3$、$q>R$ 有
$$
     \sum_H\pi_{s,H}^q\le3,\qquad
     \max_H h_H\pi_{s,H}^q\le 8q/R .                               \tag{1868}
$$
前者用长度 $X/(2s)$ 中至多 $X/(4s)+1$ 个奇数。后者仅需考虑含合适 $w$ 的箱。单格时 $4s h_H/X<4$；否则 $h_H<2w$，整数个数至多 $2^c/R\le q/R$，也足够。

令 $A^*_{q,d}$ 为 (1859) 第一式中不计分箱、各项改用 $1/(2jb)$ 的对照和。用 $\tau(km)\le\tau(k)\tau(m)$ 有
$$
 \begin{split}
 A^*_{q,d}
 &\le\frac{.65}{2jU}\frac{\tau(qd)}{\varphi(qd)}
                          \sum_{m\le X}\frac{\tau(m)}{\varphi(m)}
   \le\frac{.07j}U\frac{2\tau(d)}{(q-1)\varphi(d)},\\
 \sum_H\overline A_{q,d,H}
       &\le3 A^*_{q,d},\qquad
 \sum_H h_H\overline A_{q,d,H}^2
       \le(8q/R) A^*_{q,d}\sum_H\overline A_{q,d,H}
       \le(24q/R)(A^*_{q,d})^2 .
 \end{split}                                                       \tag{1869}
$$
对 $d$ 用 $\tau(d)^2\le\tau_4(d)$，在素幂 $t^a$ 上是 $(a+1)^2\le\binom{a+3}{3}$。所以
$$
 \sum_{d\le X}\frac{d\tau(d)^2}{\varphi(d)^2}
        \le j(.455j)^4 .
$$
又 $\sum_{R<q\le X}4/(q-1)^2\le8/R$，$\sum_{R<q\le X}4q/(q-1)^2\le16j$，分别用全部整数尾积分和调和和。由 (1869) 可得
$$
           \overline{\mathcal T}_i \le
                       \frac{j^4}{U\sqrt R}\qquad(i=0,1).          \tag{1870}
$$
两式去掉公共项后的平方常数分别至多 $9\cdot.07^2\cdot8\cdot.455^4$、$24\cdot.07^2\cdot16\cdot.455^4$。后一式中的节省正来自 (1868) 的第二项。

## 4. 合并

在 $Z D^\sharp$ 对 $1.1^{2/3}x^{1/3}$ 作切线，斜率为 $\lambda$。代入 (1860)、(1866) 后，(1865) 括号内至多
$$
       1.1^{2/3}(Z D^\sharp)^{1/3}+Z\overline{\mathcal V}.          \tag{1871}
$$
下表对六笔费用各列出在**乘 $j^2$ 后**负二进对数的下界。仅用 $N\ge120 l,\ j\ge120N,\ j^{1/4}\le .011N$。三式都在 $j=2^{18}$ 验算，前两式同由 $j/l$ 递增，末式由 $j^{1/4}\sqrt l$ 递增。

|项|下界|对所有 $j\ge2^{18}$ 的保守下取值|
|---|---|---:|
|立方项|$N/24-(7/3+2)l$|12|
|$\mathcal P$|$(.288-1/12-1/8-.033)N-4l-6$|22.8|
|$\mathcal T_0,\mathcal T_1$ 各自|$(5/16-1/12-1/8)N-6l-1$|116|
|$\mathcal B$|$j/50-N/8-7l/3$|4872|
|$\mathcal F'$|$(229/840-1/4)j-N/8-2l-19$|5537|

例如立方项的指数由 $U^3Z/X=2^{-N/8}$ 得到；乘子 $(1.1^2\cdot.01)^{1/3}<1$。每项都小于 $1/(64j^2)$。因 $6\cdot10.01<64$，(1865) 从 $2^{18}$ 起合计小于 $1/(2^{18}-1)$。在先的窗用 QUARTERWEIGHT §5 估出的整笔 $.0034$，故
$$
       .09+.0034+\frac1{2^{18}-1}<.09389 .                         \tag{1872}
$$
仍按 (1831) 支付另四组。由 BARE §2.3 所用的同一首次越线比较即得 (12)。这项充分性只用 (1860)，不需要另证 (1610)。

[ALLPOWERS (1833)–(1835)](ALLPOWERS.md) 的形式表也说明，单个域或表示的那些数值限制不足以给 (1860) 的最后一行。该表各改动位置的 $C>X^{5/8}/2>U_+$，全零实际损失已由 $\mathcal B$ 的 $C^3>T$ 支逐颗收齐，见 QUARTERWEIGHT §5.1。若最后一行成立，则每个改动窗的这项费用不超过 $1/j^2$，两窗无法在同一非负检验下越线，与 (1834) 冲突。这里不涉及改表是否保留真函数方程，不是 GRH 的逻辑独立性证明。

## 5. 校准模型内，包括平方和的本行噪声（P-GRH-70 续，CONDITIONAL）

使用 [BRIDGEMODEL §1.1](BRIDGEMODEL.md) 的随机表：在每行 $M$ 上以 $L(M)/\log(2M+1)$ 留行，条件于留行后从阶 $M$ 的循环群均匀独立取两个元素。样本计算 (1860) 时，对照量不变，$p$ 换成留下的 $2M+1$，两条幂条件换成相应的指标整除。这里在引用有限段的 (1817) 时只用开头第一族 $(1,1,1)$ 的 RH。

各个一次和的期望由 (1816) 逐项上估为对照量的 $7.5$ 倍。对每个 $(s,u,H,q)$，设 (1858) 的计数为 $n$。由于 $L(M)\le2J_1(M)\le3.3\log V$，有
$$
   E S_{j,H}^{q,*}(s;u,u)
     \le\frac{3.3 n\log V}{X V u^2}
     \le 3l\,\frac{\pi_{s,H}^q}{2jb}.
$$
因为 $b=u^2\varphi(s)$，$\log V<l$。这只估到范数里各坐标的均值，还须处理同一行的随机贡献。

对 (1859) 的两个向量分别记第 $M$ 行的贡献为 $Y_M$，已含 $\sqrt d$ 或 $\sqrt{dh_H}$。给定 $u,e$ 和 $M$，$q=P^+(e)$、箱 $H$ 都已固定。相应向量的非零项只在 $d\mid e/q$，有
$\sum_{d\mid e/q}d\le(e/q)\tau(e)$，且 $h_H<2q$。单位行中至多 $\tau(M)^2$ 个 $(u,e)$，不假设它们独立，先用 Cauchy，再用 $u$ 整除两个指标的概率 $u^{-2}$。因 $e\le X/U$，
$$
 \begin{split}
 \sum_M E\|Y_M\|^2
 &\le\sum_{M<X}\tau(M)^2\sum_{\substack{ue\mid M\\u>U}}
                     \frac{2e\tau(e)^3 u^2}{X^2}\frac1{u^2}\\
 &\le\frac2{XU}\sum_{M<X}\tau(M)^7
 \le\frac2U(1+\log X)^{127}
 <X^{-1/5}.                                                       \tag{1873}
 \end{split}
$$
$\tau(M)^7\le\tau_{128}(M)$ 可在每个 $t^a$ 上看：给定七个 $0$ 到 $a$ 的整数，对 $i=1,\ldots,a$ 记录其中哪些不小于 $i$，再按 128 种子集分别计数。计数总和 $a$，每个原整数能由含其下标的子集计数之和找回，故为单射。对前 127 个因子取调和和即给求和界。最后用 $1+\log X<j$ 及 $1+127l<.04j$。

不同行独立，故 $E\|\sum Y_M\|\le\|\sum E Y_M\|+(\sum E\|Y_M\|^2)^{1/2}$。对每个范数，$3l$ 倍的对照以外只须再加 $X^{-1/10}$。又
$$
      \overline{\mathcal B}\ge 1/(12jU_+)
$$
由取 $U_+<u\le2U_+,\ X^{1/5}<e\le2X^{1/5}$ 得到。确实 $u^3e>X^{1.01}>T$，$ue\le X^{31/32}$，$u\le X/300001$，奇数个数各不小于区间长度的 $1/3$，且 $b\le u^3e$，$K_j=12$。因而 (1860) 最后一行的失败概率在每个 $j$ 至多
$$
        \frac{3l+24j X^{.17}}Z
             \le 32j X^{-.08}< X^{-1/16}.
$$
按 $\sum_{j\ge2^{18}}2^{-j/16}<24\cdot2^{-16384}$，与前面各窗的 $21039939\cdot10^{-15}$（QUARTERWEIGHT §5.1）和有限段的 $.000252329$ 合并，(1860) 在模型内失败概率仍小于 $.000252351$。没有以此给真表赋概率。

## 6. 核验

[beyond.py](code/beyond.py) 的第一部分作有理运算，验证 (1866)–(1873) 中的常数及起点单调性用的比较。枚举 $4\le j\le13$ 的奇 $s\le X/3$，$R=2,4,8,16,64$，用 $q=R+1,2R+3,9R+1$（允许合数）的 40920 个例子检验 (1868)。两上界 3 和 8 对应的最大样本分别 $819/512$、$63/16$。另对 $D<10^5$ 的全部 40408 个奇合数逐个查 $d\mid r$。85373 项保留 $d$，66730 项除去最小素因子，其中 34331 项余下非平凡 $d'$。在本目录运行

~~~sh
python3 -I -B -S code/beyond.py | cmp - code/receipts/beyond.txt
~~~

### 6.1 真数据上检验分箱和删因子（P-GRH-84 续，FINITE COMPUTATION）

对 $10^7<p\le2^{39}$ 的 10575634156 颗惰性素数，保留 $C^5>X$ 的全部 129009 颗。按 $X=2^j,\ j=23,\ldots,38$，用 (1856) 的相同公式。$U$ 的下取整从 29 至 320，均有 $(\lfloor U\rfloor+1)^5>X$，故所需 $U<u\le U_+$、$u\mid C$ 不丢。逐一以 fibrekit 和直接模幂检验 $p$ 与 $C$，核查 $D=M/C$ 使两幂为 1，且对 $D$ 每种素因子除一次就不成立。这里是远小于正式范围的检验，不强加另篇的 $u\le X/300001$，亦未按目标过滤。第 23 窗有下端截断。

对每个 $u$ 枚举 $e\mid M/u$，按 (1859) 全部限制，取正整数
$w_p=\lfloor2^{32}X/p\rfloor+1$，用 $w_p/(2^{32}X)$ 代 $1/p$ 作外包。把 $u\tau(e)w_p$ 同时计入按 $(q,d)$ 和 $(q,d,H)$ 的字典，平方和计完再除公共分母。共 51060 组 $(p,u)$，198501 项 $(p,u,e)$，767453 项 $(p,u,e,d)$。$w=M/(ue)>R$ 的 $(p,u,e)$ 有 60155 项。作为核对还计算
$$
  B_*^2=\sum_{q,d}d
       \left(\sum_{\substack{p:q_p=q\\d\mid r_p}}
           \frac{I(r_p)C_p w_p}{2^{32}X}\right)^2,
   \qquad T_*^2=\sum_{q,d}qd\left(\sum_H A_{q,d,H}\right)^2.
$$
这里 $B_*$ 只算 $U<C\le U_+$，$D$ 合成、$q>R$、$C^3(D/P^-(D))>T$ 的 42958 个真位置。第 25 窗另有 1 颗未过最后的严格比较，已排除。$I$ 以 $3^{10}$ 通分。其 $d\mid r$ 分别有 147708 项落在 (1863) 后的第一种处理和 113356 项落在第二种。各窗逐行检验 $P^-(d)$ 恢复和 $B_*^2\le8(\mathcal T_0^2+\mathcal T_1^2)$，这个检验中的两范数也用相同的上整输入。最后一列仅比较这份上整输入的两个范数，未以分母上界作真比值上界。

|$j$|$\mathcal T_0$ 上界|$\mathcal T_1$ 上界|$B_*$ 上界|$\mathcal T_1/T_*$ 上界|
|---:|---:|---:|---:|---:|
|23|.003243365430|.006284614400|.001209776678|.123240|
|24|.006992545662|.012357936642|.001239191666|.148942|
|32|.002438924730|.004978680598|.000495012787|.094700|
|38|.001355706329|.002818102299|.000227938821|.064144|

第 24 窗是末列最大上端。全部整数分子和其他窗在 [收据](code/receipts/beyondcheck.txt)。这里检验的是 (1863)–(1864) 的分组与计价，未检验 (1860) 所需的分裂主项平均。

从 BRIDGE 的 256 块原标签开始，g++、libzstd、Python 3 标准库。两批抽取依次墙钟 $95.3252,757.649$ 秒，CPU $29.3344,222.202$ 秒，峰值不超过 1792 KiB。Python 核对墙钟约 241 秒。

~~~sh
set -euo pipefail
bash code/beyondrows.sh 0 32
bash code/beyondrows.sh 32 256
sha256sum -c code/receipts/beyondrows.sha256
python3 -I -B -S code/beyondcheck.py full | cmp - code/receipts/beyondcheck.txt
~~~
