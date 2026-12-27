# 通过小因子计数越过五分之一次幂

这里 $X=2^j,V=\log X,P=1+V$，按 [COSETS.md](COSETS.md) 记半指数 $A\le B$、$C=(A,B)$、$M=(p-1)/2$、长阶 $H=M/A$、共同阶 $D=M/C$、top $q$。原 schedule C 不变。本篇只在 (N) 的充分接口工作。

## 1. 只用截止在 $X^{0.096}$ 的权（P-NTAIL-228 · PROVED）

设 $X\ge2$，$\omega$ 为不同素因子数。取 $a(d)=0$，除非 $d\le X^{0.096}$ 为平方自由正整数。在非零的范围定义
$$
   a(d)=2^{1000}+
        \sum_{\substack{m\ge1000,\ d>X^{19/400}\\
                        P^+(d)\le X^{1/m}}}2^{m+2} .
$$
$m$ 遍历整数，$d=1$ 时和为零。则
$$
 \boxed{\qquad
      2^{\omega(n)}\le\sum_{d\mid n} a(d)\quad(1\le n\le X),
       \qquad\sum_{d}\frac{a(d)}{\varphi(d)}
                   \le \exp(2^{24})P .\qquad}                    \tag{D1}
$$
因此 $\sum a(d)\le X^{0.096}\exp(2^{24})P$。所需的是平均界只有 **一个** $P$，常数的大小将在起点中保留。

**逐数证明。** 把 $n$ 的不同素因子递增排列，记 $R$ 为乘积不超过 $X^{0.096}$ 的最长前缀的积。若全取，或第一个未取的素数 $l>X^{1/1000}$，余下至多 1000 个，枚举 $R$ 的所有约数即可。否则取 $m=\lfloor V/\log l\rfloor\ge1000$。遗漏的素数数目至多 $m+1$。又
$$
   P^+(R)\le X^{1/m},\qquad R>X^{0.096}/l\ge X^{0.095}.
$$
把 $R$ 的约数和互补约数配对，至少一半大于 $X^{19/400}$。每个这样的 $d$ 的权至少 $2^{m+2}$，这足以付清。

**调和和。** 对 $z\ge2$，用 $\log(\lfloor z\rfloor!)\le z\log z$ 和 $\lfloor z/l\rfloor\ge z/(2l)$ 得
$$
 \sum_{l\le z\ {\rm prime}}\frac{\log l}{l-1}\le4\log z,\qquad
 \prod_{l\le z\ {\rm prime}}(1-1/l)^{-1}\le e^4(1+\log z).
$$
第二式将积与指数 $1+1/\log z$ 的积比较。对数之差至多为第一式左边除以 $\log z$，因为 $1-e^{-t}\le t$，而新积不超过正整数上的级数，用积分给 $1+\log z$。以下乘积均按素数。

基项对 (D1) 右和的贡献至多 $2^{1000}e^4 P$。固定 $m$，令 $z=X^{1/m}$，若 $z<2$ 则无项。否则取 $\gamma=15/\log z$，在 $d>X^{19/400}$ 处付 $d^\gamma e^{-15\cdot19m/400}$。由凸性
$$
     l^\gamma-1\le(e^{15}-1)\log l/\log z\qquad(l\le z).
$$
故
$$
 \prod_{l\le z}\left(1+\frac{l^\gamma}{l-1}\right)
       \le e^{4+4e^{15}}P .
$$
这是平方自由的 Euler 乘积，可用 $\gamma>1$。因 $\log 2<0.7$，余下乘数总计至多 $4\sum_{m\ge1000}e^{-m/80}\le320$（积分比较）。用 $4+4e^{15}+1001<2^{24}$ 得 (D1)。

**另一项同样需要的界。** $Z\ge2$ 时
$$
   \sum_{a\le Z}\frac{2^{\omega(a)}}{\varphi(a)}
       \le e^9(1+\log Z)^2 .                                     \tag{D2}
$$
将每个 Euler 因子 $1+2l/(l-1)^2$ 乘 $(1-1/l)^2$ 得 $1+1/l^2$，其总积至多 $e$，再用前一乘积上界即可。

**检验。** `python3 -I -B -S code/weighted_divisors.py`，用有理 Taylor 余项查 $e^{15}$，对 $n\le12000$ 及 114587 个约数分解核覆盖和次乘性。另取连续素数段的乘积，2000、4500、10000、8000 个素因子，前缀长 264、498、1242、800，未取素因子首项给 $m=2316,4990,11318,8283$。对这些大数在整数幂上核前缀与互补边界，没有枚举其指数多的约数。

## 2. 临界余集中 A 的两个大素因子（P-NTAIL-229 · PROVED）

令 $1<Q\le X^{1/10000}$，假设
$$
 \begin{gathered}
 X^{1/5}Q^{-3}<A\le X^{1/5} Q,\qquad
       C<Q,\quad \sqrt{AX}/Q<B<\sqrt{AX}Q,\quad q<\sqrt A Q^{12},\\
 \nexists\,u\mid A,\ w\mid B\quad
             AQ\le uw\le\sqrt X/(AQ).                           \tag{D3}
 \end{gathered}
$$
则（大素因子均按重数计）
$$
 \begin{split}
    A&=a l_1l_2,\quad a<Q^8,\qquad
         X^{1/10}Q^{-28}<l_i\le X^{1/10}Q^{13},\\
    B&=b t_1\cdots t_6,\quad b<Q,\qquad
         X^{1/10}Q^{-3}<t_i\le X^{1/10}Q^{13},                  \tag{D4}
 \end{split}
$$
其中 $l_i,t_i$ 为素数。证明只需 $AB/C^2\mid D$ 及上述条件。

**证明。** $AB$ 全部素因子均不超过 $X^{1/10}Q^{13}$，因为 $C<Q$ 且 $D$ 的 top 是 $q$。在最后一行取 $u=A$，知 $B$ 没有因子落在 $[Q,\sqrt X/(A^2 Q)]$，这个区间包含 $[Q,X^{1/10}Q^{-3}]$。把所有 $<Q$ 的素因子依次相乘，若首次达到 $Q$，积小于 $Q^2$，矛盾。因此这些因子积 $b<Q$。由
$$
     X^{0.6}Q^{-5/2}<B<X^{0.6}Q^{3/2}
$$
及 $Q\le X^{0.0001}$，剩余大素因子不多不少恰为 6 个。具体地，5 个时至多 $X^{0.5}Q^{66}$，7 个时超过 $X^{0.7}Q^{-21}$。

选任意两个，其积 $w$ 满足 $X^{0.2}Q^{-6}<w\le X^{0.2}Q^{26}$。于是
$$
 [AQ/w,\sqrt X/(AQ w)]\supseteq [Q^8,X^{0.1}Q^{-28}].
$$
这个区间没有 $A$ 的因子。再逐个乘入 $<Q^8$ 的因子，其积必小于 $Q^8$，因 $Q^{16}<X^{0.1}Q^{-28}$。同样比较 1 个的上限 $X^{0.1}Q^{21}$ 和 3 个的下限 $X^{0.3}Q^{-84}$ 得 (D4)。

### 2.1 调和代价

另设 $\Delta=\log Q\ge1$，$\mathcal A$ 只要求 (D4) 第一行。则
$$
   \sum_{A\in\mathcal A}\frac{2^{\omega(A)}}{\varphi(A)}
              \le 10^{17}\Delta^4/V^2 .                          \tag{D5}
$$
令 $\mathcal P$ 为 $l_i$ 的区间中的素数。按 $(2^m,2^{m+1}]$ 切分，共至多 $2+41\Delta/\log2\le64\Delta$ 段。每段中这些素数之积整除中央二项式 $\binom{2^{m+1}}{2^m}\le 2^{2^{m+1}}$，每个对数大于 $0.09 V$，且 $l-1\ge2^m$。故 $\sum_{\mathcal P}1/(l-1)\le 10^4\Delta/V$。用 $\varphi(xy)\ge\varphi(x)\varphi(y)$ 和 (D2)，(D5) 左边至多 $4e^9(1+8\Delta)^2(10^4\Delta/V)^2$，得到所述界。两个素数相等时也已计入。

**检验。** `python3 -I -B -S code/fifth.py`。宽度按 $\log_X Q$ 的 $10^{-7}$ 网格检查 1000 组仿射端点。取 $X=2^{200},Q=1.002$，$A,B$ 的大素因子取自 $[1048391,1048573]$，$M=726413416875\,AB$，1386 组带重整数面板均验证 $X/2<M<X$、(D3) 和各素因子范围，小样本另逐对乘所有约数。它们是形式整数，不主张 $2M+1$ 素或对应真实阶。另查 18 个二倍区间的二项式个数界和若干终端幂次。

## 3. 无穷段（P-NTAIL-230 · CONDITIONAL）

本节及 §4 的唯一标准假设 $\mathrm{GRH}_{9,25}$ 如下。对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

取任意整数 $k\ge100$。沿用 [BANDS](BANDS.md) 的 $\lambda=1/8-1/k,\rho=1/5-1/k,t=1/(3k),j_0=2^{96k+417}$。定义
$$
  \theta=1/4-1/k,\quad j_* =2^{2^{26} k^2},\qquad
   Q=Q_j=2^{\lceil j^\theta\rceil},\quad \Delta=\log Q.
$$
则对所有 $j\ge j_*$，
$$
 \log V\ge 2^{25}k^2,\qquad
 2^{214}\cdot24\log P\le \tfrac12 V^{0.24}\le\Delta
                \le 2 V^\theta\le0.0001 V.                       \tag{D6}
$$
取对数并用 $\log(1+V)\le2\log V,\ \log\log V\le(\log V)/100$ 即可。以下把每窗的
$$
          X^\rho<A\le X^{1/5}Q                                  \tag{D7}
$$
拆入两组 $F_j,G_j$。在给定完整面板、固定 parity 和 targets 下，写 $\mathcal M$ 为 [BANDS §2](BANDS.md) 的第一矩支出，$\mathcal N$ 为实际的加权二范数
$$
      \mathcal N(U)^2=\sum_q\kappa_q\mathbb E_{P_{q^-}}
             \left(\sum_{p\in U:q_p=q}\tau_p\right)^2 .
$$
允许任意先前 targets，分布始终是全体同一个面板生成的。结论为
$$
  \boxed{\quad
   \mathcal N(G_j)\le2 Q^{-1/4},\qquad
   \mathcal M(F_j)\le Q^{-1/2}+Q^{-1/24}
                             +e^{2^{25}}V^{-1-4/k}.
   \quad}                                                         \tag{D8}
$$
因而分别对全部 $j\ge j_*$ 求和都小于 $10^{-12}$，可以在这段**全取** (D7)，不留 (B6)。

### 3.1 去掉异常大的约数权

在 $1<A\le X^{0.201}$ 的范围内有
$$
                 \sum_p A\,\tau(M)^2\le X P^{2^{212}}.             \tag{D9}
$$
沿用 [WEIGHTED (W7)–(W8)](WEIGHTED.md) 的装组证明，对 $M/A$ 取上限 $X^{1/50}$。先去掉至多 50 个超过上限的带重素因子，剩余顺次装入至多 101 组，相邻两组之积超过上限。故
$$
 \tau(M)^2\le 2^{100}\tau(A)^2
         \sum_{\substack{d\mid M/A\\d\le X^{1/50}}}\tau(d)^{202}.
$$
对于每个 $A,d$，模数 $Ad$ 整除 $M$，在两种轴序用 [SPLITTING (F6)](SPLITTING.md) 的根指数 $A,1$，放宽 $\log p\ge1$。由 $\varphi(Ad)\ge\varphi(A)\varphi(d)$ 和 (W7)，主项、误差依次至多
$$
      2^{103}X P^{8+2^{203}},\qquad
      2^{101}\cdot10^6 X^{0.922}P^{7+2^{202}} .
$$
第二个幂次为 $1/2+2\cdot0.201+1/50$。相加得 (D9)。将 (D7) 中 $\tau(M)>T=Q^{1/12}$ 的点放入 $F_j$，用 $I(r)\le\tau(M)$ 及 $1/H\le2A/X$，其 $\mathcal M$ 不超过 $4P^{2^{212}}Q^{-1/12}\le Q^{-1/24}$。

### 3.2 余下的初步分类

在余下点上 $\tau(M)\le T,\ 10^{12}P^{12}\le T$，且 $X^\lambda<A\le X^{1/4}Q^{-3}$。用 [BANDS §2.1–2.2](BANDS.md)，将其中的 $X^t$ 换成 $Q$。具体适用理由如下。

1. 其中 (B5) 第一式只需 $A\le X^{1/4}$。第二式在 $C\ge Q$ 时按 $u=A,v=C$ 分组，所用每个 $u$ 均有 $\tau(u)\le T$，故上界 $10^7 X Q^{-1}T P^3$。第三式的存在因子条件是 (D3) 最后一行的否定，按相同的 $[u,w]$ 分裂计数得 $10^7 X Q^{-1}P^8$。第四式为 $B\ge\sqrt{AX}Q$ 时的 $6 X Q^{-2}P$。不对全部 $n\le X$ 要求 $\tau(n)\le T$。
2. $q\ge AQ$ 的归入 $G_j$，由 (W3) 得 $\mathcal N^2\le\mathcal E\le 8\cdot10^7 P^4 T^3/Q\le Q^{-1/2}$。其余中上项后三种可计情形归入 $F_j$，花费至多 $12\cdot10^7 T^2 P^8/Q$。
3. 余下 $C<Q$，若为零目标则如实用 $1/D$，非零且 $B\le\sqrt{AX}/Q$ 时用 (T1)。两者都可用 $\mu(F_p)\le 14 A Q^{-2/3}/X$，因为 $A>Q^2$，$(hg)^{1/3}\ge300$。一并归入 $F_j$，花费至多 $28\cdot10^7 T P^3 Q^{-2/3}$。加到上项后小于 $Q^{-1/2}$。
4. 剩余非零目标如 $q\ge\sqrt A Q^{12}$ 则归入 $G_j$，其 $\mathcal N\le Q^{-1/2}$ 由 [COSETS (C6)](COSETS.md) 给出。与第 2 项在 $\mathcal N$ 下用三角不等式，得 (D8) 左式。

最后的标签满足 $X^{1/5}Q^{-3}<A$。否则取 [BANDS §1](BANDS.md) 中 $t$ 为 $\Delta/V$，所有幂次比较均成立，且该节只用到 $q<A Q$、$C<Q$、$B$ 的两侧和 $A\le X^{1/5}Q^{-3}$，必有被第 1 项第三式计入的因子对。因此恰可用 (D3)。

### 3.3 最后的标签用第一矩

把它们归入 $F_j$。此处保留 (F6) 中的 $\log p\ge V$。由 (D1)，
$$
  I(r)\le 2^{\omega(A)}\sum_{d\mid M/A} a(d).
$$
对给定 $A\in\mathcal A,d$ 用模数 $Ad$，其上界为 $X^{0.2+0.096}Q<X$。由 (F6)，两轴序合计最多
$$
        \frac{8X}{V A\varphi(Ad)}+2\cdot10^6\sqrt X V^2
$$
个。在误差一侧用 $A\varphi(A)\le X^{0.4}Q^2$。因而这一部分的 $\mathcal M$ 至多
$$
 \begin{split}
 & 4 e^{2^{24}} P\cdot
     \left(\sum_{A\in\mathcal A}\frac{2^{\omega(A)}}{\varphi(A)}\right)
              \left(\frac8V+2\cdot10^6 V^2 X^{-0.004}Q^2\right)\\
 &\hspace{12mm}\le e^{2^{25}}V^{-1-4/k}.
 \end{split}                                                       \tag{D10}
$$
第一行的 4 来自 $1/(1-\delta_q)\le2,\ 1/H\le2A/X$。第二项中的 $X^{-0.004}$ 来自 $-1/2+0.4+0.096$，加上 $Q^2$ 后仍至多 $X^{-0.0038}$。按 (D6) 最后一括号小于 $9/V$，再用 (D5)、$\Delta\le2V^\theta$ 和 $4\theta-2=-1-4/k$ 即得。故 (D8) 两式成立。

**求和。** $Q^{-1/24}\le V^{-80}$ 由 (D6) 给出，故 (D8) 中各 $Q$ 负幂连同系数的和小于 $j_*^{-70}$。最后一项按积分至多
$$
       4 e^{2^{25}}(1+k) j_*^{-4/k}<10^{-14}
$$
因 $4(\log j_*)/k\ge4\cdot 2^{25} k$。这一估计的巨大起点是实际限制，给定 $k$ 时仍为显式有限整数。

**数值自检。** `python3 -I -B -S code/through.py`。对 $j=5,\ldots,18$ 的实际阶核 inflation 次乘性，其中 $1<A\le X^{0.201}$ 有 1892 个素数，对 $d\mid M/A$ 的 13791 个模数逐个核对，2314 个也满足 (D1) 的截点。另用合成的分组、反复素因子检查装组上界，精确分数验证各幂次和最终预算。小窗只检验代数步骤。

## 4. 接入充分条件（P-NTAIL-231 · CONDITIONAL）

仍取 $\mathrm{GRH}_{9,25}$ 如 §3 逐字陈述及整数 $k\ge100$。采用 [PEEL (J5),(J9)](PEEL.md) 的术语。定义算术命题 $S_{\rm fifth}(k)$ 如下。在 $p>4\cdot10^9,\ D>300001$ 的惰性素数中，

- $j<j_0$ 全选；
- $j\ge j_0$ 先要求 $q<X^{1/16}\min(A,(ABC)^{1/3})$，再要求下列二者之一：
  1. $A>X^{1/4-1/k}$；
  2. $A>X^\rho$ 且满足 [BANDS (B1)](BANDS.md)，不存在 (B2) 的因子对，$q<\sqrt A X^{12t}$。

此外，$j\ge j_*$ 还必须 $A>X^{1/5}Q_j$。对每个正整数 $N$，令 $v_N$ 是所选标签中 $D\le N$ 的真实 $(h,g)$ 格计数，要求
$$
              \mathcal Y(v_N)+2\sum_x L_{A_{4,*}}(x)v_N(x)
                         \le0.038818519988250877.                 \tag{D11}
$$
原 (9) 的 $\mathcal Y,L$ 见 [WEIGHTED §2.1](WEIGHTED.md)，计数仍可逐格由 [SHAPES (Y1)](SHAPES.md) 算出。$j_*$ 以前未通过的桥段没有漏掉。

**结论。** $\mathrm{GRH}_{9,25}$ 和某个 $k$ 的 $S_{\rm fifth}(k)$ 一起推出 (N)。若 (D11) 成立，沿 [PEEL §4](PEEL.md) 原有的互斥分配，先取 $R$，再取 $W$。原来由 $G,F$ 支付的部分不变。剩余有两类。

- $j\ge j_*$ 且 $A$ 在 (D7) 的用 (D8)。
- 其它删去的 (B6) 均有 $q\ge\sqrt A X^{12t}$。取 [COSETS §3](COSETS.md) 的 $Q=X^t$，(B4) 给其全部约数和常数前提，故其 $\mathcal N\le X^{-t/2}$。零目标早已在 [BANDS §2.2](BANDS.md) 的第一矩内。

这些费用的和在 $G$ 的二范数与 $F$ 的第一矩上各增加不到 $2\cdot10^{-12}$，因最后一项跨窗和至多 $j_0^{-30}$。在 (J10) 对应的实际二范数三角不等式中，合并后的费用至多
$$
        0.798137+
        (0.209762+3\cdot10^{-10})^2/0.219+3\cdot10^{-10}<0.9991 .
$$
由同一历史的正部控制给出每类一个共同避点，投回任意有限面板。这里跟 [RESERVE.md](RESERVE.md) 一样共享旧轨道表。原 T 没有作为前件，也不能由 (D11) 和本证明反推。$S_{\rm fifth}(k)$ 的真值 **UNRESOLVED**。
