# 跨批合并时用共同因子的间距

## 1. 只知道各批模长和支撑次数时的最优合并（P-GRH-47 续，代数部分）

沿用 [GRAM §1](GRAM.md) 的非负约数投影。对固定 top 片和一批惰性素数，考虑坐标 $(q,e)$，$q$ 为 top，$e\mid r_p$。该批向量在此坐标的值为
$$
 \sqrt{\kappa_q j(e)}\sum_{p:\ q_p=q,\ e\mid r_p}
                \frac{I(r_p)\Gamma_p}{D_p}.
$$
也可用 GRAM 中分母 $2^{64}$ 的逐颗向上取整值。这里 $j(e)$ 为 [BARE §2.1](BARE.md) 的非负函数。各批互不相交，原来只用三角不等式。现在令 $x=qe$，选一格 $l\le x<h$ 并只看这些坐标。在块号 $a,\ldots,b-1$ 中，有
$$
        A=a\,2^{30}<M_p<B=b\,2^{30},\qquad M_p=xw,\quad w\text{ 为奇数}.
$$
因此同一个坐标至多在 $c$ 批出现，其中
$$
 \begin{gathered}
    u=\lfloor A/h\rfloor+1,\qquad v=\lfloor(B-1)/l\rfloor,\\
 c=\min\left(\left\lceil\frac{B-A}{2l}\right\rceil,\
               \left\lfloor\frac{v+1}2\right\rfloor-\left\lfloor\frac u2\right\rfloor\right).
                                                                  \tag{1843}
 \end{gathered}
$$
因为不同素数对应于不同 $w$，对固定 $x$ 允许区间的长度不超过 $(B-A)/l$，且都在整数 $[u,v]$ 内。此处块的左端至少为第 4096 块，左右端都是偶数，$M_p$ 为奇数。

令这格内各批的非零范数平方降序为 $d_1\ge\cdots\ge d_n>0$。$n=0$ 时合价为零，$n\le c$ 时用三角不等式。否则取满足
$$
      (c-k)d_{k+1}\le S_k=\sum_{i>k}d_i,\qquad 0\le k<c
$$
的最小 $k$，至迟在 $c-1$ 存在。给这格的合并平方价上界
$$
          \boxed{\left(\sum_{i=1}^{k}\sqrt{d_i}
                      +\sqrt{(c-k) S_k}\right)^2 .}                 \tag{1844}
$$
只知道这些 $d_i$ 和每个坐标至多 $c$ 个非零项时，这是任意有限维数上可能的最大值。

**证明。** 令 $\rho=\sqrt{S_k/(c-k)}$，$i\le k$ 时 $b_i=\sqrt{d_i}$，否则 $b_i=\rho$。若 $k>0$，最小性给 $(c-k+1)d_k>S_{k-1}=d_k+S_k$，所以 $b_i$ 非增。对任一坐标的分量 $a_i$，加权 Cauchy 给
$$
     |\sum_i a_i|^2\le (\sum_{i\le c} b_i)\sum_i |a_i|^2/b_i.
$$
对所有坐标求和，两个因子相同，得 (1844)。

取等可在 $[0,1)$ 实现。前 $k$ 个向量是常值 $b_i$；将 $d_i/\rho^2\le1$（$i>k$）作为相邻半开区间长度，无重叠地铺满 $[0,c-k)$。对各区间取模 1，在其像内放值 $\rho$、外面放零。每点恰有 $c-k$ 个后组覆盖，且每个后组的平方积分恰是 $d_i$。用全部端点划分后以区间长度的平方根乘值，就得到有限坐标。$n\le c$ 时共用一个坐标即可。没有断言算术向量能取等。

各格是正交坐标，先按 (1844) 求和，只在同一 top 片内部与不分格的原三角上界取小。它可以替换 [FOLD §2.1](FOLD.md) 未保留片的那一步，仍包含一切跨批的有序项。它不更改 (12)、不改每个目标的取值，也不用于原 (9) 价格。

## 2. 整数程序与小段（P-GRH-84 续，FINITE COMPUTATION）

[spacing.hpp](code/spacing.hpp) 保留 $x<2^{32}$ 一格，其余对 $32\le t\le42$ 按 $[2^t,2^{t+1})$ 内 8 个等长区间分格，共 89 格。因 $x\mid D\le M<2^{43}$，全部覆盖。按 GRAM 的原整数 $2^{20}j(e)$ 和 $2^{64}$ 格的分子逐坐标相乘，四个 64 位字带溢出检查，分格之和与同一片原始 $G_i$ 分子必须逐整数相等。输出非零的片号、格号与分子。在 [spacing.py](code/spacing.py) 对整数平方根上整到 $2^{-64}$ 格，最后按该片乘 $\kappa_q 2^{-148}$。

~~~sh
set -euo pipefail
for a in 4096 4608 8188; do
    b=$((a+4))
    bash code/spaced.sh "$a" "$b" sample
    for suffix in csv edge; do
        f="spaced${a}_${b}.$suffix"
        cmp ".work/$f" "code/receipts/$f"
    done
done
python3 -I -B -S code/spacing.py sample | cmp - code/receipts/spacing.txt
~~~

从本目录用 g++、libzstd、Python 3 标准库。每批只取 4 块各自头尾 8192 个整数，所得 1116、1050、1064 颗，均与 fibrekit 逐颗核对，另按 $p-1$ 完全分解逆验素性。独立复算 $10705,10497,9697$ 个非空 $(q,e)$ 坐标，89 格的整数分子逐格一致。上述三个缩小批在整个 $[4096,8192)$ 块号区间、不分格的上整平方价以 $10^{-24}$ 为单位为 356123167944，分格后为 181591447632，加入 (1843) 后有严格节约但上整到该精度仍为 181591447632。这里主要收益来自分格本身。另验 1335 个容量端点和各六维平方范数取 $1,\ldots,5$ 的非降序列上六种容量，共 1260 例的取等构造。三个 C++ 任务最大墙钟含编译 31.900 秒，运行峰值不超过 100208 KiB；Python 复算墙钟 272.768 秒、CPU 78.964 秒。未由小段推断整个新窗的价格。
