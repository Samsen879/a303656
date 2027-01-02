# 改动一颗分裂位所迫使的双向偏差

## 1. 有限支撑的强唯一性估计（P-GRH-142 续，CONDITIONAL）

> 固定奇素数正次幂 $t$ 和 $a=9$ 或 $25$，取 $\zeta_t=\exp(2\pi i/t)$ 和正实根。数域 $E=\mathbb Q(\zeta_t,a^{1/t})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只用 P212 第一族中的**一个**域。改表满足的等式是单列的附加条件。下文也可把真表换成第二张满足同样等式、次数、判别式和系数范围的表，此时无需任何零点假设。目标是确定 [JOINTTRACE (2231)](JOINTTRACE.md) 这类近平方根反例能否靠继续在远处稀疏修补来满足 [TRACEFIT (355)](TRACEFIT.md)。检索情况见 §6。以下证明自足地处理强唯一性步骤。

令 $d=t\varphi(t),\ A=\log|\operatorname{disc} E|,\ W=A+d$。在 $p\nmid30t$ 上真系数为
$$
 c(p^s)=d\log p\ \mathbf1_{t\mid p^s-1,\ a^{(p^s-1)/t}=1\bmod p},
 \qquad s\ge1 .                                                    \tag{2727}
$$
先检整除，见 [POWERCLASS §1](POWERCLASS.md) 和 [MAJORITY §2](MAJORITY.md) 的域次数。改表 $\widetilde c(p)$ 可任选 $0,d\log p$，$\widetilde c(p^s)$ 对 $s\ge2$ 可在 $[0,d\log p]$ 中独立取实数。坏素数处的所有幂不动，其余非素数幂处仍为零。记
$$
   \Delta(p,s)=\frac{\widetilde c(p^s)-c(p^s)}{d\log p},
   \qquad \Delta_p=\Delta(p,1).
$$
设 $\Delta_{p_*}\ne0$。定义（本篇 $\log$ 均为自然对数）
$$
 \begin{gathered}
  \beta=2^{-15}\min(1,d^2/p_*),\qquad H=\log(2^{12}W^2p_*/\beta),\\
  r=\lceil2^{11}d^2+4\log(64/\beta)\rceil,\qquad J=\lceil8H\rceil,
       \qquad B=2^{34}WrJ/\beta .                                    \tag{2728}
 \end{gathered}
$$
对任一整数 $n\ge64H$，取 $T=e^{8rJn},\ w=2^{26}W\log(3+T)/\beta$，故 $6w+4<Bn$。要求改表有一组对称局部有限的实纵坐标，**非负整数重数** $\widetilde m_y$，对所有支撑于 $[-Bn,Bn]$ 的 $C_c^4$ 函数满足
$$
 \begin{split}
 \sum_y \widetilde m_y\widehat g(y)
 ={}& \frac1{2\pi}\int_{\mathbb R}\widehat g(y)
 (A+d\Re\Psi(1/2+iy)-d\log(2\pi))\,dy\\
 &+2\int_{\mathbb R}g(x)\cosh(x/2)\,dx
 -\sum_{p,s\ge1}\frac{\widetilde c(p^s)}{p^{s/2}}
         [g(s\log p)+g(-s\log p)] .                               \tag{2729}
 \end{split}
$$
$p$ 始终是素数，$\widehat g(y)=\int g(x)e^{iyx}dx,\ \Psi=\Gamma'/\Gamma$。每个 $n$ 可另给一张改表和一组纵坐标。(2729) 对真表唯一要用的 GRH 是篇首所列，取 $m_y$ 为真零点重数，按 TRACEFIT §1.1。(2729) 在本篇只是有限支撑的等式，不假设改表的解析延拓。

**定理。** 设 $I_b=[6b/T,6(b+1)/T)$。必有
$$
 \boxed{\quad
 \sum_{b\ge0}\left(\sum_{\substack{n<\log p\le6w\\
              \log p\in I_b}}\frac{|\Delta_p|}{\sqrt p}\right)^2
                      \ge\frac{\beta}{16d^2} .\quad}               \tag{2730}
$$
再设 $n\ge 2^{64}W^2/\beta$，令
$$
 F_k=\min_{\epsilon=\pm1}\,
      \sum_{\substack{k-1\le\log p<k+2\\\Delta_p=\epsilon}}
                   \frac1{\sqrt p}.
$$
则
$$
 \boxed{\quad
   \sum_{k=n}^{\lfloor6w\rfloor} F_k^2
                   \ge\frac{\beta}{2^{14}d^2}.
 \quad}                                                           \tag{2731}
$$
故有同一个 $k\in[n,Bn-3]$，在 $[e^{k-1},e^{k+2})$ 内增加、删去的完全分裂位**各自**至少
$$
       \frac{\sqrt\beta\,e^{(k-1)/2}}
                       {128d\sqrt{k(1+\log B)}} .                 \tag{2732}
$$
若要求位置严格超过 $X$，可取 $n=\lceil\log X\rceil+2$，或按下限再增大。若 $\lceil\log X\rceil+2$ 已满足下限，则区间右端可用 $X^{2B}$。这里并未声称有这么多惰性素数，除非另限只改惰性位。

## 2. 把整数重数用在平滑后的计数函数上

取 $K(v)=c_0(\sin v/v)^6$，连续补零点，积分归一。$5/12\le c_0\le3/4$，上积分界用 $\min(1,|v|^{-6})$，下界用 $|v|\le1$ 上 $(1-v^2/6)^6\ge1-v^2$。于是 $\int |v|^j K(v)dv\le2$ 对 $1\le j\le3$ 成立。记 $\phi(x)=\int K(v)e^{-ixv}dv$，它是 $C^4$、偶、支撑于 $[-6,6]$，$0\le\phi\le1,\ \phi(x)\ge1-x^2$。事实上 $\sin v/v$ 是 $[-1,1]$ 上均匀密度的变换，六次卷积后反演（同 TRACEFIT §1.1 的指数阻尼），四阶求导由 $v^4 K$ 可积。

先取 $g(x)=\phi(12x)e^{-i\xi x}$，复数形式用实虚部分开。没有 Euler 项。$\widehat g(y)=2\pi K((y-\xi)/12)/12$ 非负，在 $|y-\xi|\le1$ 大于 $1/8$。在 $\Re s=1/2$ 用 TRACEFIT §1.1 的级数，按 $m\le2|s|+2$ 和其后分，得
$\Re\Psi(1/2+iy)\le20+3\log(3+|y|)$。具体地前段至多 $3(1+\log(2|s|+3))$，后段至多 $2(|s|+1)/(2|s|+1)$，另付 1。用
$\log(3+|\xi+12v|)\le\log(3+|\xi|)+4|v|$，极点项绝对值小于 4，故对两表分别
$$
  \sum_{|y-\xi|\le1}m_y\le512W\log(3+|\xi|),\qquad
  \sum_{|y-\xi|\le1}\widetilde m_y\le512W\log(3+|\xi|).             \tag{2733}
$$

记 $\eta=\sum_y(m_y-\widetilde m_y)\delta_y$，$N$ 是它的奇原函数，即 $v>0$ 时取 $\eta(\{0\})/2+\eta((0,v))$，在 $0$ 取 0，负数用奇性。于是除去可数集
$$
                     e^{2\pi iN(v)}=(-1)^{\eta(\{0\})}.
$$
令 $K_w(v)=wK(wv)$，在 (2729) 真减改，代 $g(x)=\phi(x/w)e^{-ivx}$，由 $\widehat g(y)=2\pi K_w(y-v)$ 得
$$
 S_w(v):=2\pi(N*K_w)(v)
   =2d\sum_{p,s\ge1}
       \frac{\Delta(p,s)\phi(s\log p/w)}{s p^{s/2}}\sin(sv\log p). \tag{2734}
$$
两边导数相等且在零处同为零。分部积分可先在有限区间做，再用 (2733) 和六次衰减消去边界。这一步保留了整数重数，无法用每个域各自给出的均值误差代替。

记 $\langle f\rangle_T=\int f(v)K(v/T)\,dv/T$。对 $U\ge1$，用至多 $2U$ 个长度 2 的区间覆盖 $[-U,U]$，得 $|\eta|([-U,U])\le2^{11}WU\log(3+U)$。平移 $z/w$ 时，每个跳点影响的长度至多 $|z|/w$，从而
$$
 \begin{split}
 \frac1{2U}\int_{-U}^U |N*K_w-N|\,dv
 &\le\frac{2^{10} W}{w}\int |z|(1+|z|)(\log(3+U)+|z|)K(z)dz\\
 &\le2^{13}W\log(3+U)/w .
 \end{split}
$$
先用 $U=T$，外面用 $U=2^iT$ 的环带。因 $2+\sum_{i\ge1}2^{i+1-6(i-1)}(i+1)<16$，加权均值至多 $2^{17}W\log(3+T)/w$。记 $\omega=(-1)^{\eta(\{0\})}$。用 $|e^{iu}-1|^2\le2|u|$，
$$
             \left\langle |e^{iS_w}-\omega|^2\right\rangle_T
                 \le 4\pi\,2^{17}W\log(3+T)/w<\beta/32.             \tag{2735}
$$

## 3. 低段离散相位不能恒定

令 $Y(v)$ 是 (2734) 限 $p\le e^n,\ s\le J$ 的和。以下证明
$$
             |\langle e^{iY}\rangle_T|\le1-3\beta/4 .             \tag{2736}
$$
用 $\mathbb E$ 表示把各 $v\log p$ 换成独立均匀角 $\theta_p$ 的积分。这里只是有限维矩的计算，没有假定素数独立。

### 3.1 一颗素数给的亏损

取 $p=p_*$ 在 $Y$ 中的整段为 $f(\theta)$，令 $D=d/\sqrt p$。在 $-1/2\le\theta\le1/2$ 上
$$
              D/3\le |f'(\theta)|\le4D .
$$
因为 $s=1$ 的项除去 $2D$ 后模至少为 $(99/100)(7/8)$，其余之和模至多 $1/(\sqrt7-1)<5/8$，导数不变号。故在像中可取长 $L=D/3$ 的区间，推前的均匀概率密度至少 $1/(8\pi D)$。对任意 $\alpha$，$1-\cos(u-\alpha)$ 在该段的积分至少
$$
     L-2|\sin(L/2)|\ \ge\ L\min(1,L^2)/32 .
$$
$L\le1$ 用五次 Taylor 上界，$1<L\le2\pi$ 用 $\sin x/x$ 在 $[0,\pi]$ 递减（分子 $x\cos x-\sin x$ 的导数非正），再大取 $2/L$。于是
$$
     1-|\mathbb E e^{if}|\ge
         \frac{\min(1,D^2)}{8\pi\cdot3\cdot32\cdot9}>\beta .
$$
其它素数各自因子的模至多 1，所以 $|\mathbb E e^{iY}|\le1-\beta$。

### 3.2 只用 $T$ 为 $e^n$ 的固定次幂

若对整个 $Y$ 一次截断 Taylor 级数，方差估计要付增长因子。改按 $v_i=n/2^i$ 分组，$Y_i$ 只含 $v_i/2<\log p\le v_i$ 的素数，$i=0,1,\ldots$，忽略空组和零项。每个单素数贡献无均值，模至多 $2d/(\sqrt p-1)\le4d/\sqrt p$。按 [HATSEAL §3](HATSEAL.md) 的初等证明 $\vartheta(x)\le2x\log 2$，分部求和给
$$
  \sum_{v_i/2<\log p\le v_i}\frac1p
  \le\frac{2}{v_i}(2\log2)(1+v_i/2)<4
       \quad(v_i\ge\log7).
$$
从而各模上界的平方和 $V_i\le64d^2$。每项随角度反号而反号，由 $\cosh u\le\exp(u^2/2)$（比较系数）及独立性，$\mathbb E \exp(zY_i)\le\exp(z^2V_i/2)$。取实 $z=\sqrt{2a/V_i}$，对正整数 $a$ 有
$$
       \frac{\mathbb E Y_i^{2a}}{(2a)!}
                \le\left(\frac{eV_i}{2a}\right)^a .              \tag{2737}
$$
$V_i=0$ 时直接略过。取 $r_i=r+i$，以 $P_i$ 表示 $\exp(iY_i)$ 到 $r_i-1$ 次的 Taylor 多项式。实轴积分余项和 $\binom{2a}a\le4^a$ 给
$$
   \|e^{iY_i}-P_i\|_2
   \le\|Y_i^{r_i}/r_i!\|_2
   \le(2eV_i/r_i)^{r_i/2}\le 2^{-r_i}.                             \tag{2738}
$$

上述余项的二次矩上界在 $\langle\cdot\rangle_T$ 下也成立。更一般地，任何在各组上次数至多 $2r_i$ 的多项式，两个积分完全相等。每个频率是 $\log(a/b)$，$a,b$ 为正整数且
$$
   \max(a,b)\le\exp\left(2J\sum_i r_i v_i\right)
                   =\exp(4(r+1)Jn)
$$
（和可补到无穷）。非零频率的模至少 $\exp(-4(r+1)Jn)>6/T$，被 $\phi$ 的支撑杀掉。零频由整数分解唯一性正好是所有角度的常数项。于是任意部分乘积 $\prod_{j<i}P_j$ 在两种积分下二范数相等，由独立角的计算都不超过 $\prod_{j\ge0}(1+2^{-r_j})<2$。将全部指数依次替换成 $P_i$，每次用 Cauchy–Schwarz 对已换乘积和本步余项，未换乘积的模为 1。在两种积分下每次误差均不超过 $2\cdot 2^{-r_i}$。因此
$$
     |\langle e^{iY}\rangle_T-\mathbb E e^{iY}|
                \le8\cdot 2^{-r}<\beta/4 ,
$$
证明 (2736)。

## 4. 高段必须支付的平方和

以下二范数均对 $\langle\cdot\rangle_T$。由 (2735)–(2736)，
$$
    \|S_w-Y\|_2
       \ge \|e^{iY}-\omega\|_2-\|e^{iS_w}-\omega\|_2
       \ge(\sqrt{3/2}-\sqrt{1/32})\sqrt\beta .                    \tag{2739}
$$
对正频率均大于 $6/T$ 的有限和，
$$
  \left\|2\sum_{\lambda} u_\lambda\sin(\lambda v)\right\|_2^2
        \le 6\sum_b\left(\sum_{\lambda\in I_b}|u_\lambda|\right)^2.   \tag{2740}
$$
实系数即可。正负频率不交叉，同号频率只有本格和相邻格可有贡献。用 $|\phi|\le1$ 和 $2ab\le a^2+b^2$ 即得。

从 $S_w-Y$ 扣掉以下三项。

1. $p\le e^n,\ s>J$，绝对值至多 $4d\sum_{m\ge7}m^{-J/2}\le4d\,6^{1-J/2}/(J/2-1)$。
2. $p>e^n,\ s\ge3$，绝对值至多 $4d\sum_{m>e^n}m^{-3/2}\le16d e^{-n/2}$。
3. $p>e^n,\ s=2$，取 $\lambda=2\log p$。含 $p$ 的格至多有 $1+4p/T$ 个整数底数，因 $e^{3/T}-1\le4/T$。按 (2740) 及格内 Cauchy–Schwarz，此项二范数平方至多
$$
 \frac{6d^2}4\sum_{e^n<p\le e^{3w}}
           \frac{1+4p/T}{p^2}
       \le40d^2(e^{-n}+(w+1)/T).
$$
这里每项二范数都小于 $\sqrt\beta/32$。为核大常数，$H>16,\ \log T\ge8n,\ n\ge64H$，由
$\log(w+1)\le28\log 2+\log(W/\beta)+\log\log T\le(\log T)/2$
得 $(w+1)/T\le e^{-n}$。其余代 $J\ge8H,\ d^2/\beta\le e^H$ 即够。

所余只有 $p>e^n$ 的 $s=1$ 项，其二范数平方大于 $\beta/2$。再用 (2740) 及 $|\phi|\le1$，即得 (2730)。特别地，这个下界不能靠在任意次高幂上多给自由度规避。

## 5. 一次素数的两种符号

令 $M_k=\sum_{k\le\log p<k+1}|\Delta_p|/\sqrt p$。把 (2730) 的每格沿整数分开至多两片，先付 2，再把同一单位区间的片合在平方号内，得
$$
       \sum_{k=n}^{\lfloor6w\rfloor} M_k^2\ge\beta/(32d^2).
$$
取 $g(x)=(1-(2(x-k-1/2)/3)^2)_+^6$。支撑 $[k-1,k+2]$，在 $[k,k+1]$ 上大于 $1/3$。两次分部积分（$\int|g''|\le3\cdot132\cdot4/9$）给 $|\widehat g(y)|\le512/(1+y^2)$。由 (2733) 得
$\int (1+y^2)^{-1}d|\eta|(y)\le 2^{15}W$。
具体地，正负各按 $[j,j+1]$ 的绝对值分，用 $\log(4+j)\le2\sqrt{j}$ 对 $j\ge1$，$\sum_{j\ge1}j^{-3/2}\le3$，零段另取 $\log4$。所以 (2729) 真减改的谱项模不超过 $2^{24}W$。对 $s=2$，除去 $d$ 后的素数幂贡献至多 $2e^{3/2}\log 2$，用 $\vartheta$ 界。对 $s\ge3$ 合计至多 512，按 [REMOTE §3.2](REMOTE.md) 在 (2340) 前的整数和（或直接对 $4\sum_{m\ge2}(\log m)m^{-3/2}$ 积分估计）。

在较小符号一侧付整段 $(k+2)F_k$，另一侧由上述差值控制，故
$$
    M_k\le F_k+3(k+2)F_k/k+
          3(2^{24}W+520d)/(dk)\le8F_k+2^{27} W/(dk).
$$
于是 $\sum M_k^2\le 128\sum F_k^2+2^{56}W^2/(d^2 n)$。代入 $n$ 的第二下限得 (2731)，再用 $\sum_{n\le k\le Bn}1/k\le1+\log B$ 得 (2732)。

### 5.1 对 T 的实际限制

对 $p>10^7,\ p\equiv3\bmod4$，真阶整除 $M=(p-1)/2$。把一轴的阶改为另一个 $M$ 的因子，必使某个奇素数幂 $t\mid M$ 检验 $t\mid M/\operatorname{ord}_p(a)$ 变值。这就是 (2727) 的一次位。因此若一张无限表在所有这样的单轴域上都满足 (2729) 的任意紧支撑版本，则以下任一条件均强迫它和真表给出完全相同的两轴阶和同一个 T。每个域分别要求条件即可。

- 在每个域里，一次位只向一方改变，允许有限例外。
- 在每个域里，对其全部一次位有
$$
       \sum_{k\ge1}\left(
       \sum_{k\le\log p<k+1}\frac{|\Delta_p|}{\sqrt p}
                    \right)^2<\infty .                            \tag{2741}
$$
  事实上只要把 (2731) 的左边延长到无穷且可和就够，因其尾部趋于零。特别地，在每个二进窗 $(X,2X]$ 改动数至多 $C\sqrt X/(\log X)^{1/2+\epsilon}$ 且 $C<\infty,\ \epsilon>0$ 即可，因每个单位段交至多三个这样的窗。

[JOINTTRACE (2231)](JOINTTRACE.md) 若在一切足够大的二进窗都保持 $X^{.4995}$，只取该域正则表示的归一化迹、只取一次幂就符合 (2741)。因此那里的反例**无法**用同样稀疏的远端改动延伸到完整公式。此处只在给定反例的局部下标改变时使用 (2727)，不需其选点过程的其余 GRH。这个结论也解释了 TRACEFIT 的有限支撑为何重要。仍不能借此给真表的 (2664) 估值。要从强唯一性得到价格，需要另一张已能估价的表，并能在覆盖所需各窗的精度下满足 (2729)。本篇没有假设这样的表存在。

## 6. 检索、核算与重放

检索了仓库已给的 wave4 文献表、原始分析、n-tail 和本目录的 strong multiplicity one、Selberg class、almost periodic、Besicovitch、强重数与同义词。命中的是覆盖或固定周期的界。外部全文取得情况同 [SPLIT §1](SPLIT.md)，不引用未核原文的强唯一性或平均值定理，不据此声称文献首创。

在本目录执行

~~~sh
python3 -I -B -S code/rigidity.py | cmp - code/receipts/rigidity.txt
~~~

核验六重卷积在 7001 个网格点的有理值、(2735) 和 (2738) 等的常数、以 $7,11,13$ 为底各取正负一二次幂的 1 至 6 次频率计数、(2740) 含近邻的全部 $3^8=6561$ 组系数。另有 960 个单素数相位浮点检查和 90 组对数尺度边界检查，参数压力测试不要求每组 $d,p$ 都对应真域。它们用于发现归一化错误，不承担证明。没有试图枚举 (2728) 所指定的区间。即使只存每个整数一位，$n\ge64H>1024$ 时就远超内存限额。
