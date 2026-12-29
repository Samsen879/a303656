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

## 5. 怎样和现有的整片结果相加（P-GRH-84 续）

取 [BARE §4](BARE.md) 的 $G(N)$，$N=4096,4608$。第 8 片起用 $2^{148}$ 作分母，$G_i$ 用其中的整数分子；在第 8 至 10 片中，1024 到 2048 的两段各 512 块分别合为一批，其余用原 fold 批次。故前两窗各片的批数为 66 或 128，新增部分有 29 批。支撑扣除的分子左移 76 位。每个根号用整数平方根向上取整，保留同一分母。

令 (2515) 在某片所有批次上的上界为 $T$，前两窗内与新增批次内的分别为 $H,F$。新批另取 $E=\min(F,\text{(1844) 的分格和})$。使用
$$
           \min\left(T-F+E,\,(\sqrt H+\sqrt E)^2\right) .             \tag{2520}
$$
第一项可用是因为 $T-F$ 是旧段和两段交叉的逐对上界，第二项来自两段重新用三角不等式。第二项只把 $\sqrt{HE}$ 在 $2^{-96}$ 网格上向上取整。$N=4096$ 时直接用 $H$。

$q\le997$ 的前两窗用 [CELLBUDGET §7.8](CELLBUDGET.md) 的 $\Gamma$ 整列区间，新增段用 [FOLD §§4.6–4.7](FOLD.md) 低片原价，最小两片仍用完整前缀相减的上界。两段合并用三角不等式。总下界在 $q>997$ 和新段的第 2 片起只用批内，按 BARE 的相对误差规则。最后由 [RANGESQUARE §5.4](RANGESQUARE.md) 已核出的前两窗低片全额节省和高片对角节省，
$$
                  G_{\rm ax}(N)\le G(N)-534526641936\cdot10^{-18}.
$$
只用旧段节省，因为一切新增有序项在 (1875) 中都未增。下表作起点，未给 (2515) 任何扣除，单位 $10^{-18}$。

|$N$|$G$ 下端|上端|$G_{\rm ax}$ 上端|其根号上端|
|---:|---:|---:|---:|---:|
|4096|43356732028667|734774395214027|734239868572091|27096860861953934|
|4608|44536652539802|808089100508286|807554573866350|28417504708653606|

[矩阵实现](code/qmatrix.cpp) 用 $\lfloor(tw-1)/a\rfloor$ 和 $\lfloor sw/b\rfloor$ 各自以下的奇数个数之差决定 (2516) 是否有解。用 6 组固定种子的加权矩阵枚举全部允许的奇数核对，96768 次判断，11754 次至少有一端为整数，59903 次无解。另在每个完整片用最小可行奇数重新判 200 对批次。

~~~sh
set -euo pipefail
bash code/qjoin.sh test | cmp - code/receipts/qmatrix_test.txt
for n in 4096 4608;do
  python3 -I -B -S code/qjoin.py "$n" | cmp - "code/receipts/qjoin_base$n.txt"
done
~~~

## 6. 直接扣除完整 top 片（P-GRH-84 续，FINITE COMPUTATION）

### 6.1 第 11 片

在 $2^{41}<p\le9\cdot2^{40}$ 上枚举 $3001\le q<5001$ 的 239 个 top，分界 3517、4001、4507。四次共核 $949373465$ 颗，其中 $948203190$ 颗贡献了 6360846347 项。与旧表该片 949373481 颗差 16 颗，未访问者不作扣除。单次 CPU 至多 936.889 秒，墙钟至多 2995.49 秒，峰值 5248 KiB。每个端点的压缩矩阵均有整数上界检查 $0\le L_{ij}\le \sum B_i\le G_i$，人数逐批不大于整批，且对角扣除为 0。两表共用的前 128 批，人数、各自总量及 $128^2$ 个扣除数完全一致。4608 块表含 157 批。对两个端点均另验 200 对区间的所有短倍数。

在 §5 其它片不变时如下，单位 $10^{-18}$。第 11 片旧价是未用 (1844) 或 (2515) 前的分批三角上端；第 11 片新价用本次矩阵和可用的 (1844) 两路合并。全段差值取 §5 上整值与本表上整值之差，不能另扣一次 (1844)。

|$N$|第 11 片旧价|第 11 片新价|$G$ 上端|与 §5 上端差|$G_{\rm ax}$ 上端|其根号上端|
|---:|---:|---:|---:|---:|---:|---:|
|4096|161090501384411|19420059004039|593103952833656|141670442380371|592569426191720|24342748944844320|
|4608|206095370481263|23435868885512|657875678358527|150213422149759|657341151716591|25638665170335816|

在 $N=4608$ 取小有三种合法上端。第一种用全体的 (2515)。第二种保留所有跨过 4096 的同一批对，只有新版内部的同一组有序项换成 (1844) 和 (2515) 的小者。第三种对 4096 两侧分别得上界后再按整段用三角不等式。换掉一组内部的和时，减的是第一种方法在这一组**实际加到表中的同一个整数上端**，不作上界相减的推断。矩阵均只用于上界，故 §5 下端不变。

~~~sh
set -euo pipefail
for edge in '3001 3517' '3517 4001' '4001 4507' '4507 5001';do
  bash code/qgrant.sh 1024 4608 $edge
done
for n in 4096 4608;do
  sha256sum --check "code/receipts/qmatrix_${n}_11.sha256"
  bash code/qjoin.sh "$n" 11 | cmp - "code/receipts/qjoin_${n}_11.txt"
  cmp ".work/qmatrix_${n}_11.txt" "code/receipts/qmatrix_${n}_11.txt"
  python3 -I -B -S code/qjoin.py "$n" 11 check | cmp - "code/receipts/qjoin_${n}_11.txt"
done
~~~

最后一条直接读已提交的两个矩阵；原始表在 .work 中，散列见上列文件。未估计 $p>9\cdot2^{40}$ 的搭档。

## 7. 将 (2515) 用到同一实际历史下的前缀（P-GRH-47 续，PROVED）

这里不使用 GRH。原 schedule C、固定 parity $c$、每颗一次选定目标，同一新旧全体历史下取 (12) 的各轮条件比例。写 $\mathcal A$ 为 $10^7<p\le 2^{41}$，$\mathcal B$ 为 $2^{41}<p\le9\cdot2^{40}$ 的惰性素数。取 [FRONT §3.1](FRONT.md) 的任一 $s\ge8$ 的 top 片。以下用上界
$$
 \begin{array}{c|l}
 P_{As},P_{ABs}&\mathcal A,\ \mathcal A\cup\mathcal B\text{ 各自的签名平方价}\\
 G_{As},G_{Bs}&\mathcal A,\ \mathcal B\text{ 各自的 (1609) 第一和}
 \end{array}
$$
各段均限该片，$G_{Bs}$ 取 §6 或 §5 的上端。另置
$$
  L_s=\sum_{a=1024,1026,\ldots,4606}
   \left(\underline B_{a,a+2,1}
          +\mathbf1_{a\ge3072}\underline B_{a,a+2,3}\right).           \tag{2570}
$$
$\underline B$ 为 (2517) 的下端，可只纳入一部分位置或全取 0。则整段该片的平方价可改取
$$
 \boxed{\quad
 \min\left\{P_{ABs},\ P_{As}+G_{Bs}+
     2\min\{\sqrt{P_{As}G_{Bs}},\,\sqrt{G_{As}(G_{Bs}-L_s)}\}\right\}.
 \quad}                                                               \tag{2571}
$$
这允许在两个端点之间采用有方向的签名上界，同时只在检验一笔内积时使用较宽的共同阶核。

**证明。** 在真实历史上先把该片条件并集比例至多放成两段比例之和。对两段向量各自计平方，对交叉项先有通常 Cauchy。另将两段各放成逐颗比例之和，(1609) 上界逐有序项有效，故一侧的交叉项至多 $\langle F_A,F_B\rangle$，其中 $F_A,F_B$ 是 [SPACING §1](SPACING.md) 的非负向量。$F_A$ 的支撑全在 $x=qe\le M<2^{40}$。在 (2570) 的各坐标 $x=M/w$，由块下端、$M$ 为奇数得 $x>2^{40}$，属于支撑外。各单颗自项的和是这些坐标的平方和下界，故按支撑限制做 Cauchy 得第二个根号。这笔减量只用于 $\mathcal A,\mathcal B$ 间的交叉，$\mathcal B$ 内部即使也用了同一笔 (2517)，仍可在此再用。对各片可独立选较小价格。没有从 $P_{As}$ 扣任何属于无方向核的减量。

### 7.1 回代第 11 片（P-GRH-84 续，FINITE COMPUTATION）

沿用 §6.1 和 [FRONT §6.14](FRONT.md) 的输入。$P_{As}$、$P_{ABs}$ 取前 1024 块签名至第 11 片的版本，后者附加至第 4608 块。$G_{As}$ 取 [GRAM §1](GRAM.md) 到 256 块的三列之和，并把其后的两个窗按 [puregram.py](code/puregram.py) 分窗在该片取范数相加再平方。$G_{Bs}$ 取 qjoin 每片最后一列除 $10^{18}$，不扣 $G_{\rm ax}$ 额外节省。对 $s\le7$ 仍用原整段价，其中 $s=0,1$ 合并到前者。其余 $P,G_A$ 在 $10^{-21}$ 单位上整后才用 (2571)。$L_{11}$ 两项下界分子为 $2799761685479424,325015677698048$，分母 $2^{72}$。其它 $L_s=0$。

|用到的 (2515) 片|00|01|10|11|
|---|---:|---:|---:|---:|
|11|.001267030681008|.002450067172613|.003415611379661|.002943910477046|

四个数均为同一 $9\cdot 2^{40}$ 前缀的平方上界，上整到 $10^{-15}$。核算 140 项，其中 35 项可用原整段价，105 项可用常规三角。这里没有任何一项依赖 (2570) 的额外扣除；例如第 11 片 $G_{As}$ 比该片签名后的 $P_{As}$ 大得多，抵消了减掉 $L_s$ 的好处。第 11 片在 $\mathcal B$ 内的 (2515) 则已生效。此处只给有限前缀，不声称跨过上端的配对也已经支付。

~~~sh
set -euo pipefail
python3 -I -B -S code/grantfront.py 12 | cmp - code/receipts/grantfront12.txt
python3 -I -B -S code/grantfront.py 12 11 | cmp - code/receipts/grantfront12_11.txt
python3 -I -B -S code/grantcheck.py 12 11 | cmp - code/receipts/grantcheck12_11.txt
~~~

第二条需要 §6.1 的四个原始文件，先核各自 SHA-256。第三条只用已提交的收据，先把两组前缀各列与原总价核对至取整格，再逐个平方核相应分支。

### 7.2 逐片扩展矩阵（P-GRH-84 续，FINITE COMPUTATION）

仍按 §6.1 给两个右端点 $N=4096,4608$ 做各片的 (2515) 表。对完整的 $N=4608$ 下表记录新片、分段边界、原始表处理的颗数、未作扣除的颗数（同 FOLD 相减）、短倍数访问总次数和最大单次资源。相邻边界为左闭右开。每片均核了两个端点共有的前 $m$ 批在 $m\times m$ 的全部整数项；后端再增加 29 批。

|新增片|边界|已处理|未访问|访问次数|$m$|最大墙钟秒|最大 CPU 秒|峰值 KiB|
|---:|---|---:|---:|---:|---:|---:|---:|---:|
|8|1001,1401|216731565|85|1795920972|66|2979.31|827.103|5248|
|9|1401,1847,2001|342686197|53|2640483118|66|3307.54|925.977|5248|
|10|2001,2459,2939,3001|539463461|54|3867515638|66|3393.99|935.408|5248|
|12|5001,5521,6053,6571,7103,7501|988821001|4|6265425764|128|2809.23|774.225|5248|

下表最后列为 (2571) 用第 10 列 parity 的价格，其余三种也都不超过最后列。中间三列是 $10^{18}$ 单位的平方上界，分别是两个端点全部已用矩阵合并后的 $G_{\rm ax}$，以及右端点本次新增片的 $G$。第 11 片仍用 §6.1。

|新增片|全部已用片|$G_{\rm ax}(4096)$|$G_{\rm ax}(4608)$|新增片价|完整前缀四列最大值|
|---:|---|---:|---:|---:|---:|
|8|8,11|547904476722075|608908739158363|23525657645657|.003304724245291|
|9|8,9,11|502332382187988|559461632039848|21768787640187|.003192699166953|
|10|8,9,10,11|457455167674724|510794140947785|20251736399685|.003085253564683|
|12|8,9,10,11,12|368901384932627|417108479210175|15320456314737|.002911651956192|

**重放。** 在 §7.1 之后，按表中顺序调用以下函数，第一参数为新增片，第二参数为全部已用片连字符拼接。用全部已用片的顺序重建联合表。先验证逐片矩阵，再直接从提交的矩阵重算。原始表只放在 .work，散列逐片列在两个端点对应的 .sha256 中。

~~~sh
set -euo pipefail
verify_grant_slice() {
  local s="$1" key="$2" n line name
  local -a parts active
  IFS=- read -r -a active <<< "$key"
  while read -r line name;do
    IFS=_ read -r -a parts <<< "$name"
    bash code/qgrant.sh 1024 4608 "${parts[3]}" "${parts[4]%.txt}"
  done <"code/receipts/qmatrix_4608_$s.sha256"
  for n in 4096 4608;do
    sha256sum -c "code/receipts/qmatrix_${n}_$s.sha256"
    bash code/qjoin.sh "$n" "$s" | cmp - "code/receipts/qjoin_${n}_$s.txt"
    cmp ".work/qmatrix_${n}_$s.txt" "code/receipts/qmatrix_${n}_$s.txt"
    python3 -I -B -S code/qjoin.py "$n" "${active[@]}" check |
      cmp - "code/receipts/qjoin_${n}_$key.txt"
  done
  python3 -I -B -S code/grantfront.py 12 "${active[@]}" |
    cmp - "code/receipts/grantfront12_$key.txt"
  python3 -I -B -S code/grantcheck.py 12 "${active[@]}" |
    cmp - "code/receipts/grantcheck12_$key.txt"
}
verify_grant_slice 8 8-11
verify_grant_slice 9 8-9-11
verify_grant_slice 10 8-9-10-11
verify_grant_slice 12 8-9-10-11-12
~~~

## 8. 短倍数用搭档的素性（P-GRH-47 续，PROVED）

取第 1 节同一坐标。设参与的块号在 $[a,b)$，$a\ge4$、$b/a\le9/2$，$q>255$。对 $w\le27$ 的单颗贡献，保留真实 $x=M/w$。设 $\mathcal B_j=[s_j,t_j)$ 是搭档所在的一批，$L=\prod_{3\le f\le73,\ f\ {\rm prime}} f$。必要条件为
$$
 \exists w'\in\{1,3,\ldots,121\},\quad
        s_j2^{30}< x w'<t_j2^{30},\qquad
        (2xw'+1,L)=1 .                                                \tag{2574}
$$
确实 $M'=xw'$，所以 $w'<27\cdot9/2$，且 $p'=2M'+1>73$ 是素数。对每个 $i\ne j$，在 (2515) 的 $L_{ij}$ 里加上不满足 (2574) 的单颗平方下界；仅在 $w>27$ 时继续按 (2516) 的两块和原精度计。此处和 §1.1 的扣除按 $w$ 完全分开，不在一个内积中重复扣除。同一素数可以给多个不同的 $x$。若不同素数给出相同 $x$，这些单项的和仍被合并平方支配。实条件 (2574) 蕴涵 (2516)，故小 $w$ 实数扣除量只增不减。

[实现](code/qmask.hpp) 为每个小素数 $f$ 及 $x\bmod f$ 预存 64 个二进位，位 $k$ 表示 $2x(2k+1)+1$ 不为该素数的倍数。模 $f$ 的算法同 §2。令 $d=\lfloor a2^{30}/x\rfloor+1,\ u=\lfloor (b2^{30}-1)/x\rfloor$，先保留 $\lfloor d/2\rfloor\le k<\lfloor(u+1)/2\rfloor$，右端至多 61。依次取交，再按每个位给出的 $\lfloor(2k+1)x/2^{30}\rfloor$ 读批号。批号非减，每个只计一次。对 $i$ 批总和和可能搭配各 $j$ 的部分和使用 §3 除以 $2^{24}$ 后的原 128 位累加值，检查 $w$ 自身仍在，$j=i$ 时两和相等。两和相减后按相同批次先跨 top 分段求和，再除以 $3^{20}2^{20}$ 向下取整。截断前小 $w$ 足额与旧 18 位截断分别作上下校验。[qjoin.py](code/qjoin.py) 在 sieve 参数下先将旧行 $w\le27$ 的 14 列清零，余下仍用原 (2516)，最后合并两个整数矩阵。较短前缀只需取全表前若干整批的子阵，因为 (2574) 在某一搭档批是否成立和别批无关。

### 8.1 小表的独立核验（P-GRH-84 续，FINITE COMPUTATION）

在块 $4,\ldots,15$ 每两块一批，$q=3001,3011$ 有 117793 颗。重算 378234 个 $w\le27$ 的贡献，[独立程序](code/qmask.py) 用试除和有理数分子分母各自相乘算出 §3 的整数，对六个批逐一遍历所有合法奇数并和 $L$ 求最大公因数。通过筛的批次累计 831448。全部 $6\times6$ 个**取整前**的扣除量相等，原 (2516)、只用精确端点、再验素性必要条件三种矩阵逐项非减。仅供比较，把矩阵的元素加起来后按 $2^{-72}$ 的单位下整，三种数值依次为 404094418875860、485288457070442、615299539179625。这些是跨不同内积的扣除量，不能从平方费用中直接减去该和。

~~~sh
mkdir -p .work
set -euo pipefail
r=code/receipts
bash code/qbench.sh 4 16 3001 3012 list
bash code/qgrant.sh 4 16 3001 3012
bash code/qmask.sh 4 16 3001 3012
for i in qgrant qmask;do
  cmp ".work/${i}_4_16_3001_3012.txt" "$r/${i}_4_16_3001_3012.txt"
done
python3 -I -B -S code/qmask.py | cmp - "$r/qmask_pilot.txt"
~~~

上述第三条会与已有普通 qgrant 输出逐字比较。第一条的完整逐颗表 SHA-256 在 [收据](code/receipts/qmask_pilot.txt) 第一行。独立检查实测墙钟 19.36 秒、用户 CPU 5.09 秒以内。

### 8.2 逐片启用 (2574)（P-GRH-84 续，FINITE COMPUTATION）

本节对 $w\le27$ 改用 (2574) 的逐颗检验。在每个长表重算时，先将正文 §7.2 的前 14 个奇数列清零，再加上逐颗得到的矩阵。按 §7.2 给出每片的分段和计数。下表的“进入”指实际作了短倍数检查的标签数。“小项”指 $w\le27$ 的访问次数，已经包含在全部 $w\le255$ 的次数内。“保留”按每一小项满足必要条件的不同搭档批个数求和，含本批，每批至多一次。时间、峰值各取一段的最大值。

|片|边界|进入|未进入|全部次数|小项|保留|墙钟秒|CPU 秒|KiB|
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|13|7501,7963,8521,9001,9473,9974|867409620|2|5276359920|2819832960|7962053279|2702.92|714.692|5892|

使用 §7.2 的全部旧片，新增片之间同样累加。前两列价格为 (2572) 整个区间内两端点的 $G_{\rm ax}$ 上界，第三列价格为新增片自身右端点的 $G$ 上界，三列均用 $10^{-18}$ 的整数单位。最后一列按 (2571)，符号子表仍只用到第 11 片。每片两个端点的矩阵大小为 $128,157$，共同 $128\times128$ 项逐一核对。未进入的标签仍在原上界中。

|片|合计片|$G_{\rm ax}(4096)$|$G_{\rm ax}(4608)$|新增片价|完整前缀四列最大值|
|---:|---|---:|---:|---:|---:|
|13|8–13|319209200049098|364335995641405|6371956970264|.002812871757699|

重放在 §7.2 后按下列顺序执行。每个分段产生普通 grant 和补充的 mask 两份原始输入，校验两份散列。各次独立从原始表建矩阵，另从已提交矩阵直接算合计。矩阵间重合部分的单独比较也在下方。

~~~sh
set -euo pipefail
verify_mask_slice() {
  local s="$1" key="$2" n hash name
  local -a parts active
  IFS=- read -r -a active <<< "$key"
  while read -r hash name;do
    IFS=_ read -r -a parts <<< "$name"
    bash code/qmask.sh 1024 4608 "${parts[3]}" "${parts[4]%.txt}"
  done <"code/receipts/qmask_4608_$s.sha256"
  for n in 4096 4608;do
    sha256sum -c "code/receipts/qmatrix_${n}_$s.sha256"
    sha256sum -c "code/receipts/qmask_${n}_$s.sha256"
    bash code/qjoin.sh "$n" "$s" sieve | cmp - "code/receipts/qjoin_${n}_$s.txt"
    cmp ".work/qmatrix_${n}_$s.txt" "code/receipts/qmatrix_${n}_$s.txt"
    python3 -I -B -S code/qjoin.py "$n" "$s" check |
      cmp - "code/receipts/qjoin_${n}_$s.txt"
    python3 -I -B -S code/qjoin.py "$n" "${active[@]}" check |
      cmp - "code/receipts/qjoin_${n}_$key.txt"
  done
  head -n128 "code/receipts/qmatrix_4608_$s.txt" | cut -d' ' -f1-133 |
    cmp - "code/receipts/qmatrix_4096_$s.txt"
  python3 -I -B -S code/grantfront.py 12 "${active[@]}" |
    cmp - "code/receipts/grantfront12_$key.txt"
  python3 -I -B -S code/grantcheck.py 12 "${active[@]}" |
    cmp - "code/receipts/grantcheck12_$key.txt"
}
verify_mask_slice 13 8-9-10-11-12-13
~~~
