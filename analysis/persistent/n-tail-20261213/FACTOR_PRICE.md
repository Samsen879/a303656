# 原 (9) 的分组与分裂模数的两份稀疏性

## 1. 在整轮先固定被除掉的部分（P-NTAIL-245 · PROVED）

全篇先在单窗 $X=2^j,\ j\ge7,\ X<p\le2X$ 内工作，只计真实惰性素数，可以任意删减。用 [WEIGHTED §1](WEIGHTED.md) 的
$$
 M=(p-1)/2,\quad A=M/H\le B=M/\min(h,g),\quad C=(A,B),\quad
 D=[h,g]=M/C,\quad q=P^+(D),\quad r=D/q^{v_q(D)} .
$$
仍用原 schedule C、按素数升序读完 primary 块，$\bar w=1/H$。$\mathcal E_s$ 为 (W1) 在第 $q$ 轮再乘 $q^s$ 的和，$s$ 取实数。即它以
$\kappa_q q^s I([r,r'])(r,r')/(HH')$ 对同轮有序项计价，含对角。每轮 (W1) 支配相应原 (9)，正定分解 (W2) 给出跨窗三角不等式。

令 $\operatorname{rad}(n)=\prod_{\ell\mid n}\ell$（遍历素数）。定义
$$
 Q=q^{v_q(M)},\qquad c=C/q^{v_q(C)},\qquad
        G=Q\,c/\operatorname{rad}(c),\qquad V=\log X,\quad P=1+V .
$$
这里的 $Q$ 读的是 $M$，可能大于 $L_p=q^{v_q(D)}$。任意一批 $U$ 的估计为
$$
   \boxed{\quad
     \mathcal E_s(U)\le\frac{8 e^8 P^4}{X}
             \sum_{p\in U}\tau(M)^5\,\frac{A^2 q^s}{G} .
        \quad}                                                   \tag{P1}
$$
其更一般的形式允许对每个 $q,Q$ 在出现的 $c$ 上任选正权 $w_{q,Q}(c)$，令 $K=\max_q\sum_{Q,c}w_{q,Q}(c)$（空时为零）。有
$$
     \mathcal E_s(U)\le\frac{8 P K}{X}
            \sum_{p\in U}
             \frac{\tau(r)^3 A^2 q^s}{Qc\,w_{q,Q}(c)} .          \tag{P2}
$$
因此也可直接利用各组的实际人数。若 $a_{q,Q,c}=\sum_{p\ {\rm in\ group}}\tau(r)^3 A^2/(Qc)$，则把每轮 $w$ 取成与 $\sqrt{a_{q,Q,c}}$ 成正比并使其和为 1，右边即为 $\frac{8P}X\sum_q q^s(\sum_{Q,c}\sqrt{a_{q,Q,c}})^2$。对每轮别的权不能更小，由 Cauchy 即得。

**证明。** 固定 $q,Q,c$ 时有 $M=Qcr$，所以每个 $r\le X/(Qc)$ 至多一颗素数。用 $1/H\le2A/X,\ \kappa_q\le2,\ I([r,r'])\le\tau(r)\tau(r')$，再以 $(A^2+(A')^2)/2$ 代 $AA'$。对固定 $r$ 有
$$
 \sum_{r'\le X/(Qc)}\tau(r')(r,r')
 \le \sum_{d\mid r}\varphi(d)\tau(d)\frac{XP}{Qcd}
 \le \frac{XP}{Qc}\tau(r)^2 .
$$
第一步用 $\sum_{d\mid n}\varphi(d)=n,\ \tau(dt)\le\tau(d)\tau(t),\ \sum_{t\le z}\tau(t)\le z(1+\log z)$。代回得组内上界 $8P q^s a_{q,Q,c}/X$。在同一轮先对 (W2) 的向量用三角不等式，再加权 Cauchy 就是 (P2)。

取 $w=(\operatorname{rad}(c)\prod_{\ell^a\Vert c} a^2)^{-1}$，积内仅取正指数。每个 $q$ 至多 $P$ 种 $Q$，且
$$
 \sum_{c\le X}w\le\prod_{\ell\le X}(1+2/\ell)
                  \le(e^4 P)^2
$$
由 $\sum_{a\ge1}a^{-2}\le2$ 和 [FIFTH §1](FIFTH.md) 的初等乘积上界。又 $\tau(r)^3\prod a^2\le\tau(M)^5$。这给出 (P1)。即使没有分裂假设也可使用这两式。不需要把同一组内的 (9) 当 Gram 矩阵。

**检验。** `python3 -I -B -S code/factor_price.py`。用 $7\le j\le16$ 的 6140 个真实阶标签，逐项核每轮的 33452 个有序项、3510 个非空 $(q,Q,c)$ 组的费用上界和跨组 Cauchy，再核 $w$ 的和（在这批小窗实际小于等于 $(1+j)^3$）及 (P1) 的权比较。有 117 个 $Q>q$、10 个 $c>\operatorname{rad}(c)$。$s$ 在每一轮是公共因子，检查取 $s=0$。所有估计独立于 targets 和历史，零目标没有另行降价。

## 2. 分裂模数本身也能少付重复幂（P-NTAIL-246 · CONDITIONAL）

本节只假设 $\mathrm{GRH}_{9,25}$，即对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根，数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 $j\ge j_\diamond=2^{8192}$，仍用 $X,V,P$，置
$$
 k=\lfloor \log_2 j/32\rfloor,\quad Y=X^{1/k},\quad L=X^{1/2}/Y^2,
 \qquad S=e^{\sqrt V},\quad T=V^{7/16},\quad F=e^T.
$$
$L,S$ 仅用于本篇的筛选，与 $L_p$ 无关。在 **每颗** 素数的 $m\mid[A,B]$ 上定义
$$
 \begin{split}
 J(m)&=\prod_{\ell^a\Vert m}\max\{1,\ell^{a-1}/a^{12}\},\\
 R_m&=J(m)\min\{m(m,C),L/m\},\\
 \sigma_m&=
 \begin{cases}
 +1,& (M/m)_{<S}\ge Y,\\
 -1,& (M/m)_{<S}<Y,
 \end{cases}\\
 W_*&=\max_{m\mid[A,B]}R_m F^{\sigma_m}.
 \end{split}                                                       \tag{P3}
$$
下标 $<S$ 表示只取 $<S$ 的素因子并保留重数。$m$ 可以超过 $L$。合并稀疏性时，本篇只要求剩下的 **$M/m$** 光滑部分足够大才用正号。没有把 $J(m)$ 放在普通平滑数的 Rankin 乘积内。

**结论。** 对任意 $s\in[0,1/2]$，在每个窗内取
$$
                 U_j(s)=\{p:A^2 q^s\le G W_*\} .
$$
则按原 schedule C 有
$$
 \boxed{\qquad
  \mathcal E_s(U_j(s))\le e^{-T/2},\qquad
  \mathcal E_s\left(\bigcup_{j\ge j_\diamond}U_j(s)\right)
                           \le j_\diamond^{-60}.
 \qquad}                                                          \tag{P4}
$$
无限和按有限子集上确界理解，跨窗也计。每一窗都可删掉任意部分。第一份因子 $G$ 来自 (P1) 同一轮内的代数，第二份 $J(m)$ 来自模数的枚举。两者即使使用了同一个素数幂也可相乘。

### 2.1 模数权和算术总量

对 $1\le m\le X$ 求和，有
$$
       \sum\frac{\tau(m)^9 J(m)}m\le(e^4 P)^{2^{25}} .           \tag{P5}
$$
这里只需奇 $m$，式 (P5) 和下文相应的 $m$ 和均限奇数。对 $\ell\ge3$ 的 Euler 因子，去掉 1 后乘 $\ell$，上界
$$
 \sum_{a\ge1}\frac{(a+1)^9}{3^{a-1}}
          +\sum_{a\ge1}\frac{(a+1)^9}{a^{12}}<2^{25}.
$$
第一和自第 25 项起相邻比至多 $1/2$，前 24 项加两倍第 25 项和 1024 的整数比较见 `code/factor_aux.py`。第二和至多 $2^9\sum a^{-3}\le1024$。故 (P5) 由 (P2) 证明中的乘积界得出。

每颗标签的每个 $m$ 取 $u=(m,A),v=(m,B)$，于是 $uv=m(m,C),[u,v]=m$，见 [MODULUS (R2)](MODULUS.md)。固定 $m,u,v$，加入额外要求 $mr\mid M$ 及任一轴序。这里局部用 $r$ 表示额外模数，不指 §1 的低位。对两轴序求和，按 [SPLITTING (F6)](SPLITTING.md)，有
$$
        \sum R_m\le J(m)\left(
          \frac{8X}{\varphi(mr)}+\frac{2\cdot10^6 X V^3}{mY^2}
                                \right).                          \tag{P6}
$$
只取 $mr\le X$ 奇数，$mr=1$ 时整数个数已足。可丢 $\log p$ 权，主项用 $R_m\le J(m)uv$，误差用 $R_m\le J(m)L/m$。每个 $m$ 最多 $\tau(m)^2$ 对 $u,v$。

令以下两式左端外和均取全窗惰性素数。将 [WEIGHTED (W8)](WEIGHTED.md) 改用六次方，$b=12k+6$，有
$$
 \tau(M)^6\le2^{6k}\tau(m)^6
              \sum_{r\mid M/m,\ r\le Y}\tau(r)^b .
$$
直接在 $M/m$ 上照该文分组，组数至多 $2k+1$，另有至多 $k$ 个大素因子。于是用 $\varphi(mr)\ge\varphi(m)\varphi(r)$、$m/\varphi(m)\le\tau(m)$，再用 (W7)、(P5)、(P6)，得
$$
 \begin{split}
 \mathcal A&=\sum_p\sum_{m\mid[A,B]} R_m\tau(M)^6\\
 &\le 2^{6k}(e^4P)^{2^{25}}\left(
          8X P^{2^{b+1}}+\frac{2\cdot10^6 X V^3}Y P^{2^b}\right)
             \le X\exp(V^{2/5}).                                 \tag{P7}
 \end{split}
$$
特别地 $m$ 取值多到 $X$ 时，(P6) 第二项仍用的是经过 $J(m)$ 加权的调和和。

### 2.2 只有小素因子的额外模数

对 $\sigma_m=1$ 的项，从 $M/m$ 的小素因子依次累乘至首次达到 $\sqrt Y$，所得 $r$ 满足 $\sqrt Y\le r\le Y$，因为 $S\le\sqrt Y$。用 [MARKERS (M12)](MARKERS.md) 证明中同一个 Euler 因子上界，取 $\gamma=1/\log S=1/\sqrt V$，得到
$$
    \sum_{\substack{r\ge\sqrt Y\\P^+(r)<S}}
             \frac1{\varphi(r)}\le(e^4P)^{18}e^{-\sqrt V/(2k)} .
$$
因 $r\mid M/m$，即使 $(m,r)>1$ 也可用模数 $mr$。在 (P6) 误差中按 $r\le Y$ 计长度，所以
$$
 \begin{split}
 \mathcal B&=\sum_p\sum_{\substack{m\mid[A,B]\\\sigma_m=1}} R_m\\
 &\le X(e^4P)^{2^{25}}\left(
       8(e^4P)^{18}e^{-\sqrt V/(2k)}
           +2\cdot10^6 V^3/Y\right)
                 \le X\exp(-\sqrt V/(4k)).                        \tag{P8}
 \end{split}
$$
这样没有在两次不同的除数展开里同时花掉 $Y$ 的长度。Hölder 给出
$$
 \begin{split}
 \sum_p W_*\tau(M)^5
 &\le F^{-1}\mathcal A+F \mathcal A^{5/6}\mathcal B^{1/6}\\
 &\le X\big[e^{-T+V^{2/5}}
       +e^{T+5V^{2/5}/6-\sqrt V/(24k)}\big].
 \end{split}                                                       \tag{P9}
$$
代入 (P1) 即得第一式 (P4)。最后用 (W2) 的半范数三角不等式及 $e^{-T/4}\le j^{-40}$，
$\sum_{j\ge j_\diamond} j^{-40}\le 2 j_\diamond^{-39}<j_\diamond^{-30}$。

**端点。** $v_0=\log_2 V\ge8191,\ 32k-1<v_0\le32k+32$。有
$$
 12k+10\le0.378 v_0,\quad \log P\le v_0+2\le2^{v_0/100},
 \quad V^{1/16}\ge1000k,\quad V^{3/80}\ge2000 .
$$
在左端点直接比较，指数函数除以 $v_0+3$ 在此范围递增。因而 (P7) 中除 $X$ 外各因子的对数总计至多 $2^{12k+10}\log P\le V^{2/5}$（$k\ge256$，两项用较大项的两倍），(P8) 同样的正对数可并入 $\sqrt V/(4k)$。又 $\sqrt V/(24k)>40T,\ T\ge2000 V^{2/5},\ \log(16e^8 P^4)\le V^{2/5}$，足以覆盖 (P9) 到 (P4) 的损失与最后的级数比较。

**校验。** `python3 -I -B -S code/factor_aux.py`。490 个局部幂检验和 7744 个 $k$ 的幂次比较。$8\le j\le18$ 小窗以 $Y=X^{1/3},S=X^{1/6}$ 作操作检查，共 34937 个 $(p,m)$；2861 个可取额外 $r$，其中 519 个 $(m,r)>1$。已核分裂条件的真实模幂、$\varphi$ 乘积及 $mr\mid M$。不在这些小窗使用 (P7)–(P8) 的最终数值。

## 3. 直接作用于原价的范围（P-NTAIL-246 续）

在 §2 的 GRH 下，(P4) 可以同时拿走
$$
     \boxed{\qquad \frac{A^4}{C}\le L/F^2 .\qquad}                \tag{P10}
$$
即该范围包含于 $U_j(1/2)$。特别是短阶整除长阶时（含等阶），$C=A$，可取 $A\le X^{1/6-2/(3k)}e^{-2T/3}$。共同半指数为 1 时可取 $A\le X^{1/8-1/(2k)}e^{-T/2}$，覆盖 [WEIGHTED §4](WEIGHTED.md) 中 $k$ 固定时充分靠后的窗。这里 $k$ 可以随 $j$ 增长。

**证明。** $q\ge S$ 时取 $f=F$，否则 $f=1$。有 $f\le\sqrt q$。从 $C$ 出发逐个乘入 $B/C$ 的带重素因子，达到 $Af/\sqrt q$ 即停。$C$ 已足时立即取 $C$。因 $B/C\mid D$，所得 $b$ 满足
$$
       b\mid B,\qquad Af/\sqrt q\le b\le Af\sqrt q,
                \quad m=[A,b]=Ab/C,\quad m(m,C)=Ab.
$$
末两式因 $C\mid b\mid B$。所以 $Ab\ge A^2 f/\sqrt q$，且
$$
       m A^2 f/\sqrt q \le A^4 f^2/C\le L,
       \qquad R_m\ge A^2 f/\sqrt q .
$$
若 $f=F$，即使 $\sigma_m=-1$ 也够用。若 $f=1$，$D/(D,m)$ 整除 $M/m$，所有素因子小于 $S$，且
$$
       \frac D{(D,m)}\ \ge\ \frac{X}{2Ab}
           \ge\frac{X^{2/3}}{2\sqrt S}\ge Y .
$$
用到 $A^3\le A^4/C\le L$。故此时 $\sigma_m=1$。两种情形用 $G\ge Q\ge q$ 都得所需比较。`code/factor_aux.py` 的 268384 组约数试验按 $f=1,2,3,4$ 查过单步上界、可停性、lcm 与 (P10) 在端点的比较。

### 3.1 余集假设

仍假定 §2 的 $\mathrm{GRH}_{9,25}$。固定 $0\le s\le1/2$。保留全部 $p>4\cdot10^9,\ D>300001$ 的惰性素数，唯在 $j\ge j_\diamond$ 时删去 $U_j(s)$。用 [SHAPES (Y1)](SHAPES.md) 的原生成员计数，把所保留的 $D\le N$ 的真实阶对重数记作 $b_N$。取 **$S_{\rm fac}(s)$** 为对一切正整数 $N$，
$$
 \begin{split}
      \mathcal Y(b_N)+2\sum_x L_{A_{4,*}}(x)b_N(x)
                                      &\le 0.038818519988250876,\\
                       \mathcal E_{-s}(b_N)&\le j_\diamond^{40}.
 \end{split}                                                       \tag{P11}
$$
符号见 [WEIGHTED §§2.1、4.1](WEIGHTED.md)。则 **T 成立**。事实上前缀 $A_{4,*}$ 加第一行的原价至多 $11/250-10^{-18}$。其 $\mathcal E_{-s}$ 半范数至多 $1+j_\diamond^{20}$。把 (W2) 每轮向量分别乘 $q^{-s/2}$ 与 $q^{s/2}$，连同 (P4) 支配全部另两方向交叉项及所删部分内项，新增至多 $2(1+j_\diamond^{20})j_\diamond^{-30}+j_\diamond^{-60}<10^{-18}$。不是在原价上假定正定性。两行仍是**未证明**的算术假设。对于任意面板，无须把所有标签归入同一方向，也不用为不同 targets 重选阶。

## 4. 看有限窗中哪些判别式起作用（P-NTAIL-247 · FINITE COMPUTATION）

取 $10^7<p\le4\cdot10^9$ 的全部惰性素数，**不含** $A_{4,*}$ 的两颗额外素数。只在本节的分类中令 $L=\sqrt X,F=1$，$X=2^{\lfloor\log_2p\rfloor}$。从上到下取第一个满足的格。对 $s=1/2$ 的条件写成 $A^4q\le G^2 W_*^2$。若本行 $J$ 未启用，把它逐项换成 1。

|次序|判定|人数|本格最小 $p$|
|---|---|---:|---:|
|0|$A^8\le X$|94327584|未取|
|1|$A^8\le X C^2$|179075|10035631|
|2|$s=1/2,\ G$ 改成 $q$，无 $J$|136119|10003951|
|3|$s=1/2,\ G$ 改成 $Q$，无 $J$|174|11924719|
|4|$s=1/2$，原 $G$，无 $J$|307|10767751|
|5|$s=1/2$，原 $G,J$|0|—|
|6|$s=0$，原 $G,J$|6405|10025891|
|7|剩余|652|10716007|

重放 `timeout 360 python3 -I -B -S code/factor_price.py .work/full4.bin`，数据生成见 [SMOOTH §5.4](SMOOTH.md)。实测 116.057 秒。0 格用整数根表，1 格用整数比较，二者可直接进 2 格的证明见 (P10)。其它逐因子计算全部 $m$，使用 Fraction。另在 $3\le M<3000$ 的 25580 组奇数半指数上逐项检验无余量的筛选。用的是 2 格与最终 5 格的比较，有 980 组不经过 2 格而能通过 5 格（含 3、4 格）。

真实窗 3 格首例为 $q=23,A=17,B=39,C=1,Q=529$；4 格首例为 $q=293,A=49,B=1225,C=49,Q=293,G=2051$。没有根据这张表外推后续素数的命中比例。**不以本节的 $L,F$ 代替 (P3)，也没有以 652 颗替换 (P11) 的桥段。**
