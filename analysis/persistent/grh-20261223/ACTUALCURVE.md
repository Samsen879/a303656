# 任意固定目标在实际历史上的同阶方向界

## 1. 主结论（P-GRH-109 续，PROVED）

这一结论用于原 (12)，在 [CONTROL (373)](CONTROL.md) 的首次达到场景下工作，包含达到的整轮。原 schedule C、单一 parity、每颗一次指定的目标、同一份新旧完整历史。§§1–6 不用 GRH。$p$ 是 $10^7$ 以外的惰性素数，沿用 [OVERLAP §1](OVERLAP.md) 的 $h,g,n,k,D=q^a r,\Gamma_p,\theta_p$。在任一有限表内指定份额 $v_p\in[0,1]$。对实际非零目标给出下述表；零型仍可另用 [HISTORYLINE (2436)](HISTORYLINE.md)。

设 $X\ge\exp(\exp(10^6))$，只在 $D>\exp(X^4)$ 取正份额。取
$$
 \begin{gathered}
    a_p=v_p\Gamma_p,\quad T_p=k_p/\Gamma_p^2,\qquad
    U_p=k_p^{3/2}/\Gamma_p^4,\quad
       \Xi_{pt}=\max(T_pT_t,U_pU_t),\\
     q>e^X:\quad x=\log q,\quad U=\log x,\quad H=x/U,\quad
       \theta=8\log U/U,\quad N=\lceil x\rceil,\\
  D_p=D_t=D:\quad b_{pt}=|\theta_p(r)\cap\theta_t(r)|,\qquad
          E_{pt}^{+}=\min(r,b_{pt}\Xi_{pt}^{1+\theta}) .
 \end{gathered}                                                     \tag{2469}
$$
$\theta$ 无下标时是小的正实数；$U$ 不带下标时不表示单颗权。$\Gamma_p$ 取 [UNIFORM (173)](UNIFORM.md)，$1\le\Gamma_p\le\sqrt{k_p}$。在 $q\le e^X$ 只用 $E_{pt}^+=r$。

**定理。** 对每个 $D$，在 $q\le e^X$ 只查 $\beta=0$，在 $q>e^X$ 查 $\beta=i/N,\ 0\le i<N$，要求
$$
 \boxed{\quad C_D^+(\beta):=
      \sum_{\substack{p,t:\ D_p=D_t=D\\ E_{pt}^+\ge D^\beta}}
                         a_p a_t
       \ \le\ B_{\rho,c_\beta^\#}(D)^2 .\quad}                      \tag{2470}
$$
右端原样取 (2435)–(2436)。和为有序和，含自项。则这些实际非零目标在真实历史中的单颗条件比例 $\tau_p$ 满足
$$
        \sum_{q\le q_*}\kappa_q\mathbf E_{\rm hist}
                 \left(\sum_{p:\ q_p=q}v_p\tau_p\right)^2
                    \le X^{-8}.                                   \tag{2471}
$$
可直接用一个不区分目标的 (2470) 检查所有标签。分开支付后总范数至多 $2X^{-4}$，因 (2469) 的权与重合条件均包含 (2436) 的零型条件。还可用实际目标分成两表，各自只验各自的条件，零型不收 $\Gamma$。按原并集选见证时有同样上界。

与 (2412) 的 A 表比，这里一方面把常数提高 $\log4$，另一方面缩小了可能的重合。事实上令 $K=\sqrt{k_pk_t}$，$A=K/(\Gamma_p\Gamma_t)$，则
$$
            1\le\Xi_{pt}=\max(A^2,A^4/K)\le A^3 .
$$
所以在大 top，(2469) 中乘在 $b$ 上的因子至多 $A^{3(1+\theta)}$，旧因子为 $A^{2000/249}$。$h=g$ 时不用这个修正。**未证明真实表满足 (2470)。**

## 2. 非零目标的两个局部事实

### 2.1 同阶与异阶均可用的方向量

给定两轴指数模 $d\mid r_p$，记单颗条件命中率乘 $D_p$ 为 $f_{p,d}$，这里及本节条件平均均为 Haar。对一个同 top 有序对 $A_0=(p,t)$ 记
$$
 \begin{gathered}
    Q_p=D_p/r_p,\quad e=(r_p,r_t),\quad R_{A_0}=[r_p,r_t],\\
    c=|\theta_p(e)\cap\theta_t(e)|,\qquad
    Y_{A_0}=\frac{a_p a_t}{Q_p Q_t R_{A_0}},\qquad
    z_{A_0}=\frac{\int f_{p,e} f_{t,e}}{e\Gamma_p\Gamma_t}.
 \end{gathered}
$$
若某个份额为零，可直接略去。独立的两份 top 揭示与共同低位上的 Haar 平均给
$$
 \begin{split}
     \int v_pv_t\tau_p\tau_t&=Y_{A_0}z_{A_0},\\
    0\le z_{A_0}&\le
            \min\{1,\ 4(\Xi_{pt} c/e)^{1/4}\}.                    \tag{2472}
 \end{split}
$$
第一式由给定共同低位后其余部分分别独立。上界 1 用 (173) 及 Cauchy。自项 $c=e$ 已够。对非零异对按 [PAIRORBIT §4](PAIRORBIT.md) 选择 (2404) 内层两种次序，内层的 $b$ 用 $c/(eK)$。连用 $\sqrt{s+t}\le\sqrt s+\sqrt t$ 得
$$
          z_{A_0}\le A\big(2/e+\sqrt{2/e}+(c/(eK))^{1/4}\big).
$$
若 $e\le\Xi_{pt} c$ 仍用上界 1。否则 $A/\sqrt e\le1$，于是
$A/\sqrt e\le (A^2 c/e)^{1/4}$，且 $e$ 为奇数至少 3，$2/\sqrt3+\sqrt2+1<4$。这证明 (2472)。

### 2.2 在所有低位投影同时去掉大值

取任意实数 $M\ge64$。在单颗事件中删去满足下列情形的低位状态：存在 $d\mid r_p$ 使
$$
                        f_{p,d}> M d\Gamma_p .
$$
删去部分记上标 $\mathrm b$，保留部分记 $\mathrm g$。整个过程只依赖本颗低位，单颗实际比例 $\tau_p$ 相应不交分成两份。下面 $\mathfrak d(r)$ 为正约数个数。则对每个 $d\mid r_p$，
$$
 \begin{split}
    f_{p,d}^{\mathrm g}&\le M d\Gamma_p,\\
    \int (f_{p,d}^{\mathrm b})^2
          &\le 1000\, \mathfrak d(r_p) M^{-1/2}\,d\Gamma_p^2 .
 \end{split}                                                       \tag{2473}
$$
第一式逐点成立。在某模数的高值格上，格中所有的命中均已删去。

为证第二式，先给**原始**投影的高值一个界，省下标 $p$：
$$
      \int f_d^2\mathbf1_{f_d>B d\Gamma}
                   \le 900 d\Gamma^2/B,\qquad B\ge8 .             \tag{2474}
$$
记 $w=(n,d)$，在 [CENTER §1.1](CENTER.md) 的 $dw$ 个等权格中 $f_d=d w N_i/n$，每格的两群大小乘积 $J=Dn/(dw)$。若 $\Gamma=D/\max(h,g)$，逐格即有 $f_d\le d\Gamma$。否则 $D/n^2\le\Gamma^3$，由 (173) 直接得。计 $f_d>B d\Gamma$ 的格数为 $s$。对 $s>0$，令 $b=B\Gamma n/w\ge8$。该批每格 $N_i>b$，$4J/p<2n/(dw)\le b/4$。故 [UNIFORM (165)](UNIFORM.md) 的前缀均值界给 $2.08(J/s)^{1/3}\ge b-1\ge 7b/8$。于是
$$
     \Pr\{f_d>B d\Gamma\}
       \le\frac{27J}{dw b^3}
       =\frac{27D w}{d^2 n^2\Gamma^3 B^3}\le \frac{27}{d B^3}.
$$
乘阈值平方并在更大的值上作尾积分，(2474) 的 900 甚至可取 81。

由 (173) 在每个模数上用其二阶矩，$\int f_{p,1}^{\mathrm b}\le\mathfrak d(r_p)\Gamma_p/M$。任意 $d$ 上的均值相同。对 $f_d\le\sqrt M d\Gamma$，在坏部分的平方中用一次这个上界，余下用均值；更大的地方用 (2474)，即得 (2473)。因此每对至少一端被删的 Haar 价格至多
$$
       Y_{A_0}\min\{z_{A_0},
                64\sqrt{\mathfrak d(r_p)\mathfrak d(r_t)}M^{-1/4}\}
       \le 8M^{-1/8}Y_{A_0}\sqrt{z_{A_0}}
                             \mathfrak d(r_p)\mathfrak d(r_t).      \tag{2475}
$$
这里在 $e$ 上各用一次 Cauchy、(2473) 和 (173)，再用几何平均。它仍是支撑在 $R_{A_0}$ 上的非负价格，能够按 (4) 放大。只在良好部分需要对历史作更精细的估计。

## 3. 带权的对价，分两种精度

只讨论 $q>e^X$，先取 $\log D\le x^4$。在每一轮，将标签按
$$
           (\lfloor\log_2 T_p\rfloor,\ \lfloor\log_2 U_p\rfloor)
$$
分格。由 $1\le T_p\le D,\ D^{-1/2}\le U_p\le D^{3/2}$，非空格不超过 $32x^8$。**最后在每个 $q$ 以内按格取范数的和**。以下只对一个格算，它本身仍满足 (2470)。

令 $y$ 是各奇素数 $\ell<q$ 上 $0< y_\ell\le\ell$ 的完全乘性延拓。写
$$
 \begin{split}
 W_1(y)&=\sum_{A_0}Y_{A_0}z_{A_0}y(R_{A_0}),\\
 W_2(y)&=\sum_{A_0}Y_{A_0}\sqrt{z_{A_0}}\,
              \mathfrak d(r_p)\mathfrak d(r_t)y(R_{A_0}).
 \end{split}                                                       \tag{2476}
$$
这里 $A_0=(p,t)$ 遍历本格中所有有序对。两种精度所需的同一组指数 $s,w,L_h,F_h$ 取自 [HISTORYLINE (2440)–(2442)](HISTORYLINE.md)，随 $h=1,2$ 与网格点 $\beta$ 改变。这里 $h$ 暂不表示阶。$\sigma=(U+1)/x$。

### 3.1 同阶上的核

取 $d\mid r$。用 $a_p=v_p\Gamma_p$，定义
$$
     B_{D,\alpha}(d)^2
       =\sum_{p,t:\ D_p=D_t=D}
           a_p a_t\,\min\big(1,(\Xi_{pt}(d,b_{pt})/d)^\alpha\big).
$$
随 $d$ 按整除递减。固定 $D,D'$，$e=(r,r')$，有
$$
 \begin{split}
   \sum_{D_p=D,D_t=D'} a_p a_t z_{A_0}
       &\le 4 B_{D,1/4}(e) B_{D',1/4}(e),\\
   \sum_{D_p=D,D_t=D'} a_p a_t \sqrt{z_{A_0}}
       &\le 4\mathfrak d(e) B_{D,1/8}(e) B_{D',1/8}(e).            \tag{2477}
 \end{split}
$$
第一式仍在真实 Haar 函数空间用 Cauchy，再只对同阶项用 (2472)。第二式不能对 Gram 矩阵逐项开根后仍假定半正定。改记本格两个 dyadic 区间的左端点为 $T_*,U_*$，$L=\max(T_*^2,U_*^2)$，则 $L\le\Xi_{pt}<4L$。由 (2472)，
$$
      \sqrt{z_{A_0}}
       \le 4\sum_{d\mid e}
            \mathbf1_{\theta_p(d)=\theta_t(d)}
                       \min(1,(L d/e)^{1/8}).
$$
只取 $d=c$ 一项已足够。对所有 $d$ 和方向一起作 Cauchy。同阶时被计 $d$ 均整除 $(e,b_{pt})$，所以每对至多取 $\mathfrak d(e)$ 次，每个系数均不超过 $B_{D,1/8}(e)^2$ 中对应的取小项。这证明 (2477)。

### 3.2 约数和与 Euler 因子

令
$$
  K_+(r;s)=\prod_{\ell^j\parallel r}
      \bigg(1+\sum_{i=1}^j(\ell^{-is}+\ell^{-i\theta s})\bigg).
$$
对 $\alpha=1/4,1/8$，$s$ 按 (2440)，有
$$
   \sum_{d\mid r}d^s\min(1,(\Xi_{pt}(d,b_{pt})/d)^\alpha)
                   \le (E_{pt}^+)^s K_+(r;s).                     \tag{2478}
$$
$E_{pt}^+=r$ 时对 $r/d$ 求和。否则将取小项上界为括号内底数的 $(1+\theta)s$ 次幂，因为 $0<(1+\theta)s\le\alpha$。局部 $i=v_\ell(d)$，$j_0=v_\ell(b_{pt})$，提出 $b_{pt}^s$ 后的指数是 $-s(j_0-i)$ 或 $-\theta s(i-j_0)$，按 $i$ 是否在 $j_0$ 之前取值。这是 (2417) 中两边衰减率不同的版本。

定义
$$
 \mathcal A_q^{(b)}(y;s,w)=
       \prod_{\ell<q}\frac1{1-y_\ell\ell^{-1+s}}
       \prod_{\ell<q}\left(1+\sum_{j\ge1}
          (j+1)^b K_+(\ell^j;s)(y_\ell\ell^{-1+w})^j\right)
$$
只在括号和级数都适用时使用，所有 $\ell$ 限奇素数。则
$$
           W_i(y)\le4 F_h\max_\beta\mathcal A_q^{(b_i)}(y;s,w),
                \quad b_1=0,\quad b_2=3.                          \tag{2479}
$$
在 (2476) 中 $y(R)=y(r)y(r')/y(e)$。用 (2477) 和 $\mathfrak d(e)\le\sqrt{\mathfrak d(r)\mathfrak d(r')}$，两种上界各自等于或小于
$$
   4\sum_{P^+(d)<q} L_y(d)\left(
       \sum_{D=q^j r:\ d\mid r}
        \frac{y(r)\mathfrak d(r)^{b_i/2}}{D}B_{D,\alpha}(d)
                                    \right)^2,\quad
             L_y(d)=\sum_{u\mid d}\mu(d/u)u/y(u).
$$
这里 $\mu$ 为 Möbius 函数。用了 $e/y(e)=\sum_{d\mid e}L_y(d)$ 和 $0\le L_y(d)\le d/y(d)$，以及 $B_{D,\alpha}(e)\le B_{D,\alpha}(d)$。

按 $D^\beta\le E_{pt}^+<D^{\beta+1/N}$ 分组，如 (2418) 对各组开方后求和。固定一组，$r=d n$，以 $q^{-j}y(n)n^{-1+s}$ 在 $(j,n)$ 上作 Cauchy。所得上界除去前面的 4 为
$$
    \frac{\prod_{\ell<q}(1-y_\ell\ell^{-1+s})^{-1}}{q-1}
    \sum_{j,r} q^{-j}y(r) r^{-1-s}\mathfrak d(r)^{b_i}
        \sum_{d\mid r}d^s B_{D,\alpha}^{\rm group}(d)^2 .
$$
用 (2478)、(2470) 和 (2441)，内和不超过
$K_+(r;s)\exp(L_h)D^{s+w}$，因为 $w+(1-\beta-1/N)s$ 满足 (2441) 后的斜率条件。按 $j$ 求和得 $(q^{1-s-w}-1)^{-1}$，$r$ 产生第二个乘积。$N$ 个网点的开方上界相加再平方，仍用 (2442) 中 $N^2 e^{L_h}/((q-1)(q^{1-s-w}-1))\le F_h$。得 (2479)。

## 4. 乘积界的常数

照 [HISTORYLINE §3.3](HISTORYLINE.md)，设
$$
     Q_0=e^{x-128H},\quad
     \mathcal U=(q^{1/3},Q_0],\qquad \mathcal V=(Q_0,q).
$$
本节 $h=1$ 或 2，除明示外 $y_\ell\le 2$。有下列上界。
$$
 \begin{array}{l|l}
     \text{范围}&\text{上界}\\\hline
   y_\ell\le h\ (\ell>q^{1/3})&
                W_1(y)\le F_h e^{H+60H/U}\\
   \mathcal U\text{ 内放宽到 }2e^{64}&
                W_1(y)\le F_1 e^{5H}\\
   y_\ell\le2\text{ 全部}&W_2(y)\le F_1 e^{40H}.
 \end{array}                                                       \tag{2480}
$$
并在 $y_\ell\le1$ 对 $\ell\le100$、其余 $y_\ell\le2$ 及 $P^+(d)<q$ 时，有
$$
  \sum_{A_0:d\mid R_{A_0}}Y_{A_0}\sqrt{z_{A_0}}
      \mathfrak d(r_p)\mathfrak d(r_t)y(R_{A_0})
   \le F_1 e^{40H}\prod_{\ell^i\parallel d} R_\ell(y_\ell/z_\ell)^i ,
  \quad
    (R_\ell,z_\ell)=\begin{cases}
         (2^{24},\ell^{3/4})&\ell\le100,\\
         (4096,\ell^{1-\sigma}/2)&\ell>100 .
   \end{cases}                                                     \tag{2481}
$$
$d$ 限奇数，$z_\ell$ 与有序对的 $z_{A_0}$ 无关。

**证明。** 记 $A=sx,B=wx$，$U-4\log U-1\le A,B\le U+1$。在 (2479) 的第二个乘积用 $\log(1+t)\le t$ 后，一次项为
$$
        2^{b_i}y_\ell\big(
           \ell^{-1+w}+\ell^{-1+w-s}+\ell^{-1+w-\theta s}\big).
$$
对原先已有的前两项及第一个乘积，$b_i=0$ 时可用 (2443) 和该节第 2 项。新增项由 $\theta A\ge7\log U$ 及 $\sum_{\ell<q}1/\ell\le U+12$，不含 $2^{b_i}$ 的总和
$$
     \le2e^{64}(U+12)\max(1,ex/U^7)<H/U^2 .
$$
二次及以后令 $z=y_\ell\ell^{-1+w}\le.8$，在 $\mathcal U$ 放宽的地方仍有 $z<1/2$。$K_+(\ell^j;s)\le1+2j$。因此余项逐处至多
$$
   2\sum_{j\ge2}(j+1)^4 z^j\le
       162 z^2\sum_{k\ge0}(k+1)^4 z^k
       \le 3888 z^2/(1-z)^5.
$$
全体和不超过 $10^9 e^{128}<H/U^2$，用 $\sum n^{-3/2}\le2$（从 2 起）。在 $b_i=3$，$h=1$，不放宽时即使把 (2443) 后的 $3H$ 整体乘 8 也足够。吸收 (2479) 的 4 得 (2480)。

对 $d$ 的各素因子，把 $y_\ell$ 向上换成 $z_\ell$ 后除回指定次数。记 $a'=z_\ell\ell^{-1+\sigma}$。该素数的两个局部因子乘积至多 $48/(1-a')^6$，因为 $(j+1)^4\le24\binom{j+4}4$。小素数 $a'\le3^{-1/8}$ 时该上界略大，改用 $\sigma\le1/100$ 给 $a'\le 3^{-.24}<.77$，此时 $48/(1-.77)^6<2^{24}$。其余 $a'=1/2$ 即得 $4096$。这些改变保持 $y_\ell\le\ell$ 及级数收敛。未变部分可继续用 (2480) 的乘积证法。这给 (2481)。

## 5. 先揭示因子的误差

### 5.1 条件概率只需控制共同的过去

取 $M=e^{1024H}$，对每个有序对记
$$
      X_{A_0}=v_pv_t\tau_p^{\mathrm g}\tau_t^{\mathrm g},\qquad
      P_{A_0}^{<\ell}=\mathbf E_\mu(X_{A_0}\mid\text{早于}\ \ell).
$$
对任意 $d\mid R_{A_0}$，给定两轴模 $d$ 余类后，
$$
      \mathbf E_\mu(X_{A_0}\mid d)\le M^2 d Y_{A_0}.               \tag{2482}
$$
先揭示 $p$ 的低位及其独立 top，相当于已知 $(r_p,d)$，用 (2473) 第一行。随后 $t$ 已知 $(r_t,[r_p,d])$ 的坐标，余下低位及它自己的 top 仍均匀，用同一行。这里对给定的 $d$ 只是在一份 Haar 实验中依次揭示。两次已知的深度之积为 $(r_p,r_t)d$，逐素数取最小、最大即得。自配对也用两份 top。删去条件只读本颗所读的 $r_p$，无需附加其它阶的信息。

设 $R_-$ 表示只取早于 $\ell$ 的素数幂。对两对 $A_0,A_1$ 写 $g=(R_{A_0,-},R_{A_1,-})$。先对过去用 (4)，再对 Haar 取共同的模 $g$ 投影，两个未来仍分别独立。于是
$$
 \mathbf E_{\rm hist} P_{A_0}^{<\ell} P_{A_1}^{<\ell}
   \le I([R_{A_0,-},R_{A_1,-}])\,M^2g
          Y_{A_0}Y_{A_1}\sqrt{z_{A_0}z_{A_1}} .                    \tag{2483}
$$
因为一对用 (2482) 另一对只用均值 $Y z$，交换后取小，再放到几何平均。$g$ 的指数为两个低位公倍数的公共深度。既不平方 $g$，也不让未来的 gcd 进入这里。

### 5.2 主项

被删的所有对价由 (2475) 和 (4)，用 $y_\ell=2$，总计不超过
$$
          8 M^{-1/8} W_2(y)\le F_1 e^{-80H}.
$$
以下仅付良好部分。若 $\ell>q^{1/3}$ 处 $R_{A_0}$ 含平方，则对这些对仍用 (4)，用 $z_{A_0}\le\sqrt{z_{A_0}}$，小于等于 100 的素数在乘积外另付 $2^{100}$，按 (2481) 付
$$
    2^{100} F_1 e^{40H}\sum_{\ell>q^{1/3}}
                     4096(4\ell^{-1+\sigma})^2\le F_1 .
$$
因为该平方和不计固定常数至多 $4e^{-x/4}$。

取 $k_0=\lfloor H/8\rfloor,\ k=\lfloor(1-65536/U)H\rfloor$。若 $R_{A_0}$ 在 $\mathcal U$ 中含至少 $k_0$ 个素数，取 (4) 与 (2480) 第二行，价至多 $F_1\exp(5H-64k_0)\le F_1$。其余各取 $\mathcal U\cup\mathcal V$ 中属于该对的最小 $k$ 个素数为 (377) 所去掉放大的集合，不足时全取。总数至多 $k$ 者以 (2480) 第一行 $h=1$ 估计，超过 $k$ 的用同一行 $h=2$ 后乘 $2^{-k}$，分别给 (377) 第一部分上界
$$
       F_1 e^{H+60H/U},\qquad
       F_2 e^{H+60H/U-k\log2}
                    \le q^{-1} e^{-50000 H/U} .                   \tag{2484}
$$
前式也不超过 (2484) 的最后上界。$65536\log2<46000$，代入 $F_h$ 核对即可。两部分的 (377) 误差可以合并如下。

### 5.3 核误差

在 (377) 的 $Z_\ell$ 中，若 $\ell\in\mathcal U$ 取 $b=k_0$，若 $\ell\in\mathcal V$ 取 $b=k$。在 $q^{1/3}$ 与 $\ell$ 之间每一对至多有 $b$ 个因子，且都只出现一次。取
$$
   v=2^{-32}/\sqrt x,\quad
   y_p=\begin{cases}
     1 & p\le100,\\
     2v & q^{1/3}<p<\ell,\\
     2 & \text{其余 }p<q .
   \end{cases}
$$
本式 $p$ 是低位素数。只在限制表上插入 $v^{\#\{q^{1/3}<p<\ell:p\mid R_{A_0}\}-b}\ge1$，支付两份 $v^{-b}$ 后可把非负项扩到全表。由 (2483) 与 $g=\sum_{d\mid g}\varphi(d)$，
$$
  \mathbf E_{\rm hist}Z_\ell^2
     \le 2^{200} M^2 v^{-2b}
            \sum_{P^+(d)<\ell}\varphi(d)
                \left(\sum_{A_0:\ell d\mid R_{A_0}}
                            Y_{A_0}\sqrt{z_{A_0}}y(R_{A_0})\right)^2 .
                                                                    \tag{2485}
$$
较早支撑的并和各自未来的放大均由 $y$ 的因子逐个支付，其余只多付固定的小素数常数。当前 $\ell$ 仍在两对各自的未来；把 2 也计入上界即可。约数和只取奇数。

按 (2481)，当前素数给 $4096(4\ell^{-1+\sigma})\le 2^{16}x/\ell$，其余约数和给
$$
         \prod_{p<\ell}
            \left(1+R_p^2\sum_{j\ge1}(p y_p^2/z_p^2)^j\right)
                           \le e^{2H}.                              \tag{2486}
$$
小素数每个因子不超过 $2^{51}$。其余的比至多 $16p^{-1+2\sigma}<1/2$，对数和由 [HISTORYLINE §3.3](HISTORYLINE.md) 至多
$$
     2^{29}\left(\sum_{p\le q^{1/3}}p^{-1+2\sigma}
                         +v^2\sum_{p<q}p^{-1+2\sigma}\right)<H
$$
用该处 $10^{-6}H/U,20xH$ 两式。又 $v^{-2b}\le e^{U b+45H}$，故
$$
 \begin{split}
 \mathbf E_{\rm hist}Z_\ell^2
       &\le F_1^2 x^2\ell^{-2}e^{U b+2300H},\\
 \sum_\ell I_\ell^2\mathbf E_{\rm hist}Z_\ell^2/\kappa_\ell
       &\le8 F_1^2 x^2\big(
            e^{-5x/24+2300H}
             + e^{-(65536-128-2300)H}\big)\le F_1^2 e^{-100H}.
 \end{split}                                                       \tag{2487}
$$
前段用 $U b\le x/8$，后段用 $U b\le x-65536H$，两段用 $\sum_{n>u}n^{-2}\le2/u$。系数 2300 含 $M^2$ 的 2048、(2481) 的 80 以及 (2486) 等的全部常数。误差取平方根，原 (373) 给 (377) 的外系数 1。

### 5.4 拼回所有标签

在每个格的上界内，(373) 只作一次必要条件使用。同一历史的结果分别代回，范数三角不等式给该 $q$ 在 $\log D\le x^4$ 的总平方价
$$
       (32x^8)^2 \cdot 6 q^{-1} e^{-50000 H/U}\le 1/(q x^{12}).
$$
因此这部分按所有整数 $q>e^X$ 合计平方价小于 $X^{-10}$。对每个这样的 $q$，$\log D>x^4$ 的尾按 [PRIMEMEAN §2.3](PRIMEMEAN.md) 以参数 $x$ 支付，平方价小于 $e^{-x^3/8}$。因 (2470) 的 $\beta=0$ 项限制全阶总权，(173) 与 (4) 直接给所需的全约数核上界。对这些 $q$ 再求和小于 $X^{-10}$。最后 $q\le e^X$ 以参数 $X$ 一次支付，平方价小于 $e^{-X^3/8}$。三部分范数和小于 $X^{-4}$。这证明 (2471)。

## 6. 有限核验及接回条件命题

### 6.1 投影、整对、四颗共同过去

~~~sh
set -euo pipefail
bash code/actualcurve.sh
sha256sum -c code/receipts/actualcurve.sha256
cmp .work/actualcurve.counts code/receipts/actualcurve.counts
python3 -I -B -S code/actualcurve.py | cmp - code/receipts/actualcurve.txt
~~~

最后一步另读 [OVERLAP §4](OVERLAP.md) 同一份 .work/selplus_4096_3_13.rows.csv，核对 SHA-256。C++ 一次逐颗枚举完整周期，固定 parity 10，$q=31721$ 的四颗取目标 8，$q=42221$ 的四颗取目标 4。以 $3\cdot9^i$ 建逆表，逐个 $25^j$ 回查，命中时核幂，计到 $h/q$ 与 $g/q$ 的余类。八颗都在 $10^7$ 外，$D>300001$、$q\parallel D$、$q\mid(h,g)$，故每个余类命中数除 $q^2$ 正是该颗的本轮比例。两组的低位公倍数分别是 1155 和 525。这里 $k$ 可到 33，均有 $\Gamma=1$。C++ 首次 CPU 3.6373 秒、峰值 183808 KiB，受检内容共 104312 字节。

Python 用 fibrekit 独立核对两阶、top 和惰性。在 33596 个陪集格上共 1661054 次命中，铺成每颗 $r\times r$ 的整表。核 49 个单颗投影。每组计含自项的 10 个无序对，直接升到两颗低位公倍数，并同模 $e$ 的分开投影比较。按 $z^8 e^2\le 4^8(k_pk_t)^3 c^2$ 检查 (2472)。在这些例子中各个模数上 $f_{p,d}\le d\Gamma_p$，故另外以高于中位数的格为删项，复核只需逐点上界的 (2482)–(2483)。共 187 个成对投影，851 个过去截点。原表和中位数删项表共核 1702 次四颗的 Haar 界，其中 662 次的共同过去非空且未达两对支撑 gcd。没有把中位数删项套入 (2473) 的第二式。另有有理数的 810 个 (2478) 局部因子及 (2480)–(2487) 常数检查。

### 6.2 与上一种合并法的比较

取同一批 $q\le31,\ 10^7<p\le2^{43}$ 的 1782 个同阶异对，把 $E_{pt}^+$ 按公式计算，**临时令** $\theta$ 为指定有理数（此处不按 (2470) 的小 top 分支）。由于 $\Xi^2$ 是有理数，可以逐项比较 8 次幂，方向大小按 OVERLAP §4，全部 $D>300001$。计数如下。

|用于比较的量|达到 $D^{1/2}$ 的对数|
|---|---:|
|$b$|0|
|(2469) 取 $\theta=0$|375|
|(2469) 取 $\theta=1/4$|587|
|(2469) 取 $\theta=1$|1032|
|(2412) 的 A 表|1246|

各个 $1/8$ 分段与早早、早晚、晚晚分列见收据，分界素数为 $2^{41}$。在定理的大 top 范围内有 $0<\theta<1/4$，可以一致以 $1/4$ 代入 (2469) 作较强的充分条件。$\theta=0$ 一行只作对照。上述有限检查不代表已经核实远端重数或任意非零目标的实际值。

### 6.3 付款接口（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取 [HISTORYLINE §5.2](HISTORYLINE.md) 的充分条件。对 $X=\exp(\exp(10^6)),\ D>\exp(X^4)$，允许 **A 表也改为 (2470)**，不必使用 (2414)。其它阶仍可按原有较早起点取两表份额。若同时用到早、晚两版，各自对实际目标分零和非零，再按范数相加，总增量至多 $6(4\exp(2^{30}))^{-4}$，小于 (337) 的余量。由此若新两表能取到足够份额，使未付部分通过 (336)，则得原 $B_V<1/25$、(N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。这里的**剩余算术条件仍未经证明**。

份额可只取原条件容许的较小量，(2470) 在减小份额下保持；支付的实际比例先按同一新集的见证拆分，随后用 (2471) 的单颗之和。GRH 仍只在 (336) 的既有付款中用 [REPORT §4.1](REPORT.md) 所列两族 $(Cd,C,C),(m,u,w),(Ad,A,1),(u_1\ell,u_1,\ell),([qd,u,w],u,w),(\ell d,\ell,1),(u,u,1)$ 及交换两根指数，另用第一族 $(1,1,1)$，范围沿用该节。

## 7. 再用不同素数的环上估计（P-GRH-109 续，PROVED）

### 7.1 两个方向都不读的界

在 §2.1 假设下，若 $p\ne t$ 且均为非零目标，仍记 $K=\sqrt{k_pk_t}$，$A=K/(\Gamma_p\Gamma_t)$。则
$$
       \boxed{\qquad
           z_{A_0}\le A(2/e+2e^{-1/56})\le4A e^{-1/56}.
                         \qquad}                                   \tag{2488}
$$
这里 $e$ 是任意给定的共同低位模数，$e^{-1/56}$ 为该整数的负幂。不限 $h=g$。

取 [RINGPAIR (2382)–(2383)](RINGPAIR.md) 的群，记其中的两轴共同深度为 $U',V'$，群大小为 $H',G'$，并设 $P=\sqrt{U'V'}/e$。则
$$
       z_{A_0}=A P\,N/\sqrt{H'G'} .
$$
在该文 (2374) 对第一坐标相等或第二坐标相等的解对，用 [PAIRORBIT §4](PAIRORBIT.md) 的 $\tau_*$ 代替 $H'\epsilon_h$，其余合格解对照用 RINGPAIR (2391)。故
$$
    P N/\sqrt{H'G'}
        \le P\tau_*/\sqrt{H'G'}+ P\sqrt{\beta_g^+}.
$$
第一项至多 $2/e$。第二项用
$$
 \frac1g+\frac1{g'}+\frac{G'}{pt}\le\frac{9}{4V'},\qquad
       P\le\sqrt{V'/e},\qquad V'\le e ,
$$
即不超过 $(2^{40}/e)^{1/56}<2e^{-1/56}$。关键是 $P$ 可补偿 $V'$ 小造成的损失。合格对仍在不同素数域的直积中取比；自项不这样估计。

### 7.2 更弱的充分条件

在 (2469) 的大 top 条件下，改取
$$
  \widehat E_{pt}=
   \begin{cases}
      r,&p=t,\\
      \min\{ E^+_{pt},\ (T_p T_t)^{28(1+\theta)}\},&p\ne t .
   \end{cases}                                                      \tag{2489}
$$
小 top 不动。(2470) 改用 $\widehat E$ 之后，**(2471) 依旧成立**。不把此项缩小用于零目标。

证明给出 (2477) 的必要改变。令 $J=(T_p T_t)^{28}$，则 $A=J^{1/56}$。把 $B_{D,\alpha}(d)^2$ 中的取小项，对 $p\ne t$ 再与 $(J/d)^{\alpha/14}$ 取小，$p=t$ 仍取 1。所得量随 $d$ 按整除递减。对第一式，仍按真实函数 Cauchy 后在**同一阶**上用 (2472) 和 (2488)，常数仍是 4。对第二式，在原格内用 $J_*=T_*^{56}$，$J_*\le J< 4^{28} J_*$。若 $p\ne t$，则
$$
    \sqrt{z_{A_0}}\le 4\sum_{d\mid e}
       \mathbf1_{\theta_p(d)=\theta_t(d)}
         \min\big\{1,(Ld/e)^{1/8},(J_*/e)^{1/112}\big\}.
$$
仍是只用 $d=c$ 那一项就够，因为 $2\cdot4^{1/8}\le4$ 且 $2\cdot4^{28/112}\le4$。对 $p=t$ 再加 $\mathbf1_{p=t}$；作为标签自身正交坐标进入同一个 Cauchy。对同阶自项得到的系数至多 $1+4\mathfrak d(e)$，其它同阶项至多为新取小项乘 $4\mathfrak d(e)$。因此 (2477) 第二式的系数 4 改为 5 即可，保留 $\mathfrak d(e)$。这处不需要知道异阶的 $J$ 是否等于同阶的。

对 (2478)，当 $\widehat E=J^{1+\theta}$ 时只需
$$
       \sum_{d\mid r}d^s\min(1,(J/d)^{\alpha/14})
                \le J^{(1+\theta)s}\sum_{d\mid r}d^{-\theta s}
                \le J^{(1+\theta)s}K_+(r;s),
$$
因 $(1+\theta)s\le1/112$。其它情况保留原证明。故 (2479) 第二个上界的 4 换成 5，在 (2480)–(2481) 用 $8\cdot3H+2H/U^2+\log5<40H$ 即可。§5 无其它改动。这得 (2489) 的断言。

### 7.3 两轴等阶时只查一个数

对满足 $h=g$ 的非零目标，此时 $k=\Gamma=T_p=1$。若逐个 $D$ 仅要求
$$
          \boxed{\qquad
            \sum_{D_p=D} v_p\le B_{1,-2-\log4}(D),
                    \qquad}                                       \tag{2490}
$$
则 (2471) 成立。没有任何方向检验，也不因同阶标签全部同向而收回这一改进。

事实上 (2489) 对异对取 1，故正网点只计自项。其总量不超过 (2490) 左端，而每个 $B_{\rho,c_\beta^\#}(D)^2$ 都更大：写 $t=\log D$，有 $\rho\ge1/2,\ c_\beta^\#\ge-2-\log8$。于是 $4\rho n_{c_\beta^\#}(t)\ge2 n_{-2-\log8}(t)>n_{-2-\log4}(t)$。在 $\beta=0$ 刚好是 (2490) 的平方。这里没有用零目标反向构造说明非零型的常数最优。

一般非零型也可完全忽略方向，在大 top 对异对用
$\min(r,(T_p T_t)^{28(1+\theta)})$ 代 (2489)。例如 $k_p\le D^\lambda$ 时对 $\beta>56(1+\theta)\lambda$ 的异对不需计数。该阈值单独对每个同阶子表使用，不延伸到未限制 $k$ 的其它标签。以上所有支付仍可代入 §6.3 的条件命题，GRH 的使用原样限于该节列出的已付部分。

### 7.4 复核

~~~sh
python3 -I -B -S code/linecap.py 4096 | cmp - code/receipts/linecap4096.txt
~~~

§6 的两组真素数，异对各取全部共同模数。用两份分开投影求 $W$，由 (2383) 恢复 $N$ 并核整数性。在 39 个模数上以整数幂核两步上界，17 处 $U',V'$ 至少有一项小于共同模数。其中 (2391) 的常数在这种范围没有数值优势，检查的是正规化恒等式和代入方向。另在 264 个局部有理权例子上核 (2489) 的新分支。§6.2 的 1782 对中，两端各自 $h=g$ 的有 128 对。原来其中 72 对 $b>1$，(2489) 全部改取 1。这 72 对均未达到 $D^{1/2}$，另 1654 对中没有因 (2489) 而缩小的例子。未从这些小样本主张大范围有同样分布。

重放 [FRONT §6.14](FRONT.md) 的低片后执行

~~~sh
python3 -I -B -S code/linecap.py 4608 | cmp - code/receipts/linecap4608.txt
~~~

相同代码将同阶异对扩至 1832 对，$D>300001$ 的 91796 颗中 23386 颗两阶相等。异对中两端各自两阶相等者 131 对，原有 $b>1$ 的 74 对均严格降低，余下 1701 对没有降低。达到 $D^{1/2}$ 的对数在替换前后均为 605，其中新出现 18 对。这项单独检查未再从 (550a) 扣价。
