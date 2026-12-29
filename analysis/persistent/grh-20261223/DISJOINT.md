# 从跨批内积中扣除不可能重合的坐标

## 1. 两两不同的扣除量（P-GRH-47 续，PROVED）

固定 [BARE (1608)–(1609)](BARE.md) 的一片 top 和一组互不相交的块段。块 $l$ 表示 $l2^{31}<p<(l+1)2^{31}$。记 $F_i$ 为 [SPACING §1](SPACING.md) 第 $i$ 批的非负约数向量，$G_i\ge\|F_i\|^2$ 可以直接用 [FOLD](FOLD.md) 的整数上端。记坐标 $x=qe$，其中 $e\mid r$，故 $q=P^+(x)$，由 $x$ 可唯一恢复坐标。若 $L_{ij}$ 是 $F_i$ 在 $F_j$ 的支撑**外**的平方和下界，$0\le L_{ij}\le G_i$，则
$$
 \boxed{\quad\left\|\sum_i F_i\right\|^2
    \le \sum_iG_i + 2\sum_{i<j}\sqrt{(G_i-L_{ij})(G_j-L_{ji})}.\quad}       \tag{2515}
$$
每一对只在公共支撑上作 Cauchy 即得。允许在不同的内积里扣同一份自项，因为每一对单独给上界，$\sum_iG_i$ 本身没有扣款。已存分格的批次还可与 (1844) 在同一范围取小。若两种分组不同，须先证明在同一批次集合上的上界，不可直接相减。

### 1.1 从小奇数倍认证

只考虑 $q>W=255$。第 $i$ 批中取互不交叠的子段 $a\le l<b$；第 $j$ 批的全部块号均在 $s\le l<t$ 内。一颗素数的坐标 $x$ 满足
$$
 M=xw,\qquad w=Cq^{v_q(D)-1}(r/e),\qquad C=M/D .
$$
若 $w\le W$，则 $v_q(D)=1$，$P^+(M)=q$，因为 $C\le W$。有同坐标的搭档必对应奇正整数
$$
                            sw/b<w'<tw/a .                             \tag{2516}
$$
这由 $M'/M=w'/w$ 和块的开端点得出。反过来即使 (2516) 有解也不尝试给定搭档。对每个子段和 $w\le W$，记
$$
 B_{a,b,w}=\sum_{\substack{p\ \mathrm{in\ subinterval},\ q\ \mathrm{in\ slice}\\
                 D=qr,\ q\nmid r,\ d\mid r,\ Cd=w}}
                I(r)^2 j(r/d)/D^2,\qquad j=\mu*(n\mapsto n/I(n)).       \tag{2517}
$$
每对 $(p,d)$ 给不同的单颗贡献，按坐标合并时的所有交叉项非负；$\Gamma_p\ge1,\ \kappa_q=1$。所以只把 (2516) **无解**的 (2517) 下界相加，就是合法的 $L_{ij}$。可以只统计部分 $q$，其余不扣。以上既不改 (12) 的筛序，也不改变目标或分界点。它只用于非负 Gram 上包，不适用于带负交叉权的任意表达式。

## 2. 单独枚举 $P^+(M)$ 并认证每个联合阶

对半开区间 $[u,v)$ 的至多 64 个素数 $q$，枚举 $M=qy$，$y$ 奇，素因子均不大于 $q$，$A<M<B$，其中 $A=a2^{30},B=b2^{30}$。程序按 $y$ 的素因子严格降序及每个正指数递归，再取满足范围的 $q$。由唯一分解，每个 $M$ 至多一次。试除前 36 个奇素数只去掉 $2M+1$ 的合数。$y$ 取模 $\ell$ 用 $\lfloor y\lfloor(2^{64}-1)/\ell\rfloor/2^{64}\rfloor$ 估商，$y<2^{64}$，最多补一。实际筛用 $y\le2^{36}$，无符号 64 位保存素数幂，防止例如 $3001^3$ 截断。

**素性与阶的一起检查。** 对 $p=2M+1$ 先验 $9^M=1\bmod p$。对每个 $f^h\Vert M$，依次试指数 $M/f^j$，$1\le j\le h$。先用 9，若为 1 则试 25。第一次遇到非 1，记该次底数为 $b_f$，在 $D$ 中留下 $f^{h-j+1}$；若两底数到最后都为 1 则不留。任何地方用到 25 就验 $25^M=1\bmod p$。所有所留的见证检验
$$
             \gcd\left(p,\prod_f(b_f^{M/f^j}-1)\right)=1,\qquad D^2>p.  \tag{2518}
$$
若 $p$ 有任一素因子 $l$，则 $b_f\bmod l$ 的阶整除 $M$、不整除 $M/f^j$，故 $f^{h-j+1}\mid l-1$。于是 $D\mid l-1$。若 $p$ 合数，取 $l\le\sqrt p$ 矛盾。因此 $p$ 素，按平方剩余，两个底数的阶均整除 $M$，前面试出的 $D$ 就是准确的最小公倍数。对真素数，若 $C\le255$ 且 $a\ge4$，则 $D\ge M/255>\sqrt p$，不会因末项漏掉所需标签。最终只扣 $q=P^+(D)$ 的行。

[实现](code/qdirect.hpp) 在模乘时用 $R=2^{64}$，通过从 $p$ 开始做五次 $x\gets x(2-px)$ 得 $px=1\bmod R$，因奇数平方为 $1\bmod8$ 且每步正确位数翻倍。对 $c=ab,\ 0\le a,b<2p$，加 $((-cx)\bmod R)p$ 后右移 64 位，结果模 $p$ 为 $c/R$，在 $[0,2p)$ 内，因 $p<2^{45}$，中间和小于 $2^{128}$。幂比较使用 $R\bmod p$ 作 1。最大公因数中增删 $R$ 的因子不影响结果。

## 3. 价格整数化

设 $\alpha_f/\beta_f=I(f)$，分别为 $4/3$ 或 $2/1$。$N=3^{20} I(r)^2 j(r/d)$ 为整数，因为不超过 31 的奇素数只有十个。具体地，每个 $f\mid r$ 对于 $m=f^{v_f(r/d)}$ 有
$$
 \beta_f^2 I(f)^2 j(m)=
 \begin{cases}
   \alpha_f^2&m=1,\\
   \alpha_f(\beta_f f-\alpha_f)&m=f,\\
   \alpha_f\beta_f(m-m/f)&m>f.
 \end{cases}                                                         \tag{2519}
$$
再乘 $9^{10-\#\{f\le31:f\mid r,\ f\ {\rm prime}\}}$。截断 $d\le255/C$ 的递归中，大于该上限的素数因子只需乘一次其固定因数。每项累加
$$
        \left\lfloor N\left\lfloor2^{116}/D^2\right\rfloor/2^{24}\right\rfloor .
$$
中间乘法检查反除，128 位加法检查无回绕。每两个块按 $w=1,3,\ldots,255$ 归并，逐格除 $3^{20}2^{20}$ 再下取整，得 $2^{-72}$ 为单位的 (2517) 下界。收据保留首 18 个有效位，截掉 $k$ 个低位，每格 4 个字符表示 $k$ 与 18 位整数，每字符依次编码 6 位（字母大写、小写、数字、连字符和下划线）。读取时还核截断前总和在全部格的可行区间。

## 4. 独立核对（P-GRH-84 续，FINITE COMPUTATION）

在 [BRIDGE](BRIDGE.md) 的整块 4 和 5，$3001\le q<3200$，将两套方法的 $(p,q,C,D)$ 排序逐项比较。单块与两块分别为 125311、245313 颗，全部相同。再由 Python 直接对奇数 $n<2146769$ 筛出 $2^{20}n/I(n)$，按递增 $n$ 向真倍数扣除已得到的 $2^{20}j(n)$。245072 颗符合 $C\le255,q\parallel D$，遍历 1407851 项，逐项独立计算 (2519) 左侧乘积，128 格截断值与截断前总和均相同。小样本是核对，不加入 $2^{41}$ 以上的扣除。另在块 1024–1056 核一组 60 个 top，2798966 颗中 2794923 颗给出 18907198 项。单次 CPU 7.34 秒以内，峰值 1664 KiB。

~~~sh
set -euo pipefail
mkdir -p .work
bash code/qbench.sh 1024 1056 3001 3200
cmp .work/qbench_1024_1056_3001_3200.txt code/receipts/qbench_1024_1056_3001_3200.txt
bash code/qcheck.sh | cmp - code/receipts/qcheck.txt
sha256sum -c code/receipts/qbench.sha256
bash code/qgrant.sh 4 6 3001 3200
bash code/qgrant.sh 1024 1056 3001 3517
for n in 4_6_3001_3200 1024_1056_3001_3517; do
  cmp ".work/qgrant_$n.txt" "code/receipts/qgrant_$n.txt"
done
python3 -I -B -S code/qgrant.py | cmp - code/receipts/qgrant_pilot.txt
~~~
