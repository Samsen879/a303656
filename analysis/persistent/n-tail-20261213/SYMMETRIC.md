# 只看两个阶的 gcd 与 lcm

## 1. 共享的目标消去大公因数一侧的额外费用（P-NTAIL-156 · PROVED）

采用 [MOMENT.md §1](MOMENT.md) 的 $D=[h,g], u=(h,g),q=P^+(D),L=q^{v_q(D)},r=D/L$，$s=D/u$。奇数 $m$ 定义
$$
       B(m)=\max\{i:i\mid m,\ i^2\le m,\ (i,m/i)=1\}.
$$
$\rho_r$ 是该文 §1 的乘积概率，$z_p(d)$ 是 (L3) 的**完整投影平方量**，$z_p$ 无括号才表示固定目标。任一惰性 $p>400000000$、任一 parity class 和任一固定 $z_p$，有
$$
 \boxed{\quad B(s)=1\quad\text{或}\quad
        (D>300001,\ u\ge s^2)
   \quad\Longrightarrow\quad
           \sum_{d\mid r}\rho_r(d)z_p(d)\le1 .\quad}             \tag{S1}
$$
前一个分支即 $s=1$ 或素数幂，也适用于所有惰性 $p>3$。这个 1 保留了 P-z0 的整条线。第二个分支不要求两个阶中的一个等于另一个的倍数。证明有意允许某个单独的投影超过 1。

### 1.1 任意两陪集上统一的交点数

令 $a\ge b$ 是两个乘法子群的大小，$N=ab=T^3$。两个任意指定陪集的非零和的命中数在 $p\ge2.1T^2$ 时至多为
$$
  c(T)T,\qquad
  c(T)=\begin{cases}3&T<66,\\2.13&66\le T<300,\\2.05&T\ge300 .\end{cases}       \tag{S2}
$$
$T\ge300$ 直接用 [TRIANGLE.md §1](TRIANGLE.md) 的大 $p$ 分支。$T<9$ 时 $b\le T^{3/2}\le3T$。中间两段沿用该证明三角形 $ja+lb\le2T^2$。只需处理 $b>cT$。分别用
$$
 (T_0,\alpha,c)=(9,0.42,3),(66,0.46,2.13),\qquad
 I=\lfloor\alpha T\rfloor,\quad M=\lceil(2T^2+I)/(cT)\rceil .
$$
记 $y=2/c+(1+\alpha/c)/T_0$。两组均有 $M/T\le y$，$(\alpha-1/T_0)(2-y)>y^2/2$，故 $I(2T-M)>M(M-1)/2$，约束数小于未知数。又 $2\alpha+\alpha/\sqrt{T_0}<1$，$I(2T^2/b+1)<a$，$I<b$ 且 $2T^2+I<p$。因此同一最小 $j$ 组在 $1-x$ 的幂基下是非零的、支持大小小于 $a$，Vandermonde 排除了恒零解。$M<p$ 且次数小于 $cTM$，得 (S2)。

所有 $p$ 另有命中数 $<N/p+\sqrt p$，见 [PINNED.md §3](PINNED.md) 方差恒等式。函数 $N/x+\sqrt x$ 在任一正闭区间上最大值取在端点，因为导数的符号即 $x^{3/2}-2N$ 的符号。在 $2.1T^2$ 端得到 $<(10/21+1.45)T<2.05T$。

### 1.2 归一化

若 $z_p=0$，所有 $z_p(d)$ 同为 1 或同为 0，见 (L3)。以下取 $z_p\ne0$。设 $K$ 为完整命中数，$K_d$ 是模 $d$ 子陪集对上的最大命中数，$v=(u,d)$。按 (L3)
$$
 z_p(d)\le\frac v{u^2}\min\{K K_d,\ K+Du/(dv)\},
 \qquad v K_d\le\min(h,g)\le u B(s).                              \tag{S3}
$$
第二个费用来自全部子群陪集上的解对恒等式，丢去负项。$B(s)=1$ 时 $K\le u$ 即证。现在 $s\ge15,\ u\ge s^2,\ D>300001$。

写 $T=(Du)^{1/3},\ X=T/u=(s/u)^{1/3}$。$T>300$ 因为 $300001\cdot15^2>300^3$，且 $X^9=s^3/u^3\le1/D$，所以 $X<0.247$。本段的两个常数为
$$
                        a_*=0.582,\qquad b_*=1.194 .
$$
有 $K/u\le a_*$。确实，$p\ge2.1T^2$ 时上界是 $2.05X$。否则 $T>13800$，在 $[2D,2.1T^2]$ 用端点界，另一个端点给 $1/2+\sqrt{2s/u}$。$s\ge300$ 时用 $u\ge s^2$，$s<300$ 时用 $u^2=T^3/s>13800^3/300>93000^2$，两者均足够。

若 $d\le s$，记 $T_d=T/(dv)^{1/3}$。有
$$
 T_d\ge(u^2/s)^{1/3}\ge\max(s,D^{2/3}/s)>66,\qquad
 vT_d/u=(s v^2/(d u))^{1/3}\le(d/s)^{1/3}.
$$
若 $T_d<300$，则 $s<300$ 且 $T^3<300^3s^2\le300^5<13800^3$，故完整命中仍可用 $K/u\le2.05X$。这样在所有 $d\le s$ 都有
$$
 (K/u)c(T_d)\le\max(2.05\cdot0.582,\,2.05\cdot0.247\cdot2.13)<b_* .
$$
当 $p<2.1T_d^2$，还可以直接用
$v K_d/u\le1/(2d)+1.45(d/s)^{1/3}$，因为子陪集大小的积是 $Du/(dv)$ 且 $p>2D$。综合 (S3)，得到
$$
 z_p(d)\le Z(d)=
 \begin{cases}
 \max\{b_*(d/s)^{1/3},\ a_*(1/(2d)+1.45(d/s)^{1/3})\}&d\le s,\\
 a_*\min(1,d/s^2)+s/d &d>s .
 \end{cases}                                                       \tag{S4}
$$

### 1.3 用约数的分散性收回常数

$d>s$ 意味着 $d\ge s+2$。第二个式子在 $[s+2,s^2]$ 上凸，此后下降。两个端点均小于 1，因为 $a_*(17/15)^2<2$ 且 $a_*+1/15<0.7$。从 $7s/4$ 起同理至多 $0.7$。第一式中第二支在 $d=1$ 时小于 $0.7$，在 $d\ge3$ 时小于 1。直接立方比较可得
$$
 \begin{array}{ll}
 Z(d)\le b_*,\qquad Z(d)>1\ \Longrightarrow\ 7s/12<d\le s,\\
 d\le s/3\ \Longrightarrow\ Z(d)\le0.829,\qquad
 d\le s/5\ \Longrightarrow\ Z(d)\le0.7 .
 \end{array}
$$
若 $\ell\ge5$ 整除 $r$，条件于 $\rho_r$ 中其它所有素数的指数。剩下的约数列相邻比为 $\ell$。若有一个 $Z(d)>1$，同列较小者均至多 $s/5$，较大者均大于 $7s/4$。这个特殊位置的条件概率至多 $\ell/(2\ell-1)\le5/9$，故条件平均至多 $(5b_*+4\cdot0.7)/9<1$。若 $r=3^e$（含 $e=0$），特殊位置 $d>7s/12\ge8.75$ 迫使 $e\ge2$，概率至多 $3/(2e+3)\le3/7$。其余位置至多 $0.829$，平均至多 $(3b_*+4\cdot0.829)/7<1$。没有特殊位置则直接得证。

### 1.4 检验和适用范围

本目录 `python3 -I -B -S code/symmetric_lemma.py` 用有理数核对所有阈值、两组 $I,M$，另检验 400 组形式 $(D,u)$ 的 3055 个投影，其中 181 个 (S4) 的右端大于 1。形式样本只用于测试。对 $p\le400$ 的真实惰性素数、四类和所有非空投影，用完整点集核对 (S3) 及下文的对称上界，共 110 个零投影、53930 个非零投影，1973264 个点次。这些小素数只检验通用引理，未对它们套用四亿的起点。

由 [COMPRESS.md §6](COMPRESS.md) 的完整有限表，$p>400000000,\ D\le300001$ 只有六项，$s$ 分别为 $9,5,1,1,1,1$。因此在本题的真实面板上，(S1) 的第二分支也可不检查 $D>300001$，前提是用这项有限计算。下文公式仍保留此检查。

## 2. 一个只看对称阶参数的尾部条件（P-NTAIL-157 · CONDITIONAL）

### 2.1 数论输入

令 $Y=400000000$。每个奇 $D>1$ 和 $u\mid D$ 定义
$$
 c(D,u)=\#\{p>Y\text{ 惰性素数}:\ [\operatorname{ord}_p9,\operatorname{ord}_p25]=D,\
                       (\operatorname{ord}_p9,\operatorname{ord}_p25)=u\}.
$$
只需 $G(D)=\gcd(9^D-1,25^D-1)$ 的一元原生部分 $J_D(Y)$，即 [HEIGHT.md §2](HEIGHT.md) 的饱和删因子结果。每个 $p^a\Vert J_D(Y)$ 对应唯一共同阶 $D$，且 $p\nmid D$。对 $\ell^e\Vert D$ 和 $0\le i<e$，用
$$
    \gcd\left(J_D(Y), (9^{D/\ell^{e-i}}-1)(25^{D/\ell^{e-i}}-1)\right).       \tag{S5}
$$
这给出 $v_\ell(u)\le i$ 的**全部素数幂**。确实，任一底数 $t=9,25$ 在模 $p^a$ 的阶均与模 $p$ 的阶相同。前者除以后者是 $p$ 幂（也可由二项式逐级升幂），又整除 $D$，故商为 1。于是两个因子至少有一个含 $p^a$ 当且仅当两阶的 $\ell$ 指数至少有一个不超过 $i$。递增地分割当前尚未取走的部分，最后的余数给指数 $e$。对各 $\ell$ 依次做，得到记为 $J_{D,u}$ 的互素因子。每步都没有分辨哪一轴取到较小指数。$c(D,u)$ 恰为 $J_{D,u}$ 的不同惰性素因子数。

**免分解输入。** 可以取 $c^+(D,u)=j_Y(D,J_{D,u})$，这里 $j$ 是 [HEIGHT.md (H2)](HEIGHT.md) 的升序候选乘积界（不排除任何符号）。该上界只要整数乘除、gcd、模 4 和比较。所有因子为 $1\bmod2D$，惰性相当于乘数为奇数。若实际不同惰性素因子数为正且奇偶性与 $J_{D,u}\bmod4$ 指示的不符，需要至少一个重复惰性因子，所以 (H2) 的重复补款也适用。

### 2.2 费用

对 $d\mid r$，置
$$
 v=(u,d),\quad A=D/d,\quad b=u/v,\quad t=B(A/b),\quad
 x=bt,\quad y=A/t,\quad P=\max(Y,2D+1),\quad U=\lceil(Ab)^{1/3}\rceil.
$$
$A/b=s v/d$ 是 $s$ 的约数。令
$$
 \begin{split}
 c_0&=\begin{cases}3&Ab<300^3,\\41/20&Ab\ge300^3,\end{cases}\\
 K_d&=\min\left\{x,\ \max\left(\lfloor c_0 U\rfloor,\
 \mathbf1_{10P\le21U^2}\left(\lfloor Ab/P\rfloor+\lceil\sqrt P\rceil\right)\right)\right\},
 \qquad K=K_1 .
 \end{split}
$$
这里 $K,K_d$ 从本节开始表示上界。定义
$$
 \mathcal A(D,u)^2=\max\left\{1,\
     \sum_{d\mid r}\rho_r(d)\frac{v}{u^2}
       \min\left(K^2,K K_d,K+(x-1)(y-1)-(b-1)\right)\right\}.      \tag{S6}
$$
落在 (S1) 时直接置 $\mathcal A=1$。取正平方根。令 $\kappa_q,C_q,J(r),W_D$ 如 [MOMENT.md §1](MOMENT.md)，其中 $q\le31$ 用 $\delta_q=1/4$，$q>31$ 用 $1/5$。在 $3,5$–$31,37$–$97,101$–$997,1009$–$9973,>9973$ 六个 top 段，$b_q$ 依次为 $128,16,3,7/4,5/4,17/16$。

**唯一新增假设 $S_{\rm sym}$ 逐字为**　对每个整数 $M\ge1$，
$$
 \boxed{\qquad
    \sum_{\substack{1<D\le M\\ D\ {\rm odd}}} b_q W_D
              \left(\sum_{u\mid D}\mathcal A(D,u)c(D,u)\right)^2
          \le 29/125 . \qquad}                                   \tag{S7}
$$
**可替换的独立假设 $S_{\rm sym}^+$** 为 (S7) 中所有范围和常数不变，将每个 $c(D,u)$ 换为按 (S5)、(H2) 计算的 $c^+(D,u)$。两个假设的真值均未定。任一个都推出 **(N)**。与 (Y3) 不同，此处不推出原价 T。不需要比较两个不同 $D$ 的因子，不需要把每个 $D$ 的素因子计数放到互异的序号上，也不需要给定两阶方向。

### 2.3 证明

真实子陪集大小 $X=h/(h,d),Z=g/(g,d)$ 满足 $[X,Z]=A,(X,Z)=b$，所以 $X/b,Z/b$ 是 $A/b$ 互素的两个因子。于是 $\min(X,Z)\le x$，$XZ=xy$ 且 $X+Z\ge x+y$。由 (S2) 和 §1.1 的端点估计，$K_d$ 上界任一子陪集对的非零和解数。具体地，在小 $p$ 分支，只要该分支非空便有 $10P\le21U^2$，在 $P$ 端向外取整上界，在另一端用 $2.05U$。按 [MOMENT.md (L3)](MOMENT.md) 的全陪集有序解对恒等式，$(X-1)(Z-1)\le(x-1)(y-1)$，故 (S6) 控制所有非零固定目标的加权投影平方量。零目标用 1，(S1) 的直接置值已另证。

还可直接用
$$
        \mathcal A(D,u)^2\le\max(1,K B(s)/u)=:\mathcal R(D,u)^2.    \tag{S8}
$$
因为 $A/b\mid s$，任一互素分拆可将已有素数幂补全、其余素数幂全放在任一边，两边均不减。所以 $B(A/b)\le B(s)$，得 $vK_d\le u B(s)$。直接置值的情形亦然。

对任一有限面板补齐 $p\le Y$，任意指定全部目标。用 [MOMENT.md (L4)](MOMENT.md) 的证明，将其中最后一步的 $\rho_r$ 均方上界换成 $\mathcal A^2$。这一步没有比较 (L1) 和 (S6) 两个不同上界的大小。取权 $t_p=\mathbf1_{p>Y}$，得到后段实际并集范数平方按 $b_q\kappa_q$ 求和不超过 (S7)，因为可取 $M$ 容纳整份后段。先前分布仍由全部先前新旧目标确定。用 [AXIS.md (A12)、§4](AXIS.md) 已核四亿前段，二阶总费用
$$
                <0.767954886970683+29/125<1 .
$$
按 R01/S1 §§2–5 一份共同避点即得。用 $c^+$ 时由非负性保持。

## 3. 费用与反例（P-NTAIL-158 · FINITE COMPUTATION）

用 [SHAPES.md §3](SHAPES.md) 的同一筛结果，取 $400000000<p\le2000000000$ 的全部 38443908 个惰性素数。这里按素数窗算 (S7) 非负子和，没有把窗外同一 $D$ 的计数并入。共有 38357033 个不同 $D$，86859 个有多项，重数至多 3。$B(s)=1$ 有 36584156 项，不在此列而满足 (S1) 第二分支有 1791061 项。$\mathcal R>1$ 有 1832059 项，$\mathcal A>1$ 只有 7993 项。

下表均已乘 $b_q$，上端点向上取到 $10^{-15}$。平价列只作下界参照，不能据此省去 (S6)。

|top|均取 1|(S6)|(S8)|
|---|---:|---:|---:|
|3|0|0|0|
|5–31|0.006109748658885|0.007276519812948|0.064328065491074|
|37–97|0.007784094484964|0.008279517688266|0.040682860409564|
|101–997|0.013808651490467|0.020561849738397|0.380764322290734|
|1009–9973|0.002569061622362|0.002647321480977|0.005448953057809|
|>9973|0.000260757442010|0.000266365344744|0.000365490903161|

合计的精细区间依次为
$$
 \begin{aligned}
 & [0.030532313696604903,0.030532313698685642],\\
 & [0.039031574063247451,0.039031574065329536],\\
 & [0.491589692150218947,0.491589692152340109].
 \end{aligned}
$$
**所以 (S7) 若一律改用 (S8) 已被真实素数否定。** 分项 $\mathcal A=1$ 的已证情形应保留，不能据此否定所有不采用约数加权的公式。

**误差与核对。** `code/symmetric.cpp` 复用 `moment4.cpp` 的筛、$C_qJ(r)$ 乘积外向取整（$2^{48}$）、有校正的整根及溢出检查。$\rho_r$ 用共同分母 $\prod_{\ell^e\Vert r}((e+1)(\ell-1)+1)$，递归中权重乘积不超过该分母。命中上界用 uint64 及 uint128，$A b\le D^2\le10^{18}$，$K,K_d\le D$，$v K K_d\le u D$。同一 $D$ 统一 $P$。$\mathcal A,\mathcal R$ 的正平方根用 GMP 在 $2^{40}$ 网格取整，同向加和、平方后逐 $D$ 向外到 $2^{64}$ 再累加。大窗 31.0438 s，124160 KiB。`symmetric_scan.cpp` 是最初的浮点筛查，其中大 $q$ 素数乘积只作近似，未用于上表。

Python 另筛五窗，依次 20、131、310、2244、366 个惰性素数，用 fibrekit 准确阶、$2^{88}$ 乘积与根号区间、有理数 (S6) 从头算六段，核对 C++ 全部区间。小窗 $Y$ 改成窗口下端，并禁用 (S1) 的大公因数第二分支。对 $D\le501$ 的全部奇 $D>1$ 从头算 (S5)，对 $D\le300001$ 的全部非单位收据用 (S5) 与分轴 signed gcd 核对。$Y=10^7,4\cdot10^8$ 时分别有 345、6 个真实不同惰性因子，免分解上界逐格相等。完整性依赖 [COMPRESS.md §6](COMPRESS.md) 两窗生成步骤，不以重读非空行代替。

**重放。** 在本目录，需 C++17、GMP 和 Python 3 标准库。二进制输入生成命令和 SHA-256 见 SHAPES.md §§3.2–3.3。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -O3 -Wall -Wextra -std=c++17 code/raydata.cpp -o .work/raydata
g++ -O3 -Wall -Wextra -std=c++17 code/symmetric.cpp -lgmpxx -lgmp -o .work/symmetric
python3 -I -B -S code/symmetric_lemma.py
python3 -I -B -S code/symmetric.py test .work/raydata .work/symmetric
timeout 600 .work/symmetric .work/rays2b.bin 400000000 2000000000 > .work/symmetric.txt
cmp .work/symmetric.txt code/receipts/symmetric.txt
python3 -I -B -S code/symmetric.py read .work/symmetric.txt
```
