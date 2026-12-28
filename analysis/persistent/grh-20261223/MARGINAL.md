# 用一次除数和控制实际历史

## 1. 平方和里的常数小于 1（P-GRH-120、126 续）

以下 §§1–5 只用有限表、正项级数和原 D-CRIT (12) 的核公式，不用 GRH。固定 schedule C、固定任一 parity、每颗目标只选一次。在 [SPENT (933)](SPENT.md) 的首次越线检验中，$P$ 为同一全体新旧历史，$q_*$ 为停止轮，$\alpha_\ell$ 为先前轮两集的真实并集比例，
$$
       \nu^2=\sum_{\ell<q_*}\mathbf E_P\alpha_\ell^2\le1 .
$$
对任何有限面板的 (12) 反例，在含完整首次越线轮的前缀此式成立，理由同 (933)。这里只对 $q_p\le q_*$ 的项使用。给定任意一张子表，$p>10^7$ 为惰性素数，$D=[\operatorname{ord}_p9,\operatorname{ord}_p25]>300001,\ q=P^+(D),\ r=D/q^{v_q(D)},\ M=(p-1)/2,\ C=M/D$。$P_p$ 为把本轮取 Haar 时该单颗固定目标的平均命中率，低位用上述历史。

对每颗取 $F_p>0$，设在完整环面和前段模 $e$ 的 Haar 条件投影上有
$$
   f_p=\frac{M}{F_p}\mathbf1_{\{\text{命中}\}},\qquad
    \mu f_p\le1,\qquad \mu f_{p,e}^2\le e\qquad(e\mid r).                      \tag{1037}
$$
其中 $f_{p,e}$ 对两个坐标模 $e$ 同时条件化，$\mu$ 表示完整 Haar。可按实际类型给零型取 $F_p=C$，非零型取 $F_p=C\Gamma_p$，见 [UNIFORM (173)](UNIFORM.md)。更大的数也可用，特别是非零型取 $(21/8)Y_p$，见 [SCALAR §4.1](SCALAR.md)。$q$ 轮的 Haar 只为计算 $P_p$，实际转移都未改变。

在每颗的 $r$ 中按素数大小取一个**前缀** $E_p$，含所取素数的完整幂。空前缀允许。记 $E_{p,<\ell}$ 为其中严格小于 $\ell$ 的素幂之积（这里比较的是素底）。设 $w_p\ge0$，令
$$
   b_p=w_p I(r/E_p),\quad
   T(a)=\sum_{p:a\mid E_p} b_p,\qquad
   T=\max_{a}\varphi(a)T(a).
$$
$a$ 只需取 1 和最大素因子只出现一次的奇数。$I(\ell)=4/3$ 对 $3\le\ell\le31$，$I(\ell)=2$ 对 $\ell>31$，$I$ 只乘不同素数。则
$$
  \boxed{\quad
     \sum_p w_p\frac{M}{F_p}P_p
       \le T(1)+2\nu\sqrt{\mathcal A}
       \le T(1)+2\nu T\sqrt{\mathcal S_0}\le 3T .\quad}                        \tag{1038}
$$
设 $J(d)=\sum_{a\mid d}\mu_{\mathrm{ar}}(a)(d/a)/I(d/a)$，其中 $\mu_{\mathrm{ar}}$ 为 Möbius 函数。记 $P^+(1)=1$。两项为
$$
 \begin{split}
    \mathcal A&=\sum_{\ell}\ \sum_{P^+(d)<\ell}J(d)
       \left(\sum_{p:\ell d\mid E_p} b_p I(E_{p,<\ell})\right)^2,\\
    \mathcal S_0&=\sum_{\ell}
       \frac1{(\ell-1)^2}
         \prod_{t<\ell}
         \left(1+\frac{I(t)-1}{t-1}\right)^2
         \left(1+\frac{I(t)(t+1-I(t))}{(t-1)^2}\right)<1 .                   \tag{1039}
 \end{split}
$$
本文没有另加说明时 $\ell,t$ 是奇素数，$d,a$ 为正奇数。第一项 $\mathcal A$ 可直接用，不需要沿所有余类作最大化。它是各颗读取**早期块**时的平方和，来自不同最终轮的成员也要在同一括号内相加。若 $\nu=0$，只需 $T(1)$。

### 1.1 证明

按 (938) 的先后次序，在前缀之后对该颗的各低位用 $I$，前缀内用逐点 $1+2\alpha_\ell$。该不等式是 D-CRIT §3 的原转移在两支上的直接上界，$\alpha_\ell=1$ 时转移均匀。逐轮先对最后一个要读的块取 Haar，便得
$$
    w_p(M/F_p)P_p\le b_p
          \left(1+2\sum_{\ell\mid E_p}
                       \mathbf E_P\alpha_\ell f_{p,E_{p,<\ell}}\right).
$$
对固定的 $\ell$，以 $U=E_{p,<\ell},\,V=E_{p',<\ell}$。共同坐标模 $(U,V)$ 给定后，两组剩余位在 Haar 下独立。用 (1037)、Cauchy 及 D-CRIT (4)，有
$$
  \mathbf E_P f_{p,U} f_{p',V}
     \le I([U,V])(U,V)
     = I(U) I(V) \sum_{d\mid(U,V)}J(d).
$$
同一素数也允许。$J$ 在奇数上正，因 $J(t)=t/I(t)-1$，$J(t^i)=(t^i-t^{i-1})/I(t)$ 对 $i\ge2$。先按 $p$ 加权，再对 $\alpha_\ell$ 作同一历史的 Cauchy，得 $\mathcal A$ 一项。

将 $I(E_{p,<\ell})$ 从已知 $d$ 的素数外展开，逐项用 $T(\ell d a)$，$a$ 只含小于 $\ell$ 且不除 $d$ 的素数、为平方自由数。得到
$$
   \sum_{\ell d\mid E_p} b_p I(E_{p,<\ell})
     \le\frac{T I(d)}{\varphi(d)(\ell-1)}
                         \prod_{t<\ell}\left(1+\frac{I(t)-1}{t-1}\right).
$$
没有用过最大素因子的更高次幂。再代入
$$
  1+\sum_{i\ge1}J(t^i)\frac{I(t)^2}{\varphi(t^i)^2}
        =1+\frac{I(t)(t+1-I(t))}{(t-1)^2}
$$
即得第二个上界。

### 1.2 核对 $\mathcal S_0$

对奇素数 $\ell\le2^{20}$，从 $Z=G=1$ 开始，先将 $Z^2G/(\ell-1)^2$ 加入和，再把 $Z,G$ 分别乘入 (1039) 乘积内的第一个因子（不取平方）及第二个因子。每次都可向上舍入至 $2^{-96}$ 的倍数。[程序](code/marginal.py) 给出此段 $<.982$。在每一素数 $t$ 处，两个因子的合积除以 $(1-1/t)^{-4}$ 至多 1，因 $I(t)\le2$ 且 $a(t+1-a)$ 在 $1\le a\le2$ 不减。至 31 的这些比值的积小于 $.117$。由 [EARLY (66)](EARLY.md) 后的 $Q=1009$ 式，$z\ge1009$ 时奇素数 Mertens 乘积小于 $1.19\log z$。因此尾段小于
$$
   .117\cdot1.19^4 (1+2^{-20})^2\,
        \frac{14^4+4\cdot14^3+12\cdot14^2+24\cdot14+24}{2^{20}}<.013 .
$$
这里对全部整数的 $(\log t)^4/t^2$ 求和，用递减函数从 $2^{20}$ 开始的积分及 $20\log2<14$。这也给出 $\mathcal S_0<.995$。

## 2. 只检验短约数的版本

取 §1 的量词，给定一个固定正奇数 $b$ 和任意实数 $H\ge2^{80}$。从表中取一行，置 $Z=\exp(H/g),\ U=\exp(H/A)$。在每颗上选正奇数 $N_p,B_p$，要求
$$
 r_p\mid b N_p B_p,\quad \log N_p\le H,\quad
 \ell\mid B_p\Longrightarrow\ell>Z,\qquad
       \omega(B_p)\le w .
$$
$\omega$ 只计不同素数。无需三段互素，$N_p$ 可有额外因子。对 $w_p\ge0$，若
$$
    \sum_{p:a\mid N_p} w_p\le T/\varphi(a)
       \quad(1\le a\le U,\ a\ \text{奇},\ P^+(a)\le Z),                         \tag{1040}
$$
则
$$
     \boxed{\quad 3\sum_p w_p\frac M{F_p}P_p
         \le K\ 2^w I(b)^{3/2}\sqrt b\ T .\quad}                               \tag{1041}
$$
其中 $F_p$ 满足 (1037)。允许拿 $3M/F_p$ 直接控制 $M/Y'_p$（SPENT §1 的 $Y'_p$），无须再乘 3。$A$ 是截断参数，与半指标无关，$B$ 是 Rankin 估计参数。

|$A$|$g$|$B$|$k_0$|$K$|
|---:|---:|---:|---:|---:|
|2.01|4|5|3|$2^8$|
|3.1|4|8|7|$2^{12}$|
|4.1|5|13|11|$2^{17}$|
|6.25|8|45|27|$2^{35}$|
|8.01|10|160|63|$2^{72}$|

若已有更强的计数，本结论只用 (1040) 的有限部分。$H$ 是 $N_p$ 的大小上限的对数。特别地，若在一次指标分裂后尚有若干已知的大素因子，可以直接将它们留在 $B_p$ 里。最后一行保留 [SMALLK (956)](SMALLK.md) 的截点，常数指数从 128 减到 72，具体代入另列。

## 3. 从尾端数不同因子

### 3.1 选择

在 $N=N_p$ 中将素因子按非降序逐个乘入（重复照计），只取 $\le Z$ 的因子，且积不超过 $U$，所得为 $W$。若所有 $\le Z$ 的因子都已乘入，保留 $r_p$ 上素数 $\le Z$ 的前缀 $E_p$，令 $k$ 为 $N$ 中不同的 $>Z$ 素因子数，$k\le g-1$。否则令 $\ell_+$ 为第一个不能乘入的素数，保留 $r_p$ 上素数 $<\ell_+$ 的前缀 $E_p$，令 $k$ 为 $N$ 中不同的 $\ge\ell_+$ 素因子数。特别地，即使 $W$ 中已乘入了几个 $\ell_+$，也**不保留** $E_p$ 中的 $\ell_+$ 块。有
$$
    W\le U,\qquad W\ell_+>U,\qquad W\ell_+^k\le N
      \quad\text{（有 $\ell_+$ 时）}.
$$
最后一个比较是因为 $N/W$ 中仍含全部 $k$ 个不同素因子。

对 $h>k_0$，在 $k\ge h$ 的集合内一定存在 $\ell_+$，且
$$
 \ell_+ \le z_h=\min\{Z,\exp((1-1/A)H/(h-1))\},\quad
 P^+(W)\le z_h,\quad W>U/z_h.
                                                                            \tag{1042}
$$
取 $s=\min(\log B/\log z_h,9/19),\ \rho=(z_h/U)^s$。于是 $1\le\rho W^s$。另外设置初项（全部表），$s=0,\rho=1,z=Z$。其余项 $z=z_h$。无成员则跳过。下文只用 $z\ge3$。

### 3.2 同一次支出的不等式

对 $E_p$ 前缀外各轮及前缀内整除 $b$ 的各轮用 $I$，前缀内其余用 $1+2\alpha_\ell$。按 §1.1 逐轮处理，前缀内那些用 $I$ 的坐标仍须保留在更大轮的早期投影中。所有乘法损失的积至多 $I(b)2^{w+k}$。因此
$$
  \frac M{F_p}P_p\le 2^w I(b)2^k
     \left(1+2\sum_{\ell\mid E_p,\ \ell\nmid b}
                    \mathbf E_P\alpha_\ell f_{p,E_{p,<\ell}}\right).
$$
用下式
$$
  2^k\le 2^{k_0}+\sum_{h>k_0}2^{h-1}\mathbf1_{k\ge h}.
$$
右边在 $k\ge k_0$ 才是等号。**按集合 $k\ge h$ 计价**，初项只计一次，避免逐个指定遗漏的因子和重复初项。对其中任一项的子表 $\mathcal P$（包括初项），定义
$$
  G_\ell=\sum_{\substack{p\in\mathcal P\\ \ell\mid E_p,\ \ell\nmid b}}
                           w_p f_{p,E_{p,<\ell}},\qquad
  T_\ell(d)=\sum_{\substack{p\in\mathcal P\\ \ell\mid E_p,\ \ell\nmid b\\
                        d\mid N_{p,<\ell}}} w_p I(N_{p,<\ell}) .
$$
这里 $N_{p,<\ell}$ 是 $N_p$ 中小于 $\ell$ 的素数的整个幂之积。当 $\ell$ 计入时，$E_{p,<\ell}\mid b N_{p,<\ell}$，$N_{p,<\ell}\ell\mid W$，因为 $\ell$ 不除 $bB_p$。对另一颗同样。共同低位的最大公因数至多 $b(N_{p,<\ell},N_{p',<\ell})$，且两支撑并的 $I$ 只需乘一次 $I(b)$。故同 (1039)
$$
       \mathbf E_P G_\ell^2\le I(b)b\sum_{P^+(d)<\ell} J(d) T_\ell(d)^2 .
$$

### 3.3 正项分解

记
$$
 \begin{split}
 Z(s,\ell)&=\prod_{3\le t\le z}
       \left(1+c_t\frac{t^{s-1}}{1-t^{s-1}}-\frac1{t-1}\right),
       \qquad c_t=\begin{cases}I(t)&t<\ell,\\1&t\ge\ell,\end{cases}\\
 G(s,\ell)&=\prod_{3\le t<\ell}\left(1+
            I(t)^2\sum_{i\ge1}\frac{J(t^i)t^{2is}}{\varphi(t^i)^2}\right),\\
 \mathcal S(s,z)&=\sum_{\ell\le z}
                \frac{\ell^{2s}Z(s,\ell)^2G(s,\ell)}{(\ell-1)^2}.
 \end{split}
$$
$Z(s,1)$ 取全部 $c_t=1$。由 (1040) 得
$$
 \sum_{p\in\mathcal P}w_p\le T\rho Z(s,1),\qquad
 T_\ell(d)\le
     T\rho Z(s,\ell)\frac{I(d)(d\ell)^s}{\varphi(d)(\ell-1)}.                 \tag{1043}
$$
详言之，后者乘入 $\rho W^s$，令 $a=W/(d\ell)$，则
$I(N_{p,<\ell})\le I(d)I(a_{<\ell})$。对 $v^s I(v_{<\ell})$ 作约数展开，系数在 $t^i$ 处是该函数在 $t^i$ 与 $t^{i-1}$ 之差，非负。对每个 $v\mid a$ 用 (1040) 的 $d\ell v$，它不超过 $W$，且只含 $\le z$ 的素因子。利用 $\varphi(d\ell v)\ge\varphi(d)(\ell-1)\varphi(v)$ 后再放宽求和。各局部因子的几何级数正是 $Z(s,\ell)$。前者同理直接展开 $W^s$。没有把 $W$ 的按颗选择作为外加模数。

用 (1043) 合并所有轮，按 (933) 作 Cauchy，得
$$
 \sum_{\ell}\mathbf E_P\alpha_\ell G_\ell
     \le\sqrt{I(b)b}\ T\rho\sqrt{\mathcal S(s,z)} .
$$
故去掉 $2^w I(b)^{3/2}\sqrt b\,T$ 后，(1041) 左侧至多为
$$
    9\cdot 2^{k_0}
     +\sum_{h>k_0} 2^{h-1}\rho\big(3Z(s,1)+6\sqrt{\mathcal S(s,z)}\big).      \tag{1044}
$$
初项用了 $Z(0,1)=1$ 和 (1039)。所有 $h$ 使用同一历史；这里只用线性拆分中的各自系数，并未假定各项的 $\alpha_\ell$ 相互独立。

## 4. 大小两段的 Euler 常数

对所有 $B\le160$ 和 $0\le s\le9/19,\ z^s\le B$，先有粗界
$$
           3Z(s,1)+6\sqrt{\mathcal S(s,z)}\le 2^{4000000}.                    \tag{1045}
$$
在 [SPENT (941)](SPENT.md) 的局部证明中取 $B_0=256$，$1-2s\ge1/19$。该处的 $c_t$ 和第二乘积权逐项上控本文的 $c_t,\ I(d)^2 J(d)$，分别用 $c_t\le 2$ 和 $I(d)^2 J(d)\le4^{\omega(d)}d$。原证明对任意 $\ell\le z$ 都可用，所用的数值条件只有以上斜率上界、$z\ge3$ 和 $z^s\le B_0$。代 (942) 前的 $2^{60}$，
$$
        \mathcal S(s,z)\le 2^{16+48\cdot256+104\cdot256^2+60}.
$$

### 4.1 大 $z$ 时保留 $s=0$ 的完整乘积

令 $E(a)=\sum_{i\ge1}a^i/(i\,i!)$。若 $\log z\ge2^{40}$，有
$$
         3Z(s,1)+6\sqrt{\mathcal S(s,z)}\le10\exp(E(\log B)).                  \tag{1046}
$$
证明如下。记 $u=\log z$，$s\le 5.1/2^{40}<10^{-10}$。对 $h\ge2^{29},\ a\ge0$，如 [SMALLK §3](SMALLK.md)，(65) 分部求和给
$$
       \sum_{t\le e^h}\frac{t^a-1}t
                     \le E(ah)+3.11\frac{e^{ah}-1}h .
$$
分别取 $(h,a)=(u,s),(u/8192,s),(u/8192,2s)$，得到上界
$E(\log B)+.000001,\ .0007,\ .0014$。在后两次用 $5.1/8192,\ 10.2/8192$。

$\ell\le z^{1/8192}$ 时，逐项比较 $Z(s,\ell)$ 和 $Z(0,\ell)$。每个因子的对数增量不超过
$$
    c_t\frac{t^s-1}t\cdot \frac1{(1-1/t)(1-t^{s-1})} .
$$
末因子至多 $1+5t^{s-1}$，因为 $t^{s-1}\le 3^{-.99}<.34$，$(1-v)^{-2}\le1+5v$ 在 $[0,.34]$ 成立。额外部分的总和不超过 $10s\sum_{n\ge2}(\log n)n^{-2+2s}<100s$，由 $\log n\le\sqrt n$ 和指数 $-1.49$ 的积分。故
$$
      Z(s,\ell)\le Z(0,\ell)\exp(E(\log B)+.001),
      \qquad Z(s,1)\le\exp(E(\log B)+.001).
$$
对 $G$ 逐项看相对 $s=0$ 的对数增量，因 $J(t^i)\le t^i$，至多
$$
   \frac{4}{(1-1/t)^2}
       \left(\frac{t^{2s-1}}{1-t^{2s-1}}-\frac{t^{-1}}{1-t^{-1}}\right)
           \le 27\,\frac{t^{2s}-1}t ,
$$
此处 $t^{2s-1}<1/2$。于是 $G(s,\ell)\le e^{.04}G(0,\ell)$。代入 $\ell^{2s}\le e^{.002}$，得这一早段至多 $\exp(2E(\log B)+.044)\mathcal S_0$。

对迟段 $\ell>z^{1/8192}$，仍取刚才 (1045) 的乘积上界，从 $\ell^{-1/2}$ 提出 $\exp(-2^{26})$，将 $2^{60}$ 换成 [SMALLK §4](SMALLK.md) 的 $2^{90}$（带 $\sqrt\ell$ 的和）。所得小于 $1/64$。两段合计不超过 $\exp(2E(\log B)+.08)$，而 $3e^{.001}+6e^{.04}<10$。这证明 (1046)。

### 4.2 按 $h$ 求和

记 $\xi=2B^{-1/(A-1)}$。各行 $0<\xi<.971$。若 $s=\log B/\log z$，由 (1042)
$$
       2^{h-1}\rho\le B\,\xi^{h-1} .
$$
因此 (1044) 的大 $z$ 部分，包括初项，至多
$$
         9\cdot2^{k_0}
          +10\exp(E(\log B))\frac{B\,\xi^{k_0}}{1-\xi} .                      \tag{1047}
$$
初项在 $H\ge2^{80}$ 时始终属于此处。余下 $\log z<2^{40}$ 时，$h-1>H/2^{41}$。若仍在上述斜率，$2^{h-1}\rho\le256\exp(-H/2^{47})$，因为 $.971<e^{-1/64}$。若 $s=9/19$，非空子表有
$$
  2^{h-1}\le2^{\omega(N)}\le2^{2^{20}}e^{H/20},
    \qquad
    2^{h-1}\rho\le 256\cdot 2^{2^{20}} e^{-H/128}.
$$
把 $2^{20}$ 以下的素数全部计一次，其余用 $2\le t^{1/20}$，并用 $9/(19A)-1/20>1/128$。非空项总数至多 $H$，因 $\log3>1$。以 (1045) 放大，合计小于 1，直接代入 $H=2^{80}$ 并用 $H e^{-H/2^{47}}$ 以后递减。§2 的五行保持 $(1047)+1<K$，比较方法见 §5。

## 5. 有理核查与重放

~~~sh
python3 -I -B -S code/marginal.py | cmp - code/receipts/marginal.txt
~~~

* 奇素数筛至 $2^{20}$ 共 82024 个。§1.2 的比值、首段、余段三个上界向上取 $10^{-12}$ 分别为 $.116370984799,.981681981032,.011658580817$，故 $\mathcal S_0<.994$。另查 10 个素数的 12 个素幂，含 $J$ 的约数和及其 (1039) 局部式的几何尾。
* 用 [moments.py](code/moments.py) 的 logbounds、einbounds、expbounds 作有理上下界。对 $A-1=u/v$，用 $(2\cdot10^8)^u\le n^u B^v$ 确认 $\xi\le n/10^8$。据此 (1047) 加 1 的五个整数上界依序为 148、3163、102764、26826698154、2441824453327336669263，均小于表中 $K$。
* 把 $e^H$ 缩到 1201、5001、30001，遍历不超过相应值的正奇数与五行，81370 次取满，9145 次截断，含 4643 次已取入部分同一素数的幂。另构造五个超过 $k_0$ 的例子。此处只验 (1042) 的整数比较。
* 用 [spent.py](code/spent.py) 的原核和四个 parity，在 $7,11,31,43,71,211$ 上固定目标 $3^i+5^j$，得到模 105 的历史。另取 19 颗 $331\le p\le3571$、$r\mid105,\ q>7$ 的素数，试 $0,1,3^i+5^j$ 三个目标，去重并跳过空集。按 (1037) 枚举每个 $e\mid r$，以 $2^{-40}$ 向上取投影二次矩除以 $e$ 后的平方根最大值作为 $F_p/M$，含 $e=1$。共 186 个标签、864 次检查。每颗每次只用一个目标，取 80 张变权、变前缀小表。11 张实际值超过单计 $T(1)$，所有表都满足 (1038) 的第一、二、末界，两种转移分支都出现。此处是小模数的代数检查，未把旧素数当成正式计价范围内的新素数。

## 6. 在原截点代入（CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

用 [SMALLK §1](SMALLK.md) 全部条件，包括 $j\ge2^{128},\ m\le\sqrt X,\ muvU\le\sqrt X/(60V)$。在 (1041) 末行取 $H=\log(X/m)$，$b=m_0,\ B_p=m/m_0,\ N_p=M/m$，$w=\omega(m/m_0)$，$w_p=1$。于是 $r_p\mid M=bB_pN_p$，$H>2^{80}$ 且 $2^w=I(m/m_0)$。只在 (940) 用以上两域 $(ma,u,v)$，$a$ 为 (1040) 范围内的正奇数。该式给 $T=X/(Vuv\varphi(m))$。按 §1 取 $F_p=C$ 或 $(21/8)Y_p$，均不超过 $3Y'_p$。这就将 (956) 中的
$$
        2^{128} I(m)^2\sqrt{m_0}
         \quad\text{改为}\quad
        2^{72} I(m_0)^{3/2}\sqrt{m_0}\,I(m/m_0).
$$
若 $N_p$ 可以换成更小的整除因子，只要另行满足 §2 的覆盖与 (1040)，即可直接改用相应行。
