# 在共同约数的条件分布下估计两端筛

## 1. 在什么地方取平均（P-GRH-98 续，PROVED）

本节至 §3 不用 GRH。取 [FIRSTSIEVE (3484)–(3490)](FIRSTSIEVE.md) 的同一份原历史、符号合格的零型和 $1/C$ 权。保留 (3486) 里还未对 $x$ 取最小值的非负函数
$$
 b_\ell(i,a,x)=\max_{i\le k\le N}
       \left[m_\ell(k,a,x)-\sum_{t\text{ 在 }\ell\text{ 前面}}
                     \max_y B_{\ell t}(k,a,x,y)\right]_+ .
$$
这里 $x,y$ 为单位。以 $d_\ell$、$D_\ell$ 分别记其最小值和最大值。令
$$
     h_\ell(i,a,x)=
       \begin{cases} b_\ell(i,a,x)-d_\ell(i,a),&x\ne0\bmod\ell,\\
                     0,&x=0\bmod\ell .
       \end{cases}
$$
以 $\widehat T$ 记 (3488) 的 $T$ 或任一逐点上界，置
$$
       C_0=\widehat T-\sum_\ell d_\ell,\qquad
       C_1=\widehat T-\sum_\ell D_\ell,\qquad
       0\le C_1\le C_0 .                                             \tag{3492}
$$
因为每处可同时指定达到最大值的单位，(3487) 的分拆证明给 $\sum_\ell D_\ell\le T$。这里 $C_0,C_1$ 是端点函数，与共同指标 $C$ 不同。

对固定 $q,e$ 和外乘子 $w$ 仍取
$$
 i=[N-b_q-L(e)-L(w)]_+,\quad a=e q w\bmod R,\quad
 x_\ell=-2e q w\bmod\ell .
$$
把 $C_0$、$\sum_\ell h_\ell(i,a,x_\ell)$、$\sum_{\ell\mid e,\ \ell\in\mathcal L}d_\ell$ 分别按 (3489) 的 $\sum_w I(w)/w$ 加权，记为 $V,H,B$。则 $0\le H\le V$，而且
$$
   U(q,e)^2\le(V-H+B)^2
                      \le (V-H)^2+2VB+B^2 .                          \tag{3493}
$$
即当 $\ell\nmid e$ 时直接用该处实际的 $x_\ell$；$\ell\mid e$ 时原额补回。最后两项仍可逐项用 (3490) 中除了 $(0,0)$ 以外的全部列。只需对主列另估 $(V-H)^2$。这里不是从两个主列上界的差推出真值能扣除多少。

### 1.1 条件分布

另取 $P_1\ge P_0$，只估 $q>\max(97,P_1)$。分解
$$
    e=e_0 e',\qquad P^+(e_0)\le P_1,\qquad
     \ell\mid e'\ \Longrightarrow\ P_1<\ell\le q .
$$
$W(e)=W(e_0)W(e')$。固定 $e'$，先在 $W(e_0)$ 下给定
$$
     r=e_0\bmod R,\qquad j=\min(N,L(e_0)).
$$
若总质量为 0，则不作条件化且不需任何约束。把 $j$ 分到预定的带 $A$。给每个 $g\mid R,\ \ell\in\mathcal L,\ 1\le k<\ell$ 取一个数 $F_{A,g,\ell}(k)$，使对 $j\in A,\ (r,R)=g$ 的每个非空格和任意 $k$ 个模 $\ell$ 的非零类所成的 $S$，有
$$
 0\le F_{A,g,\ell}(k)
     \ \le\ \Pr_{W}\{e_0\bmod\ell\in S\mid r,j\}.                    \tag{3494}
$$
这只是一种有限质量的记法。概率中保留了 $e_0\equiv0\bmod\ell$ 的情形，分母**没有**删去这个质量。

对同一个 $(i,a)$，把 $h_\ell(i,a,x)$ 的 $\ell-1$ 个单位值降序排为 $h_{\ell,1}\ge\cdots\ge h_{\ell,\ell-1}=0$。以 $g=(a,R)$ 置
$$
 \begin{split}
    d_A(i,a)&=\sum_{\ell\in\mathcal L}
       \sum_{k=1}^{\ell-2}F_{A,g,\ell}(k)
                  (h_{\ell,k}-h_{\ell,k+1}),\\
    B_A(i,a)&=\sqrt{C_0(i,a)^2-
                   (C_0(i,a)+C_1(i,a))d_A(i,a)} .                    \tag{3495}
 \end{split}
$$
允许对 $d_A$ 向下、$B_A$ 向上取整。若某个 $g,A$ 中全是零质量，取 $F$ 在 $[0,1]$ 内任意。总有 $0\le d_A\le C_0-C_1$，因此根号内非负。

### 1.2 可代入 (3490) 的主列

对每个 $q,e'$ 和 $(r,j)$，在每个固定的 $w$ 上，$i,a$ 已经确定。且 $(a,R)=(r,R)$，因为 $q,e',w$ 与 $R$ 互素。对每个 $\ell$，$-2e' q w$ 是模 $\ell$ 的单位，故 $x_\ell$ 的前 $k$ 个高值对应恰好 $k$ 个非零的 $e_0$ 类。按降序差分和 (3494)，
$$
       \mathbf E\Big[\sum_\ell h_\ell(i,a,x_\ell)\mid r,j\Big]
                                  \ge d_A(i,a).
$$
写 $h$ 为这个和。由 $h\le C_0-C_1$，有
$$
     (C_0-h)^2\le C_0^2-(C_0+C_1)h,\qquad
       \mathbf E[(C_0-h)^2\mid r,j]\le B_A(i,a)^2 .
$$
在同一条件下对 $w$ 用平方范数三角不等式。由此 (3493) 的第一项总和满足
$$
 \boxed{\quad
     \sum_e W(e)(V-H)^2
     \ \le\
       \sum_A\sum_{e:\ \min(N,L(e_0))\in A}
          W(e)\left(\sum_w\frac{I(w)}w B_A(i,a)\right)^2 .
       \quad}                                                        \tag{3496}
$$
注意右端最内层的 $i,a$ 都依赖 $e,q,w$，带只读 $e_0$。每个 $q$ 只有有限个素因子，各幂有绝对收敛的几何和，可先对有限多个 $w$ 使用三角不等式再取极限。没有假定两端的 $x_\ell$ 独立，也没有假设给定长度以后共同约数在单位上等分。若取下界均为 0，(3496) 的数学表达式便回到未用实际余数的主列。分带后重新取范数和上整可能引入额外损失，所以在同一 top 段可以对两个完整主列的上界取小。

## 2. 两个方向的有理舍入（P-GRH-98 续）

对共同约数的长度质量用 [PAIREDSIFT (368)](PAIREDSIFT.md)。写 $I=I(p)$。正幂 $p^j$ 给 $W$ 的系数在 $j=1$ 是 $I(1-I/p)/p$，在 $j>1$ 是 $I(1-1/p)/p^j$。所以可先计算每一正幂的 $p^{-j}$ 收到的总量 $H$，再将旧量乘以第一系数、$H$ 乘以 $I(p-1)/p^2$，相加后再推一步。所有算子非负。末格 $N$ 饱和时，对到达这一格的 $H$，上界从旧总量除以 $p-1$ 向上取整的常向量开始，下界从零向量开始。在每个模数上做同样的 52 轮，分别用 $2^{-44}$ 网格向上或向下取整。这里 $H$ 为本段递推的临时向量，与 (3493) 的量不同。

具体在模 $R$ 上求上界，在模 $R\ell$ 上求下界。给定 $(r,j)$，若模 $R$ 的上界为零就跳过。否则以此作分母，把模 $R\ell$ 上约化到 $r$ 的 $\ell-1$ 个非零类下界从小到大排，前 $k$ 项相加作分子。分子除以分母向下取到 $2^{-28}$，再对同一 $A,g$ 内的所有这些格取最小，若无格取 1。即使 $r$ 与 $R$ 不互素，仍恰有 $\ell-1$ 个非零类，因为 $\ell\nmid R$。这给 (3494)。取 $A$ 的编号为 $\lfloor j/(u w_0)\rfloor$，饱和格单列为最后一带。

读出 FIRSTSIEVE §3.1 的单位值，取最大、最小及排序差分。用 (3495) 时各 $\ell$ 的贡献向下取到 $2^{-44}$，根号用整数平方根向上取到 $2^{-44}$。各步检查 $\sum_\ell D_\ell\le\widehat T$ 和 $0\le d_A\le C_0-C_1$。对每一带，以 $B_A$ 为端点初值，在 $P_0<p\le P$ 递推。共同约数初值取到 $P_1$ 的模 $R$ 质量，仅留该带的长度格，在 $P_1<p\le P$ 继续加入正幂。这样，先加入 $p=q$ 再计价恰覆盖 (3496) 右侧的主列。对 $P<q<2^{24}$ 用 (3491) 和逐素数分组的上界。把同一 top 段的各带计价相加后，才能与原主列取小。补回各列完全沿用 (3490)。

**核查范围。** 本库 PAIREDSIFT、RADIALFILTER、FIRSTSIEVE 和包含条件均值的 CAPMOMENTS 给出了本节所需的已有部件。新增步骤只用排序差分、平方恒等式和有限加权和的三角不等式，逐项如上。

## 3. 延至更大的 top（P-GRH-116 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只在 $2^{24}<q<2^{64}$ 的四分之一位分组使用第一族 $(1,1,1)$，即 $\zeta_{\mathbb Q}(s)$ 的零点假设。分组的素数和上界由 [PAIREDSIFT (370)](PAIREDSIFT.md) 给出。此后每一带的两份非负初值按 [FIRSTSIEVE §3.3](FIRSTSIEVE.md) 的同一个 (3491) 向上计价。$e_0$ 的分带在这些步骤前就已确定，往后的素数均大于 $P_1$，不会改变分带。

## 4. 计算和重放（P-GRH-84 续，FINITE COMPUTATION）

取 FIRSTSIEVE §4 的 $R=R_0=105,P_0=97,P=251,z=43,s=10$。这里含主列和全部补回列，仍只估活跃零型的 $1/C$ 权。表内为平方上界乘 $10^{18}$ 后向上取整。$h=\lg Q=24$ 的列不需 GRH。第二种分带单用的行，在 $97<q\le997$ **全部**沿用原主列。合并行则对这段单独处理，先以第一种分带支付 $97<q\le251$，再与第二种分带的 $251<q\le997$ 相加，才能与原主列和第一种主列对该整段取小。其余段可直接在相同范围上取小。

|$u$|$(P_1,w_0)$|$h=24$|$h=64$|
|---:|---|---:|---:|
|4|$(97,4)$|125620664178167506|125693702187659683|
|4|$(251,2)$|122540217199012326|122611239681220694|
|4|合并|121484055503321639|121555077985530007|
|12|$(97,4)$|114610721172393775|114683970678934353|
|12|$(251,2)$|112522841786250806|112594798308421981|
|12|合并|111806532402026746|111878488924197921|

$u=4$ 的直接主列共 $11\times29=319$ 项，付 $97<q\le251$ 至多 $2053510350135719\cdot10^{-18}$。$u=12$ 的同一笔直接主列至多 $1731134649368509\cdot10^{-18}$，整个合并行在 $h=24$ 时比 FIRSTSIEVE 同一网格的上界低 3.32% 至 3.33%。无论哪一行都未达到 (3337) 的剩余预算。

独立短表直接枚举到 $p^j\le2^{84}$，每步下整到 $2^{-96}$，用精确的全质量 $\prod_{3\le p\le23}(1+I(p)(1-I(p)/p)/p+I(p)/p^2)$ 减已得总和作分母端最坏余量。模 $R$ 表留有下界质量的格对五个 $\ell$ 共 1565 个，验证 160 份分布的 24414 个不等式，其中 6176 个下界为正。另将导出单位表的 25725 个最小值对照原表，并检查 8 个直接 top 的分组和。该短表是实现检查，所有长度格的方向以 §2 证明为准。

先完成 FIRSTSIEVE §4 的对应命令，再在本目录运行。大文件仅提交 SHA-256。各个主列、分带、合并前原始整数及舍入后的值可分别核对。
~~~bash
bash code/firstexpose.sh 105 15 4 23 2 23 12
bash code/rescurve.sh 105 15 4 23 2 23 12 23 4
bash code/resprice.sh 105 15 4 23 2 23 12 23 4 137
python3 -I -B -S code/rescurve.py check | cmp - code/receipts/rescurve_check.txt
for u in 4 12; do
    bash code/firstexpose.sh 105 105 "$u" 43 2 97 40
    for pair in '97 4' '251 2'; do
        bash code/rescurve.sh 105 105 "$u" 43 2 97 40 $pair
        bash code/resprice.sh 105 105 "$u" 43 2 97 40 $pair 251
        key=105_105_"$u"_43_2_97_40_$(echo "$pair" | tr ' ' '_')_251
        python3 -I -B -S code/rescurve.py price "$key" | cmp - code/receipts/resprice_"$key".txt
    done
    python3 -I -B -S code/rescurve.py join "$u" | cmp - code/receipts/resjoint_"$u".txt
done
~~~
