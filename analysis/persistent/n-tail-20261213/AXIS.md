# 一维阶重数的加权均方

## 1. 只合并阶相同的项（P-NTAIL-45 · PROVED，候选）

这里给 (N) 的一条充分途径，数值及单一的未证算术假设见 §§3–4。与 (H4)、(S8) 不同，输入中**两个不同的阶之间没有乘积、共同约数行或交叉项**。只需对 $i=3,5$ 各自的原生素因子计数作平方。一个素数的权重用到另一个底数在同一素数处的阶。全篇改用 [EXCESS.md (X1)](EXCESS.md) 的 schedule，保留按素数递增揭示完整 primary 块。

记 $h_{p,3}=h_p=\operatorname{ord}_p9,\ h_{p,5}=g_p=\operatorname{ord}_p25,\ H_p=\max(h_p,g_p)$，$D_p=[h_p,g_p]=r_p L_p$，$q=P^+(D_p)$，$L_p=q^{v_q(D_p)}$。对每个奇素数 $\ell$，
$$
 \delta_\ell=\begin{cases}1/4&\ell\le31\\1/5&\ell>31,\end{cases}
 \quad \kappa_\ell=\frac1{4\delta_\ell(1-\delta_\ell)},\qquad
 I(d)=\prod_{\ell\mid d}(1-\delta_\ell)^{-1}.                 \tag{A1}
$$

取一个有限面板 $V$。每个素数可选非负分配 $\alpha_{p,3}+\alpha_{p,5}=1$，约定 $q\nmid h_{p,i}$ 时 $\alpha_{p,i}=0$。另选对每个 parity 及 target 都成立的**全环面**命中数上界 $K_p$，即全域质量至多 $w_p=K_p/(h_p g_p)$。本篇具体检验以下两套，均只需整数运算。

* **I，按完整 top 幂选一轴。** 取 $K_p=\min(h_p,g_p)$。在 $L_p\mid h_{p,i}$ 的轴中取阶较长的一条，给权 1。两者相等时各给 $1/2$。
* **II，按 top 素数均分。** 在所有 $q\mid h_{p,i}$ 的轴中均分权重，不要求本轴含完整 top 幂。取
$$
 K_p=\max\left(\gcd(h_p,g_p),\
       \min\left(h_p,g_p,\left\lfloor\frac{h_pg_p}{p}\right\rfloor
                                        +\lceil\sqrt p\rceil\right)\right). \tag{A2}
$$

对一条轴及一个奇阶 $n>1$，写 $q=P^+(n)$，$n=mq^a,\ q\nmid m$。定义实际计数
$$
 U_i(n;V)=\sum_{\substack{p\in V\\ h_{p,i}=n,\ P^+(D_p)=q}}
 \alpha_{p,i}\frac{I(r_p)}{I(m)}\sqrt{\frac{K_p}{h_{p,j}}},
 \qquad \{i,j\}=\{3,5\}.                                     \tag{A3}
$$
若不截断 $p$ 的上端，固定 $i,n$ 后仍只有有限项。只须对 $\Phi_n(i^2)$ 取不同惰性因子 $p\nmid n$，在每个这样的 $p$ 上计算另一阶并筛选。准确性见 [ENERGY.md (E1)](ENERGY.md) 的无重根证明。一个 $p$ 只有两条轴都含 $q$ 时才可贡献于两个计数，不在同一轴重复。

只由阶下标确定的函数为
$$
 C_q=\prod_{3\le \ell<q}\left(1+\frac{I(\ell)}{\ell-1}\right),\qquad
 J(m)=\prod_{\ell^e\Vert m}
 \frac{I(\ell)((e+1)(\ell-1)+1)}{\ell-1+I(\ell)} .             \tag{A4}
$$
均为素数乘积。定义单轮非负量
$$
 T_q(V)=\frac{2\kappa_q C_q}{q-1}
 \sum_{\substack{n>1\ \rm odd\\ P^+(n)=q}}
 \frac{J(n/q^{v_q(n)})}{n}\big(U_3(n;V)^2+U_5(n;V)^2\big).       \tag{A5}
$$

**定理。** 用 (A1) 的真实 distortion，并给任意面板补任意多其它惰性素数。任取一个 parity class 和任意所有固定 targets，记 $\alpha_{V,q}$ 为当轮 $V$ 内事件在给定低位后的实际并集比例。若 $P_{q^-}$ 为用新旧全体 targets 所得的先前分布，则
$$
     \kappa_q\|\alpha_{V,q}\|^2_{L^2(P_{q^-})}\le T_q(V).       \tag{A6}
$$
这里 $\alpha_{p,i}$ 是算术分配系数，与 $\alpha_{V,q}$ 不同。定理不声称控制原 schedule C 的 (9) 纯算术费用。

## 2. 证明

**命中数。** 第一套来自逐行、逐列至多一解。第二套中 $z_p=0$ 时两陪集相交至多 $\gcd(h_p,g_p)$ 点，因为非空交为交子群的陪集。非零时缩放为两项和 1，直接用 [PINNED.md §3 (R2)](PINNED.md) 的方差证明，那里 $a_0=h_p,b_0=g_p$。具体地所有两陪集命中数 $N$ 的均值 $<h_p g_p/p$，离均差平方和 $<p$，故整数 $N\le\lfloor h_p g_p/p\rfloor+\lceil\sqrt p\rceil$。这验证 (A2)，保留了全零整线。没有对每个低位使用 (A2)。

**先在一条轴内。** 固定一个 $q$ 和一条轴 $i$。对该轴有正分配的 $p,t$，记 $h_{p,i}=m q^a,\ h_{t,i}=m' q^{a'}$，$u=\gcd(m,m')$。在 Haar 下按 R01/S1 (7) 条件在**两轴的共同低位**。这时 $p$ 在轴 $i$ 的所有 $h_{p,i}/u$ 个 lift 等概率，另一轴固定后至多一解，故条件比例至多 $u/h_{p,i}$，另端同理。剩余的低位 lift 在给定共同余数后独立，由 CRT 计数；本轮 $\tau$ 是高位比例函数。因而
$$
 \mathbb E_\mu[\tau_p\tau_t]\le
 \min(w_p u/h_{t,i},w_t u/h_{p,i})\le
 u\sqrt{\frac{w_p w_t}{h_{p,i}h_{t,i}}}.
$$
当 $p=t$ 时条件于全部低位，右侧为 $w_p/q^a$，仍成立，即使 $q^a<L_p$。由 R01/S1 (4)，对实际 $P_{q^-}$ 的期望还要乘 $I([r_p,r_t])$。$u\mid\gcd(r_p,r_t)$，故
$$
 I([r_p,r_t])\le\frac{I(r_p)I(r_t)}{I(u)}
  = I([m,m'])\frac{I(r_p)}{I(m)}\frac{I(r_t)}{I(m')}.
$$
现在乘 $\alpha_{p,i}\alpha_{t,i}$，用 $\sqrt{h_{p,i}w_p}=\sqrt{K_p/h_{p,j}}$ 和 $u/(mm')=1/[m,m']$。对所有有序项求和，得到
$$
 \left\|\sum_{p:\mathrm{top}=q}\alpha_{p,i}\tau_p\right\|^2_{L^2(P_{q^-})}
 \le \sum_{m,m'\in\mathcal R_q}
 \frac{I([m,m'])}{[m,m']} V_i(m)V_i(m'),\qquad
 V_i(m)=\sum_{a\ge1}\frac{U_i(mq^a;V)}{q^a}.                   \tag{A7}
$$
左侧只对 $p\in V$ 求和，$\mathcal R_q$ 为奇且无 $\ge q$ 素因子的正整数集。

**去掉不同阶的乘积。** (A7) 核的 $m$ 行和恰为 $C_q J(m)/m$。确实，$\ell\nmid m$ 时局部和为 $1+I(\ell)/(\ell-1)$，$\ell^e\Vert m$ 时为 $I(\ell)\ell^{-e}(e+1+1/(\ell-1))$。用 $2xy\le x^2+y^2$ 及对称性，(A7) 至多
$$
 C_q\sum_{m\in\mathcal R_q} \frac{J(m)}m V_i(m)^2,\qquad
 V_i(m)^2\le\frac1{q-1}\sum_{a\ge1}\frac{U_i(mq^a;V)^2}{q^a} . \tag{A8}
$$
后一式为 Cauchy。$q$ 必须整除每条获分配的轴，否则从 $a=0$ 开始，分母会失去一个 $q$ 因子。

最后 $\alpha_{V,q}\le\sum_{i=3,5}\sum_{p\in V:\mathrm{top}=q}\alpha_{p,i}\tau_p$。**在同一个真实概率**下用 $(x+y)^2\le2x^2+2y^2$ 合并，两方向交叉都已计入。由 (A7)–(A8) 得 (A6)。没有对两条轴分开选择 targets。

**可保留的更弱输入。** 若不愿将深 top 幂的代价乘 $q^a/(q-1)$，可把 (A5) 替为
$$
 T_q^{\rm ray}=2\kappa_q C_q\sum_{m\in\mathcal R_q}
 \frac{J(m)}m\big(V_3(m)^2+V_5(m)^2\big)\le T_q .              \tag{A9}
$$
即仅合并 $q$ 外部分相同的阶。由 (A8) 第一步，(A6) 仍成立。特别在 $q=3$，只剩 $m=1$，这里仍可利用 P-NTAIL-02 的跨层一阶可求和性。在 $q=3$ 时 $D_p=H_p=3^k$；套 I 只给满阶轴分配，$V_3(1)+V_5(1)=\sum 1/H_p$。套 II 如向更短轴分配，不能沿用这个等式。可逐轮使用不同分配。

## 3. 只需一个分布命题（P-NTAIL-46 · CONDITIONAL）

设 $Y=400000000$。取 $q$ 的 6 个不交区间 $J$，以及以下有理常数。

|$J$|3|5–31|37–97|101–997|1009–9973|$>9973$|
|---|---:|---:|---:|---:|---:|---:|
|$\beta_J$|0.533851|0.573623|0.203493|0.157940|0.040397|0.008594|
|$b_J$|128|16|3|7/4|5/4|17/16|

$\beta_J$ 为 $p\le Y$ 时 (A1) 下各段的**范数**上界，来源和四类数值见 §4。$b_J$ 只用来合并分段。给定 (A3) 中的分配与整数 $K_p$，写 $V_\infty=\{p>Y:\ p\text{ 为惰性素数}\}$，按各 $n$ 的有限原生计数定义
$$
 \mathcal M=\sum_{\substack{n>1\\ n\ \rm odd}}
 \frac{2 b_{[q]}\kappa_q C_q J(m)}{(q-1)n}
 \big(U_3(n;V_\infty)^2+U_5(n;V_\infty)^2\big),\qquad
 q=P^+(n),\quad m=n/q^{v_q(n)} .                            \tag{A10}
$$
这里 $b_{[q]}$ 表示按 $q$ 所在区间查表。不同 $n$ 各贡献一个非负数，没有无穷级数的有符号重排。

**唯一新增假设 $S_{\rm axis}$ 逐字。** 对 $Y=400000000$，用 §1 套 II 的分配与 (A2)，(A3) 中计 $p>Y$ 的全部惰性素数，(A4)、(A10) 的数值满足
$$                  \mathcal M\le29/125=0.232.                  \tag{A11} $$
等价地，只需每个 $n\le M$ 的有限部分和都不超过右端。该版本不设 $p$ 的上限，每个 $n$ 可由单个底数的原生整数求取对应素因子，再查另一个阶。**这里没有假定不同阶的统计独立性**。它是准确写出的分布输入，未经证明，未作为已有标准猜想引用。

**结论。** $S_{\rm axis}$ 推出 (N)。取任意有限面板，补齐 $p\le Y$ 的全部惰性素数并任意固定缺失 targets，后段记为 $V$。在区间 $J$ 各轮的 $L^2(P_{q^-})$ 上用权 $\kappa_q$ 作直和。由 (A6) 与 (A10) 的非负性，后段真实范数平方至多 $y_J^2=\sum_{q\in J}T_q(V)$，且 $\sum_J b_J y_J^2\le\mathcal M$。前段每一轮的概率分布也使用全部先前新旧 targets。对真实并集先用逐点上界，再取三角不等式。R01/S1 §§2–5 的总二阶费用满足
$$
 \sum_q\kappa_q\|\alpha_q\|_2^2
 \le\sum_J(\beta_J+y_J)^2
 \le\sum_J\frac{b_J}{b_J-1}\beta_J^2+\mathcal M
 <0.767954886970683+0.232<1.                                  \tag{A12}
$$
第二步为 $(\beta+y)^2\le b\beta^2/(b-1)+b y^2$，等价于 $(\beta-(b-1)y)^2\ge0$。于是共同避点存在，投回所给面板即得。该步骤没有在实际扭曲概率下使用任何低位独立性。

**两种可直接替换的独立输入。** 每一种均只需一个假设，均未证明。其一是「对 $Y=400000000$，用 §1 套 I 的分配与 $K_p=\min(h_p,g_p)$，(A3) 中计 $p>Y$ 的全部惰性素数，(A4)、(A10) 的数值满足 $\mathcal M\le29/125$」。其二是「对 $Y=400000000$，取全部 $p>Y$ 的惰性素数，$q=3$ 用套 I，$q>3$ 用套 II，按 (A3)、(A7)、(A9) 计有 $\sum_J b_J\sum_{q\in J}T_q^{\rm ray}\le29/125$」。前者省去 (A2)，后者在 $q$ 外部分固定时保留不同幂层的精细计价。证明同 (A12)。若给定一个展开式的数值试验，只能就同一假设下的子和作判断，不能把套 II 的数值直接移给套 I。

## 4. 有限检查和前缀接合（P-NTAIL-47 · FINITE COMPUTATION）

**前段范数。** 对 $O$（至 $10^7$），用 [EXCESS.md §4](EXCESS.md) 的 $o_q$ 及 $o_J$，对 $A=(10^7,Y]$ 用其 $a_J$，不加该文的 $U$。$q\le997$ 从 P-NTAIL-04 重放的 `refined_cap.json` 取未归一化 `psi` 的 `quarter`、`split` 两栏逐类取小，乘**当前** $\kappa_q$；(A1) 的先前 inflation 逐支撑不增加。$q>997$ 对旧集改用 `whole10.txt`，$A$ 全段用 `ex400.txt`。这两个表均以 (A1) 重新乘 inflation 和 $\kappa_q$。旧集和 $A$ 只用 $\sqrt{o_J}+\sqrt{a_J}$ 作上界，$o_J=\sum_{q\in J}o_q$ 用于 $q\le997$。四类上端点如下。

|$c$|3|5–31|37–97|101–997|1009–9973|$>9973$|
|---|---:|---:|---:|---:|---:|---:|
|00|0.340758164|0.431789160|0.167877613|0.140923700|0.040396334|0.008593131|
|01|0.476098008|0.542049426|0.202422448|0.157939175|0.040396334|0.008593131|
|10|0.533850308|0.573622029|0.203276895|0.157223543|0.040396334|0.008593131|
|11|0.398510464|0.521317998|0.203492869|0.155377482|0.040396334|0.008593131|

各列最大值并非都由同一类取得，已逐列取上。$\beta_J$ 的精度足以验证 (A12) 的严格性。

**新窗口。** 从 $Y$ 开区间到 $2000000000$ 闭区间的全部 38443908 个惰性素数，8339844 个非空 top。两套方法均用准确阶，按 (A3) 合计后再平方。表中给出 $\sum_{q\in J}T_q$ 的向上端点，未乘 $b_J$。

|$J$|套 I|套 II|
|---|---:|---:|
|3|0|0|
|5–31|0.001462088132241|0.000371870486963|
|37–97|0.007691227459889|0.002433045501592|
|101–997|0.018435401110882|0.007420590466207|
|1009–9973|0.003968430002150|0.001935350210711|
|$>9973$|0.000436420508066|0.000232487970693|

套 I 有 38327472 个不同 $n$，其中 116385 个由多于一个素数给出，最大重数 3。套 II 有 13913560 个素数在两个不同阶上分别计半份，得到 52357468 行，其中 51463660 个不同 $n$，880838 个多行，最大重数 5。两套中 24514589 个 $h=g$ 的素数都只存一行，向两轴各加半份。

设 $\mathcal M_*$ 只对这个窗口内的素数按 (A10) 计。直接以整数桶求和得
$$
 \begin{aligned}
 0.084153278721141&<\mathcal M_{*,{\rm I}}<0.084153278732059,\\
 0.028901303831002&<\mathcal M_{*,{\rm II}}<0.028901303844288 .
 \end{aligned}
$$
套 II 用 (A12) 第一次不等式，全部 $p\le2000000000$ 的二阶费用上界 $<0.767719400208465$。因此这个有限范围确有共同避点。**不能**用 $0.232-\mathcal M_*$ 作为新窗后假设，因为同阶内还有交叉项。这次检查是按 $p$ 截断，并未检尽每个较小 $n$ 的全部原生因子。

**格点。** `anchor.cpp` 从 `exterior.cpp` 复用筛和阶逐因子删除。用 $(q,n)$ 排序，每个 $n$ 的 $q$ 唯一。套 I 根号是 $\sqrt{n/H_p}$，套 II 为 $\sqrt{K_p/h_{p,j}}$。先对根号、再对乘有理权后的 (A3) 原子取 $2^{-44}$ 两端点，按同 $i,n$ 用整数相加。求两轴平方和后向外到 $2^{-54}$。递推 $C_q$ 及 $C_q J(m)/m$ 在每个局部因子向外到 $2^{-48}$。最后对每个 $n$ 乘 $2\kappa_q/((q-1)q^a)$ 后取 $2^{-62}$ 两端点，因 $54+48-62=40$，尾部除数中有 $2^{40}$。所有非负取整均单调。

上限 $2\cdot10^9$，$D\le10^9$，$q^a\le n\le D$。$2^{88} K_p$ 及平方根后的核验乘积均小于 $2^{119}$，$hg<2^{60}$。不同素因子数至多 10，分配的分子至多 $5^{10}$，分母至多 $2\cdot4^{10}$。$C_q 2^{48}$ 检查小于 $2^{60}$，递推时单步的附加量至多此前的量，故在检查前也不会溢出。局部校正乘数的分子小于 $2^{39}$，相乘用 128 位。最终除数至多 $2\cdot4\cdot10^{18}\cdot 2^{40}<2^{104}$。平方和、各关键乘法、64 位聚合与转换都有检查。平方根的初猜不定端点，最后只以整数比较为准。

## 5. 重放

从本目录按 RESERVE.md §2 生成 `.work/old`，按 EXCESS.md §6 与 HEIGHT.md §4 生成或核对两个前缀表。再运行

```sh
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra code/anchor.cpp -o .work/anchor
timeout 1300 .work/anchor 400000000 2000000000 > .work/anchor2b.txt
timeout 1300 .work/anchor 400000000 2000000000 dual > .work/dual2b.txt
cmp .work/anchor2b.txt code/receipts/anchor2b.txt
cmp .work/dual2b.txt code/receipts/dual2b.txt
python3 -I -B code/anchor.py .work/anchor .work/old code/receipts/whole10.txt code/receipts/ex400.txt .work/anchor2b.txt
python3 -I -B code/anchor_dual.py .work/anchor .work/dual2b.txt
```

两份收据的 SHA-256 为 `2ed4dc85b515a8f51f6fff94d1ec10ae12463b366de80b6ecdd96e7725bba041` 与 `b2139d1a5308b5bb33a5a523bed0764de67262da5e55648d07992f21b526bd01`。两个 Python 验证程序均在 5 个小窗从 fibrekit 重新筛选、算阶和计算上下格点。套 I 对 2 个实际和 1 个混合形式面板逐项检查同轴比较、(A7)–(A8)。套 II 另查 $p\le500,2000$ 的实际两轴组和 $p\le500$ 的四类全部 45886 个非空 fibres，含零 targets 的交点数。
