# 双指标余项只检验较小的共同低位

## 1. 付费公式（P-GRH-131 · PROVED）

沿用 [HARDY §1](HARDY.md) 的原 (12)、同一新旧历史和首次到达的检验向量 $f$。**这里不要求 $b=1$。** 本篇不使用 GRH。$\mathcal A$ 为同一有限面板中任选的 [TWOINDICES (548)](TWOINDICES.md) 形状，$j\ge2048$，不要求 (549)。保留单个 parity 和每颗一个固定目标，可选取其中若干颗或只抽出其非零型。写
$$
\begin{gathered}
  X=2^j<p=2qtb+1\le2X,\quad q>t>X^{2/5}\text{ 为素数},\quad
  b<X^{1/5}<\sqrt t,\quad a_1=\ell_1 u,\ a_2=\ell_2 v,\quad
      \{\ell_1,\ell_2\}=\{q,t\},\quad u,v<X^{1/10}<T=t^{1/4},\\
  h=\ell_2 e_1,\quad g=\ell_1 e_2,\qquad
  e_1=b/u,\quad e_2=b/v,\quad d_p=[e_1,e_2]\mid b,\quad
  q>t\ge H=2^{819},\quad t>q^{2/3}.
\end{gathered}                                                     \tag{586}
$$
$a_1=M/h,a_2=M/g$，$M=(p-1)/2$。因 $qt\le X$ 得最后一式。对同一 $q,t,b$ 至多一颗，同一 $q,t$ 允许很多颗，两轴可交换。写 $R_p$ 为该 parity 上非零目标的最大表示数。若也抽出零型，则用其与 $(h,g)$ 的最大值作为 $R_p$。可用已证的上界代替。定义
$$
\begin{split}
 A_p&= I(d_p) R_p/(hg),\qquad I(d)=\prod_{\ell\mid d}(1-\delta_\ell)^{-1},\\
 P_q^2&=\max\left\{\left(\sum_{p:q_p=q}A_p\right)^2,
  \sum_{p,p'\in\mathcal A:q_p=q_{p'}=q}
      A_p A_{p'} \frac{(e_1,e'_1)(e_2,e'_2)}{I((d_p,d_{p'}))}\right\},
 \quad P=\Big(\sum_q P_q^2\Big)^{1/2}.
\end{split}                                                        \tag{587}
$$
乘积取不同素数。平方和含有序自对。与 (542) 不同，这里不在公因数中保留 $t$，也不用 $I(t)$。定义 $P_q^{\rm near}$ 为 (587) 只取 $2048\le j<2^{24}$ 的同一行（两端均限制），$P^{\rm near}$ 为其二次范数。

**结论。** 在 [BLEND §2](BLEND.md) 首次到达的实际历史中，$\mathcal A$ 的并集比例 $Z_q$ 满足
$$
 \boxed{\qquad \langle f,Z\rangle\le P+P^{\rm near}+2^{-80}.\qquad}      \tag{588}
$$
因而在 (336) 中可以先取出这些类型，把右边的量加到 (336) 左端，不改变右端。这里 $0\le f_q\le5,\ \sum_q\kappa_q\mathbb E f_q^2=1$，$\alpha_{V,t}$ 的平方在实际使用的全部 $t$ 上的期望和 $<1/25$（[HISTORY (269)](HISTORY.md)）。仅消去这一级历史与交叉因子，**没有证明 (587) 足够小**。这条替换不依赖于 (548) 以外的素数如何分布。

## 2. 先固定所有的较小位

对同一 $q$，在 $\mathcal F_{\sqrt q}$ 处（读完素数 $\le\sqrt q$ 的全部 primary 块）已知每颗两轴模 $e_1,e_2$ 的值，但未读任何 $t$。令 $L_p$ 为给定低位和 $t$ 块值后在 $q$ 块的命中比例。记
$$
  L_{qt}=\sum_{p:q,t}L_p,\quad
  u_p=\int L_p\,d\mu_t,\quad U_{qt}=\sum_{p:q,t}u_p,\qquad m_q=\sum_t U_{qt}.
$$
积分只读 $t$ 的 Haar 分布。$U_{qt},m_q$ 均为较小位的函数。若 $m_q$ 对一类标签求和，则
$$
  \mathbb E_P m_q^2\le P_q^2,\qquad\sum_{p:q_p=q}A_p\le P_q.          \tag{589}
$$
第一式对乘积先用 [D-CRIT (4)](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) 付 $I([d_p,d_{p'}])$，只需较小位。Haar 下固定两轴的共同余类，比例条件均值至多原全周期均值乘 $(e_1,e'_1)(e_2,e'_2)$。另一颗按实均值积分，给出 (587)。第二式直接用最大值的第一项。若同一小素数在两颗分居不同轴，分母 $I((d_p,d_{p'}))$ 可以大于分子，第一项不一定冗余。

## 3. 同一 $t$ 上的二次矩

对任意固定 $q,t$，在原历史上有
$$
                \mathbb E_P L_{qt}^2
          \le 2^{21} q^{-5/8}\sum_{p:q,t} A_p.                       \tag{590}
$$
这也包括 $p=p'$。固定第二颗 $p'$，第一颗的 $b$ 记为 $b$，取
$$
             l=b/(b,d_{p'}),\qquad 1\le l<\sqrt t .
$$
对 $L_pL_{p'}$ 用 D-CRIT (4)，只须付 $2I(d_{p'}) I(l)$，因为 $t$ 是共同的一整块，新增的其它素数均整除 $l$。在 Haar 下固定 $t$ 以及第二颗的全部小位，则第一颗带 $q$ 的那条轴还有至少 $q\max(1,l/T)$ 个均匀值。确实，该轴的小周期 $e=b/u$ 或 $b/v$，且 $e/(e,d_{p'})\ge l/T$。对另一轴任意取值，能完成和式的至多一个，故第一颗比例的条件均值 $\le T/(ql)$。再积掉第二颗，得
$$
   \mathbb E_P L_pL_{p'}\le 2A_{p'}\,I(l) T/(ql).
$$
这里对两颗各自的 **比例** 求积，没有先令两颗在同一 $q$ 块点上命中。每个 $l$ 至多对应 $\tau(d_{p'})$ 个 $b$，因为 $b/l\mid d_{p'}$。因此第一颗的和至多
$$
         2 A_{p'} \frac{T}{q}\,\tau(d_{p'})(1+\tfrac12\log t)^2.     \tag{591}
$$
用了 $I(l)\le\tau(l)$ 及调和和的平方。对任意奇 $d$，有 $\tau(d)\le 2^{20}d^{1/5}$。局部在素数 $\ge32$ 用 $a+1\le2^a$，在另外十颗上各用 $a+1\le4\cdot3^{a/5}$（至 4 直接核，此后连续项之比 $\le6/5$）。$d_{p'}<\sqrt t$，又 $(1+\tfrac12\log t)^2\le t^{1/40}$ 从 $\log t=567$ 成立且右端增长更快，所以得到 (590)。

令 $D_{qt}=L_{qt}-\mathbb E_P[L_{qt}\mid\mathcal F_{t^-}]$，$D_q=\sum_tD_{qt}$。这是按 $t$ 递增的 martingale 差之和，与 $\mathcal F_{\sqrt q}$ 上的函数正交。由 (590) 和 (589)，
$$
 \sum_q\mathbb E D_q^2\le 2^{21}\sum_{q>H}q^{-5/8}P_q
       \le 2^{22} H^{-1/8}P < 2^{-80} P\qquad(P>0).                  \tag{592}
$$
用 $\sum_{n>H}n^{-5/4}\le4 H^{-1/4}$。$P=0$ 时左右都为 0。故
$\|m+D\|\le P+2^{-81}$。这里保留正交性，若先对每个误差开平方会丢掉这一点。

## 4. 较小位高阶矩

要把实际核的密度 2 进一步换成接近 1，须限制它与 $U_{qt}$ 同时偏大的程度。以下估计不假设各 $b$ 独立。对任意正整数 $s$ 和固定 $q,t$，
$$
 \boxed{\quad
  \|U_{qt}\|_{L^s(P)}
     \le12 q^{-2/3}t^{-5/12}(1+\tfrac12\log t)^{(2^{s+1}-2-s)/s}.
       \quad}                                                     \tag{593}
$$
将 $s$ 次幂展开成有序 $s$ 元组，允许重复。令 $B_0=1,\ B_i=[B_{i-1},b_i]$，
$l_i=B_i/B_{i-1}=b_i/(b_i,B_{i-1})$，故 $B_s=\prod_i l_i$。先付 D-CRIT (4) 的 $I(B_s)\le\prod_i\tau(l_i)$，之后只对小位取 Haar 积分。若 $B_i$ 有额外位，可扩展无关的 Haar 坐标以写条件期望。

给定模 $B_{i-1}$ 的两轴，令 $a=e_1/(e_1,B_{i-1})$，$a'=e_2/(e_2,B_{i-1})$，二者至少 $\max(1,l_i/T)$。$u_{p_i}$ 对剩余小位的 Haar 条件均值是在两个剩余陪集上的完整命中比例，大小的积是 $L=qt aa'$。因 $aa'\le b_i^2$，所以 $4L/p_i\le2b_i\le2(qt)^{1/3}$。用 [UNIFORM (165)](UNIFORM.md) 的一个陪集对，非零目标的命中数 $\le3L^{1/3}$；零目标至多 $b_i$ 个解，也有同一个界。于是其 Haar 条件均值至多
$$
          3(qt)^{-2/3}\min(1,(T/l_i)^{4/3}).                         \tag{594}
$$
在此处把 $u_{p_i}$ 中已平均过的 $t$ 和 $q$ 看作该单颗自己的 Haar 变量。真实共同的 $t$ 在 (590) 已另行处理。在 (594) 里分别先积最后一颗再往前，乘积得到每个元组的界。

固定 $l_1,\ldots,l_s$，$b_i/l_i\mid B_{i-1}$，所以元组数至多
$\prod_i\tau(B_{i-1})\le\prod_i\tau(l_i)^{s-i}$。按基线 [WINDOWS §1.2](../n-tail-20261213/WINDOWS.md) 的有序因子数 $d_k$，$\tau(l)^a\le d_{2^a}(l)$，因为每乘一次 $\tau$ 可用非负整数矩阵的行列和编码。又
$$
  \sum_{l\le y}d_k(l)\le y(1+\log y)^{k-1},\qquad
  \sum_{l\le\sqrt t}d_k(l)\min(1,(T/l)^{4/3})
      \le4T(1+\tfrac12\log t)^{k-1}.
$$
后式对非增权部分求和，用从 0 到无穷的积分 $4T$。取 $k=2^{s-i+1}$，幂次和为 $2^{s+1}-2-s$，再开 $s$ 次方即得 (593)。

## 5. 在检验向量上消去远端的密度代价

把 $m_q$ 中 $j<2^{24}$ 的部分记为 $m_q^{\rm near}$，其余按上标 $\infty$ 标记。因 $t$ 没有旧 top，[HISTORY §1.1](HISTORY.md) 给实际条件密度 $\le\min(2,1+2\alpha_{V,t})$。于是逐点
$$
      Z_q\le\sum_tL_{qt}
      \le m_q+D_q+m_q^{\rm near}+2\sum_t \alpha_{V,t}U_{qt}^{\infty}.
                                                                    \tag{595}
$$
接下来只对最后一项的内积付款。此处 $t>2^{6710886}$，由 $\log2>.693$ 统一用 $\log t\ge4640000$。取 $s=14$ 时，(593) 的对数因子不超过 $t^{1/128}$；指数 $<2340$，在下端 $\log(1+\tfrac12\log t)<15$ 且 $2340\cdot15<4640000/128$，之后比值递减。写 $a_q=\mathbb E f_q^2,\ b_t^*=\mathbb E\alpha_{V,t}^2$。因 $0\le f_q\le5,\ 0\le\alpha_{V,t}\le1$，Hölder 指数 $14,28/13,28/13$ 给
$$
 2\mathbb E(f_q\alpha_{V,t}U_{qt}^{\infty})\le
      24\cdot5^{1/14} q^{-2/3}t^{-5/12+1/128}
                         (a_q b_t^*)^{13/28}.                        \tag{596}
$$
没有交换 $f$ 与实际条件核。$\sum a_q\le1,\ \sum b_t^*\le1$，后式只计使用的 $t$。令 $2^i<q\le2^{i+1},\ 2^h<t\le2^{h+1}$，则 $6710886\le h\le i$。在两段上分别求 $13/28$ 次方和，上界为 $2^{15i/28},2^{15h/28}$。故 (596) 合计至多
$$
     32\sum_{i\ge6710886} 2^{(15/28-2/3)i}
                 \sum_{h\le i} 2^{(15/28-5/12+1/128)h}
     < 2^{-24000}.
$$
内层指数大于 $.12$，和至多末项的 14 倍。两指数之和 $=-1/84+1/128<-1/250$，外层几何和至多首项的 400 倍。结合 (592)、(595)、(589) 及 Cauchy 得 (588)。全程没有使用其它标签的分布假设，完成这部分付款。

## 6. 计算复核

~~~sh
python3 -I -B -S code/twolevel.py | cmp - code/receipts/twolevel.txt
~~~

[收据](code/receipts/twolevel.txt) 用有理数检查 (590)–(596) 的舍入，包括两个几何级数的常数。另取 $q=563,t=487,b=1,3,13,15$，$p=2qtb+1$ 均为真惰性素数。为有实例可检验，在 $\mathbb F_p^\times$ 中取指定阶的循环子群，$u,v\in\{1,3\}$ 各自须整除 $b$，两轴均试，目标为 $0,1,3,p-1,8,34$。这些底数只检验群上恒等式，不断言真底数 9、25 具有相应阶。120 个目标合计 252 个解。按小位共同周期和 $t$ 位所在轴，重新数 9624 个有序配对的两个 Haar 积分，其中 4752 个 $t$ 不在同一轴。用立方核对 720 次 (594)，并把 $4^6$ 个元组按 $l_i$ 分为 154 组，最大重数 256，均满足 §4。真素数形状的空样本见 [TWOINDICES §4](TWOINDICES.md)。
