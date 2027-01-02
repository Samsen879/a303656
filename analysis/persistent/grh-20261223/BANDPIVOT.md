# 逐段相加的超额和新的无穷额度

## 1. 整表可以直接用的版本（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保留 [UNIONCAP §§1–2](UNIONCAP.md) 的**清单 II**，即所有 $p>2^{41}$、$p\equiv3\bmod4$ 的素数，$M=(p-1)/2,h=\operatorname{ord}_p9,g=\operatorname{ord}_p25,D=[h,g],C=M/D,P=M^2/(hg)$。令 $l=\lfloor\lg p\rfloor,X=2^l$。对所选 $c=(c_1,c_2)$，考虑 $(3^{c_1}5^{c_2})^M=-1\bmod p$ 的零型，删去 $l\ge768,C^{50}\le X^9$ 的项。考虑其余资格不受此符号限制的非零型，删去 $l\ge288,400P^2\le M$ 的项。两类独立删，一颗只收实际目标所属的一类。

令 $q=P^+(D),Q=q^{v_q(D)},r=D/Q$。对 $q$ 奇素数、$P^+(u)<q$ 的正奇数 $u$，用 $j=\lfloor\lg q\rfloor,i=\lfloor\lg u\rfloor$ 和 [CELLBUDGET (2191)–(2192)](CELLBUDGET.md) 的 $W(u),\kappa_q,\tau_{ji}$。记 $B_{qu}$ 为 [FREQMATCH (2250)](FREQMATCH.md) 的 $B^f_{qu}$，也可用较大的 [LINECHOICE (2241)](LINECHOICE.md)、[UNIONCAP (2208)](UNIONCAP.md) 或只看两阶的 (2191) 的 $T_{qu}^2$（此时用当前清单，取所有至少有一种未付资格的行）。在固定的一套取法下，定义
$$
 Z_c(a)=\sum_{q,u}\frac{\kappa_q W(u)}{q^2}
                      (B_{qu}-a^2\tau_{ji}^2)_+ .                 \tag{2255}
$$

**定理。** 在篇首 GRH 下，如果对四种 $c$ 各有本表一行满足 $Z_c(a)\le s^*_c(a)$，则在原 D-CRIT §10 (12)、原 schedule C 下，对每个有限面板、每颗预先给定一个目标、新旧全体使用同一历史，有新集平方价 $<1/25$。因而得到 (N)、LP，另加 A2、V 得 [REPORT §3.1](REPORT.md) 的密度结论。下表为 $s_c^*(a)$，数字均为精确有理数。

|$a$|00|01|10|11|
|---:|---:|---:|---:|---:|
|1|.030859965|.026260394|.023298474|.024585989|
|2|.023065291|.018460845|.015547214|.016812542|
|3|.010261709|.005949897|.003582492|.004650833|

单一输入可写为
$$
        \boxed{\quad\mathbf S_{\rm GRH}^{\rm bands}\colon\
             \max_c\ \min_{1\le a\le3,\ a\in\mathbb Z}
                          Z_c(a)/s_c^*(a)\le1 .\quad}               \tag{2256}
$$
**未证明 (2256)。** 它比清单 II 的 (2209) 需要更少的算术信息。每个 parity 的一行要同时覆盖所有 top 和所有素数窗。允许不同 parity 分别选行，也允许用 §3 较灵活的版本。不混合两份清单或不同历史。原阈值没有改变。

## 2. 免费额度用一列 Euler 乘积接到无穷

本节连同有限表的核算**不用** GRH。写
$$
           A=\sum_{q,u}\frac{\kappa_q W(u)}{q^2}\tau_{ji}^2
                  \le .002600236670233 .                           \tag{2257}
$$
低于 $2^{16}$ 的 top 用 (2198)，改为 $B=4096$，即每个低位素因子 $\ell$ 上移 $\lceil B\lg\ell\rceil$，在 $96B$ 饱和。没有舍掉超过此处的重量。$q\ge2^{16}$ 时分两种情况。

1. $P^+(u)<2^{16}$。保留上一段的尾列 $w$，按 $i=0,\ldots,96$ 定价，末格包含饱和部分，合计质量记为 $W_0$。只用 $q$ 各自窗内的 $\sum q^{-2}$。
2. $u$ 有一个或以上不小于 $2^{16}$ 的素因子。这时 $3j+i\ge64$，且 $(j+1)/6>1$，故第一支已经饱和，$\tau_{ji}=(j+1)/6$。又由 [SHAREDPART (2184)](SHAREDPART.md)，$\ell\ge 2^{16}$ 时
$$
            \sum_{a\ge1} W(\ell^a)=2(\ell-1)/\ell^2 .
$$
于是对 $2^{16}\le q<2^{32}$ 依次更新
$$
 P_q=\prod_{2^{16}\le\ell<q,\ \ell\ \mathrm{prime}}
              (1+2(\ell-1)/\ell^2),\qquad
 x_j=\sum_{2^j<q<2^{j+1}}\frac1{q^2},\qquad
 y_j=\sum_{2^j<q<2^{j+1}}\frac{P_q-1}{q^2}.
$$
这两种情况下的总价满足
$$
        A_j\le x_j\sum_i w_i\tau_{ji}^2+
                       y_j W_0 (j+1)^2/36\qquad(16\le j<32).     \tag{2258}
$$
上式先用本轮 $P_q$ 再把 $q$ 放进乘积。相对于 (2194) 的原证明，既未把同一组的所有较大素数加入低位，也没有在这些组用素数计数误差。

### 2.1 $j\ge32$ 不用零点估计

令 $x=2^j$，每个 $x<q<2x$ 均整除 $\binom{2x}{x}<4^x$，故这样的素数至多 $2x/j$ 个。于是 $\sum 1/q^2\le2/(jx)$，且新的低位总质量增长因子至多 $e^{4/j}\le j/(j-4)$。令 $U_{31}=W_0 P_{2^{32}}$（这个乘积的上端仍不含 $2^{32}$），对 $j\ge32$ 取 $U_j=U_{j-1}j/(j-4)$。有
$$
 A_j\le U_j\frac{2(j+1)^2}{36j2^j}.
$$
相邻两项右端之比至多 $34^2/(2\cdot33\cdot29)<5/8$。因此第 40 组及以后用第 40 组右端乘 $8/3$。这个论证无例外导子，也无需 GRH 扩充清单。

### 2.2 数值和外向取整

低位表仍用 $2^{-80}$，$B$ 的程序上限改为 8192，实际 $B=64,4096$。下标 $96B$ 和误差校验的 $4(96B+1)$ 仍在 32 位有符号整数内。$P,x,y$ 三列用 $2^{-88}$ 上下整，逐个奇素数处理。筛块至多 $2^{19}$ 个整数，对每个奇素数 $\ell\le65535$ 从块内不小于 $\ell^2$ 的第一个奇倍数划去，直至 $\ell^2$ 超过块的末端。连 2 在内，$q<2^{32}$ 共 203280221 个素数。分母 $q^2<2^{64}$，计算前检查 $P<32$，乘 $2q-2$ 后的相应分子小于 $2^{126}$。$x,y$ 各窗的累加项数小于 $2^{32}$，各项至多 $32\cdot2^{88}$，故 128 位足够。另在 $j=16,17,18$ 的 36848 颗上以 $2^{-112}$ 的独立更新重算三对区间，均落在 (2258) 所用的区间内。$B=64$ 的全上界为 $.002608021257210$。

在反向计算时，用 $\lfloor B\lg\ell\rfloor$ 和逐步下整。奇素数幂非 2 的幂，上下移动量相差 1。低位因子系数及所有转移非负，故反向表确为下界。对 $\tau_{ji}$ 先用 (2219) 的四次、八次幂比较下整到 $2^{-64}$，再平方。第 32 组及以后在下界全弃。此处的下界是对 $A$，并非对 (12) 的真实价格。

## 3. 同一份历史下分段分摊

按 top 的 $j$ 把全部行分为 13 段 $J$，分界点为
$$
        1,5,7,10,12,14,16,18,21,24,28,32,40,\infty .
$$
每段含左端，不含右端。记 $A_J$ 为本段 (2257) 的上界，各段分别向上取到 $10^{-18}$，见 [bandpivot_base.txt](code/receipts/bandpivot_base.txt) 首行。$Z_{c,J}$ 为 (2255) 只取本段的值。令 $G=0,\ldots,5$ 是 [UNIONBANDS (301)](UNIONBANDS.md) 的六组，每段 $J$ 完全落在一组 $G(J)$。采用 [FRONT §6.12](FRONT.md) 第 1024 块的第 11 片签名方案。所得前缀为 $10^7<p\le2^{41}$，按 top 分为 34 个互不相交的片 $L$，每片平方上界 $y_L$ 见上述收据第 3 行起的四列，单位 $10^{-18}$。收据的片号 0 代表合并 0、1 两片，即 $q<37$，只可能在第 1 段。设 $\mathcal J(L)$ 为片所能相交的各段，除该首片外直接比较区间端点，允许把只有合数的交集也计入。

假设首次在某一整轮达到 $1/25$，按 [BLEND §2](BLEND.md) 固定一个非负的单位检验函数 $f$，$0\le f\le5$。使用该轮以前并包括该轮的完整历史。作用于这个 $f$ 的费用分为以下几类。

* 根号外的上界取 $\alpha=.000369633$，见 [NEWBANDS (1155)](NEWBANDS.md)。清单 II 不要求使用所有已付项，仍扣全价。
* 前缀每片的范数至多 $\sqrt{y_L}$。按真实 $J$ 细分，其各段范数平方之和至多 $y_L$。
* (301) 中六个支撑在各自 $G$ 的范数至多 $a_G$，再有一项 $b$ 只在 $G\ge2$，这里取
$$
              10^9(a_0,\ldots,a_5,b)=
      (38860,1585083,1019090,722950,439286,5290136,293100).
$$
* 未付的**并集**在每段的平方价至多 $a^2A_J+Z_{c,J}$，按 (2250) 的证明。这里 $a$ 是整数倍数，$a_G$ 才是上一类的范数。每一段独立由其所有 $q$ 的和给出，不在一段中重启一次历史。即使使用 (2208) 或 (2191)，也可以在同一未付并集上应用这个比较。

给每段四个非负的份额 $d_J,e_J,h_J,r_J$，和为 1。在各自可能有质量的地方须严格正，其中 $r_J$ 总是正。写
$$
 \begin{split}
      T_c(a)={}&(.2-\alpha)^2-\sum_L
                     \frac{y_L}{\min_{J\in\mathcal J(L)}d_J}
            -\sum_{G}\frac{a_G^2}{\min_{J:G(J)=G}e_J}
            -\frac{b^2}{\min_{J:G(J)\ge2}h_J}
            -a^2\sum_J\frac{A_J}{r_J}.
 \end{split}                                                        \tag{2259}
$$
**带权版本。** 对每个 $c$，只须有一套份额及倍数使
$$
                 \sum_J Z_{c,J}(a)/r_J<T_c(a) .                    \tag{2260}
$$
确实，四种范数在一段内之和的平方，用对应份额的 Cauchy 上界为四项平方分别除以该份额后相加。第一类根号外的 $\alpha$ 不在这四项内。前缀各片在一段内先用 top 互不相交求平方和；跨段求和后，每片总共只付一次 $y_L$ 除以能遇到的最小份额。$a_G,b$ 同理，或者直接对它们与 $f$ 的内积上界使用 Cauchy。这样根号内总额严格小于 $(.2-\alpha)^2$。与 $\alpha$ 合并即与首次达到的整轮矛盾。这一步未将 (301) 用作原 (9) 的独立平方界。

这里使用的 GRH 与清单 II 相同。按 [UNIONCAP (2216)](UNIONCAP.md) 处所列，分裂项用两族 $(Cd,C,C),(\ell d,\ell,1),(\ell d,1,\ell),(u,u,1),(u,1,u),(Ad,A,1),(u_1\ell,u_1,\ell)$ 及交换，约数范围按 (300)、ALLOWANCE 第四行、NEWBANDS §§2–3；辅助素数权仅用第一族 $(1,1,1)$。$j\ge2048$ 的衔接按 TRIAD §2。初始签名和本文所有新计算都不需要 GRH。没有把 (2257) 的省款再加到 (2216) 的范数中。

## 4. 十二份整数证书（P-GRH-84 续，FINITE COMPUTATION）

给定 [bandpivot_plans.txt](code/receipts/bandpivot_plans.txt) 的一行，前两列是二进取值 $c$ 的十进编号、$a$，之后每段依次是 $(d,e,h,r)\cdot10^{11}$。各行均有
$$
               s_c^*(a)<T_c(a)\min_J r_J .
$$
所以 (2256) 逐一给出 (2260)。证书的搜索使用浮点数，只负责提出这 624 个整数。下述核对只读整数和有理数。证明无需假设这些整数最优。

例如 $c=10,a=3$，在 $10^{-18}$ 单位下，(2259) 中四个扣除项按顺序上整为
$$
      6981642661459682,\quad 192979492976640,\quad
      7831220950921,\quad 27718704994421547 .
$$
$T$ 在同单位下整为 $4951125058745900$，$\min r_J=72357148889/10^{11}$。因而可用 $.003582492$。在其它行也一样，即使把全部超额交给最贵的一段，所报预算仍足够。若另有分布估计，可直接用 (2260)，例如本行全部集中于 $12\le j<14$ 能用 $.004334389$。不能把最后这些孤立预算相加。

* [bandpivot.py](code/bandpivot.py) 的 base 以 1024 块的收据重算前缀，核对 [signprice](code/receipts/signprice_1024_4_12.txt) 的原输出，另按 (2257) 存入各段上界。verify 从两张整数表重算 (2259)，全见 [bandpivot_verify.txt](code/receipts/bandpivot_verify.txt)。
* [bandcheck.py](code/bandcheck.py) 不导入上述程序，逐片检查端点连续性、总价与更粗单位的前缀、各段与 (2258) 收据的对应。按二进长度重建支撑，并将表中超额分别全部放入各段。12 行共 156 个顶点，最小剩余至少为 $86455306\cdot10^{-18}$，见 [bandcheck.txt](code/receipts/bandcheck.txt)。各行均严格大于清单 II 旧 (2209) 的预算。

### 4.1 重放

本地目录中先按 [FRONT §6.12](FRONT.md) 生成 base 的前缀输入。其余证书检查可只用仓库内的短表。下列脚本不修改经过核对的收据。

~~~sh
set -euo pipefail
bash code/cellfar.sh 32
cmp .work/cellfar_32.txt code/receipts/cellfar_32.txt
for b in 64 4096; do
  bash code/cellbudget.sh 16 "$b"
  cmp ".work/cellbudget_16_${b}.txt" "code/receipts/cellbudget_16_${b}.txt"
  bash code/cellbudget.sh 16 "$b" lower
  cmp ".work/cellbudget_16_${b}_lower.txt" "code/receipts/cellbudget_16_${b}_lower.txt"
  for f in cellsharp cellfloor; do
    python3 -I -B -S "code/$f.py" "$b" | cmp - "code/receipts/${f}_${b}.txt"
  done
done
python3 -I -B -S code/bandpivot.py base | cmp - code/receipts/bandpivot_base.txt
python3 -I -B -S code/bandpivot.py verify | cmp - code/receipts/bandpivot_verify.txt
python3 -I -B -S code/bandcheck.py | cmp - code/receipts/bandcheck.txt
~~~

可另跑 python3 -I -B -S code/bandpivot.py plans 生成候选。检查时用存档的整数，浮点精度差别不会影响核对。

### 4.2 反向产品

(2257) 的实际上下界由 [cellfloor_4096.txt](code/receipts/cellfloor_4096.txt) 给出，使用 $10^{-18}$ 单位，
$$
              2599898950449393\ \le\ 10^{18} A\ \le\ 2600236670232768.
$$
端点相减为 337719783375，另对差直接上整得到 337719783374。由此可见单靠精算此乘积已几乎不能继续放宽 (2256)。尤其不应把 (2257) 看作畸高的数量级估计。可以另换逐格分摊的数值，或利用实际可出现的 $D$。
