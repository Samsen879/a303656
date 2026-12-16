# 在短基判据中只保留乘法独立的谱

## 1. 由满秩直接排除相关点（P-NTAIL-589 · PROVED）

用 [P585](ADELIC_PROFILE.md) 的全部设定和 $E,c,j,V$，将 $c$ 取到至少 $64E$。则**每个不在 $\Theta$ 且 $y_A\in V_\mathbb C$ 的代数点 $A$ 均有乘法独立的两坐标**。不需要假设局部角度个数，也允许有坐标的阶严格小于 $d$ 的轨道。与 (AL9) 相容，因为该例必须 $R>d/4$。

若 $A$ 两轴皆扭且 $A\notin\Theta$，取一轴阶不整除 $d$，其 $d$ 次幂减一的积公式给 $\lambda\le1$，同 [P587 (RS1)](RANDOM_SLOPES.md)。若无此轴，近度为零。这与 (AL4) 冲突。否则若乘法相关，取本原 $m$ 使 $\eta=A^m$ 为扭，令 $L=\|m\|_1$。用 (RS2) 证明的 $w,\alpha,q$。若 $q\nmid d$，仍有 $\lambda\le\ln(100L)+\ln2$。若 $q\mid d$，仅为本段记 $r=d/q$。每轨道取 $(\zeta^{a_1},\zeta^{a_2})$ 的形式，$(a_1,a_2,d)=1$。在 (RS2) 证明中把 $(s,1)$ 换成 $(a_1,a_2)$，则合格轨道要求 $m\cdot a=r k,\ (k,q)=1$，用 $(w\cdot a)/k\bmod q$ 给出同一个幂差。故每个仍至多付 $r h(\alpha)+\ln2$，复处另一次付 $\ln(100L)$。

只读复核指出可以用总次数满秩直接计这些轨道。合格点全部在 $X^{q m_+}-X^{q m_-}=0$，故合格轨道数 $b$ 满足
$$
         b\varphi(d)\le R q L,\qquad b\le2R L/r,\qquad b\le2R.
$$
确实次数小于 $R$ 时，上述式子乘总次 $<R-qL$ 的所有单项式给线性独立零列，维数相减得第一式；末式用 $b\le R^2/\varphi(d)$。因此
$$
             \lambda(A,\Theta)\le 2R h(A)+2R\ln2+\ln(100L).
$$

为控制 $L$，记 $t=[\mathbb Q(\alpha):\mathbb Q]$，由 (AL4) 的候选数及共轭稳定有 $1\le t\le R/16$。有
$$
                       h(\alpha)\ge(\ln2)/(t\,2^{t+3}).
$$
非整时用本原最小式的首项及 Gauss 范数相乘，有限处总高度至少 $(\ln2)/t$。整时设整数伴随矩阵 $M$ 的特征式为首一最小式。对任一整数矩阵 $H$，
$\operatorname{Tr}(H^{2^a})\equiv\operatorname{Tr}(H^{2^{a-1}})\bmod2^a$。按闭路最小周期 $2^j$ 分组，每条原始循环的权记为 $z$，前一和中贡献 $2^j z^{2^{a-j}}$。$j=a$ 时自动整除，$j<a$ 时用连续平方的两级差被 $2^{a-j}$ 整除（从 $z^2-z$ 归纳）。将此结论用于各外幂矩阵，迹就是对应初等对称和，由三角化可见。若高度严格小于所示下界，取 $a=t+3$，两级特征式的每个系数模都至多 $2^t\exp(t 2^a h(\alpha))<2^{t+1}$。逐系数同余即相同，故平方在有限非零根集上置换，迫使 $\alpha$ 为扭点，矛盾。

由 $h(A)=L h(\alpha)$ 有
$\ln(100L)\le h(A)+\ln(100t\,2^{t+3}/\ln2)\le h(A)+2R$，后者用 $R\ge16t$。代回即与 (AL4) 下界冲突。此处说明排除谱例外时第一件必须检查的就是乘法独立点，真实 $(9,25)$ 属于保留的一类。

## 2. 共轭聚在同一扭点的损失（P-NTAIL-590 · PROVED）

仍用 (AL1)，取 $A$ 的联合共轭个数 $t$。对每个 $\theta\in\Theta$，指定非零整数式 $P_\theta$，次数为 $D_\theta$，在 $A$ 至少有 $k_\theta\ge1$ 重零，而 $P_\theta(\theta)\ne0$。允许不同点给不同式子，置
$$
        B=\max_\theta\ln^+\!\frac{2eD_\theta}{d k_\theta}.
$$
则
$$
 \boxed{\displaystyle
   \lambda(A,\Theta)\le (t-1)(h(A)+(\ln2)/2)+B+
       \frac1t\sum_{\theta\in\Theta}
                       \frac{\ln\|P_\theta\|_1}{k_\theta}.}       \tag{IP1}
$$
不要求 $A$ 乘法独立。各式的系数只用有理整数，所以同一重数也在所有共轭成立。

在一个选定的绝对值下将 $A$ 的 $t$ 个共轭同时列出。每个正近度的共轭归给唯一最近 $\theta$。每组只留近度最大的，组内其余各个 $A'$ 与留下的 $A''$ 配一次。固定每一无序对的一个不等坐标 $i$，则余下者的近度至多 $\ln^+(1/|A'_i-A''_i|_v)$，因为复处有 $2/d\le1$，有限处用超度量。按所有无序对加回，即便某处该对未配。对所有嵌入平均并用积公式，每对的总损失至多 $2 h(A)+\ln2$。再除 $t$ 就是第一项。用同时置换所有共轭计算平均时，可对原来编号的每一对固定坐标。

对留下者设 $P=P_\theta,\ D=D_\theta,\ k=k_\theta,\ \delta=\delta_v$。有限处 $|P(\theta)|_v\le\delta^k$，由 Taylor 公式。复处对次数为 $n\le D$ 的一个单项式，高于等于 $k$ 阶的项模之和至多
$$
       \binom Dk\delta^k (1+2\delta)^{D-k},
$$
因 $\binom n l\le\binom n k\binom{n-k}{l-k}$，且坐标模至多 $1+\delta$。当 $\delta\le k/(4D)$ 时得 $|P(\theta)|_v\le\|P\|_1(2eD\delta/k)^k$。否则近度本身不超过 $B$。故每一处先扣复处至多 $B$，其余由
$$
     \frac{\mathbf1_{v\mid\infty}\ln\|P_\theta\|_1
                         -\ln|P_\theta(\theta)|_v}{k_\theta}
$$
支付。该项任何处非负，每个 $\theta$ 每处最多付一次，加到所有处再用积公式即得 (IP1)。若按各自固定绝对值先列全体 $t$ 个共轭再作域平均，和所有 $\theta$ 上的项本身不需要给相同的 $P_\theta$，因为对每个 $\theta$ 的完整代数数都可作积公式。

## 3. 校验和范围

本目录 `python3 -I -B -S code/independent_points.py` 检查 24216 次整特征式的平方同余、5696 次两个整数向量的相位恒等式、8712 个局部簇及 8640 个维数比较。只用标准库。未以有限高度点代替全部嵌入。对 (IP1) 若使用很高的次数须保留 $B$，这一项只从复处发生，对 $(9^L,25^L)$ 因根本没有复贡献可去掉。这里未改目标和历史，仅研究算术方向标签，P-z0 与 P-proj 的约束仍照旧。
