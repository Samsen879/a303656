# 第一类的统一次数下界 $X^{3/4}$ 除以对数因子

**(1612) 用域补记。** 涉及该笔预算时，继承的基本付款和圆分域等调用按 [USEFIELDS](USEFIELDS.md) 的完整清单；下文简表中个别分支的“只用”限该分支自身。逐字 GRH 不变。

## 1. 定理（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [JUMP (1738)–(1740)](JUMP.md) 的原 [D-CRIT §10 (12)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md)，schedule C、固定 parity、目标一次指定及新旧同一历史。对每个整数 $j\ge256$ 令 $X=2^j,\ V=\log X,\ L=\lceil\log_2 j\rceil$。素数只取 $X<p\le2X,\ p\equiv3\bmod4$。定义
$$
   M=(p-1)/2,\quad h=\operatorname{ord}_p9,\quad g=\operatorname{ord}_p25,
     \quad C=M/[h,g],\qquad Z_j=\frac{X^{3/4}}{2^{87}j^3 L^2}.           \tag{1750}
$$
对 1 和最大素因子只出现一次的正奇数 $a$，取 [HIGHDEGREE (1699)–(1702)](HIGHDEGREE.md) 的第一类。完整量和保留量分别为
$$
 \begin{split}
    F_j(a)&=\sum_{p}\ \sum_{\substack{u\mid C,\ u>X^{1/6}\\a\mid M/u}}u/p,\\
    F_j^\dagger(a)&=\text{同一和，仅取 }
          b=u^2\varphi(ua)>B_j(a),\qquad u^3 a>Z_j.                    \tag{1751}
 \end{split}
$$
这里 $B_j(a)$ 如 (1699)。后两个条件不看 $p$，可先判定分母，再调用完整分裂计数差。两族的次数为 $b,2b$。第二类 $Y_j^\dagger$ 用 (1739)，允许那里的逐颗收缩；$\mathfrak G$ 是 [BARE (1609)](BARE.md) 的同一有限段。

**定理。** 在上述 GRH 下，只须下列一个算术条件就有每个有限面板的原 (12)、(N)、LP，再加 A2 和 V 得 [REPORT §3.1](REPORT.md) 的零密度结论。
$$
 \boxed{\quad
      \sqrt{\mathfrak G}+10\sum_{j\ge256}\frac{X}{X-1}
                \big(\mathcal B(F_j^\dagger)+1.664Y_j^\dagger\big)
                    \le .09205 .
       \quad}                                                        \tag{1752}
$$
同样可用 (1704) 的三条输入，将两个函数均换成上标 $\dagger$。条件 (1752) **尚未证明**。与 (1740) 相比，右端不变，左端不增。第一类所有剩余域都有
$$
 b>\max\left(B_j(a),\frac{X^{3/4}}{1.65\cdot 2^{87}j^3 L^2\log V}\right).
                                                                      \tag{1753}
$$
这由 [NEARDEGREE §2](NEARDEGREE.md) 的 $ua/\varphi(ua)<1.65\log V$ 得到。特别地，对 $0<\epsilon\le1$，
$$
 j\ge \max\{256,(144+8\lg(1/\epsilon))/\epsilon\}
              \quad\Longrightarrow\quad b>X^{3/4-\epsilon},           \tag{1754}
$$
其中 $\lg=\log_2$。分母的二进对数小于 $88+6\lg j$。在 $v=\lg(1/\epsilon)$、$j_0=(144+8v)/\epsilon$ 处，$\lg j_0\le8+(1+12/144)v$，而 $(88+6\lg j)/j$ 递减。第一类不再有辅助约数导致的 $2/3$ 的统一指数损失。**没有**得到 $X^{3/4}$ 以上的充分 GRH 平均。

本篇新增 GRH 只在 (1762)，取两族 $(u,u,u)$ 的 [LOGSPLIT (1144)](LOGSPLIT.md) 第二式。沿用 JUMP §1 所列两族 $([s,t],s,t),(Cd,C,C),(ua,u,u)$，真指标的两族 $(m_c,Cc,Cc)$ 与第一族 $([60,m_c],Cc,Cc)$，两族 $(C,C,C),(Cc,C,C)$ 与第一族 $([60,Cc],C,C)$，其中 $c,m_c$ 分别按 EXACTSIEVE 和 PLAINPOWER 的辅助下标。高幂、虚质量与补偿用第一族 $(1,1,1)$。取奇素数倒数和时在 §3 给出初等估计。

## 2. 单颗的短约数和

**关键。** 对每个 $(p,u)$，若 $R=M/u$ 含许多小素因子，短约数能产生大权。把各素数的放大倍数写成 Euler 乘积，再展开成 $R$ 的平方自由约数。展开时允许用到**整个** $F_j$，包括待付的小次数部分。这个总量只以 $1/22$ 次幂返回，可在有限个窗上解不等式。

固定窗，省略下标。用 $I(t)=4/3$（奇素数 $t\le31$）及 $I(t)=2$（$t>31$），$I(n)$ 只乘不同素因子。用 $w(e)=\prod_{t\mid e}(I(t)-1)$，$e$ 限平方自由数，$J(d)=\sum_{f\mid d}\mu_{\rm ar}(f)(d/f)/I(d/f)$。对非负表 $G$，
$$
 \begin{split}
 \mathcal L(G)^2&=\sum_\ell\sum_{P^+(d)<\ell} J(d) I(d)^2
       \left(\sum_{\substack{P^+(e)<\ell\\(d,e)=1}}
                           w(e)G(\ell de)\right)^2,\\
 \mathcal B(G)&=\tfrac43G(1)+2\mathcal L(G).
 \end{split}                                                         \tag{1755}
$$
$\ell$ 取奇素数，$P^+(1)=1$，所有变量只取奇数。用 (1751) 中的 $(p,u)$，放 $Y=Z_j/u^3$。只看 $Y\ge1$，取表 $G_{R,Y}(a)=\mathbf1_{a\mid R,\ a\le Y}$。放
$$
 \begin{split}
  D_t&=\left(1+\frac{I(t)-1}{t^{5/8}}\right)^2+\frac{I(t)}{t^{1/4}-1},\\
  T_t&=J(t)I(t)^2=I(t)(t-I(t)),\\
  b_t&=\min\{T_t,D_t^{11}-1\},\qquad
  H(R,Y)=\prod_{\substack{t\mid R\\t\le Y}}(1+b_t).
 \end{split}                                                         \tag{1756}
$$
这里 $b_t$ 是权，与次数 $b$ 区分。下列显式界在 §5 复核：
$$
  \prod_t\frac{D_t^{11}}{1+b_t}\le2^{252},\qquad
  \prod_t(1+b_t^2/T_t)\le2^{1003},\qquad
  b_t\le2048 t^{-1/4}.                                                \tag{1757}
$$

在 (1755) 的内和用 $\mathbf1_{\ell de\le Y}\le(Y/\ell de)^{5/8}$，保留所用素数均除 $R$ 且不超过 $Y$。按 $t\mid d$ 与否分两种情况。若不除 $d$，允许 $e$ 中指数为 0 或 1 得到 $D_t$ 第一项。若除 $d$，则 $t\nmid e$，且
$$
       \sum_{i\ge1}J(t^i)I(t)^2 t^{-5i/4}
          \le I(t)\sum_{i\ge1}t^{-i/4}
          =I(t)/(t^{1/4}-1)
$$
由 $J(t^i)\le t^i/I(t)$。去掉 $t<\ell$ 的限制，$\sum_\ell\ell^{-5/4}\le\int_1^\infty x^{-5/4}\,dx=4$。于是
$$
 \mathcal L(G_{R,Y})\le
   2Y^{5/8}\left(\prod_{\substack{t\mid R\\ t\le Y}}D_t\right)^{1/2}
   \le 2\cdot2^{252/22}Y^{5/8}H(R,Y)^{1/22}.                         \tag{1758}
$$
没有把 $D_t$ 乘积取到所有 $t$。在 (1757) 中取到所有 $t$ 的是不同的两个乘积。

## 3. 展开后的第二个和只花原来的范数

记 $F^\#=F_j-F_j^\le-F_j^\dagger$，即在 (1700) 的 $F_j^>$ 中只取 $u^3a\le Z_j$。以下 $\sum'$ 指 (1751) 第一行在 $a=1$ 的 $(p,u)$ 再要求 $Y\ge1$。置
$$
 A_j=\sum'\frac up Y^{2/3},\qquad
 E_j=\sum'\frac up Y^{-1/4}H(R,Y).
$$
有 $F^\#\le\sum'(u/p)G_{R,Y}$ 以及 $F^\#(1)\le A_j$。由 (1758) 的三角不等式和 Hölder，因 $\frac58=\frac23\frac{21}{22}-\frac1{4\cdot22}$，
$$
 \mathcal L(F^\#)\le
              2\cdot2^{252/22} A_j^{21/22} E_j^{1/22}.                \tag{1759}
$$

令 $b(d)=\prod_{t\mid d} b_t$，这里 $d$ 只取平方自由数。展开 $H$，空集的总价至多 $F_j(1)$。每个非空集的乘积写成 $\ell d$，$\ell$ 为最大素因子，则 $Y^{-1/4}\le\ell^{-1/4}$，且 $\ell d\mid M/u$。所以
$$
 \begin{split}
 E_j&\le F_j(1)+
   \sum_{\ell<X}\frac{b_\ell}{\ell^{1/4}}
            \sum_{P^+(d)<\ell} b(d) F_j(\ell d)\\
 &\le F_j(1)+\mathcal L(F_j)
     \left(\sum_{\ell<X}\frac{b_\ell^2}{\ell^{1/2}}
               \prod_{t<\ell}(1+b_t^2/T_t)\right)^{1/2}
 \ \le\ 2^{514}\sqrt{\log j}\,\mathcal B(F_j).                          \tag{1760}
 \end{split}
$$
第二行在 $\mathcal L$ 只用 $e=1$ 及平方自由 $d$，在 $(\ell,d)$ 用 Cauchy，分母为 $J(d)I(d)^2=\prod_{t\mid d}T_t$。最后用 (1757) 和 $\sum_{\ell<X}1/\ell\le3\log j$。确实取 $s=1+1/V$ 时，各 $\ell^{1/V}\le\mathrm e$，且
$$
  \exp\left(\sum_{\ell<X}\ell^{-s}\right)
       \le \prod_{\ell<X}(1-\ell^{-s})^{-1}
       \le 1+\int_1^\infty x^{-s}\,dx=1+V<j
$$
由有限乘积的正项展开得出。于是 $3\cdot2048^2\cdot2^{1003}<2^{1028}$ 足够。这里的全表 $F_j$ 是必要的，因为乘积 $\ell d$ 可能超过 $Y$。

由 (1755)、(1759)、(1760)，$2+(252+514)/22<37$，故
$$
  \mathcal B(F^\#)\le \tfrac43 A_j+
   2^{37}\big(A_j(\log j)^{1/42}\big)^{21/22}
                        \mathcal B(F_j)^{1/22}.                        \tag{1761}
$$

## 4. GRH 付款与有限窗上的吸收

现在仅对 $X^{1/6}<u\le Z_j^{1/3}<X^{1/4}$ 的两族 $(u,u,u)$ 使用 GRH。在 (1144) 第二行取 $d=u^2\varphi(u)\le X^{3/4}$，$\log(64c)<7$。由 (1708) 的 $u/\varphi(u)<V$，并用 $V>177$，得
$$
    \sum_{p:u\mid C}\frac1p
        \le\frac{.351}{u^3}
              +\frac{2.221(.75+7/177)}{\sqrt X}
        \le\frac{2.11}{\sqrt X}.                                      \tag{1762}
$$
对这些奇数 $u$ 求 $1/u$ 的和，第一项不超过 $X^{-1/6}$，余项用步长 2 的递减积分至多 $V/24$，故合计 $<.042V$。所以
$$
 A_j= Z_j^{2/3}\sum_u\frac1u\sum_{p:u\mid C}\frac1p
       \le\frac{j Z_j^{2/3}}{16\sqrt X}
       \le\frac{2^{-62}}{j(\log j)^{4/3}}.                            \tag{1763}
$$
此处 $2.11\cdot.042\cdot.694<1/16$，$L\ge\log j$。记 $c_j=X/(X-1)$。由递减积分和 $\log255>5.5$，
$$
 \sum_{j\ge256}c_j A_j(\log j)^{1/42}
 \le 2^{-62}\frac{2^{256}}{2^{256}-1}\frac{42}{13}(\log255)^{-13/42}
 <2^{-61}.                                                          \tag{1764}
$$

给定任意整数 $m\ge256$，置 $x=\sum_{j=256}^m c_j\mathcal B(F^\#)$。由 (1752) 的非负性和 (1717) 对整张 $F_j^\le$ 的上界，
$$
  \sum_{j=256}^m c_j\mathcal B(F_j)
   \le x+(.09205+.002143575000001)/10<x+.00942 .
$$
将 (1761) 乘 $c_j$ 求和并用 Hölder，有
$$
   x\le\tfrac43 2^{-61}+2^{37}(2^{-61})^{21/22}(x+.00942)^{1/22}.
                                                                       \tag{1765}
$$
右端在 $x=.00000034$ 处小于 .000000329508257，且右端除以 $x$ 在 $x>0$ 上严格递减。故对全部 $m$ 有 $x<.00000034$，允许上确界取等。未假定完整无穷和先验有限。新增的总价至多 .0000034，直接代回 JUMP 的最终预算，得到
$$
 .09205+.002143575000001+.000124385348127+.000015535243533
       +.0000034=.094336895591661<.094337679105.                       \tag{1766}
$$
右界来自 [BARE (1612)](BARE.md)。这一步沿用导出 (1740) 时的各项付款，在 (1706) 对第一类增加 $10x$。不能把 (1752) 直接当成 (1740) 的前提。若用 (1704) 的替代输入，其两项费用按 HIGHDEGREE (1718) 合计不超过 .002006168440001，连同 $\sqrt{\mathfrak G}\le .09$ 仍小于 .09205。

## 5. 常数、重放和量级

$t\le65536$ 的 6541 个奇素数逐个处理。对 $z=t^{-1/8}$ 用 $2^{-68}$ 格向上取整，整数八次幂比较确认。代入 $D_t^{11}$ 后上整至 $2^{-72}$ 格。$x/(1+\min(T_t,x-1))=\max(1,x/(1+T_t))$ 不减，故两种乘积的局部因子都可用上端计算。每次相乘再向上舍至同格。第一乘积至多 $3759\cdot2^{240}<2^{252}$，最后一次非平凡修正是 $t=233$。第二乘积的有限段至多 $2182\cdot2^{975}<2^{987}$，这一段的 $b_t t^{1/4}\le1832$。

对余下 $t$ 令 $z=t^{-1/4}<1/16$。由 $2z^{3/2}+z^4+2/(1-z)<2.17$，有
$$
 D_t\le1+2.17z,\qquad
 D_t^{11}-1\le16((1+2.17/16)^{11}-1)z<50z<T_t .
$$
中间用 $( (1+2.17z)^{11}-1)/z$ 逐项不减。故第一乘积的尾因子全为 1。又 $T_t>1.9t$，第二乘积的尾部对数至多
$$
 \frac{2500}{1.9}\int_{65536}^\infty x^{-3/2}\,dx
       \le10.279606<16\log 2 .
$$
这证明 (1757)。以下是 (1753) **只用新界**的结果，小 $j$ 仍可用 (1705) 取大。用 $1.65\log V<1.65L$ 后将分母放大至严格大于它的二次幂 $2^h$。

|$j$|1280|1536|2048|4096|8192|16384|65536|1048576|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$h$|130|130|132|135|138|142|148|161|
|$\log_X b$ 下界|.648437|.665364|.685546|.717041|.733154|.741333|.747741|.749846|

~~~sh
python3 -I -B -S code/dualdiv.py | cmp - code/receipts/dualdiv.txt
python3 -I -B -S code/dualsample.py | cmp - code/receipts/dualsample.txt
~~~

小规模测试用 $Z=2^{16},2^{20},2^{24},2^{28}$，无次数筛，另将 $b_t$ 向下取 $2^{-24}$ 格作任意正测试权。对 74 组合成 $(R,u)$ 和 $10^7<p\le10500000$ 的 15546 颗惰性素数中 $u\mid C,\ u^6>2^{23}$ 的全部 20 个 $(p,u)$，枚举 $a\mid R$ 及其 $(\ell,d,e)$ 分解，核 (1758) 第一个界、三角不等式、短表到全表的包含、完整平方自由展开及 (1760) 前两个不等式。用 $e=1$ 的下界前先以全表直接算 Cauchy 两端。每个 $Z$ 两批的分解项分别为 14873 和 453。缩小测试只检验代数，未在 $2^{256}$ 处枚举。

## 6. 限制

[HIGHDEGREE §6](HIGHDEGREE.md) 的改动表检验仍然适用。只取 [PAIRPROJECTION (1501)–(1503)](PAIRPROJECTION.md) 的两窗中改动的那部分，目标全零。第一类在 $C^6>X$ 覆盖它们。若 (1752) 的高次数价可由改动后仍保持的分裂界等数值约束推出，则对该表取 $\mathfrak G=0$。因 (1762) 只需保留的 $(u,u,u)$ 估计，其余步骤仍成立。按 (1706) 第一类和 (1766) 的上界，首次越线轮的检验内积小于 .094337679105，却又至少 $1/5$。故需要那组数值约束以外的输入。这里没有改动实际问题，也没有得到 GRH 对真实 (1752) 的逻辑独立性。
