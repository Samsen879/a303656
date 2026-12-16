# 在一个固定的高位余数上指定连续多行

考察 $d=nq$ 的高位分解。两坐标都为准确 $d$ 次根时，要求消失的点可写成 $(\alpha^t,\alpha)$，$t$ 是斜率的逆向写法。真正的素数若 $h_p=g_p=d$，则 $9=25^t\bmod p$ 给出这样的单位 $t$。本篇先让第二坐标取固定的 $n$ 次幂，处理其中的全部 $t$。只读研究提出在单个余数上用首一乘积取得最后一行的 Bézout 控制。下面多行一起做，直接把一件标量插值从一组根转到另一组根。

## 1. 结论（P-NTAIL-820 · PROVED）

设 $d=nq$ 为奇数，$\mathrm{rad}(d)\mid q$，$\beta$ 为 $q$ 次本原根，
$$
     A=\{\alpha:\alpha^n=\beta\},\qquad
     S\subset(\mathbb Z/d)^\times,\quad m=|S|\ge1,\quad
     E_\alpha=\{\alpha^t:t\in S\},\qquad
                       1\le k\le n-m.
$$
每个 $\alpha$ 是 $d$ 次本原根（$d$ 的每个素因子已在 $q$ 出现），故 $|E_\alpha|=m$。任选 $D\subset A$，$|D|=k$。对每个 $\alpha\in D,\gamma\in E_\alpha$，可选 $T_{\alpha,\gamma}\subset A$ 有 $k$ 个元素，且 $\gamma\notin E_u$ 对所有 $u\in T_{\alpha,\gamma}$，因为固定 $t$ 时取 $t$ 次幂是单射。置
$$
 \begin{split}
 Z_{\alpha,\gamma}&=E_\alpha\cup\bigcup_{u\in T_{\alpha,\gamma}}E_u,
   \qquad B=\max_{\alpha,\gamma}|Z_{\alpha,\gamma}|
         \le\min(\varphi(d),(k+1)m),\\
           D_0&=n^2d,\qquad L(N,r)=N^{r-1}/(r-1)!\quad(1\le r\le N).
 \end{split}                                                       \tag{CR1}
$$
对任意 $0\le h<k$ 存在 $F_h\in\mathbb Z[\beta][X,Y]$ 满足
$$
 \begin{gathered}
   \deg_X F_h<B,\qquad \deg_Y F_h<n,\qquad
   F_h(\alpha^t,\alpha)=0\quad(\alpha\in A,\ t\in S),\\
      [Y^{n-1-i}]F_h=D_0\,\mathbf1_{i=h}\qquad(0\le i<k),\\
 \max_\sigma\|\sigma F_h\|_1
 \le D_0 n k L(n,k)\big(1+m L(d,B)(1+k L(n,k))\big).              \tag{CR2}
 \end{gathered}
$$
$\sigma$ 取所有复嵌入。每行的指定值是整个 $X$ 多项式的等式。任意给定的 $k$ 行可乘相应的 $X$ 多项式相加，按卷积计次数和系数。$k=1$ 时 $B\le2m$。若 $S$ 包含于单位群的一个陪集 $s_0 H$，其中 $H$ 的每个元素模 $q$ 为 1，且 $|H|\ge k+m$，甚至可取 $B\le|H|$。将 $D$ 放在 $\{\alpha_0^v:v\in H\}$ 中，所有备用组也从此处选取，全部 $E$ 都落到 $\{\alpha_0^r:r\in s_0H\}$ 中即可。

### 1.1 插值元的统一分母和高度

令 $U$ 是 $Z^N=\eta$ 的全部根，$\eta$ 为单位根。对 $T\subseteq U$、$u\in T$，取
$$
 {\cal L}_{T,u}(Z)=\prod_{v\in T,\ v\ne u}\frac{Z-v}{u-v}.
$$
用导数 $Nu^{N-1}$ 得 $N{\cal L}_{T,u}(Z)$ 的系数是群环中单位根的整数线性组合。具体地以 $u/\eta$ 乘 $\prod_{v\in U\setminus T}(u-v)$，再乘 $\prod_{v\in T\setminus\{u\}}(Z-v)$。在每个复嵌入，分母距离从小到大第 $i$ 项至少 $2i/N$，因为至多两项占同一离散弧距 $l$，弦长至少 $4l/N$。故 $\|{\cal L}_{T,u}\|_1\le L(N,|T|)$。$L$ 在所用范围非降。

### 1.2 行转移

先在全圆分域上工作。以 $v(a)=(1,a,\ldots,a^{k-1})^{\rm tr}$ 记矩向量。需要
$$
     \sum_{a\in A} v(a) C_a(X)=e_h,\qquad
             C_a|_{E_a}=0,\quad\deg C_a<B                         \tag{CR3}
$$
（$e_h$ 从 0 编号）。初始在 $D$ 上取 $C_a=[Z^h]{\cal L}_{D,a}(Z)$，其它置 0。由插值前 $k$ 个单项式得第一个等式。记初始值为 $c_a$。对每个 $\alpha\in D,\gamma\in E_\alpha$ 同时作如下加法，写 $T=T_{\alpha,\gamma}, Z_*=Z_{\alpha,\gamma}, R={\cal L}_{Z_*,\gamma}(X)$，
$$
        C_\alpha\ \mathrel{-}= c_\alpha R,\qquad
        C_u\ \mathrel{+}= c_\alpha {\cal L}_{T,u}(\alpha)R
                                                  \quad(u\in T).
$$
因为 $\sum_{u\in T}v(u){\cal L}_{T,u}(\alpha)=v(\alpha)$，不改变矩。每个备用列收到的整项均已在自身的 $E_u$ 消失。初始列在 $E_\alpha$ 的每个值则恰被减去一次，故得 (CR3)。以 $Z_*$ 的并集代替多重集使每个分母只需各付一次 $d,n,n$。

令
$$
       F^*(X,Y)=D_0\sum_{a\in A}\sum_{i=0}^{n-1}a^{n-1-i} C_a(X)Y^i .
$$
代入 $Y=\alpha$，由几何和只余 $D_0 n\alpha^{n-1} C_\alpha$。最高 $k$ 行由 (CR3) 保证。每个嵌入按 §1.1 计，初始 $k$ 份各至多 $L(n,k)$，每份在 $m$ 个根有一次减法和 $k$ 次加法，给出 (CR2) 上界。

### 1.3 回到余数域

取 $\zeta$ 使 $\zeta^n=\beta$ 且阶 $d$。$F^*$ 各系数已在 $\mathbb Z[\zeta]$。取 $\zeta\mapsto\zeta^{1+lq}$、$0\le l<n$ 的共轭平均。各指数都是模 $d$ 单位，且固定 $\beta$，在 $A$ 上置换，故 (CR2) 的消失和最高行条件均保留。对每个 $\zeta^j$ 的平均在 $n\mid j$ 时等于 $\beta^{j/n}$，否则为零，因而无需再付 $n$ 的分母。每个 $\beta$ 的共轭都可提升（模 $q$ 单位也是模 $d$ 单位），故各嵌入的一范数界也保留。圆分共轭用 [SHIFT_SPACE §2.1](SHIFT_SPACE.md) 的证明。

## 2. 首一商和代入（P-NTAIL-821 · PROVED）

在 $Y^n=\beta$ 的商中取
$$
             P=\prod_{t\in S}(X-Y^t).
$$
有 $F_h=P Q_h$，其中 $Q_h$ 为此整商上的多项式，取每个 $Y$ 次数 $<n$ 的代表后
$$
     \deg_X Q_h<B-m,\qquad
         \|\sigma Q_h\|_1\le {B-1\choose m}\,\|\sigma F_h\|_1 .    \tag{CR4}
$$
按 $X$ 作首一除法，余式在每个 $\alpha$ 上有 $m$ 个不同根且次数 $<m$，故为零。每个余式系数在 $Y$ 处的次数小于 $n$，因此在整商中为零。倒序除法中 $1/\prod_t(1-Y^t z)$ 的 $z^j$ 项有 $\binom{m+j-1}j$ 份单项式，模 $Y^n=\beta$ 不增加一范数，总和至 $B-m-1$ 即得。$B\ge m+1$，因每个非空备用列回避 $\gamma$。

在 $r$ 接近 $N$ 时采用另一个上界
$$
 L^+(N,r)=\min\left(L(N,r),\frac{2^{N-r}}N\binom{N}{r-1}\right),
 \quad B_*=\max_{\alpha,\gamma} L^+(N_*,|Z_{\alpha,\gamma}|).
$$
当 $S$ 仅有一个模 $q$ 的类，取 $N_*=n$；其它情形取 $N_*=d$。前一选择可行，因为此时所有 $E_a$ 都在同一个 $X^n=\beta^{t_0}$ 的根集中。§1.1 的 Lagrange 分子是 $(Z^N-\eta)$ 除以 $(Z-u)\prod_{v\in U\setminus T}(Z-v)$，从最高次项展开的绝对和至多 $\sum_{j=0}^{r-1}\binom{N-r+j}j=\binom N{r-1}$。分母倒数至多 $2^{N-r}/N$，由 §1.1 的补集公式。因此在 (CR2) 中可同时将两处 $L(n,k)$ 换成 $L^+(n,k)$，$L(d,B)$ 换成 $B_*$。保留原来的公共分母，因为 $n\mid d$。

若想把最高行的真值与 $X$ 次数分开，可在 $S$ 先换成 $-S$，取 $h=0$，再换 $X^{B-1}F_0(1/X,Y)$。此时最高行是 $D_0 X^{B-1}$，其余行的 $Y$ 次数至多 $n-k-1$，故若
$$
                n k L^+(n,k)\big(1+m B_*(1+k L^+(n,k))\big)<25^k,  \tag{CR5}
$$
则在 $(9,25)$ 的值各共轭均非零，因最高项的绝对值严格大于低行总和。对大 $B$ 并未给出 (CR5)。即使非零，通过范数合并这一个余数上的真素数时还须对 $\varphi(q)$ 个共轭计费。没有把一个余数类等同于全体。

## 3. 并集价格可能是整阶量级（P-NTAIL-822 · NEGATIVE STRUCTURAL）

给奇数 $d$，$N=\varphi(d)$，$K=\lceil\log_2 N\rceil\ge30$。存在单位群中的集合 $S$，有
$$
 \frac N{2K}\le m\le\frac{2N}K,\qquad
     |TS|\ge N/2\qquad\text{对每个单位子集 }|T|\ge512K^2 .        \tag{CR6}
$$
因此在 §1 对这个 $S$ 使用允许的任何 $q$ 和 $512K^2\le k\le n-m$，**每一个**备选集都使 $B\ge N/2$。将根写成 $\zeta^v$，$v$ 是单位，备用组接触的根正是这些 $v$ 与 $S$ 的乘积集。特别对混合 $d=3^a5^b$，$N/2=4d/15$。例如取 $q=15$ 时只要 $K$ 充分大即可用这条限制，具体 $K\ge120$ 即可，由 $N>2^{K-1}$ 及 $2^{K-1}>2048K^3$（在 30 验后比较相邻比）。这仅为 (CR1) 合并根的**价格**下界，未排除消去高项、同时补偿多颗根或利用真实算术。

**构造存在性。** 在单位群独立以概率 $\rho=1/K$ 选取元素，记示性量 $Z_u$。每个实权 $|a_u|\le1$，$|t|\le1$，
$$
  \mathbb E\exp(t\sum a_u(Z_u-\rho))
       \le \exp(\rho N t^2)
$$
由 $1+x\le e^x,\ e^x-1-x\le x^2$（$|x|\le1$ 时用级数）。取偏差 $x=8\sqrt{\rho NK}$，$t=x/(2\rho N)\le1$，指数加权得两侧超出的概率至多 $2e^{-16K}$。对所有 $N$ 个乘法字符的实、虚部并用，例外概率至多 $4Ne^{-16K}<1$。存在同时满足的 $S$，主字符给 $|m-\rho N|\le x\le\rho N/2$，其它字符和模平方至多 $128\rho NK$。可枚举有限子集按 (CR6) 检验，未假设随机选取总会成功。

设 $r(v)=\#\{(a,b)\in S\times T:ab=v\}$。有限群的平移同时对角化得到字符正交基，见 [CARRY_UNITS §1.1](CARRY_UNITS.md)。展开平方，字符在卷积上相乘，故
$$
     \sum_v r(v)^2\le m^2|T|^2/N +128\rho NK |T| .
$$
用 Cauchy 得 $|TS|\ge N/(1+512 K^2/|T|)$，证明 (CR6)。

## 4. 数值反查与限制

本目录 `python3 -I -B -S code/colour_rows.py`。取 $(d,q)=(9,3),(25,5),(27,3),(45,15),(75,15),(81,9)$，固定种子选择方向、初始列与备用列。76 个系统有 514 次校正，327 次确有重合可省。逐系数验证 2265 项最高行条件及降域前后 1246 个扭点消失，687 次距离下界和参数检验，另有 276 次首一整除及求和恒等式，13 次符合 (CR5) 并直接核非零。所有循环数组用整数，是否在本原根消失通过乘 $\prod_{\ell\mid d}(1-Z^{d/\ell})$ 后模 $Z^d-1$ 全零来判定，这个乘积恰消去全部非原生根。平均迹等式也在本原根上比较。没有声称在完整周期群环里可逐项相等。

另用 $d=9,15,25,27,45,81,125,135$ 核对 14531 个乘积集。以 $\sum_{v}|N\,|S\cap vS|-m^2|$ 代替 $N$ 倍的最大非常字符和平方上界，因为对非常字符加权求和时常数项消失，第一项的和是相应模平方的 $N$ 倍。概率常数另以 $K=30,31,32,40,50,100,1000$ 核整数端点。不假设这些有限表有 (CR6) 的大参数。

这些是扭点辅助式的结论。对四个 parity 和所有新旧固定 targets 使用的阶都与 [TARGET](TARGET.md) 一致，无论目标是否为零。不涉及任何历史条件下的 fibre 大小。未证明 (9) 收敛或给出充足尾部。
