# 覆盖 $101\le q\le 2^{24}$ 的变权后缀筛

## 1. 先吸收轮权再作分部求和（P-GRH-117 · PROVED）

本节至 §3 不用 GRH。沿用 [CREDIT (422)–(423)](CREDIT.md) 的 $Q,R,K,\mathcal P,D_q^0,D_\infty^0,\mathcal M_c$、动作和列表过程。轮权是 [TWOMARKS §1](TWOMARKS.md) 的 $w_q$。在 $\mathcal P$ 上取
$$
 w_0=5/4,\qquad
 \varphi_q=w_q/w_0=\begin{cases}8/5&q<401,\\1&q\ge401.\end{cases}
$$
下文 $\varphi_q$ 专指该比例。以前未计 $q<401$ 的后缀扣款，因为 $w_q$ 在 401 会下降。现在设 $0\le\xi_q,b_{c,g}\le1$。要求对每个 $z\bmod R,\ g=(z,R)$ 及每个 $u\in\mathcal P$，
$$
 \sum_{\substack{q\in\mathcal P\\q\ge u}}
 \frac{\varphi_q D_q^0}{q^2}
       \left(1-\mathcal M_c(qz)-b_{c,g}\xi_q\right)
         +K D_\infty^0\ge0.                                       \tag{441}
$$
对所有按 CREDIT §2.1 产生的列表，无须 $\xi_q$ 单调，在 **全部** $\mathcal P$ 上有
$$
 \begin{split}
 \sum_q\mathbf E H_q(X'+B,r_q)
  &\le\sum_q\mathbf E\left[H_q(X+B,r_q)-
         \frac{X_b}{X}\xi_q\frac{\Phi(w_q X)}{w_q}\right]
       +K\mathbf E[\mathcal A\min(w_0\mathcal A,2Q)],\\
 X_b&=\sum_i A_i(q)b_{c,(z_i,R)}/q .
 \end{split}                                                       \tag{442}
$$
$X=0$ 时扣款仍为零。注意补偿用 $5/4$，即末轮的 $w_0$。

**证明。** (423) 的逐点凸性不等式不要求跨轮比较。只需在每个不跳段内按 (441) 把真实排除标志换成 $b_{c,g}\xi_q$。冻结本段的列表。取 $L_i(q)$ 如 CREDIT §2.2。原来在后缀上乘 $P_q L_i(q)/D_q^0$，现在改乘
$$
              (P_q/D_q^0) L_i(q)/\varphi_q .
$$
$P_q/D_q^0$ 非降。令 $T_q=w_0\sum A_i(q)$，$y_q=q/\varphi_q$，二者非降。此时
$$
 L_i(q)/\varphi_q=A_i(q)
       \begin{cases}T_q&T_q\le y_q,\\
               2y_q-y_q^2/T_q&T_q>y_q.
       \end{cases}
$$
右边也非降，且至多为 $a_i\min(w_0\sum a_i,2Q)$。因此包括最后一项在内可作同一非负增量分解，末项乘 $P_\infty/D_\infty^0$ 及上述上界。各段相加时只有最后无跳转段能用到末项。这里 $\xi_q$ 在方括号内，未对它作分部求和。即证 (442)。

## 2. 绝对整数的选取

采用 [curve.csv](code/receipts/curve.csv) 的第二行中交替出现的起点和整数 $x$，$\xi_q=x/1000$，直到下一起点之前。共有 61 段，其中 $q<401$ 各一段，后八段的起点和 $x$ 如下。

|$q$ 起点|401|601|1009|2003|4001|10007|30011|100003|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$x$|840|828|854|929|929|966|989|1000|

余下各行中前两列为 $101,g$，随后三组三元组为 $1000 b_{c,g}$、取到下界的剩余类和组首，按 $c=01,10,11$ 的次序。例 $c=10$ 时 $g=3,15,21$ 对应 $.475,.294,.367$。这些系数还要乘 $\xi_q$。

下面给 (441) 的完整计算。按 [CREDIT §3](CREDIT.md) 的相同 1398 组、CRT 算法和 $2^{84}$ 倍的上下值推进 $D_q^0$，其中 $D_q^0$ 仍是按 $1-2/q$ 的乘积。只在每个 $q$ 取除法界时先乘 $\varphi_q$，即将 $2^{70}\varphi_q D_q^0/q^2$ 夹在两个整数之间。若 $q<401$，把当前的 $D_q^0$ 定点整数乘 8 后除以 $5q^2 2^{14}$，其余与原法相同。所有上侧之和为 2499021635201097851，末端下侧 $e=2698664226$ 不变。分子在 128 位内，总和加末端在 64 位内。

每组 $i$ 上侧质量和为 $m_i$，$x_i$ 为该组的 $x$。令 $a_i(c,g)$ 是在 $(z,R)=g$ 的全部 $z$ 上，下述值的最小值
$$
 e+\sum_{\substack{\text{组 }i\text{ 之后的 }q\\
                         \mathcal M_c(qz)=0}}
       \left\lfloor 2^{70}\varphi_q\underline{D_q^0}/q^2\right\rfloor ,
$$
其中单元素组再包括本身，$\underline{D_q^0}$ 为下侧递推值。负项则始终包括全组。于是只需
$$
       (1000 b_{c,g})\sum_{j\ge i}x_jm_j\ \le\ 10^6 a_i(c,g)
                    \qquad(\text{全部 }i,c,g).                     \tag{443}
$$
选取 $x$ 时从末段向前，每段取使 (443) 对 $c=10,\ g=3,15,21$ 和上述三个指定 $b$ 在该段每个组首成立的最大 $0\le x\le1000$ 整数。只用于选参数。再独立对所有组首取小，令 $1000 b_{c,g}$ 为不超过 1000 且符合 (443) 的最大整数。分母总和为 1458860641451927907488，乘法及后缀和用 Python 整数。此项复核覆盖 $1398\cdot96=134208$ 个不等式，各 $a_i$ 已取该 gcd 类所有剩余类的最小值。另用 fibrekit 的素数表独立重做上下取整，在输出的 96 个限制位置用 5760 个单位直接试除、复核下侧和与商，不走 CRT 张量。

## 3. 递推中的替换和复核

按 (425) 的相同范围。取 $s=101$，在 (426) 中将 $\theta$ 换为 $\xi_p\theta$，$b_1,b_2$ 用本篇的 $b_{c,(z_i,R)}$。两标记的 $z_i$ 以后只乘 $>13$ 的素因子，gcd 不变。101 起按 (442)，其余幂仍放在 $B$ 中。分组时在 TWOMARKS §4.1 的条件上另要求 $\xi_p$ 固定。组内 $0\le\xi_p\theta\le1$，(426) 的单调性、(427)–(430) 的递推、共用四角点以及整数位数证明逐项不变。

在本目录运行

~~~sh
bash code/curve.sh
python3 -I -B -S code/curve.py .work/curve.txt | cmp - code/receipts/curve.csv
python3 -I -B -S code/curve.py check code/receipts/curve.csv | cmp - code/receipts/curvecheck.txt
python3 -I -B -S code/curveproof.py | cmp - code/receipts/curveproof.txt
~~~

第一步保留了旧参数逐字节对照。末行取 $101\le q\le149$ 的十轮，$q=127$ 处将 $w$ 从 2 变为 $5/4$。在这个短区间用 $K=1/40000$、同一列 $\xi_q$，逐张重算短后缀允许的 $b$，不从全区间的 (441) 推出部分区间成立。12 棵完整树的全部 12276 个节点，计 49152 条初始及跳转新标签，按有理数核 (442) 均通过。

小参数用相同的 61 段，但只重算其中 $p\le521$ 的算子，不以此为部分区间的费用上界。

~~~sh
bash code/twomarks.sh 24 1 101 test
python3 -I -B -S code/markscheck.py test .work/marks_24_1_101_test.txt | cmp - code/receipts/curve_marks.txt
~~~

78 组、92 颗素数、三角点共 276 次正算子，独立复算 5616 个输出和 44361 个初始积的 22545579 次约数访问，最终三种价格整数一致。主程序 11.925 秒，Python 415.072 秒。

## 4. 缩短角点之间的距离

按 [TWOMARKS §2.1](TWOMARKS.md) 的 $T_0$ 初筛。通过模 15 必要条件的 $g$ 个数、$1000b_{c,g}$ 的最小值和最大值按 $c=01,10,11$ 依次为 $(16,492,815),(16,0,475),(24,0,815)$。对 10 更有 $3\mid g$。因此只为控制 10 时，可在 (426) 中用 $(0,475/1000)$ 为两个端点。其它类也可将 $1000b$ 先截小至 475 再用此法，但也许更贵。

精确地，固定整数 $1\le l\le1000$，改用 $\tilde b=\min(b,l/1000)$，(441) 逐项仍成立，(442) 不变。两项 $\tilde b_1,\tilde b_2$ 以 $1000\tilde b_i/l$ 为角点坐标，取 $0,l/1000$ 两个端点。每个角点的 (426) 中 $\xi_p$ 改乘 $l/1000$。如原 §3.1 的论证，每套固定策略都被同一套角点表的凸组合控制。一切乘以 $1000$ 算的初值角点权，现改乘 $l$，初值除数也改为 $l$，其余不变。角点更近时不须在四种目标之间改变 GRH 假设，本步也不依赖任何零点假设。

独立复核的命令为

~~~sh
bash code/halfcorners.sh 24 1 475 test
python3 -I -B -S code/markscheck.py test .work/half_24_1_475_test.txt | cmp - code/receipts/halfcheck.txt
~~~

小表主程序墙钟 17.949 秒，完整 Python 核验 325.755 秒。三个角点的 276 次转移、5616 个格和 44361 个 $T_0$ 上的三类初值均一致。

## 5. 对 10 类增加试除轮，仍用三个角点

限于 (425) 的 $c=10$。§4 的必要条件保证 $3\mid d$，对一次幂 $D=dq$ 而言，检查 $\mathcal M_{10}(dq)$ 就只剩模 5005 的互素性。取
$$
 (\ell_i)=(5,7,11,13,17,19,23),\quad
 R_s=\prod_{i=1}^s\ell_i,\quad
 \mathcal M_{10,s}(dq)=\mathbf1_{(2dq+1,R_s)=1}.
$$
$s=4,6,7$ 时 $R_s=5005,1616615,37182145$。素数 $2dq+1>23$ 必通过此检验。只以之必要，不以之充分。用 $\mathcal M_{10,s}$ 替换 (441) 的 $\mathcal M_{10}$ 后，(442) 和 [WEIGHTMARK (449)](WEIGHTMARK.md) 的分部求和逐字适用。

### 5.1 混合进制复核

在 §2 的 1398 个组上从大到小加入 $q$ 的下侧整数质量。单元素组先加入再取值，其它组先取值再加入。在第 $i$ 轴，格点为 $q\bmod\ell_i$，外层的序号按第一轴变化最快排列。过轴时，固定其它坐标，输出第 $t$ 格为整行之和减去原第 $t$ 格。尚未过的轴在 0 处没有质量，因为 $q>97$。因此过完全部轴，在坐标
$$
 t_i=\begin{cases}
       0 & \ell_i\mid d,\\
       -(2d)^{-1}\pmod{\ell_i} &\ell_i\nmid d
     \end{cases}
$$
处得到恰好通过筛的质量。所有坐标可由某个 $3\mid d$ 同时实现。按零坐标的指标集合 $F$ 分类，取该类通过质量的最大值，从总下侧中减去后加 $e$，得 $a_j(F)$，$j$ 为组号。中间行和均不超过 §2 的上侧总质量，64 位足够。$s=4$ 时和 §2 全部 $22368$ 格相同。$s=6$ 时将最后两轴取 0 也逐格相同。

取 [aux6.txt](code/receipts/aux6.txt) 的 61 个 $x$ 和 16 个 $\beta_g$，$g=3(d,5005)$。$s=6$ 时 $(\alpha_{17},\alpha_{19})=(880,900)$。令 $F^+=F\cap\{5,\ldots,s\}$。验算的整数条件是
$$
 a_j(F)\cdot10^6\,1000^{|F^+|}
 \ \ge\ \left(\sum_{i\ge j}m_i x_i\right)
       \beta_g\prod_{r\in F^+}\alpha_{\ell_r},
 \qquad
 b(d)=\frac{\beta_g}{1000}\prod_{r\in F^+}\frac{\alpha_{\ell_r}}{1000}.
                                                               \tag{450}
$$
和式按组首从小到大编号。于是 $b(d),\xi_q=x_j/1000$ 满足增强的 (441)。例如 $s=6$ 时 $g=3,15,21,105$ 的 $\beta_g$ 为 $530,363,426,185$。构造 $x$ 时，倒序每段在这四类、辅助坐标都非零时按 $530,363,426,203$ 暂定约束，取不超过 1000 的最大可用整数。最终对每个 $g$ 连同所有辅助坐标类型一起向下取 $\beta_g$。只依赖 (450) 的验算。

### 5.2 在读到辅助素数时共同缩小扣款

在 17 之前记录 $\beta_g/1000$。辅助素数 $\ell$ 对应的跳转指数 $k\ge1$ 时，把**两条**记录以后的扣款系数同时乘以 $\alpha_\ell/1000$，即使某条未选取因子 $\ell$ 也照乘。$k=0$ 保持原值。于是每个可见记录的实际系数都不超过 (450)，理由是每个 $\ell\mid d$ 都必有过正跳转。所有新轮都在 101 之前，之后的跳转不改变这些模数的 gcd。抽取次序按 [WEIGHTMARK §5](WEIGHTMARK.md)，首轮采用 $\beta$ 排序，公共缩放保持次序。

具体算子只需在这些单素数组把角点 $h$ 的正跳转延续值 $H_{1,h}$ 换成
$$
 \left\lceil\frac{\alpha_\ell H_{1,h}+(1000-\alpha_\ell) H_{1,00}}{1000}\right\rceil
$$
（定点整数）。这里 $00$ 指两个扣款系数都为零的角点。理由为先按实际确定的缩小系数应用 (449)，再对扣款后的价值插值。固定动作及抽取策略下每个增量乘以对应系数，是系数的线性函数，其余支出及末项与系数无关。继续沿同一策略的总价是两个端点总价的上述凸组合。各端点单独优化动作仍给上界。其余轮的公共缩放可按同一理由逆序处理。抽取概率仍由零角点确定，三张表的同一输入格使用同一概率。不在筛前随机决定是否使用扣款。对 $s=6$ 用 $l=530$。这一步及 (450) 均无 GRH。

### 5.3 重放

先按 §3 生成 .work/curve.txt。之后运行

~~~sh
bash code/sign10.sh 4
bash code/sign10.sh 6
python3 -I -B -S code/sign10.py check 4
python3 -I -B -S code/sign10.py build 6 | cmp - code/receipts/aux6.txt
python3 -I -B -S code/sign10.py check 6 | cmp - code/receipts/auxcheck6.txt
bash code/auxmarks.sh 24 1 6 4 test
python3 -I -B -S code/markscheck.py test .work/aux_24_1_6_4_test.txt | cmp - code/receipts/auxtest6.txt
~~~

$s=6$ 的 89472 个不等式全过。对每类限制系数的一个见证独立按 CRT 还原 $d$，用 fibrekit 重列 1077846 颗素数，合计 68900596 次直接 gcd 检验，与变换值全同。
小表主程序 13.924 秒，独立 Python 252.350 秒。76 组、92 颗素数、276 次转移，5472 个输出和 1226 个初值的三张角点表均相符。

### 5.4 再加 23

$s=7$ 的相同检验取 $(880,900,930)$，四个暂定系数为 $550,396,446,243$，最终这四项为 $550,396,446,207$。全部系数与时间段见 [aux7.txt](code/receipts/aux7.txt)。$l=550$，三个公共缩放在 17、19、23 的正跳转分别操作。沿用 §5.1–5.2；这个变体与 $s=6$ 是独立的两套上界。取最后一轴 0 时与 $s=6$ 的 89472 格完全相同。原数据 SHA-256 见 [auxcheck7.txt](code/receipts/auxcheck7.txt)。

~~~sh
bash code/sign10.sh 7
python3 -I -B -S code/sign10.py build 7 | cmp - code/receipts/aux7.txt
python3 -I -B -S code/sign10.py check 7 | cmp - code/receipts/auxcheck7.txt
bash code/auxmarks.sh 24 1 7 4 test
python3 -I -B -S code/markscheck.py test .work/aux_24_1_7_4_test.txt | cmp - code/receipts/auxtest7.txt
~~~

在 §5.3 后执行。变换 1334.411 秒、主程序 506.365 CPU 秒。独立检查用 77.687 秒，178944 个 (450)、128 个限制处、137770147 次直接 gcd 检验均通过。78 组小表与 Python 核对分别用 18.435 秒和 226.260 秒，核 276 次转移、5616 个数值，初值核 1226 组。
