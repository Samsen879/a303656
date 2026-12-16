# 用实际较短的阶换取超过临界线的非零目标重数

## 1. 只改非零目标的上限（P-NTAIL-190 · PROVED）

取 [TWO_CAPS.md](TWO_CAPS.md) 的 (O7) 及 $B_q,\eta,W_p$。定义 $x=\log q,\ a=\log x$。以下 $s,\gamma$ 是两个参数，只要求 $0<s\le1/4,\ \gamma\ge0$。写 $I$ 为 (O7) 的 inflation，$r=D/q^{v_q(D)}$。令
$$
 \begin{split}
   P_\gamma(q,s)
    &=\prod_{3\le\ell<q}\left(1+
       I(\ell)\sum_{\substack{i,j\ge0\\i+j>0}}
       \frac{\ell^{s(i+j)/2}I(\ell)^{\gamma({\bf1}_{i>0}+{\bf1}_{j>0})}}
            {\ell^{\max(i,j)}}\right),\\
    U^\dagger(D)&=I(r)^\gamma(q^{1-s/2}-1)D^{s/2}
                              \sqrt{\frac{B_q\eta}{\kappa_q P_\gamma(q,s)}} .
 \end{split}                                                       \tag{N1}
$$
乘积只取奇素数，$\kappa_q=1/[4\delta_q(1-\delta_q)]$。局部和均为几何级数及乘积（分 $i=j$、$i>j=0$、$i>j>0$ 及其对称式）。若同轮的非零目标标签有非负权 $w_p$，并对每个 $D$ 有
$$
       \sum_{p:D_p=D} w_p\frac D{H_p}\sqrt{H_p W_p}
                             \le U^\dagger(D),                     \tag{N2}
$$
则该轮阈值 $\eta\delta_q$ 的正部价格至多 $B_q$，对所有合格历史有效。

**证明。** 直接用 (B2) 的二阶和 $e_p=H_pW_p$。按 $r$ 合并，上界中的 $D^{s/2}$ 在 $q$ 部求和给 $(q^{1-s/2}-1)^{-1}$，在低位两个端点的 $I(r)^\gamma$ 给 (N1)。原核低位的 $I$ 仍只在并集上付一次。取正部的上界系数为 $\kappa_q/\eta$。这是 (D3) 非零组的一种独立替代，也可以与另一种上界分份相加，但同一笔 $\eta,B_q$ 不能重复使用。

### 1.1 下面统一使用的参数

对 $a\ge1000$，取 $s=a/x,\ \gamma=a/10$。则
$$
 \log U^\dagger(D)\ge
   \gamma\log I(r)+\tfrac12(x+at/x)-5x/a,\qquad t=\log D.          \tag{N3}
$$
对 $a<1000$ 取 $s=\min(1/4,\log(1+x)/(2x)),\ \gamma=0$。这时
$$
               \log U^\dagger(D)\ge st/2-e^{1000}.                 \tag{N4}
$$
参数可自由替换，尤其在小 $q$ 的实际数值计算中不必使用这里的粗下界。

**细节。** 对 $a\ge1000$，置 $A=\ell^{s-1},\ J=\ell^{s/2-1}$。按 [REAL.md §2.3](REAL.md) 的同一分部求和，$b=a$，
$$
 \sum (A+2J)\le3x/a,\qquad \sum\delta_\ell A\le400,\qquad
                        \sum A^2\le2 .
$$
这里用到的积分界可直接在 $x/2$ 分开，前段至多 $3a\sqrt x$，后段至多 $2(x+4\sqrt x)/a$，三次分部求和的总误差至多 144。$\delta_\ell$ 的四段为 $v=\log\ell\le32$、$32<v\le x/a$、$x/a<v\le x/2$、$x/2<v\le x$，上界分别为 66、1、1、$2a(3x/a+144)/x$。这些比较在 $a=1000$ 成立，所用的 $a^j e^{-a/2}$（$j\le4$）随后递减。

局部首层至多 $I(\ell)^{1+2\gamma}(A+2J)$。后续按 $\max(i,j)=m$ 有至多 $2m+1$ 项，上界总计
$14 I(\ell)^{1+2\gamma}A^2$，因为 $\sum_{m\ge2}(2m+1)2^{2-m}=14$。用 $(1-u)^{-k}-1\le k2^{k+1}u$ 对 $0\le u\le1/2$ 成立，$k=1+2\gamma$，故
$$
        \log P_\gamma\le3x/a+(2400k+28)2^k\le4x/a .
$$
末式可用 $k\le1+a/5$，在 1000 处比较 $e^{(1-\log2/5)a}$ 与 $10^5 a^2$，其后看导数。把 $\log(q^{1-s/2}-1)\ge x-a/2-1$、$\kappa_q\le x$ 代入 (N1)，余下的损失至多 $2a+20<3x/a$，得 (N3)。

对 $a<1000$，$sx\le\log(1+x)/2$。首层和至多 $6\sqrt{1+x}(a+12)$，后续至多 56，总和小于 $e^{1000}/2$。此处 $x\ge\log 3>1$，$\kappa_q\le2e^{1000}$，而 $q^{1-s/2}-1>1$，故 (N4) 成立。

## 2. 一条明确的非零目标增长定理（P-NTAIL-191 · PROVED）

对每个奇 $D>1$ 写
$$
 n=\lfloor\log D\rfloor,\quad L=\log n,\quad
 V=L+\log L-10000,\qquad U=\sqrt{nV/2},\quad c=\sqrt5/2 .         \tag{N5}
$$
本节只在 $L\ge10^6$ 时使用这些量，$L$ 不指 top 幂。设 $N$ 为任意满足 $\log N\ge10^6$ 的正整数。只用 $n\ge N$ 的**真实**惰性素数。给每个标签任意权 $0\le b_p\le1$，要求对每个 $D$ 有
$$
                   \sum_{p:D_p=D} b_p\,D/H_p\le \exp(cU).         \tag{N6}
$$
则可按 $p,h_p,g_p$ 及权重，把 $b_p$ 整份分为 $w_p$ 或 $v_p$，使 $w$ 满足 (N2)，同时
$$
        \sum_p v_p I(r_p)W_p/(1-\delta_q)<\exp(-N^{1/4}).          \tag{N7}
$$
这里 $W_p$ 逐字用 (D4)，$q$ 为本标签的 top。因而以 $b_p$ 计的**全部非零目标**的正部总价在阈值 $10^{-5}\delta_q$ 下小于 $10^{-6}+\exp(-N^{1/4})$，不依赖先前目标或零目标的选择。这是所有 $D$、两个阶可任意不等、$p$ 无上限的估计。常数 $\sqrt5/2>1$ 是相对于 $\sqrt{\log D\log\log D/2}$ 的主项系数。零目标需单独检查。假设 (N6) 对全体真实素数是否成立仍未知。

### 2.1 划分

记 $\xi=x/U$，$\ell_p=\min(h_p,g_p)$，$S_p=\ell_p/\sqrt{H_p}$。以下把 $\ell_p$ 写成 $g$，允许它是 9 或 25 的阶，两者相等时任选一个。只有同时满足以下条件才分给 $v$，其余全给 $w$：
$$
    1/4\le\xi\le4,\qquad \log I(r)\le50U/L,\qquad
                         S_p\le\exp(3U/(8\xi)).                   \tag{N8}
$$
下文使用 $0.99L\le V\le1.01L,\ U/L>e^{L/3}$，起点以上由 $(\log L)/L$ 递减和指数直接得出。中央区间 $1/4\le\xi\le4$ 有
$$
     a=\tfrac12(L+\log(V/2))+\log\xi\ge L/2,\qquad 2a-V>9995 .
$$
利用 $\log(V/(2L))+2\log\xi\ge\log(0.99/32)>-5$。特别
$$
            \frac{a}{\xi V}>\frac1{2\xi}+\frac{1000}{L}.          \tag{N9}
$$

### 2.2 二阶部分

先按 $D$ 验 (N2)。若 $\xi\ge4$，单靠 (N3) 的 $x/2-5x/a$ 已大于 $cU$。若 $\xi\le1/4$ 且 $a\ge1000$，$a/x$ 递减，故 $at/(2x)$ 至少是在 $x=U/4$、$t=n$ 的值，大于 $2U$，$x/2-5x/a>0$。若 $a<1000$，$s\ge e^{-1000}/2$，(N4) 也足够。以上用 $H W_p\le1$ 即可。

在中央区间，(N3)、(N9) 给
$$
      \log U^\dagger(D)\ge
       \gamma\log I(r)+\tfrac12(\xi+1/\xi)U+900U/L .               \tag{N10}
$$
当 $\log I(r)>50U/L$ 时 $\gamma\log I(r)>2U$，也足够。剩下的 $w_p$ 满足 $S_p>\exp(3U/(8\xi))$。因为 $hg\ge D$ 远大于 $300^3$（此处 $hg$ 为两个原阶之积），由 (D4)
$$
      \sqrt{H W_p}\le 2 S_p^{-1/3}+2\sqrt{H/p}.
$$
第一项的加权总和至多 $2\exp((c-1/(8\xi))U)$。每个标签满足 $p=1+2Dm$，且同格内 $m$ 互异。全部这样的 $p$ 整除 $9^D-1$，所以个数至多 $2D$（因 $p\ge 3$）。用 Cauchy，第二项总和至多
$$
     2\sqrt{\left(\sum b_pD/H_p\right)\left(\sum b_pD/p\right)}
      \le2\sqrt{e^{cU}(1+\log(2D))/2}< e^{0.6U}.                  \tag{N11}
$$
最后由
$$
                   c\le\xi/2+5/(8\xi)
$$
（两项等于时取最小值）及 $(\xi+1/\xi)/2\ge1$，两项和不超过 (N10)。注意 (N11) 用了 $b_p\le1$ 的假设。

### 2.3 一阶部分

实际底数在这里再次进入。若较短阶为 $g$，所有相应素数的积整除 $(9^g-1)(25^g-1)$，不论另一个阶多大。个数至多 $6g$，因 $225<3^6$ 且 $p\ge3$。先固定 $n$。当 $g<\exp(n/2-2U)$ 时，每个标签有
$$
           v_p W_p\le b_p/H_p\le e^{cU-n},
$$
第二步用 (N6) 逐点。故这一段合计，含 $I(r)/(1-\delta_q)$，至多
$12\exp((c-4)U+50U/L)< e^{-U}$。

余下按 $j=\lceil x\rceil$ 分组。同组所有短阶 $g$ 与 $D$ 的素因子都不超过 $e^j$，$U/4\le j\le 4U+1$，只取非空组。置 $\mu=(\log j)/j$。对 $M\ge1$，
$$
 \sum_{\substack{m\ge M\\P^+(m)\le e^j}}\frac1m
       \le \exp\big(-\mu\log M+6j/\log j\big).                    \tag{N12}
$$
确实，对各项乘 $(m/M)^\mu$ 再求 Euler 乘积。奇素数部分按 §1.1 的 $x=j$ 得 $\sum \ell^{\mu-1}\le3j/\log j$，其中计入端点也用同样分部求和。$-\log(1-u)\le u+u^2$ 在 $0\le u\le1/2$ 成立，故后续损失至多 2；素数 2 的整个对数项至多 2。这样得 (N12)，不需用素数定理。

同组以实际 $x$ 最小的标签定义 $\xi_*=x/U$ 与 $a=\log x$。因 $j\in[x,x+1]$，由 (N9) 及 $a n/(2 x^2)\le32$，
$$
 \mu n/2\ge \frac{a n}{2(x+1)}
       \ge\frac{U}{2\xi_*}+1000U/L-32,\qquad
      2U\mu\le8L,\qquad 6j/\log j\le60U/L .                      \tag{N13}
$$
又 $D\ge e^n$，对每个这样的 $D$ 按 (N11) 的调和和有
$\sum_{p:D_p=D}4v_p/p\le 2(n+3)/D$。故 (D4) 中 $4/p$ 给的部分用 (N12) 取 $M=e^n$，含 inflation 及分母在内，至多
$$
             4(n+3)\exp(50U/L-\mu n+60 U/L)
                         < e^{-100U/L}.
$$
对另一项，(N8) 给
$$
       \frac{41}{20(H g)^{2/3}}
                =\frac{41 S_p^{4/3}}{20g^2}
                \le\frac{3}{g^2}\exp(U/(2\xi_*)).
$$
用每个 $g$ 的个数上界 $6g$，(N12) 取 $M=\exp(n/2-2U)$。含 inflation 及分母，至多
$$
     36\exp\left(50U/L+U/(2\xi_*)-\mu(n/2-2U)+60U/L\right)
                     <e^{-100U/L}.
$$
(N13) 中的系数来自
$$
    \frac{a n}{2x}=\frac{a U}{\xi_* V}
                  >\frac{U}{2\xi_*}+1000 U/L .
$$
这里是按每个**对数区间**统一求光滑整数和，不再为每个可能 top 另乘素数个数。

同一 $n$ 至多 $5U$ 个组，故总和小于 $e^{-50U/L}$。由 $U/L>n^{1/3}$，在 $n\ge N$ 有
$50U/L>N^{1/4}+2\log n+1$，总和小于 $e^{-N^{1/4}}\sum_{n\ge N} e^{-1}/n^2< e^{-N^{1/4}}$。这证明 (N7)。

### 2.4 接回全轮输入

在 [TWO_CAPS.md §3](TWO_CAPS.md) 的 $S_{\rm two}$ 中，可把非零目标那一条上限改为 (N2)，其余不变。对 $w_p+v_p$ 的总份额使用该节的放宽版零目标条件。于是，若 $\mathcal L_M$ 中所有 $n\ge N$ 标签都想以 $b_p=1$ 扣除，只需这段 (N6)、零目标仅对 $\mathcal B$ 的 (D3) 计数条件，并在其它阶也按 (N2) 逐格使用各自的额度。第一矩的未用余量为 $10^{-6}-\exp(-N^{1/4})$。$N$ 虽很大，(N1)–(N2) 的检验在每个小阶直接可用。这里未证明 (N6)、零线计数或未扣除部分的 (D8)。

## 3. 数值反驳检查

`python3 -I -B -S code/short_axis.py`。对 $7\le p\le400000$ 的实际惰性素数按阶分组，共 16790 个 $D$、15503 个较短阶。15723 个标签通过交点公式的大小门槛，对这些项用立方根向外取整核 $\sqrt{HW}$ 的三角形部分。另核对 (N11) 的分数权测试及各短阶和各 $D$ 的计数。39112 个双端约数项直接与 (N1) 的有限局部乘积相等。对 $L=10^6,2\cdot10^6,10^7$ 和 $\xi=0.25,0.26,\ldots,4$ 共 1128 组，用 72 位十进制数检验 (N9) 及二阶余量的主项。在这个网格上，
$L(\xi/2+a/(\xi V)-50\xi/L-c+1/(8\xi))$ 的最小值分别约为 4454.8272、4433.9261、4429.7937。未在如此大的 $n$ 上假装生成素数样本。
