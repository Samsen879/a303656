# 每个条件因子的共同 top 幂

## 1. 在完整新块留下的节省（P-NTAIL-256 · PROVED）

沿用 [PEEL §1](PEEL.md) 与 [BATCH §1](BATCH.md) 的全部历史、固定 targets 和四个 parity 中任一个。下文的 $D=[h,g]$ 为单标签周期，写
$$
 u=(h,g),\quad s=D/u,\quad q=P^+(D),\quad
 L=q^{v_q(D)},\quad U=q^{v_q(u)},\quad r=D/L,\quad
 C=(p-1)/(2D),\quad b=D/H .
$$
取 $0\le w_p\le1$。若 $z_p=0$，设 $\sigma_p=e_p=1$。若 $z_p\ne0$，设
$$
 \begin{split}
 \lambda_p&=\min\{b,\,5(s/U)^{1/3}\},\\
 \sigma_p&=\min\{b,\,5(s/U)^{1/3}+2/C\},\\
 e_p&=\min\{\sigma_p,\,5(s^2/D)^{1/3}+2/C\}.
 \end{split}                                                       \tag{P1}
$$
这里 $e_p$ 用 $D$ 归一化。对任意正整数 $m$，同一个标签可使用任意多次。取 [BATCH §1.1](BATCH.md) 的人工随机整数 $V$，则
$$
 \boxed{\quad
 \mathbb E_{P_{q^-}}\Big(\sum_{p:q_p=q}w_p\tau_p\Big)^m
 \ \le\
 \mathbb E\Big(\sum_{p:q_p=q,\ r_p\mid V}
       w_p e_p^{1/m}\sigma_p^{1-1/m}/L_p\Big)^m .\quad}            \tag{P2}
$$
这里允许任意整块历史，所用 $I(\ell)$ 取相应的边际上限且不超过 2。费用用于 (N) 的替代接口，无权把这些系数直接写入原 T。特别是两阶相等且 $L$ 大时，非零项每次提取所付的 $1$ 都可降到 $5L^{-1/3}+2/C$。零目标不降。

**证明。** 记 $d\mid r$，两轴同时给定模 $d$ 的余数后，未给定的部分是两个独立陪集，大小 $x=h/(h,d),\ y=g/(g,d)$。[PEEL (J2)](PEEL.md) 用了 $v=(u,d)\le u$。这里 $q\nmid d$，故 $v\le u/U$，并且
$$
 \frac{D^3}{d^3(xy)^2}=\frac{s v^2}{du}\le s/U,\qquad
      d=u/U\ \text{时等号成立}.                                   \tag{P3}
$$
用 [COSETS (C1)](COSETS.md) 的单对结果，非零目标概率至多
$5(xy)^{-2/3}+4/p$，再用逐行或逐列界。乘 $D/d$ 后至多 $\sigma_p$。$d=1$ 时左式为 $s^2/D$，故可降至 $e_p$。对零目标，剩余阶 lcm 是 $D/d$，非空时概率恰为 $d/D$。这些步骤首先对剩余**完整**陪集取平均，未使用解集投影的注入性。

照 (J1) 的逆序积分，设元组的低位 lcm 为 $R$。保留第一项的 $e_p$，再对第一项在各位置的选择取几何平均，得到
$$
       I(R)R^{-1}\prod_{i=1}^m e_{p_i}^{1/m}
                                \sigma_{p_i}^{1-1/m}/L_{p_i}.
$$
即使低位全部重合，新块也是各自已独立平均的量，因而 $d=r$ 仍用 (P3)。按非负权展开，$\Pr(R\mid V)=I(R)/R$ 给出 (P2)。

对同一 $D$，全体真实标签给出的加性误差可按
$$
   \sum_{p:D_p=D} 2/C_p\le 2(1+\log(2D))                           \tag{P4}
$$
计算。所有 $p$ 不同，整除 $9^D-1$，个数至多 $2D$，且 $C_p$ 为不同的正整数。仅在**矩展开后的上界**中用此加法，并未在历史上把条件概率平移。特别当用 $\sigma_p$ 代替两个系数时，每格只需 $\sum_{z_p=0}w_p+\sum_{z_p\ne0} w_p\lambda_p$ 和 (P4)。

**数值先验检查。** `python3 -I -B -S code/shared_power.py`。$7\le p\le10^5$ 的真实惰性素数，共 16984 个 $(p,d)$，其中 16434 个在 (P3) 右侧相对 $s$ 有严格节省，4807 个检查 $d=u/U$ 的等式。$p\le200$ 逐 parity 遍历全部 768 个陪集对及 93312 个目标实例，含 86 个非空零线及 652 个 $d=r$ 测试。小处所说节省只指 (P3) 的因子，逐点 min 可能仍由逐行界给出。

## 2. 用整数个标签再加一个分数次幂（P-NTAIL-257 · PROVED）

固定同轮，任选 $d=m+\theta$，$m\ge1$ 整数，$0\le\theta<1$。置
$$
  \gamma=1/d,\quad   b(r)=\sum_{p:r_p=r}w_p e_p^\gamma\sigma_p^{1-\gamma}/L_p,\qquad
      B(v)=\sum_{r\mid v}b(r).                                     \tag{P5}
$$
(P1) 的 $e_p$ 可和 $D_p\mu(F_p)$ 取 min，也可把 $e_p,\sigma_p$ 同时增至任一有效的首端、条件端上界，保持 $0\le e_p\le\sigma_p$。遇到零权或 $e_p=0$ 直接去掉该项。仍用 §1 的全部量词，设 $Y=\sum w_p\tau_p$。令 $V$ 由各奇素数 $\ell<q$ 的独立指数给出，$\Pr(v_\ell(V)\ge j)=I(\ell)/\ell^j$ 对 $j\ge1$ 成立。可同时在包含全部 $r_p$ 的任意公倍数处截断，记 $t(R)=I(R)/R$。则
$$
 \boxed{\quad
   \mathbb E_P Y^d\le
    \sum_{r_1,\ldots,r_m}\prod_i b(r_i)\ t(R)
       \left(\mathbb E[B(V)\mid R\mid V]\right)^\theta,
                \quad R=[r_1,\ldots,r_m].\quad}                  \tag{P6}
$$
$\theta=0$ 时去掉末因子。重要的是允许 $m$ 增长，不必写出实阶的 Taylor 多项式。

若 $F$ 是正函数，随整除非降，$F(xy)\le F(x)F(y)$，且
$$
                         B(v)\le K F(v)                            \tag{P7}
$$
对所有可能的 $V$ 成立（包括 1），则
$$
  \boxed{\qquad
             \mathbb E_P Y^d\le
                 K^d\mathbb E F(V)^d\,(\mathbb E F(V))^\theta .
         \qquad}                                                   \tag{P8}
$$
只需对原面板的低位 lcm 的约数检验 (P7)，因为余下的 $B(v)$ 等于取 gcd 后的值。这样可以控制互相极不均匀的格。例如 $F=\tau$ 为正约数个数时，约束的是所有约数上 $b$ 的平均。一个孤立的 $r$ 可以容许 $K\tau(r)$。

### 2.1 证明

取有序 $m$ 元组 $A$，$Y_A=\prod_{i\in A}w_i\tau_i$，$c_i=w_i\sigma_i/L_i,\ \rho_i=e_i/\sigma_i$。逆序积分并选首端给
$$
 G(A)=t(R)\prod_{i\in A}c_i\min_{i\in A}\rho_i
              \ \ge\ \mathbb E_P Y_A .
$$
对正的 $\theta$，按 $Y_A$ 加权，用 $x^\theta$ 的凹性（均值 0 时直接得零），
$$
 \mathbb E_P Y_A Y^\theta
       \le G(A)^{1-\theta}\Big(\sum_j G(A,j)\Big)^\theta .         \tag{P9}
$$
这里只用非负前缀的项，不对带符号的插值系数使用 (P2)。用
$$
 \min_{i\in A}\rho_i\le(\prod_{i\in A}\rho_i)^{1/m},\qquad
 \min_{i\in (A,j)}\rho_i\le
           \rho_j^\gamma(\prod_{i\in A}\rho_i)^{(1-\gamma)/m}.
$$
第二式在求和内。留给 $j$ 的指数就是 $\gamma$，因为整个和要取 $\theta$ 次幂，不能把此幂分配给各项。前缀每项的合计指数为 $(1-\theta\gamma)/m=\gamma$。用 $t([R,r_j])/t(R)=\Pr(r_j\mid V\ \text{成立}\mid R\mid V\ \text{成立})$，再把全部前缀的上界加起来即为 (P6)。整数情形直接用 (P2)。

条件于 $R\mid V$，$V/R$ 中各素数的指数独立，$\ell\mid R$ 时超出部分的尾概率取 $\ell^{-j}$ 或在截断处更小，其余不变。因为 $I(\ell)\ge1$，按同一组独立均匀数逐素数耦合可使商整除一个具有无条件分布的拷贝，故
$$
       \mathbb E[B(V)\mid R\mid V]\le K F(R)\mathbb E F(V).
$$
在 (P6) 中把 $t(R)$ 还原为 $\Pr(R\mid V)$，此事件内 $F(R)\le F(V)$，从而 (P6) 至多
$(K\mathbb E F(V))^\theta\mathbb E[B(V)^m F(V)^\theta]$，给出 (P8)。全程只在人工 $V$ 中使用独立性。无限指数时可以先截断再递增，或直接对有限前缀使用上述耦合。

### 2.2 数值反驳检查

`python3 -I -B -S code/real_prefix.py`。与 [BATCH §3](BATCH.md) 的七组实际面板同源，$d=1.5,2.5,3.5,4.5,6.5,9.5$，取真实 $e=D\mu(F)$，条件端非零用 $D/H$、零用 1。逐项把 $e^{1/d}/\sigma^{1/d}$ 用 $2^{-40}$ 网格上整，平方根用 $2^{-80}$ 网格分上下，lcm 更新前缀。513 个按 $Y$ 合并的状态，336 个矩，其中 240 个两步都严格，48 个低位 lcm 为 1 的退化情形直接比较幂底。无浮点容差。
