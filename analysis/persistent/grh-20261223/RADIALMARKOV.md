# 共同倍数核中素因子指数的压缩

## 1. 一个素数上的精确边际（P-GRH-45 续，PROVED）

本篇不用 GRH。将 [LOWDIAGONAL (2860)](LOWDIAGONAL.md) 左侧按行和归一化，保留非负的常分量，再区别其它分量涉及多少个素数。这里检索了基线 n-tail、D-CRIT 和本目录关于 Markov 核、Wasserstein 收缩、最大相关和正交分解的可用证明。未找到适用于下列具体核的常数；外部原文未核，不作为依据。下面给出所需的全部论证。

设 $\ell$ 为奇素数，$i=I(\ell)=4/3$（$\ell\le31$）或 2（其余），$y=\ell-1,\ t=1/y$。对 $a,b\in\mathbb Z_{\ge0}$ 记
$$
 \begin{gathered}
 k(a,b)=i^{\mathbf1_{a+b>0}}\ell^{-\max(a,b)},\qquad
 m(a)=\sum_b k(a,b)=
  \begin{cases}1+it,&a=0,\\ i\ell^{-a}(a+1+t),&a\ge1,\end{cases}\\
 B_\ell=\sum_a m(a)=1+i\frac{3\ell-1}{(\ell-1)^2},\qquad
 \pi(a)=\frac{m(a)}{B_\ell},\qquad
 P(a,b)=\frac{k(a,b)}{m(a)}.                                        \tag{3243}
 \end{gathered}
$$
$x\mapsto Px$ 是马尔可夫平均，$\pi$ 是可逆概率测度。令 $\Pi$ 为关于 $\pi$ 的常数投影。结论是在 $L^2(\pi)$ 的二次型次序下
$$
        \boxed{\quad 0\le P-\Pi\le \lambda_\ell(1-\Pi).\quad}         \tag{3244}
$$
这里 $1$ 表示恒等算子。可以直接取 $\lambda_\ell=1/2$，还可以用下表或 $\ell\ge37$ 时的 $\lambda_\ell=1/2-1/\ell$。
$$
\begin{array}{c|rrrrrrrrrr}
 \ell&3&5&7&11&13&17&19&23&29&31\\\hline
 1000\lambda_\ell&465&457&456&464&467&472&475&479&483&484
\end{array}                                                         \tag{3245}
$$

### 1.1 无穷矩阵的证明

$B_\ell$ 用 $\max(a,b)=h>0$ 时有 $2h+1$ 项求得。由对称和 Jensen，$P$ 自伴且为 $L^2$ 压缩。将 $k(a,b)$ 写成
$$
  (1-i/\ell)\mathbf1_{a=b=0}+
      \sum_{h\ge1} i(1-1/\ell)\ell^{-h}\,
                     \mathbf1_{a\le h}\mathbf1_{b\le h}
$$
即见正半定，先对有限支撑，再取极限。常向量是特征值 1 的向量，故 $P-\Pi$ 正半定。

$P(a,\cdot)$ 随 $a$ 按随机序非降。对 $a\ge1$ 和下限 $1\le j\le a+1$，下尾 $b<j$ 的概率为 $j/(a+1+t)$，增加 $a$ 时下降。对 $j>a+1$ 比较上尾，相邻旧、新概率之比为 $(a+2+t)/(\ell(a+1+t))<1$。从 $a=0$ 到 1，任意 $j\ge1$ 的上尾比为 $i(2+t)/(\ell(1+it))\le1$，只需 $i\le\ell$。

对递增 $H(a)=a+w a^2,\ w\ge0$，若
$$
     (PH)(a+1)-(PH)(a)\le\lambda_\ell[H(a+1)-H(a)]                   \tag{3246}
$$
对每个 $a\ge0$ 成立，则 $H$ 距离下的 Lipschitz 常数经过 $P$ 后至多为原来的 $\lambda_\ell$ 倍。确实按相邻差与上尾概率求和，再用上尾差非负。二次多项式的所有矩都收敛，故可迭代。取 $w=0$ 就有 $\lambda_\ell=1/2$，因为 $a\ge1$ 时
$$
             (PH)(a)=a/2+t/2+\frac{t(1+t)}{2(a+1+t)},
$$
而 $a=0$ 时真均值 $it(1+t)/(1+it)\ge t$。

若 $f$ 是中心化的有限支撑函数（也可先取有限支撑再减均值），Lipschitz 常数为 $L$，则由独立复制的方差公式
$$
 \|P^n f\|^2\le L^2 \lambda_\ell^{2n}{\rm Var}_\pi H .
$$
而对单位 $f$，反复用 Cauchy 及自伴性给
$\langle f,Pf\rangle^{2^j}\le\langle f,P^{2^j}f\rangle$。令 $n=2^{j-1}$，右边就是 $\|P^n f\|^2$，取 $2^j$ 次方根后令 $j$ 增大，得所需上界。中心化的有限支撑列的线性闭包包含整个均值零空间。因而 (3244) 对所有 $L^2$ 函数成立。这一步没有将有限主子式的最大特征值当作无穷极限的上界。

### 1.2 严格常数的有理证书

依 $\ell=3,5,\{7,11\},[13,31],[37,\infty)$ 五种情况分别取
$$
                   w=1/14,\quad 3/5,\quad5/(2\ell),\quad2/\ell,
                            \quad4/\ell .
$$
令 $r_a=1$（$a>0$），$r_0=i$。由等比级数，
$$
\begin{split}
 G_a&=3y^3a(a+1)+6ay^2+6y(y+1)\\
    &\quad +w\big[y^3 a(a+1)(2a+1)+6a^2y^2
                     +12ay(y+1)+6(y+1)(y+2)\big],\\
 X_a&=r_aG_a,\qquad Y_a=6y^2((a+1)y+r_a),\qquad PH(a)=X_a/Y_a.
\end{split}
$$
故只须检查
$$
        \lambda_\ell(1+w(2a+1))Y_a Y_{a+1}
                          - X_{a+1}Y_a+X_aY_{a+1}\ge0.               \tag{3247}
$$
对 (3245) 逐个查 $a=0,1,2$。此后关于 $a$ 的次数至多 4，从 $a=3$ 起的第 0 至 4 阶前向差非负。对 $\ell\ge37$ 将左侧乘 $2\ell^2$，$a=0$ 与 $a\ge1$ 分开。所得多项式关于 $\ell$ 次数至多 8，后一种关于 $a$ 至多 4。在 $\ell=37$（后一种另有 $a=1$）处，所有这些阶数内的单、双变量前向差均非负。各整数点由 $\binom{n}{i}$ 的 Newton 展开得非负。此展开直接由移位等于恒等加前向差的二项公式给出。

[证书](code/receipts/radialmarkov.txt) 开头十行给出 (3245) 的三项初值和五项差分。后面 large 行依次记录 $a$ 起点、$\ell$ 差分阶、对应的各阶 $a$ 差分，整行均零的省略。可由 [程序](code/radialmarkov.py) 的 num、gap 和 diff 直接重算。程序还在更大的网格验多出的差分全零。

## 2. 只保留少数素数上的条件平均（P-GRH-45 续，PROVED）

设 $\mathcal L$ 为任一有限奇素数集，$\mathcal S$ 为这些素数生成的正整数半群，含 1。令 $\pi=\otimes_{\ell\in\mathcal L}\pi_\ell$，$B=\prod B_\ell$，$P_\ell,\Pi_\ell$ 分别作用在单个坐标上。有限维实向量值列 $F\in L^2(\pi)$ 也可用以下公式。定义
$$
 F_A=\prod_{\ell\in A}(1-\Pi_\ell)
                       \prod_{\ell\notin A}\Pi_\ell F,\qquad
 V_A=B\|F_A\|^2,\quad
 E_A=B\left\langle F_A,\left(\prod_{\ell\in A}P_\ell\right)F_A\right\rangle_\pi
                   \quad(A\subseteq\mathcal L).                     \tag{3248}
$$
$F_A$ 只需 $F$ 关于 $A$ 各指数的条件平均，随后在 $A$ 中逐个去掉常分量。空集只有 $B\|\mathbb E_\pi F\|^2$。则
$$
\begin{split}
 \mathcal K(F)&=\sum_{d,d'\in\mathcal S}
                 \frac{I([d,d'])}{[d,d']}\langle F(d),F(d')\rangle
                       =\sum_{A\subseteq\mathcal L}E_A,\\
 0\le E_A &\le \left(\prod_{\ell\in A}\lambda_\ell\right)V_A,
              \qquad\sum_A V_A=B\mathbb E_\pi\|F\|^2 .
\end{split}                                                        \tag{3249}
$$
特别对任意整数 $k\ge1$，
$$
 \boxed{\mathcal K(F)\le
    \sum_{|A|<k}E_A+2^{-k}
               \left(B\mathbb E_\pi\|F\|^2-\sum_{|A|<k} V_A\right).}  \tag{3250}
$$

**证明。** 任意两端的系数正是 $\prod_\ell k_\ell(v_\ell(d),v_\ell(d'))$。和绝对收敛，因为可用两端模平方的算术平均上界。乘积分解给 $\mathcal K(F)=B\langle F,\prod P_\ell F\rangle$。各坐标独立，不同 $A$ 的投影正交，展开 $\prod_\ell(\Pi_\ell+(1-\Pi_\ell))$ 得完整分解，所有投影均与 $P_\ell$ 交换。对 (3244) 在各因子相乘可先限制到有限维的单坐标函数子空间，在其上正半定矩阵的张量积正半定，再由简单张量和在 $L^2$ 稠密及算子有界延拓。逐实分量相加得 (3249)，用 $\lambda_\ell\le1/2$ 即得 (3250)。

### 2.1 对 (2998) 桥段本身的一个用途

对每个 $q$ 取 $\mathcal L=\{\ell:2<\ell<q\}$。记 $F_{q}(d)=\sum \Gamma_p/q^{a_p}$，和取 [REPORT §3.1.1](REPORT.md) 中 $2^{41}<p\le2^{256},\ q_p=q,\ r_p=d$ 的全部惰性素数，此处 $a_p=v_q(D_p)$。则
$$
       \mathfrak G_{\rm ax}\le
             \sum_q\kappa_q\mathcal K(F_q).                          \tag{3251}
$$
这只用了 $0\le Z_p\le1$，放大后可逐 $q$ 用 (3250)。**此处的 $\sum V_A$ 不假定小**，因为 $F_q$ 可以包含相同阶的多颗标签。下节的统一估计需要另有逐点界，不可直接代到 (3251)。该上界也可逐轮与原来的精确值取小。对 $q=3$ 取空乘积，$d=1$。

## 3. 全部轮的归一化质量（P-GRH-45 续，PROVED）

记 $B_{<q}=\prod_{2<\ell<q} B_\ell$。则
$$
              \sum_{q>97}\frac{B_{<q}}{(q-1)^2}
                        \le 2.068024882948566 .                     \tag{3252}
$$
$q,\ell$ 都为素数。因而对 $q>97$、$\mathcal L$ 为 $q$ 以下全部奇素数、$\sup_d\|F_q(d)\|\le1/(q-1)$ 的列，所有 (3250) 的第 $k$ 层起残价之和最多为 (3252) 右边乘 $2^{-k}$。

**证明。** 取 $Q=2^{24}$，以 $2^{-76}$ 上整，在每个奇素数先按已积累的 $B_{<q}$ 加一项（只对 $q>97$），再乘 $1+i(3q-1)/(q-1)^2$，每次向上。有限和上界 $2.049720944899514$，最后积上界 $516765.117761676321868$。余下按 [CENTER §2.3 (110)](CENTER.md) 取 $F$ 为终积、$h=6,\nu=2,\ c=0$。确实 $\ell>Q$ 时 $\log B_\ell\le 6/\ell+18/\ell^2$，对所有整数求二次项和至多 $18/Q$。其余步骤照 (110) 后的求和，尾上界 $.018303938049052$。这一项不用零点假设。

## 4. 重放

~~~sh
python3 -I -B -S code/radialmarkov.py | cmp - code/receipts/radialmarkov.txt
~~~
除 §1.2 的有限证书外，用几何尾和另核 682 个一阶、二阶合成矩及 (3246)。取至 127 的 30 个奇素数、下标 0 至 11，按全空间边际分别对 (3244) 左右两个差作有理消元，720 个主元均严格为正。取 $\mathcal L=\{3,5,7,11\}$、各指数 0 至 2，对 $p=26d+1$ 为素数的 32 项取向量 $(2\mathbf1_{p\equiv1\bmod3}-1,\mathbf1_{p\equiv2,3\bmod5},1)$，其它为零。直接逐对计算每个 $E_A,V_A$，逐项核 (3249) 且两处合计相同。最后对 1077846 个 $q$ 累加 (3252) 的有限项。[收据](code/receipts/radialmarkov.txt) 重放一致。
