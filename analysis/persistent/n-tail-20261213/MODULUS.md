# 同时选择分裂模数与可以承受的权重

## 1. 把同一模数内的两个条件都用足（P-NTAIL-236 · PROVED）

取 $X=2^j,\ j\ge7$，$X<p\le2X$ 的真实惰性素数，$k\ge12$ 整数。仍用 [WEIGHTED §1](WEIGHTED.md) 的排序
$$
    M=(p-1)/2,\quad A=M/H\le B=M/\min(h,g),\quad
                C=(A,B),\quad D=M/C .
$$
令
$$
 \begin{split}
   Y&=X^{1/k},\qquad L=X^{1/2}/Y^2,\\
   W&=\max_{m\mid[A,B]}
          \min\{m(m,C),L/m\},\\
   Z_0&=C,\qquad Z_1=\min\{A,\max\{1,(YA^2B^2/X)^{1/3}\}\}.
 \end{split}                                                     \tag{R1}
$$
$Z_0$ 用于零目标，$Z_1$ 用于所有非零目标。每个最大值可指定取最小的最优 $m$。精确等式为
$$
   W=\max_{u\mid A,\ v\mid B}\min\{uv,L/[u,v]\}.                  \tag{R2}
$$
对任何 $d\mid D,\ d\le Y$，按 [MARKERS §1](MARKERS.md) 的完整 Haar 条件概率，有
$$
          \|\eta_{p,d}\|_\infty\le 30 d Z_i/M,\quad
               i=\mathbf1_{z_p\ne0}.                            \tag{R3}
$$

**证明。** 固定 $m=[u,v]$ 时，取 $u=(m,A),v=(m,B)$ 使乘积最大，lcm 仍是 $m$，乘积为 $m(m,C)$。由此得到 (R2)。特别 $W\ge1$。给定两轴模 $d$ 后，两个子陪集大小 $a=h/(h,d), b=g/(g,d)$ 满足
$$
         [a,b]=D/d,\quad ab=hg/(dt),\quad t=(h,g,d).
$$
所以零目标有 $0$ 或 $(a,b)$ 个解，概率至多 $dC/M$。其它目标逐行给 $dA/M$。再用 [PEEL §1](PEEL.md) 所证明的统一非零概率界 $18(ab)^{-2/3}+4/p$。由
$$
        \frac{M^3}{d^3(ab)^2}
               =\frac{t^2 A^2 B^2}{d M}\le 2Y A^2 B^2/X ,
$$
结合 $18\sqrt[3]2+4<30$ 得 (R3)。只取得益于小 $d$ 的界；大 $d$ 的真实投影将作为标记处理，不对它使用 (R3)。

有三个直接比较。若 $A\le X^{1/4}/Y$，取 $m=A$ 给 $W\ge A$，两种目标均已满足 $Z_i\le W$。若只要求零目标，则 $C\le X^{1/4}/Y$ 就足够，取 $m=C$。更一般地，对任意 $s\mid C$，若 $\sqrt C\le s\le L/C$，取 $m=s$ 也足够，容许 $C$ 达到 $L^{2/3}$。用 $uv$ 代替 (R2) 的 $[u,v]$ 会丢掉这最后一种节省。

**操作。** `python3 -I -B -S code/modulus.py`。$7\le j\le15,k=12$ 的全部 3268 个标签，按 fibrekit 实际阶独立穷举 (R2) 两边和只用乘积的版本。3236 个两种目标都合格，其中 18 个超出 $A\le X^{1/4}/Y$。在这些合格标签上逐项核 17786 个附加模数 $mr$，7443 个低位条件的剩余阶与立方界，1624 个合并模数组的重数。实际目标的有限域逐点校验见 [PEEL §1](PEEL.md) 和 [COSETS §2.2](COSETS.md)。

## 2. GRH 下用同一行和估计付清（P-NTAIL-237 · CONDITIONAL）

本节只假设 $\mathrm{GRH}_{9,25}$，即对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根，数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。令
$$
 \begin{gathered}
    j\ge j_\diamond=2^{8192},\quad V=\log X,\quad P=1+V,\quad
                 k=\lfloor(\log_2 j)/32\rfloor,\\
    Z=\exp(V^{3/20}),\quad S=2^{\lceil j^{4/5}\rceil},
                   \qquad R=\lceil2V^{1/5}\rceil.
 \end{gathered}
$$
在 $X<p\le2X$ 中取任意一批
$$
                          Z_i\le W,\qquad i=\mathbf1_{z_p\ne0}.  \tag{R4}
$$
其中 $i$ 逐标签选，固定后在全部历史中不动。则 [MARKERS (M9)](MARKERS.md) 两个结论原样成立。这里的 $\mathcal M$ 只计该批内送去付第一矩的部分，$\alpha^*$ 只计该批其余标签的替代事件。可预先要求 $\max(Z_0,Z_1)\le W$，从而连选择这批的规则也与 targets 无关。没有对 $A,B$ 单独加上界。

### 2.1 共同模数的代价

统一按 (R1) 的最优 $m$ 分组，$u=(m,A),v=(m,B)$。有 $m\mid M$ 且 $W\le uv,\ W\le L/m$。对同一 $m$ 至多有 $\tau(m)^2$ 对 $u,v$。用 [SPLITTING (F6)](SPLITTING.md) 加两个轴序，允许附加任意 $\ell\mid M$ 且 $m\mid\ell$。固定组和附加条件后的权重总和有上界
$$
    \sum W\ \le\ 8X/\varphi(\ell)
                     +2\cdot10^6 (X/Y^2) V^3/m.                  \tag{R5}
$$
这里一组固定 $m,u,v$，左右两项使用 $W$ 的不同上界。$\ell=1$ 时 $m=u=v=1$，整数个数已足。取 $s=4k+2$。对 $M/m$ 用 [WEIGHTED (W8)](WEIGHTED.md) 的二次幂版本，再以 $r\mid M/m,\ r\le Y,\ \ell=mr$ 用 (R5)，得**整个窗**
$$
 \begin{split}
  \sum W\tau(M)^2
  &\le 2^{2k}\sum_{m\le L}\tau(m)^4\sum_{r\le Y}\tau(r)^s
       \left(\frac{8X}{\varphi(mr)}
                    +\frac{2\cdot10^6 XV^3}{Y^2m}\right)\\
  &\le 2^{2k}\left(8 X P^{32+2^{s+1}}
                 +2\cdot10^6 (X/Y) P^{19+2^s}\right)
       \le X P^{2^{4k+8}}\le X\exp(V^{0.14}).                    \tag{R6}
 \end{split}
$$
第一步中 $m\le L$ 因 $W\ge1$；第二步用 (W7)，末步用 (M10)。特别没有将 $uv$ 当作同余模数使用。

将 (R4) 内 $\tau(M)>Z$ 的标签放入 $F_j$，(R3) 取 $d=1$ 及 $1/(1-\delta_q)\le2$，得到第一矩费用至多 $120\exp(V^{0.14})/Z$。

### 2.2 小素数部分

对余下的 $M$ 仍令 $M_{<S}$ 为其所有小于 $S$ 的素因子的带重乘积。若 $M_{<S}\ge Y$，在 $m$ 或 $M/m$ 中必能取出一个所有素因子 $<S$ 且 $\sqrt Y\le r\le Y$ 的因子。同 (M12)，这用到 $S\le\sqrt Y$。记
$$
 \mathcal L=\sum_{\substack{r\ge\sqrt Y\\P^+(r)<S}}\frac{\tau(r)^2}{\varphi(r)}.
$$
则
$$
    \mathcal L\le (e^4P)^{72}\exp(-V^{1/5}/(4k)).
$$
确实按 (M12) 付 $r^{1/\log S}$，并用 $\tau(r)^2/\varphi(r)\le\tau(r)^3/r$ 和 (W7) 的 8 个有序因子。Euler 因子上界 $(1-\ell^{-1+1/\log S})^{-8}$。因 $t=\ell^{-1+1/\log S}\le 2^{-3/4}$ 且 $t\le e/\ell$，用 $-8\log(1-t)\le24t\le72/\ell$ 以及 [FIFTH §1](FIFTH.md) 的乘积估计即可。

在 $r\mid m$ 的一边，用 $\ell=m$，主项里写 $m=rw$，用 $\tau(m)\le\tau(r)\tau(w)$ 和 $\varphi(m)\ge\varphi(r)\varphi(w)$，误差每个 $m$ 只付一次。在 $r\mid M/m$ 的一边用 $\ell=mr$ 并把所选 $r$ 的数目放宽为 $Y$。所以 (R5) 给这一批
$$
         \sum W\le 16 X P^8\mathcal L+
                       4\cdot10^6 (X/Y)P^7.                     \tag{R7}
$$
也送入 $F_j$，此时仍有 $\tau(M)\le Z$。将 (R7) 右侧乘 $120Z/X$ 加上 §2.1 的费用，由 $V^{1/5}/(4k)\ge1000V^{3/20}$、$V^{1/20}\ge4000k$ 和 (M10)，得 $\mathcal M(F_j)\le Z^{-1/2}$。同时 $Y$ 的对数远大于 $1000V^{3/20}$，可用 $V/k\ge V^{1/5}/(4k)$。

### 2.3 每个低位行

给未送入 $F_j$ 的 (R4) 标签记组名 $U_j$。它们的 $D>Y$。否则 $A,B\ge C=M/D\ge X/(2Y)$，直接有 $Z_0,Z_1\ge X/(3Y)>L\ge W$。又 $M_{<S}<Y$，所以每个 $D$ 有 1 到 $R$ 个不同素因子 $\ge S$，且 $\tau(D)\le Z$。由 (R3)、(R6)，$\sum_{U_j}\mu_p\le60\exp(V^{0.14})\le Z$。

固定素数 $q\ge S$ 和 $P^+(d)<S$。有 $qd\mid D$ 的各项均有 $d<Y$，(R3) 可用。对各 $m,u,v$ 取 (R5) 中的 $\ell=[m,qd]$，只保留有实际贡献的组。一个 $\ell$ 至多有 $\tau(\ell)^3\le Z^3$ 种三元组，且 $\ell/\varphi(\ell)\le Z$。故
$$
 \begin{split}
    \left\|\sum_{\substack{p\in U_j\\qd\mid D_p}}\eta_{p,d}\right\|_\infty
     &\le 480 Z^4 P/q+120\cdot10^6\, d P^7/Y^2\\
     &\le \exp(-V^{4/5}/4)\le Z^{-18R^2}.                         \tag{R8}
 \end{split}
$$
主项按 $\ell=qd n$ 用调和和。误差仍按 $m$ 求和，付 $\sum_{m\le X}\tau(m)^2/m\le P^4$，无须再乘 $\ell$ 的个数。末行用 (M10)、$R\le3V^{1/5}$。

[MARKERS §2](MARKERS.md) 的证明实际只要求 (M1) 及 $\sum\mu_p\le Z$。这两个地方直接代入上面的界，其余推导不变，得到 (M7) 和 (M9)。因此可取 (R4) 的任一子集，允许先按完整固定 targets 分类。用的是同一个合并历史，先前 $E_{q,d}$ 上的截断是逐项的，没从一个子陪集的交点数推出高位平均。

## 3. 新的剩余算术式（P-NTAIL-238 · CONDITIONAL）

仍假定 §2 的 $\mathrm{GRH}_{9,25}$。在 $p>4\cdot10^9,\ D>300001$ 的惰性素数内，保留全部 $j<j_\diamond$；其后只保留满足下列**至少一行**的标签，$q=P^+(D)$：
$$
 \begin{array}{ll}
  C>W,\quad &q<X^{1/16} C,\\
  Z_1>W,\quad &q<X^{1/16}\min(A,(ABC)^{1/3}).
 \end{array}                                                     \tag{R9}
$$
以 $v_N$ 表示保留标签中 $D\le N$ 的真实阶对重数。假设 **$S_{\rm mod}$** 为对每个正整数 $N$，
$$
       \mathcal Y(v_N)+2\sum_x L_{A_{4,*}}(x)v_N(x)
                   \le 0.038818519988250877 .                    \tag{R10}
$$
沿用 [WEIGHTED §2.1](WEIGHTED.md) 的原价和一端已知的核。则 **(N)** 成立。由 §1 的第一个比较，(R9) 留下的集合包含在 (M14) 的余集内。因各项非负，$S_\diamond$ 蕴含 $S_{\rm mod}$。是否能从 GRH 单独推出 (R10) 仍 **UNRESOLVED**。

**证明。** 新条件及截断不依赖于 targets。先给定整个有限面板、任意 parity 与全部固定 targets。保留部分和 $A_{4,*}$ 已能按 (R10) 同时付清 $0.044$，临时补齐旧集。对远端非保留标签，若满足 (R4)，划给 §2，否则按实际是否零目标，分别有 $q\ge X^{1/16} C$ 或 $q\ge X^{1/16}\min(A,(ABC)^{1/3})$。由 [PEEL §§1–2](PEEL.md) 同一个 48 阶矩界可处理这两类的并，每项都有 $Z_i^{\rm PEEL}\le22q X^{-1/16}$。新生成的坏事件并仍含原并，所有历史都用同一份。由 [MARKERS §4](MARKERS.md) 在原 schedule C 下分配的 $0.78,0.21899,0.001,0.00001$ 及其正部次加性，有总坏质量 $<0.9991$。旧集重放仍有 [RESERVE](RESERVE.md) 的同源表限制。本结论只使用未加权标签的 (R10) 假设；并不从真实交点改进推回原 T。

### 3.1 小窗如何检查

将 §2 的 (R4) 在小窗中当作**算术分类条件**，固定 $k=256$，不使用 GRH 估计。先按 [SMOOTH §5.4](SMOOTH.md) 取得 `.work/full4.bin`，再运行

```sh
timeout 300 python3 -I -B -S code/modulus.py .work/full4.bin
```

先检验 $256\le k<8000$ 的常数。在全部 94650316 个 $10^7<p\le4\cdot10^9$ 的标签上，有 3130 个 $A>X^{1/4}/Y$，再要求 $q<X^{1/16}\min(A,(ABC)^{1/3})$ 剩 760 个。用 (R1) 检验两类 $Z_i$，并与 (R2) 中用 $uv$ 替代 $[u,v]$ 的版本比较。下表为这 760 个的互斥分类与各类最小 $p$。这里不再按零目标放宽 top 条件，故后 3 行只是 (R9) 的上集。

|通过 (R4) 的类型|人数|$p$|$q$|$A$|$B$|$C$|所取 $m$|
|---|---:|---:|---:|---:|---:|---:|---:|
|两个，乘积已足|499|11893771|31|135|441|9|27|
|两个，需要 lcm|136|13774531|89|55|55|55|11|
|仅零目标|6|114908383|263|899|7101|1|87|
|仅非零目标|110|15018763|137|151|453|151|151|
|都未通过|9|29152579|107|499|499|499|499|

这些素数都已由实际前缀处理。比如最后一行，公共半指数自身就是大素数，两个底数的分裂条件不能提供另一个中间大小的 $m$。这说明即使已检验一个窗中的所有多数标签，也不能把剩余账单按其个数比例缩小。
