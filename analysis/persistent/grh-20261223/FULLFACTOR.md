# 真实满阶、超过平方根的素因子和共同的低位

## 1. 真位置引理（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本篇在作任何局部替换**以前**选取真素数。需要在一个窗口中找到很多不同的商，同一个商又有足够多的真位置，并保证两个真实阶都满。还要能够把第一次得到的一批商一起指定为第二个窗口的因子。用 [UNITTRACE §§2–3](UNITTRACE.md) 的对数权及 [PLACEMENT §3](PLACEMENT.md) 的分裂筛，改变两个筛的先后次序。库内相关引理也查了 SINGLETRACE、ORDERBINS、ABOVEHALF；没有引用外部大素因子或原根结果。

整数 $j$ 满足 $X=2^j,\ V=\log X,\ L=\log V\ge2^{2^{3000}}$。记
$$
 \eta=L^{-8},\quad Y=X^{1/2-\eta},\quad Z=X^{1/2+\eta},
 \qquad W=L^{30},\qquad Q=\exp(V^{1/4}).
$$
给奇数 $K$ 和 $t=15^b$，满足
$$
 b\in\mathbb Z_{\ge1},\quad t\mid K,\quad t\le L^{1/10},\quad
 \log K\le V^{.02},\qquad
     \sum_{\substack{r\mid K,\ r>5\\r\ {\rm prime}}}1/r\le L^{-6}.
                                                                    \tag{2046}
$$
下文 $r,l$ 指素数。则有至少 $X/(\varphi(K)V L^2)$ 颗惰性素数 $X<p\le2X$ 同时满足
$$
 \begin{gathered}
 M=(p-1)/2=lR,\qquad l>Z,\qquad K\mid R,\qquad R<Y,\\
 h=\operatorname{ord}_p9=g=\operatorname{ord}_p25=M,\quad
             x_p\equiv z_p\bmod t,\\
 r\mid R,\ r\le W\ \Longrightarrow\ r\mid K,\qquad
 \omega(R/K)\le L^5,\qquad P^+(R)>Q.                                  \tag{2047}
 \end{gathered}
$$
$x_p,z_p$ 为 3、5 在模 $p$ 同一生成元下的指数，同余与生成元选择无关。$l$ 因大于平方根而唯一。这里的“满阶”只说 9、25 的阶为 $M$。

**同时选商。** 任给正整数 $H\le V^{3000}$，可选 $H$ 个不同的 $R$，使 $q_R=P^+(R)$ 不整除任何别的入选商，并使每个 $R$ 仍有至少 $Z X^{-\eta/4}$ 个不同的 $l$ 可用。可以给每个入选商任意指定人数 $0\le n_R\le R$，再从这些位置抽取，使全体用到的 $l$ 两两不同。

### 1.1 所用估计及余量

(2046)–(2047) 的证明中，所有调用 [SUBFIELD (492)](SUBFIELD.md) 均使用其 $(m,i,i)$ **两族** GRH，$i\mid t'$，下面逐处列明 $m,t'$。对素数幂和用 [DYADIC (121)](DYADIC.md) 的第一族 $(1,1,1)$。单式和双式筛只用本分支已证的 [PRICE (43)](PRICE.md) 和 [PRIMEINDEX (515)](PRIMEINDEX.md)。

本篇常用
$$
 (1+30\log L)^6<L^{.1},\quad L^{1000}<V^{.001},\quad
   10^6 V^{.8}<\eta V,\qquad
       V^{10000}<e^{V^{.01}}.                                      \tag{2048}
$$
取 $a=\log L\ge2^{2999}$，则 $6\log(1+30a)<.1a$，$1000a<.001e^a$；后两式由 $8a+\log 10^6<.2e^a$ 及 $a+\log 10^4<.01 e^a$。各比值从此单调。下文可把 $2^{W+3} K V^{10000}$ 一起吸收到 $\exp(3 V^{.02})$，后者与 $X^\eta$ 比较时有 (2048) 的余量。

## 2. 先取有低位同余的一批，再看大素因子

记 $\mathcal B$ 为 $X<p\le2X$ 中满足 $p\equiv3\bmod4,\ K\mid M,\ x_p\equiv z_p\bmod t,\ (x_p,15)=1$ 的素数，并排除有 $7\le r\le W,\ r\nmid K,\ r\mid M$ 者。只有此处不要求满阶。令 $\mathcal P=\{r:7\le r\le W,\ r\nmid K\}$，$C=\prod_{r\in\mathcal P}r$，以及
$$
        \beta=\frac{8}{15t}\prod_{r\in\mathcal P}
                    \left(1-\frac1{r-1}\right),\qquad
                  A=\frac{X}{2\varphi(K)}\beta .
$$
有 $\beta>L^{-1/2}$。确实 $\log(1-1/(r-1))\ge-1/(r-2)\ge-2/r$。在 $\sigma=1+1/\log W$ 把有限 Euler 乘积展开成正项，得
$\sum_{r\le W}1/r\le e\sum_{r\le W}r^{-\sigma}\le3\log(1+\log W)$，用 $\sum_{n\ge1}n^{-\sigma}\le1+1/(\sigma-1)$。再用 (2048)。

对 $m=Kd,\ d\mid C$，用 (492) 的 $t'=t$。同余是混合方向 $(1,-1)$，要求 $a\mid x_p$（$a\mid15$）再添方向 $(t/a,0)$。两方向生成群大小 $ta$。对 $a,d$ 两次容斥，有
$$
 \left|\sum_{\mathcal B}\log p-A\right|\le E,
 \qquad E=160\cdot2^W\sqrt X\,V^2 .                                  \tag{2049}
$$
若另要求素数幂 $r^c\mid M/K$，$r$ 奇，$r\notin\mathcal P$，只需把上述 $m$ 换成 $Kdr^c$，仍用两族 $i\mid t$。误差同为 $E$，主项是 $A\varphi(K)/\varphi(Kr^c)\le A/\varphi(r^c)$。其余素数幂无需计入。

将 $\log(M/K)$ 展开成每个整除它的素数幂给一项 $\log r$。由 $M>X/2$ 和 (2048)，有
$$
   \sum_{\mathcal B}\log p\log(M/K)>.99 A V .
$$
素数幂 $\le Y$ 的贡献至多 $A(\log Y+200)+YVE<.51 A V$。用到
$\sum_{r^c\le Y,\ r\ {\rm odd}}(\log r)/\varphi(r^c)\le\log Y+200$，同 [UNITTRACE (1619)](UNITTRACE.md)，包括 $r=3$ 时用 $\sum_{c\ge1}1/\varphi(r^c)=r/(r-1)^2\le1/r+4/r^2$。这里及 §3 所有 $E$ 和不带 $2^W$ 的同型误差即使合计 $100 Y V$ 倍，除以 $A$ 仍小于 $L^{-100}$，由 (2048) 和 $Y/\sqrt X=X^{-\eta}$。

余下真幂（$r^c>Y,c\ge2$）至多贡献 $9XV^2/\sqrt Y<.01 AV$，只需数 $M<X$ 的倍数，按 $r\le\sqrt Y$ 与否分开，见 (1619) 后的几何和。对 $Y<r\le Z$ 用 (43)，因 $K<Y,\ \log(X/(Kr))>.49V$，故
$$
 \#\{p\in\mathcal B:r\mid M\}
      \le\frac{4X}{\varphi(K)(r-1)(1+\log(X/(Kr)))}
      \le\frac{12 X}{\varphi(K)r V}.
$$
由 (121) 的 $\theta(w)\le2w$ 在 $w\ge Y$ 分部求和，
$\sum_{Y<r\le Z}(\log r)/r\le2+2\log(Z/Y)\le5\eta V$。所以这一段贡献至多 $120\eta XV/\varphi(K)<.01 A V$。由此保留 $l>Z$ 的位置后
$$
            \sum_{p\in\mathcal B:\,l\mid M\text{ for some }l>Z}
                           \log p>.46 A .                             \tag{2050}
$$
这里只用每颗的大素因子对 $\log(M/K)$ 的贡献不超过 $V$。

## 3. 在这些位置同时保留满阶和大的 top

下面的各项按 $\log p$ 计。半指数 $M/h,M/g$ 均为奇数。由 $\mathcal B$ 的低位条件，3 和 5 不整除任一半指数。若某个 $7\le r\le Y$ 整除任一半指数，则 $r\notin\mathcal P$。在 (492) 用 $m=[K,r],\ t'=r$，两族 $i\mid r$，两个坐标方向各算一次，损失至多
$$
 \frac X{\varphi(K)}
 \left(\sum_{r\mid K,\ r>5}\frac1r+
               \sum_{n>W}\frac1{n(n-1)}\right)+80Y\sqrt X V^2
              <.01 A .
$$
若 $Y<r\le Z$，(2050) 前所算的中间项除以 $\log Y>.49V$ 已小于 $.01 A$。若 $r>Z$，一条真轴的阶小于 $Y$，素数必整除 $\prod_{1\le n\le Y}(9^n-1)(25^n-1)$，总权至多 $6Y^2<.01A$。这些只用在已选出的真位置上。

余因子 $R/K$ 的不同素因子数超过 $L^5$ 的损失小于 $.01A$。事实上它小于 $Y$，用 (2049) 后 $c=1$ 的计数，人数的 $\log p$ 权再乘 $\omega(R/K)$ 的总和至多
$$
 A\sum_{3\le r\le Y}1/(r-1)+Y E\ \le\ 10 A L ,
$$
因 §2 的有限乘积给 $\sum_{r\le Y}1/r\le3\log(1+\log Y)$。

最后若 $P^+(R)\le Q$，分两种情形。
* $R/K\le\exp(V^{.6})$ 时固定 $a=R/K$。取 $b'=2Ka,\ T=X/(2Ka)$，应用 (515) 于 $T\le l<2T$ 和 $b'l+1$。这里 $\log T>.9V$。因 $\varphi(Ka)\ge\varphi(K)\varphi(a)$，总权至多
$$
          \frac{21 X}{\varphi(K)V}
                 \sum_{a\le\exp(V^{.6})}\frac1{\varphi(a)}<.01A .
$$
用 [PRODUCTSIEVE §3.1](PRODUCTSIEVE.md) 的 $3(1+\log T')$ 上界，$T'$ 为求和上端。奇 $a$ 的条件可在最后一步放掉。
* 若 $\log(R/K)>V^{.6}$，仍只数 $r^c\le Y$ 但加上 $r\le Q$ 的限制。用 (2049) 后的同一计数，套 (1619) 的证明（对 $r\le Q$ 放开**所有**幂次），这些小素因子给 $\log(R/K)$ 的总贡献至多 $A(\log Q+200)+YVE$。除以 $V^{.6}$ 也小于 $.01A$。

故 (2047) 的 $\log p$ 权仍超过 $.40 A$，除以 $V+1$ 得到所列下界。

### 3.1 抽取互不影响对方 top 的商

现只数颗数。设 $N_*=X/(\varphi(K)V L^2)$。先删掉可用 $l$ 少于 $Z X^{-\eta/4}$ 个的商。这些商至多 $Y/K$ 个，总损失不超过 $X^{1-\eta/4}/K<N_*/4$。按顺序从余下商任选一个 $R_i$。令 $q_i=P^+(R_i)$。删掉所有被 $q_i$ 整除或最大素因子整除 $R_i$ 的商，已选者除外。一次删除只需处理 $R_i$ 上超过 $Q$ 的各个素因子。它们均不整除 $K$，因为 $\log K<V^{1/4}$。给每个这样的 $r$ 至多有 $X/(Kr)$ 个位置，由 $Kr\mid M<X$。故前 $H$ 次选择的总损失至多
$$
          H\,(2V)\,X/(KQ)<N_*/4 .
$$
于是足够选出 $H$ 个。每个保留商的原位置都可用。按指定人数依次选取 $l$，因
$$
         H Y\le V^{3000}Y< Z X^{-\eta/4}
$$
先选的素数不足以耗尽后来的任何一组。这样 $q_i\nmid R_j$ 对 $i\ne j$，所有 $l$ 不同。这证明引理。

## 4. 缩小检验

~~~sh
python3 -I -B -S code/fullfactor.py | cmp - code/receipts/fullfactor.txt
~~~

[收据](code/receipts/fullfactor.txt) 先核筛常数和主项。再取 $t=15$，用 $j=20,22,24,26$ 的 $K=15$ 及 $j=26$ 的 $K=195,225$，改用 $l>\sqrt X,\ W=11,\ q>\max(11,P^+(K))$。六行合计有 783666 个可能的 $2Rl+1$，按行有重计。156519 个素数命中里 10262 个满足 $x_p=z_p\bmod 15$，其中 5243 个同时满阶。对满阶用 fibrekit 的 periods，再逐个素因子试排；低位分别在平方群和原群核同一同余。每行从位置较多的商开始，禁止前面已用的 $l$，每个商至多抽四颗。六行选出 156 个商，498 颗位置。实际窗口很小，不检验上述极远窗的数量下界。
