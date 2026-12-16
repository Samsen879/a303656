# 比例长度的幂块与多素数方向均方

## 1. 单幂塔（P-NTAIL-49 · PROVED，候选）

采用 [EFFECTIVE.md §1](EFFECTIVE.md) 的 $C_k(R),f_k(R)$，正奇整数 $R$ 与 3 互素。对任意整数 $A\ge287$，
$$
 \sum_{k>A}\frac{\omega(C_k(R))}{R3^k}\le
 \frac{250}{491}\left(\frac{453(\sqrt3+\sqrt2)}{128\sqrt{A-19}}+\frac1{2A^2}\right)
 <\frac{5.671}{\sqrt{A-19}}.                                  \tag{B1}
$$
右侧无大计算依赖。对 $R=1$，$\omega(C_k(1))$ 计全部原生 $Q_k^-$ 的不同素因子。左侧为全 round 3 的相应一阶余量。

**证明。** 令 $A_0=A,\ D_j=\lfloor(A_j-18)/2\rfloor,\ A_{j+1}=A_j+D_j$。对 $1\le d\le D_j$ 用 [SQUARE.md (S3)](SQUARE.md) 的 $x=-3,L=R3^{A_j},r_d=s_d=3^d,D_d=C_{A_j+d}(R)$。与 EFFECTIVE.md §2 的整除验证相同，3 部指数不同确保互素。$Z\le2\cdot3^{D_j}$，$1200\cdot512^2<3^{18}$，故 $L\ge1200(256Z)^2$。逐块有
$$
 \sum_{k=A_j+1}^{A_{j+1}}\frac{f_k(R)}k
 \le \frac{453}{128}\sqrt{\frac{D_j}{A_j(A_j+D_j)}}\le\frac{453}{128\sqrt{3A_j}} .
$$
第二步用 $2D_j\le A_j$。又 $A_j-19\ge(3/2)^j(A-19)$，故右侧合计至多
$(453/128)(\sqrt3+\sqrt2)/\sqrt{A-19}$。代入该文 (A5) 即得 (B1)，末项数字可用 $1/(2A^{3/2})<1/9000$。

**混合有限见证。** 前 $n$ 块沿用 EFFECTIVE.md §4 从 287 起的对数见证，以该文 (A6) 的 $227/128$ 计费。令 $U_n$ 为这些块的 $\sum f_k(R)/k$ 上界，$a_n$ 为最后一块末端。接上刚证的估计，得到
$$
 \sum_{k\ge288}\frac{\omega(C_k(R))}{R3^k}\le
 \frac{250}{491}\left(U_n+\frac{453(\sqrt3+\sqrt2)}{128\sqrt{a_n-19}}+\frac1{2\cdot287^2}\right).
$$

|$n$|$a_n$|质量上端点|$R=1$，再合入 $p>10^7$ 的第 1–20 层后的内部 (11) 上端点|
|---:|---:|---:|---:|
|17|232872|0.178883204383|0.042665615856|
|32|101521867|0.173302685960|0.040045108929|

最后一列按 $\tfrac43(\text{质量}+4/129140163)^2$ 向上取，使用 [TOWER_DATA.md](TOWER_DATA.md) 的精确前缀。未覆盖第 21–287 层，不能用末列与缺失段的内部费用直接相加。

## 2. 多素数全方向的同时估计（P-NTAIL-50 · PROVED，候选）

令 $D_p=[\operatorname{ord}_p9,\operatorname{ord}_p25]$，只用惰性素数 $p>3$。给定 $D>1$ 及 $d\mid D$，对 $D_p=D$ 的每个 $p$，记 $\theta_p(d)$ 为
$$
 \{(A,B)\bmod d:9^{(D/d)A}=25^{(D/d)B}\bmod p\} .
$$
由 [PROJECTIVE.md §1](PROJECTIVE.md) 同一循环群证明，它是由一个原始向量生成的阶 $d$ 循环子群。对 $d=1$ 只有一个方向。定义
$$
 P(D,d,\theta)=\prod_{\substack{p:D_p=D\\\theta_p(d)=\theta}}p,\qquad
 M(D,d,\theta)=\omega(P(D,d,\theta)) .
$$
所有乘积有限，因为 $p\mid9^D-1$。以下可把素数再任意筛掉。对每个整数 $m\ge2$，写 $\gamma=(1-1/m)/3$。置
$$
 W_m(D)=\max_{\substack{d\mid D\\ d\le D^\gamma}}
 \ d\sum_\theta\left(\frac{\log_3 P(D,d,\theta)}{D}\right)^2,\qquad
 V_m(D)=\max_{\substack{d\mid D\\d\le D^\gamma}}
 \ d\sum_\theta\left(\frac{M(D,d,\theta)}{D}\right)^2 .           \tag{B2}
$$
每个 $D$ 的两个最大值可以取不同 $d$。$V_m(D)\le W_m(D)/\log_3^2 D$，因为每个 $p$ 都大于 $D$。

**定理。** 设 $S$ 为任意 $s\ge1$ 个奇素数组成的集合。取整数 $K\ge(16ms)^2$。下式中各 $D$ 的全部素因子只须属于 $S$，每个幂指数允许为零。
$$
 \begin{aligned}
 \sum_{3^K\le D<3^{2K}} W_m(D)
 &\le C(m,s):=\left(\frac{167}{32}\right)^2\binom{(12m+1)s}{s},\\
 \sum_{D\ge3^K} V_m(D)&\le \frac{4 C(m,s)}{3K^2}.               \tag{B3}
 \end{aligned}
$$
尤其对固定 $S$，即使在每个 $D$ 分别选最坏的可用方向精度 $d$，所有同阶方向均方仍然有效可求和。与单独计一个可能方向的估计不同，$\theta$ 的和在这里包含每一个方向。

### 2.1 方向和阶一起进入同一个 Hasse 块

对第一式中每个 $D$ 选实现 $W_m(D)$ 的 $d=d(D)$。将 $D/d=\prod_{i=1}^s\ell_i^{e_i}$ 的指数向量按下列整数标签分组：
$$
 z_i=\left\lfloor\frac{6ms}{K}\log_3(\ell_i^{e_i})\right\rfloor,\qquad
 \sum_i z_i<12ms.
$$
标签个数至多 $\binom{(12m+1)s}{s}$，将非负整数和放宽至 $\le12ms$ 后用隔板计数。固定一组，令 $L$ 是所有 $D/d$ 的最大公因数。写
$$
 D=Ldr,\qquad r\le3^{K/(6m)}.
$$
这是因为在每一坐标中与最小值的差小于 $K/(6ms)$ 个对数单位。$L$ 与 $d,r$ 无须互素。

对各个非空 $(D,d,\theta)$ 取 $\theta$ 的一个原始生成元 $(A,B)\bmod d$。共同乘积 $P(D,d,\theta)$ 中的每个 $p$ 均有
$$
 9^{Ldr}=25^{Ldr}=1,\qquad 9^{Lr A}=25^{Lr B}\pmod p .
$$
以 $X=9^L,Y=25^L$ 作多项式求值。模 $dr$ 的指数格取子群 $\langle r(A,-B)\rangle$ 的陪集，类数为 $\mathcal N=dr^2$。正是 [SQUARE.md §3](SQUARE.md) 的方向系统，那里 $r,Q$ 分别取此处的 $d,r$。**此时有多个相同类数、不同方向的系统**。分别加 (S2)，共用同一个多项式。不同 $(D,d,\theta)$ 的乘积互素，因为每个 $D$ 只选了一个 $d$，每个 $p$ 又只有一个 $\theta$。因此各系统的模 $p^a$ 整除可以相乘。为避免误用 (S4) 的下标，写出这次对偶计数。取 $Z=\lceil\sqrt{\sum\mathcal N}\rceil$，空组直接略去。对任意非负单位向量 $\lambda_{D,\theta}$，给相应系统重数 $\lceil32Z\lambda_{D,\theta}/\sqrt{\mathcal N}\rceil$。行数 $\le561Z^2$、加权次数 $\le83Z$、系数一范数 $\le2^{386\cdot42Z}$ 的抽屉计算与 ANGULAR.md §2.1 相同，只用类数及平方和。若 $L\ge1200(42Z)^2$，替换后非零值的 $\log_3$ 至多 $167LZ$。各重数乘 $\log_3 P$ 的和不超过它。取 $\lambda$ 比例于 $\log_3 P/\sqrt{\mathcal N}$，得
$$
 \sum_{D,\theta}\frac{\log_3^2 P(D,d,\theta)}{L^2dr^2}
   =\sum_D d\sum_\theta\frac{\log_3^2P(D,d,\theta)}{D^2}
   \le(167/32)^2 .                                                 \tag{B4}
$$
这里按一个标签组计，同一阶内的方向已经在平方前分开。

### 2.2 阈值和求和

原始向量有 $d^2\prod_{\ell\mid d}(1-1/\ell^2)$ 个，每个方向有 $d\prod_{\ell\mid d}(1-1/\ell)$ 个原始生成元。因此方向个数是 $d\prod_{\ell\mid d}(1+1/\ell)\le d(4/3)^s$。全段不同 $D$ 不超过 $(2K+1)^s$ 个。由此
$$
 Z^2\le4\sum\mathcal N\le4(4K)^s\max_D d^2r^2 .
$$
另一方面每个 $D$ 都满足
$$
 \frac{L}{d^2r^2}=\frac D{d^3r^3}\ge D^{1/m}3^{-K/(2m)}\ge3^{K/(2m)} .
$$
当 $K\ge(16ms)^2$，有 $\log_3(4K)\le\sqrt K$（从 64 起用导数），$K/(2m)\ge8s\sqrt K\ge15+s\log_3(4K)$。因 $1200\cdot84^2<3^{15}$，刚好保证了 (B4) 所需阈值。合计全部标签得第一式。以 $2^j K$ 代入，除以 $(2^jK)^2$ 后对 $j\ge0$ 求和得第二式。

### 2.3 允许素数集合增长

以 $m=4$ 取 $d\le D^{1/4}$。令 $q_i$ 为第 $i$ 个奇素数。对 $K\ge2^{20}$，有
$$
 \sum_{\substack{D\ge3^K,\ D\ {\rm odd}\\
         P^+(D)=q_i,\ \ 2\cdot147^i\le\log_3D}}
       V_4(D)
 \le \frac{2(167/32)^2}{K}.                                      \tag{B5}
$$
求和中的 $i$ 由 $D$ 确定。对 $T=2^jK$，$3^T\le D<3^{2T}$ 中取 $s=\lfloor\log_{147}T\rfloor$，则 $i\le s$。$s\le2$ 时 $T\ge2^{20}$，$s\ge3$ 时 $147^s\ge(64s)^2$ 由归纳成立。再用 $s!\ge(s/e)^s$（积分 $\log x$）、$e<3$ 得 $\binom{49s}s\le147^s\le T$。按 (B3) 第一式，每一段贡献至多 $(167/32)^2/T$，得证。

## 3. 与真实零线、以及尚未控制的量之间的关系（P-NTAIL-50 续）

以任意相同 $D$ 的有限组素数为例。先取模 $d\mid D$ 的 $(A,B)$，均匀于原始向量，再均匀地取它们的模 $D$ lifts。即使 $d$ 与 $D/d$ 不互素，这仍给每个低位 $(D/d)^2$ 个 lift。零 target 若符号合格，模 $D$ 的整条线投到模 $d$ 后恰为 $\theta_p(d)$，每个线上点有 $D/d$ 个 lift。因此固定低位后命中比例为 $\mathbf1_{\theta_p(d)}d/D$。若先忽略符号、对全部素数用这条线，均匀原始低位上比例和的二阶矩**准确等于**
$$
 \frac{d}{\prod_{\ell\mid d}(1+1/\ell)}
      \sum_\theta\frac{M(D,d,\theta)^2}{D^2} .                   \tag{B6}
$$
理由是每个原始向量恰在一条方向上。对任意四类和全部固定零 targets 这是上界；非零 targets 另计。式 (B6) 只对上述分布断言，不把实际扭曲历史当作均匀分布。若该历史的低位密度比有上限，须另乘该上限。它也未规定一个能实现所有 $d$ 的公共 reveal 顺序。

**界线。** (B3) 给任何固定有限素数集合的完整同阶和，(B5) 还允许集合增长。没有给异阶之间的交叉项、$d>D^{1/4}$ 时的同样结论（(B3) 可换其它 $m$ 到 $1/3$ 以下）或全部非零目标的总费用。尤其不能把 (B3) 当作固定 $S$ 的原生一阶质量可求和。$s=2$ 时每个对数倍增段有至多 $(2K+1)^2$ 个 $D$，用 (B3) 第一个上界和 Cauchy 仅给该段 $\sum_{D}\omega(P(D,1,\theta))/D\le(2K+1)\sqrt{C(m,2)}/K$，在无穷多段上不能相加。原 T 也不用 (B6) 的方向信息。

## 4. 检验

从本目录运行。17 块只需 246138 位的 GMP 对数、实测约 0.30 秒。32 块的数值验证还须按 [EFFECTIVE.md §6](EFFECTIVE.md) 重放全长，不能从 17 块外推。

```sh
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/gap_cert.cpp -lgmpxx -lgmp -o .work/gap_cert
.work/gap_cert 287 77607 > .work/gap17.txt
python3 -I -B code/blocks.py .work/gap17.txt
```

程序对照 17 个见证的重算指纹、32 个块的参数和有理余项，另查所有 $(m,s)$ 取样常数。取 $p\le50000$，合并 $D$ 相同者，保留 $D\le500$ 或含至少两个 $p$ 的组。对其中每个 $d\mid D,\ d\le45$ 逐个原始向量核对 (B6)，共 356 组，62 组出现多个不同方向。$D\le150$ 时连同所有高位 lifts 也逐点核对。在 $m=4,s=2$ 的显式起点以上选 99 个样本，按整数幂比较划入 72 个标签，逐个核对 $L$、$r$ 和阈值估计。
