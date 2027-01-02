# 两个阶都超过 p 的 .544 次幂时，共同方向还能怎样集中

## 1. 先选真素数（P-GRH-142 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只对真实数域用以上条件。本文的 $X,p,M,h,g$ 是真值。以下用一批真位置检验已有 GRH 数值估计能否单独支付原 (12)。**此处的 $F$ 仅是 $M$ 的指定约数，不把它当成真阶。** 局部替换及其结论另见 [EMPIRICAL](EMPIRICAL.md)。

给定整数 $j\ge2^{2^{2000}}$，令
$$
 \begin{gathered}
 X=2^j,\qquad V=\log X,\qquad L=X^{.455},\qquad Z=X^{.0449},
 \qquad H=X^{.409},\quad Y=X/L,\quad S=X^{.0452},\\
 \eta=10^{-6},\qquad u=1+\eta,\qquad
 a=\lceil50000\log V\rceil,\qquad a_*=\lfloor\log V\rfloor,\qquad
 W=15^a,\qquad K=WP .
 \end{gathered}                                                     \tag{1881}
$$
取 $P=1$ 或任一奇平方自由整数，其素因子都 $>V^{1000}$ 且 $\log P\le V^{.01}$。再取 $V^{50}\le Z_0\le\exp(V^{.01})$，要求 $P$ 的所有素因子都不超过 $Z_0$。记 $n_{\le z}$ 为 $n$ 中所有 $\le z$ 的素因子的完整幂之积，$P^+(n)$ 为最大素因子。

**位置引理。** 有至少 $X/(K V^{210})$ 颗不同惰性素数 $X<p\le2X$，$M=(p-1)/2$，可同时指定以下条件
$$
 \begin{gathered}
  M=\ell F,\qquad L<\ell\le uL\ \text{为素数},\qquad
  K\mid F,\quad(P,F/P)=1,\\
  Y/3<F<Y,\qquad
  S<q=P^+(F)\le H,\qquad q\Vert F,\qquad
  F_{\le S}\le X^{.246},\quad (F/K)_{\le Z_0}\le Z_0^{100000},           \tag{1882}\\
  A=M/h\le V^{100},\quad B=M/g\le V^{100},\quad
                       (AB,P)=1 .
 \end{gathered}
$$
其中 $h=\operatorname{ord}_p9,\ g=\operatorname{ord}_p25$，而且同一批上 $A,B$ 各为常数。取原 $3,5$ 在任意生成元下的指数 $x_p,z_p$，则 (1469) 也成立，即对 $t=3^{a_*},5^{a_*}$、所有本原整数对 $(b,c)$、$w=\max(|b|,|c|)\le3^{a_*/4}$，
$$
                  t\nmid b x_p+c z_p .                             \tag{1883}
$$
按 $A,B$ 归类以前至少有 $X/(K V^9)$ 个位置，两个小指标可以不同。保留这一自由度可避免在大素因子筛前先扣去不满阶的所有位置。

### 1.1 大小与使用点

有 $V^{100000}<W<V^{150000}$，$\log K\le2V^{.01}$，
$\exp(V^{.1})<X^{10^{-18}}$，$V^{10^{10}}<\exp(V^{.001})$，$\tau(n)\le X^{10^{-5}}$ 对 $n\le X$。前三个量级的比较用 $\log V>2^{1999}$ 和 $(\log V)/V^{.001}$ 递减，末式是 [PRIMEINDEX (514)](PRIMEINDEX.md)。对 $n\ge1$ 用 [PLACEMENT §1](PLACEMENT.md) 的 $n/\varphi(n)\le2(1+\log n)$。

以下按用途列出 GRH 的使用点。真实位置的进程用两族 $(m,1,1)$ 的 [SUBFIELD (492)](SUBFIELD.md)，素数数目用第一族 $(1,1,1)$ 的 [DYADIC (121)](DYADIC.md)。交换待筛素数时用第一族 $(b,1,1)$ 的 [PRODUCTSIEVE (1098)](PRODUCTSIEVE.md)，$b$ 为奇筛模数及它的两倍，取该文 $k=18,\ \alpha=2^{-18}/200$。最后指标与短关系直接用下文所列两族。Selberg 平方权和奇素数调和和采用库内证明，不调用未核实的移位素数定理。

## 2. 指定一大一小两个素因子，控制其余上端

令 $d$ 为 $(Z,uZ]$ 内的素数，$\ell$ 如上，$m=K\ell d$，$M=me$，写
$$
   B_m=\frac{X}{2V\varphi(m)},\qquad
   N_0=\frac{X L_\# Z_\#}{2\varphi(K) V L Z}.
$$
下标 $\#$ 是对应短区间的素数个数。$L_\#\ge\eta L/(2V)$，$Z_\#\ge\eta Z/(2V)$，证明用 (121) 同 PRODUCTSIEVE §3。$m\le X^{.49991}$，两族 $(m,1,1)$ 的 (492) 给 $m\mid M$ 的人数在 $[(1-\eta)B_m,(1+\eta)B_m]$，因为 $\log p\in[V,V+1]$，$80\varphi(m)V^2/\sqrt X<\eta/4$。总和 $\sum B_m$ 介于 $(1-3\eta)N_0$ 和 $(1+\eta)N_0$，$N_0\ge\eta^2X/(8KV^3)$。

### 2.1 $e$ 有素因子大于 $H$ 的总人数

按三元组 $(p,\ell,d)$ 计数，以下给出总损失 $<.806 N_0$。若有这样的素因子 $s$，写 $p=2K\ell d s v+1$，$v$ 为正奇数且 $v\le X/(K LZH)$。在 $v\le X^{\eta^2}$ 时用 [PRIMEINDEX (515)](PRIMEINDEX.md) 于 $s,2mv s+1$，$X/(2mv)\le s<X/(mv)$，有贡献时区间下端对数 $>.408V$。以每个 $B_m$ 为单位，人数至多
$$
      \frac{16.1}{.408^2 V}\sum_{v\le X^{\eta^2}}\frac1{\varphi(v)}
          \le\frac{48.3}{.408^2}(1/V+\eta^2)<\eta
$$
用 PRODUCTSIEVE §3.1。

余下按 $T<v\le uT$，从 $T=X^{\eta^2}$ 起乘 $u$，$T\le X/(K LZH)$，至多 $2V/\eta$ 个区间。令 $R=X/(2K LZT)\ge H/2$，放宽为 $R/u^3<s\le2R$，相应素数数目 $R_\#\le(1+10\eta)R/(\log R-3\log u)$，用 (121)。设
$$
    A_T=L_\# Z_\# R_\#\,\eta T/2,\qquad z=X^{.24999}.
$$
计盒中 $b\mid 2K\ell d s v+1$ 的四元组数 $N_T(b)$，$b\le z^2$、$(b,2K)=1$、$b$ 平方自由。由 (1098)，
$$
 \left|N_T(b)-\frac{A_T}{b}\right|
 \le 10^4\left(X^{1/2+16\alpha}
                  +X^{1-\eta^2}\frac{\tau(b)^2}b\right).           \tag{1884}
$$
确实，非主项的四个字符和的根号乘积至多 $\sqrt{2u^3 LZRT}$，$v$ 坐标取模 $2b$ 的诱导非主字符。主项中 $v$ 的奇数计数误差至多 $2\tau(b)$，要乘 $L_\#Z_\#R_\#/\varphi(b)\le 4X^{1-\eta^2}\tau(b)/b$。三个素数坐标扣掉整除 $b$ 的位置各至多 $j$ 个，用 $\min(L,Z,R)\ge X^{.0449}$，总损失至多 $24j X^{1-.0449}/b$。$b=1$ 直接按 $v$ 计数。这也说明改成较小的 $Z$ 后仍可使用原交换方法。

沿用该文 §3.3 的平方权，支撑改成不超过 $z$ 且与 $2K$ 互素的平方自由数。于是 $G\ge\varphi(K)\log z/(2K)$。每盒人数至多
$$
       \frac{2K A_T}{\varphi(K)\log z}
       +10^4\left(X^{.99998+16\alpha}
                            +X^{1-\eta^2}(1+V)^{16}\right).
$$
第二笔合计 $<\eta N_0$，用 $16\alpha<4\cdot10^{-7}$ 及 §1.1。第一笔以 $N_0$ 为单位，$2K$ 与 $R$ 分母中的 $2K$ 消去，和至多
$$
 \frac{1+10\eta}{.24999}\sum_T\frac{\eta}{\log R-3\log u}
 \le\frac{(1+10\eta)(1+\eta)}{.24999}
        \log\!\frac{.5001}{.409-\eta}<.805.                        \tag{1885}
$$
同 (1102)，以 $\log T$ 为变量作左端和，步长 $\log u\ge\eta/(1+\eta)$，积分延到最后一格的右端。这里 $\log(R/u^4)\ge(.409-\eta)V$，起点 $\log R\le .5001V$。加两项小损失得所称的 .806。

## 3. 使光滑部分小于四次根

固定 $m=K\ell d$。对正奇数 $t\le X^{.1808}$，不要求与 $m$ 互素，有
$$
       \#\{p:m t\mid M\}\le 6.31 B_m/\varphi(t).                  \tag{1886}
$$
这里及下文只数本窗惰性素数。为核常数，写 $p=2mt(2n+1)+1$，$n$ 在长度 $E=X/(4mt)$ 的区间，$\log E\ge.3191 V$。每个与 $2mt$ 互素的模数只有一个根类，误差至多 1。用上节相同平方权，支撑上限 $E^{.499}$、避开 $2mt$，故人数至多
$$
   \frac{E}{.499\log E}\frac{2mt}{\varphi(mt)}+ E^{.998}.
$$
首项由 $\varphi(mt)\ge\varphi(m)\varphi(t)$ 及 $1/(.499\cdot.3191)<6.29$，余项除以 $B_m/\varphi(t)$ 至多 $V E^{-.002}$，够用。

先排除 $e/\operatorname{rad}(e)>X^{.0002}$ 的情形。令 $b=\prod_{s^a\Vert e}s^{\lfloor a/2\rfloor}$，此时 $b>X^{.0001}$ 且 $b^2\mid e$，按全部整数计数至多 $2X^{1-.0001}/m$ 颗。亦排除 $d,\ell$ 中任一个整除 $e$，或 $(e,P)>1$，损失至多
$$
              \frac X m \left(1/d+1/\ell+\frac{2V}{V^{1000}}\right).
$$
两笔合计 $<.0001 B_m$。现在 $e$ 中 $>S$ 的素数都只出现一次。若 $F_{\le S}>X^{.246}$，由 $F=Kde$、$Kd<X^{.045}$，必有
$$
      \sum_{s\mid e,\ s\le S,\ s\ \mathrm{prime}}\log s>.200 V.
$$
对这些**不同**的素数，把四个 $\log s$ 的乘积在有序互异四元组上求和。已取 $i$ 颗时其余的和仍大于 $(.200-.0452 i)V$，故四重和大于 $V^4\prod_{i=0}^3(.200-.0452 i)$。另一方面 $t=s_1s_2s_3s_4\le X^{.1808}$，在 (1886) 求和后，异常人数除以 $B_m$ 至多
$$
       6.31\frac{.04521^4}{\prod_{i=0}^3(.200-.0452 i)}
             <.121 .                                               \tag{1887}
$$
这里用 [基线 GROWTH §2](../n-tail-20261213/GROWTH.md) 中 $|\sum_{3\le s\le T}(\log s)/s-\log T|\le6$（$T\ge e^1$，只过素数），以及 $\sum_{n\ge3}\log n/(n(n-1))<4$，后者可用 $\log n\le\sqrt n$ 积分。因此 $\sum_{3\le s\le S}(\log s)/(s-1)\le.04521 V$。这一步保留四个不同因子，直接给 $s^a$ 的所有 $a$ 一起估计将丢掉分母中的四个余量。

还需要控制 $e_{\le Z_0}$。按 [PLACEMENT §3.2](PLACEMENT.md) 的首次越线截断，若它超过 $Z_0^{100000}$，从小到大乘入素因子（含重复），刚过界时各素数幂均 $\le Z_0^{100001}<X^{.1808}$。按 (1886) 用每个这样的整除条件 $s^i\mid e$，权 $\log s$。由 $1/\varphi(s^i)\le1.5/s^i$，合计除以 $B_m$ 至多 $6.31\cdot1.5\cdot4\log Z_0$，故所扣 $<.001 B_m$。由于 $d>Z_0$，这就是 $(F/K)_{\le Z_0}$ 的限制。

## 4. 真实的两轴与合并

对 (1883) 的每个本原对及 $t$，在 (255) 用模数 $m$、根分母 $t$ 与该向量所生成的 $t$ 元循环子群。GRH 仅用两族 $(m,i,i),\ i\mid t$。同 [PLACEMENT §3.1](PLACEMENT.md)，所扣人数至多 $1.3 B_m/t+100\sqrt X$。每个 $t$ 有关向量至多 $9\cdot3^{a_*/2}$ 个。两种幂的合计损失 $<.0001 B_m$，用 $m\le X^{.49991}$ 及 $3^{a_*/2}\le V$。

由 §§2–3 和本节，保留的三元组数至少
$$
 (1-\eta)(1-3\eta)N_0-.806 N_0
     -(.0001+.121+.001+.0001)(1+\eta)N_0>.07 N_0.
$$
$F>Y/3$，而 $F_{\le S}\le X^{.246}$，所以 $q>S$，且 $q\Vert F$。所有其余素因子不超过 $H<L$，故 $\ell$ 已由 $p$ 唯一确定。$d>Z$ 的指定有至多 23 种。取每个 $p$ 一种，得至少 $.003 N_0$ 个不同真位置。

最后对小指标的要求**只在去重后扣一次**，使用 [LOGSPLIT (1144)](LOGSPLIT.md) 的两族。若 $s\mid P$ 是素数，用 $(K,s,1),(K,1,s)$，即 $s\mid A$ 或 $s\mid B$。第一行除以 $V$，按 $s>V^{1000}$、$\log P\le V^{.01}$ 和 $K/\varphi(K)\le 2(1+V)$，两轴合计损失至多
$$
     2V\left(\frac{2(1+V)X}{K V^{1001}}+20\sqrt X\right)
          <X/(K V^{90}).
$$
现在 $A,B$ 都与 $P$ 互素。若其中之一大于 $V^{100}$，依次乘其素因子至首次越线，得到某个正奇约数 $\nu$，$V^{100}<\nu\le V^{100}uL<X^{.456}$，因为 $P^+(M)=\ell$。在 (1144) 用 $([K,\nu],\nu,1)$、$([K,\nu],1,\nu)$ 两族。令 $m'=[K,\nu]$，$\log(64\varphi(m')\nu\cdot15)<2V$。按全部可用整数 $\nu$ 求和，上界为
$$
 \frac{8X}{K}\sum_{\nu>V^{100}}\frac{(W,\nu)}{\nu^2}
                 +40 X^{.956}
       \le \frac{16 X\tau(W)}{K V^{100}}+40X^{.956}
       <X/(K V^{90}).                                             \tag{1888}
$$
这里只在第一项放开了 $(\nu,P)=1$，在变更以前用 $(K,\nu)=(W,\nu)$ 及 $m'/\varphi(m')\le2(1+V)$。中间展开最大公因数为 $\sum_{d\mid(W,\nu)}\varphi(d)$，$d\le V^{100}$ 时用尾积分，较大 $d$ 时用 $\sum n^{-2}<2$。最后用 $\tau(W)=(a+1)^2\le V^2$。

由 $N_0$ 下界，$.003 N_0-2X/(K V^{90})>X/(K V^9)$。按 $(A,B)$ 分组至多 $V^{200}$ 种，遂得 (1882)。在这些真位置上，两轴的真阶都含 $\ell$，因此都不能整除 $F$。

## 5. 核验

在本目录执行

    python3 -I -B -S code/orderbins.py | cmp - code/receipts/orderbins.txt

(1885)、(1887) 的右端常数按向上十亿分位分别为 .804422495、.120634080。另直接核 25 个单根筛、1909 项平方权配对、2221 个乘积字符、15000 个奇数的有序四重权不等式。缩小位置时取 $K=15,45,255$，$d=7,11,13$，$\ell$ 取 59–97 内素数，$e$ 遍历 1–1501 内奇数。用 fibrekit 逐一判断并按 $s>47$ 的换元独立核剔除数。在余下限制后有 990、948、808 个带标记位置，两指标不超过 13 且与指定 $P$ 互素的有 655、633、477 个，其中两指标不同的有 422、421、316 个。模 $3,5,q$ 的离散对数分量用素数阶子群显式列表计算，经模 $p$ 幂核验 41190 个混合判断。小例只检验运算和换元，不使用缩小版 GRH 余项。
