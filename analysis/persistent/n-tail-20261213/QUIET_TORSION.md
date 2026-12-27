# 用平衡的乘积处理阶差很大的交点

在 [CLUSTER_JETS §3](CLUSTER_JETS.md) 的短群阶低于长阶三分之一次的区间，需要一种不按短生成元的整数高度付款的手段。本篇先处理短陪集除以目标后在小阶平移上的情况。只读研究提出把许多坐标的同值关系放在一起并平衡各嵌入，我采用固定的小素数指标，以一个嵌入强制唯一最大项。

## 1. 本原根上任一重值的素数总价（P-NTAIL-480 · PROVED）

设 $a,H,q$ 均为正整数，满足
$$
  a\ge10^4,\qquad \ln H\ge a^{24},\qquad
          \ln q\ge a^{22},\qquad q/\varphi(q)\le a .
$$
另要求下面 (QT6) 的指标条件。取任一批不同素数 $p$，$q\mid p-1$。假定每颗分别有非零 $c_p$，使
$$
  |\{x\in\mathbb F_p^\times:\operatorname{ord}_p x=q,\
                       (1-x)^H=c_p\}|\ge\varphi(q)/a .
$$
则
$$
                          \sum_p \ln p\le H/a^2 .                  \tag{QT1}
$$
没有要求 $q\mid H$，也未对 $H$ 的真实生成元另作假设。所有估计在有限批上统一。

### 1.1 同时平衡每个嵌入

取
$$
   r=a^{16},\qquad L=a^2,\qquad s=\lfloor r/(2a)\rfloor .
$$
需要 $r$ 个不整除 $q$ 的不同素数 $n_i$。由 (QT6) 能在 $[2,r^2]$ 取到，见 §1.5。置 $\ell=10\ln r$，在圆周上写
$$
       l_i(\theta)=\max(-\ell,\ln|1-\exp(2\pi\mathrm i n_i\theta)|)
$$
（在零点取 $-\ell$）。将 $u_i$ 独立均匀地从 $0,\ldots,L$ 中选出。则至少半数向量 $u$ 对所有实 $\theta$ 都满足
$$
       \sum_i (u_i-L/2) l_i(\theta)
            \le 100 L\sqrt r(\ln r)^2 .                           \tag{QT2}
$$
**证明。** 每项分布关于 0 对称，绝对值至多 $L\ell/2$，故它的实指数矩在参数 $h$ 处至多 $\exp(h^2 L^2\ell^2/8)$，由 $\cosh x\le e^{x^2/2}$ 逐项比较。取乘积和 Markov，对固定 $\theta$ 超过 $50L\sqrt r(\ln r)^2$ 的概率至多 $\exp(-50\ln^2 r)$（取 $h=4\cdot50 L\sqrt r(\ln r)^2/(rL^2\ell^2)$）。取等距 $r^{18}$ 点求并仍小于 $1/2$。每一 $l_i$ 的 Lipschitz 常数至多 $8r^{12}$，由截断对数与弦长的复合，网格之间的总误差小于 $4L/r^5$。这就证明了 (QT2)。

### 1.2 使任意 s 项相等时均有 s 重零

从合格向量中固定一个总次 $D$，保留至少 $(L+1)^r/(2(rL+1))$ 列。存在非零的整数齐次多项式
$$
                     F(X)=\sum b_u X^u,\qquad b_u\in\{-1,0,1\}
$$
只用这些列，且对任意 $s$ 元下标集 $I$，固定其中一个 $j$，有
$$
                         F\in(X_i-X_j:i\in I\setminus\{j\})^s .
                                                                    \tag{QT3}
$$
把 $X_i$ 代为 $X_j+Z_i$，要求 $Z$ 总次小于 $s$ 的项全零。所有 $I$ 合计标量条件最多
$$
        \binom rs (L+1)^{r-s}(sL+1)\binom{2s-2}{s-1}
            \le(12r/s)^s (L+1)^{r-s}(sL+1).
$$
此处用 $(1+s/r)^r\le e^s$ 取二项式的第 $s$ 项。把输入限制在 0、1，每个输出绝对值至多 $(L+1)^r 2^{rL}$。像数对数小于列数乘 $\ln2$，因为 $12r/(s(L+1))\le36/a<1/2$ 且
$2^s>10^6 r^{10}L^{10}$（$s\ge r/(3a)$，取对数即可）。同像相减给 (QT3)，展开在整数上成立。

### 1.3 求值并排除恒零

令 $\zeta=\exp(2\pi\mathrm i/q)$，取整式
$$
       B(T)=F\left(((1-T^{n_i})^H)_{1\le i\le r}\right) .
$$
在 $\zeta$ 处，
$$
   \left|\ln|1-\zeta^{n_i}|-\ln(2\pi/q)-\ln n_i\right|
                   \le100 r^4/q^2 ,
$$
由 $1-x^2/6\le\sin x/x\le1$ 得。各单项式总次相同。不同的 $\prod n_i^{u_i}$ 是互异正整数，至多 $A=r^{2rL}$，所以其对数间隔至少 $1/A$，用 $\int_{j}^{j+1} dx/x\ge1/(j+1)$。因 $\ln A\le a^{22}/8,\ 200r^5L/q^2<1/(2A)$，每两项实际模长对数之差至少 $H/(2A)>r\ln(L+1)$。于是出现的最大项严格压过其余项之和，$B(\zeta)\ne0$。因此本原 $q$ 次根上的值全非零，用的是 [SHIFT_SPACE §2.1](SHIFT_SPACE.md) 的圆分共轭证明。

令 $\mathcal N=\prod_{(j,q)=1,\ 1\le j\le q}B(\zeta^j)$，它是乘 $B$ 在 $\mathbb Z[T]/(\Phi_q)$ 上的行列式，非零整数。对每个 $i$，有
$$
    \frac1{\varphi(q)}\sum_{(j,q)=1} l_i(j/q)
              \le \frac{\ln q+q\,e^{-\ell}}{\varphi(q)} .          \tag{QT4}
$$
确实 $n_i$ 置换单位。未截断的和为 $\ln|\Phi_q(1)|\le\ln q$，用 $\prod_{d\mid q,d>1}\Phi_d(1)=q$。对截断改变量用全部 $1\le j<q$，因弦长至少为 $4\min(j,q-j)/q$，总改变量至多 $2\sum_{k\le R}\ln(R/k)\le2R$，其中 $R=q e^{-\ell}/4$，末步按递减函数从 0 积分。

在每个嵌入先对每个单项式用 (QT2)，再对 $\ln|B|$ 求均值。这一先后次序使得不同嵌入的最大项不必相同。用 (QT4) 得
$$
    \frac{\ln|\mathcal N|}{\varphi(q)}
     \le r\ln(L+1)+H\left(100 L\sqrt r(\ln r)^2+
                    \frac{Lr(\ln q+qe^{-\ell})}{2\varphi(q)}\right)
     \le110HL\sqrt r(\ln r)^2 .                                  \tag{QT5}
$$
最后一步用 $q/\varphi(q)\le a,\ (\ln q)/q\le a^{22}e^{-a^{22}}$。

### 1.4 每颗素数能回收多少

固定 $p$，让 $z$ 在模 $p$ 本原 $q$ 次根上取遍。每个 $z\mapsto z^{n_i}$ 均为置换，故满足 $(1-z^{n_i})^H=c_p$ 的下标数平均至少 $r/a$。至多为 $r$，所以至少 $\varphi(q)/(2a)$ 个 $z$ 有不少于 $s$ 个这样的下标，毋须下标之间独立。

模 $p^s$ 时每个 $z$ 唯一提升成 $q$ 次单位根，因 $q z^{q-1}$ 是单位，逐位线性求解。该根仍消 $\Phi_q$，因为其它约数对应因子均为单位。全部提升根两两之差为单位，Vandermonde 求值给模 $p^s$ 的同构。为计算更高整除，可将同一步做至模 $p^{s\varphi(q)+1}$。于是各好根由 (QT3) 给 $p^s$ 整除，按乘 $B$ 的行列式相乘，
$$
        v_p(\mathcal N)\ge s\varphi(q)/(2a).
$$
由 (QT5) 得
$$
     \sum_p\ln p\le660H a^{-4}(\ln r)^2\le H/a^2,
$$
因 $660(16\ln a)^2\le a^2$ 在 $a=10^4$ 可用 $\ln a<10$ 核对，以后相对左侧递减。

### 1.5 取指标的精确范围

§1 另用的假设为
$$
 \text{$q$ 至多有 $r$ 个互异素因子，或已知 $[2,r^2]$ 中至少有 $r$ 个素数不整除 $q$。}            \tag{QT6}
$$
在第一种情况下，可从 $2r$ 个以上素数中取。具体地取 $m=\lfloor r^2/2\rfloor$，则 $\binom{2m}m\ge 2^{2m}/(2m+1)$，任一素数 $\ell$ 对该二项式的赋值至多 $\lfloor\log_\ell(2m)\rfloor$，因阶乘赋值逐幂下取整之差至多为 1。故 $\pi(2m)\ln(2m)\ge 2m\ln2-\ln(2m+1)$，给所需个数。

## 2. 一般短陪集在小阶平移上的应用（P-NTAIL-481 · PROVED）

取整数 $a\ge10^4,\ \ln H\ge a^{24}$，$f$ 为 5 的正幂，$\ln f\ge 2a^{22}$。记 $\mu_j$ 为域内 $j$ 次单位根群。对所有互异素数 $p$，$f,H\mid p-1$，若各自存在 $t,b\in\mathbb F_p^\times$ 满足
$$
    E=|\{w\in\mu_f:t-w\in b\mu_H\}|\ge 4f/\sqrt a,\qquad
                   d=\operatorname{ord}_p(t^f)\le\sqrt a,
$$
则
$$
                            \sum_p\ln p\le H/a .                  \tag{QT7}
$$
不要求 $t,b$ 在不同素数上共同选定。特别地包括 $t\in\pm\mu_f$。

**证明。** 对每颗选一组见证。用 $x=w/t$，所需非零等式变成 $(1-x)^H=(b/t)^H$。各 $q=\operatorname{ord}_p x$ 满足 $q/(q,f)=d$，故 $q=d\cdot5^j,\ 0\le j\le\log_5 f$。$q<f/a$ 者至多有 $\sum_{q<f/a} q\le5f/(4a)$ 个不同 $x$，只在这条序列中求和。余下命中数至少 $2f/\sqrt a$。序列内所有 $q$ 均整除 $df$，故 $\sum_q\varphi(q)\le df$。其中必有一个 $q\ge f/a$，命中不少于 $\varphi(q)/a$。它有 $\ln q\ge a^{22}$，$q/\varphi(q)\le5d/4\le a$，不同素因子数至多 $1+d$，从而满足 §1 的全部假设。每颗只按一个 $q$ 分派。在所有 $d\le\sqrt a$ 上，$q\ge f/a$ 的候选数合计至多 $\sqrt a(1+2\ln a)\le a$，由 (QT1) 得结论。

**与投影的关系。** 式 [INDEX_FLOW (I4)](INDEX_FLOW.md) 中若长轴完整阶为 $H$、短轴剩余陪集恰有 $f$ 元，格上的非零概率就是 $E/(Hf)$。故对固定 $H,f$，满足本节阶平移限制且概率至少 $4/(H\sqrt a)$ 的任一格所涉及的不同素数可用 (QT7) 一次合计。不同 witness 之间不作独立性假设。若轴已经截过，应以实际阶代入。零目标是全线风险，本篇全程要求 $t\ne0$。任意给定 target 不能保证 $d$ 小，且 $H$ 的跨阶累计仍要另行支付。这里切出的情形也是把一般目标从模根转到小高度复根时的检验例，尚无一般转移的证明。

## 3. 数值反查

本目录 `python3 -I -B -S code/quiet_torsion.py`。令 $q=25$，$H\in\{25,50,75,125,175,225\}$，指标 2、3、7、11，取普通 Vandermonde 作为任意二项相等即消失的测试式。在本原商环上用乘法矩阵算六个整数范数，含 36 个差因子。所有 $p<5000$ 且 $q,H\mid p-1$ 的 101 对 $(p,H)$，2020 个本原共轭，68 对有正价，逐颗核 710 个局部整除单位。另对 $5<p\le5000$ 的惰性素数，取两实际阶的较大者及 $5,25,125$ 中能用的短子群，五种非零平移，核 7550 个有限域项、1197 个阶层。脚本以整数验四组参数的余量。小例子只检局部代数，(QT2)–(QT3) 用到的维数及 (QT1) 起点由证明保证。
