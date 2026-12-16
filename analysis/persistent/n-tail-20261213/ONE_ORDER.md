# 只用单阶边际的有效收敛试验

## 1. 输入和结论（P-NTAIL-08，CONDITIONAL）

记 $h_{p,3}=h_p,\ h_{p,5}=g_p,\ u_{p,3}=m_p,\ u_{p,5}=n_p$，其余记号按 [ENERGY.md §1](ENERGY.md)。置
$$
 \rho_p=\left(\frac{\min(h_p,g_p)}{H_p}\right)^{1/4},\qquad
 W_i(n)=\sum_{\substack{p>10^7\ {\rm inert}\\ h_{p,i}=n}}\rho_p,\qquad i=3,5.
$$
每个 $W_i(n)$ 有限，因这样的素数整除 $i^{2n}-1$。这里固定一轴，另一轴只作降权。与 (E1) 的双变量 $W$ 分开。

**假设 U（唯一新增假设）**　对 $i=3,5$ 和每个奇正整数 $n$，有 $W_i(n)\le10\log(2n)$，其中 $\log$ 为自然对数。

**结论。** 若 U 成立，对任意实数 $N\ge1$，每个只含 $p>10^7$ 且 $D_p=[h_p,g_p]>N$ 的有限惰性素数集 $V$，都有
$$
 B_V\le 100\cdot2^{20}17^{83}85!\,4^{86}
       \exp\bigl(-\sqrt{\log N/128}\bigr). \tag{U1}
$$
因此 $N=3^{60000000}$ 起内部费用 $<10^{-16}$。这是远端有效收敛，**没有**从 $10^7$ 证明 T。U 未证，也不作为标准猜想引用。可将 10 换成任意 $C>0$，把 (U1) 的 100 换成 $C^2$。更强的单底数充分输入为每个 $n$ 的 $i^{2n}-1$ 中阶恰为 $n$ 的大惰性素因子不超过 $10\log(2n)$，不加另一轴权重。本文只在提出这一替代输入时使用 $\rho_p\le1$。

## 2. 有向计数和两端的降权（P-NTAIL-08 证明）

对同轮 $p,q$ 含自配对，$I_p=I(r_p)$，$r_p=[m_p,n_p]$。有
$$
 I([r_p,r_q])
 \le\frac{(\rho_p/\rho_q) I_q^2+(\rho_q/\rho_p)I_p^2}
          {2I(\gcd(r_p,r_q))}.
$$
这是算术几何平均。在有序对的和中，交换 $p,q$ 后两项相同。只保留第一项并取消 2。对 $p$ 从 $\ell\mid h_{p,i}$ 的轴任选一条 $i$，至少有一条。按 (E4)
$$
 C^*_{pq}\le\frac{\gcd(u_{p,i},u_{q,i})}{h_{p,i}H_q}.
$$
不要求 $q$ 的同一轴也含 $\ell$，且 $p$ 所选的轴可以是短轴。将分母的 $I(\gcd(r_p,r_q))$ 只留 $I(\gcd(u_{p,i},u_{q,i}))$。对内层 $p$ 放宽到两条可用轴的和，且只要求所用轴自身的 top 等于 $\ell$，不要求另一轴。定义 $\mathcal R_\ell$ 为所有素因子严格小于 $\ell$ 的奇正整数，含 1，令 $F(d)=d/I(d)$ 及
$$
 Y_i(w)=\sum_{a\ge1}\sum_{v\in\mathcal R_\ell}
 \frac{W_i(\ell^a v)}{\ell^a v}F(\gcd(v,w)).
$$
这给出不依赖 U 的有向上界（允许右侧无穷）
$$
 B_{V,\ell}\le
 \kappa_\ell\sum_{q\in V:\operatorname{top}(q)=\ell}
 \frac{I_q^2}{\rho_q H_q}\bigl(Y_3(m_q)+Y_5(n_q)\bigr). \tag{U2}
$$
没有从 $P_{k-1}$ 的独立性推出任何因式分解。一个轴的质量被扩大到其它 top 的素数时扩大的是原生非负算术和。任意固定 targets 包括全零和任意先前 targets 共用此上界。

**关键恒等式。**
$$ \frac1{\rho_q H_q}=\frac{\rho_q}{\sqrt{h_qg_q}} .\tag{U3} $$
因此先对 $p$ 端的单阶计数作降权，后续在 $q$ 端对两轴使用 Cauchy 时仍正好是同一组 $W_i$。这里选 $1/4$ 指数。若改成 $1/2$ 后仍用同一个降权，(U3) 在两阶不等时就会失败。

## 3. 显式 Euler 估计（P-NTAIL-08 证明）

记 $T=\log\ell>1,\ \epsilon=1/(128T),\ R=1+16T,\ k=16/15$。因 $e^{1/16}\le16/15$（逐项比较几何级数），
$$
 \sum_{q\le\ell\ {\rm prime}}\frac1q
 \le k\sum_q q^{-1-1/(16T)}
 \le k\log(1+16T).
$$
最后用正项 Euler 乘积取对数和 $\sum_{n\ge1}n^{-1-u}\le1+1/u$。$q\le\ell,\ 0\le j\le8$ 时 $q^{-1+j\epsilon}\le k/q$。由 $-\log(1-x)\le x/(1-x)$、$k^2/(1-k/3)<2$，有
$$
 \prod_{3\le q<\ell}(1-q^{-1+\epsilon})^{-1}\le R^2 .
$$
并且对 $j=1,3$，$\sum_{a\ge1}\ell^{-a(1-j\epsilon)}\le2/\ell$，若含 $a=0$ 则至多 2。

对奇数 $d$ 定义 $b(d)=\sum_{s\mid d}\mu(d/s)F(s)$。在 $q$ 的一次幂处为 $(1-\delta_q)q-1>0$，在 $j\ge2$ 处为 $(1-\delta_q)(q^j-q^{j-1})$，所以 $0\le b(d)\le d$，且 $\sum_{d\mid w}b(d)=F(w)$。因 $\log(2n)\le n^\epsilon/\epsilon$（$1+\epsilon\log n\le e^{\epsilon\log n}$），U 的一般常数 $C$ 给出
$$
 \sum_{a\ge1,\ v\in\mathcal R_\ell,\ d\mid v}
 \frac{W_i(\ell^a v)}{\ell^a v}
 \le \underbrace{\frac{256CT R^2}{\ell}}_{K_\ell}\, d^{-1+\epsilon}
 \quad(d\in\mathcal R_\ell).
$$
按 gcd 展开即得 $Y_i(w)\le K_\ell\tau(w)w^\epsilon$，$\tau$ 表示约数个数。

令 $V(w)=I(w)^2\tau(w) w^\epsilon$。用 $I([m,n])\le I(m) I(n)$ 和 $D_q\le h_qg_q$，在 (U2) 对每个 $q\in V$ 插入 $(h_qg_q/N)^\epsilon\ge1$，再用 (U3)，得
$$
 B_{V,\ell}\le2\kappa_\ell K_\ell N^{-\epsilon}
 \sum_{q\in V:\operatorname{top}(q)=\ell}\rho_q
 \frac{V(m_q)V(n_q)}{(h_qg_q)^{1/2-\epsilon}} .
$$
此处 $V(w)$ 为函数，$q\in V$ 仍指有限面板。按 $\ell\mid h_q$ 或 $\ell\mid g_q$ 取非负上界，两者可以重叠。在每个和中作 Cauchy，分给两轴的权重均为 $\sqrt{\rho_q}$。所需的四个平方和被下式控制，$e=0$ 或 $1$：
$$
 M_i(e)=\sum_{a\ge e,\ w\in\mathcal R_\ell}
 \frac{W_i(\ell^a w)V(w)^2}{(\ell^a w)^{1-2\epsilon}}
 \le128CT\sum_{a\ge e}\ell^{-a(1-3\epsilon)}
 \prod_{3\le q<\ell}\left(1+I(q)^4\sum_{j\ge1}(j+1)^2 q^{-j(1-5\epsilon)}\right).
$$
$\sum_{j\ge1}(j+1)^2x^j=x(4-3x+x^2)/(1-x)^3\le4x/(1-x)^3$，由两次求导几何级数得到。乘积取对数，用 $k/q$ 界和上面的素数倒数和。小素数和大素数共用系数
$$
 \max\left\{\frac{4(4/3)^4 k^2}{(1-k/3)^3},
             \frac{4\cdot2^4 k^2}{(1-k/37)^3}\right\}<81 .
$$
故乘积至多 $R^{81}$，$M_i(e)\le256CT R^{81}\ell^{-e}$。前一式的素数和至多 $\sqrt{M_3(1)M_5(0)}+\sqrt{M_3(0)M_5(1)}$。代入得
$$
 B_{V,\ell}\le 2^{19} C^2\,17^{83}\,(\log\ell)^{85}
     \ell^{-3/2}\exp\left(-\frac{\log N}{128\log\ell}\right),
$$
其中 $R\le17T,\ \kappa_\ell\le4/3$。这一步在 $\ell$ 不同时整除两轴的情形仍提供一个额外的 $\ell^{-1/2}$。

取 $\ell^{-1/4}$ 与最后指数项相乘，用算术几何平均至多 $e^{-\sqrt{\log N/128}}$。剩下
$$
 \sum_{n\ge3}(\log n)^{85}n^{-5/4}
 \le 2\int_1^\infty(\log x)^{85}x^{-5/4}dx
 = 2\cdot85!\,4^{86},
$$
由在 $[n,n+1]$ 上比较、$(4/3)^{5/4}<2$ 及换元分部积分。即 (U1)。代 $C=10$ 时常数小于 $3^{610}<e^{671}$，$N=3^{60000000}$ 时根号大于 710，用 $\log3>1.09,\ \log10<2.4$ 得所报上界。

## 4. 检验和局限（同一 CONDITIONAL 的核对）

`python3 -I -B code/one_order.py` 验证有理常数、幂次和 Euler 函数界。对截至 100、1000、3000 的实际面板，把 $W_i$ 换成面板自己的有限边际，逐轮比较 (U2)、约数展开及直接 (9)，另测 11 个混合、重复、仅一轴含 top 的形式格子。用整数四次根向上取值。均通过。对 $1\le n\le300$，即使不看另一轴，$n\log25/\log(10^7)\le10\log(2n)$ 也可由 $n=1,300$ 两端及右侧减左侧的凹性验证。未在无穷范围验证 U。

(U1) 控制的是 **远端内部**。它足以在 U 下给出 T 各费用的有效收敛：给定有限前段，跨段亦可直接用 (U2) 的有向行按两端分别估计，见下节。未用 $10^{-16}$ 直接替代交叉项。

## 5. 任何含远端素数的项（同一 CONDITIONAL）

沿用原 U 的 10。记 $C_0=100\cdot2^{20}17^{83}85!\,4^{86}$。给任意有限新面板，保留对角或有序 pair 中**至少一个**成员满足 $D>N$ 的全部项，它们的费用合计至多
$$
 C_0\left(e^{-\sqrt{\log N/128}}+e^{-\sqrt{\log N/1280}}\right).\tag{U4}
$$
所以在 U 下，(E2) 在 $N=3^{600000000}$ 之后的**总增量**小于 $2\cdot10^{-16}$，包括前后交叉。这个截断数只用幂式表示，不建议枚举。

证明如下。这个选项关于 $p,q$ 交换对称，§2 的有向上界仍可用。按外层 $q$ 是远端，或内层 $p$ 是远端，拆成两个非负上界。第一种逐字使用 §3，那里 $N$ 的节省只放在 $q$ 端。第二种需要控制单轴边际中来自 $D_p>N$ 的部分 $W_i^{>N}(n)$。对每个 $0<\epsilon=1/(128\log\ell)<1$ 有
$$ W_i^{>N}(n)\le10\log(2n)\,n^\epsilon N^{-\epsilon/10}.\tag{U5} $$
若 $n\ge N^{1/10}$，直接用 U。若 $n<N^{1/10}$，由 $D_p\le H_p^2$ 得 $H_p>\sqrt N$，$\rho_p\le(n/\sqrt N)^{1/4}$。同时这样的素因子个数至多 $n\log25/\log(10^7)<n$。故和至多
$(n/N^{1/10})^{5/4}\le(n/N^{1/10})^\epsilon$，即 (U5)。

将 (U5) 用于 $Y_i$，则 $K_\ell$ 多出 $N^{-\epsilon/10}$，$d^{-1+\epsilon}$ 换成 $d^{-1+2\epsilon}$，$Y_i(w)$ 的上界换成 $K_\ell N^{-\epsilon/10}\tau(w)w^{2\epsilon}$。外层不取 $N^{-\epsilon}$，把 $V(w)$ 换为 $I(w)^2\tau(w)w^{2\epsilon}$ 即可。$M_i$ 的上界中 $w$ 的指数损失仍只有 $5\epsilon$（U 的一次和新函数平方的四次），$\ell^a$ 的损失至多 $3\epsilon$，其余常数不增加。于是第二种只须把指数里的 128 换为 1280。相加得 (U4)。这里没有独立地选择前后 targets。

**逻辑范围。** U 单独并没有验证 (E2) 的具体门槛。本节给出了 U 下一个**有限、可计算但不切实际**的充足尾界。它避开了采用未知常数或未知起点的渐近估计，但不会自动消除中间区间。
