# Fixed exponent menus and short actual-target intervals for inert masks

**外定的连续指数窗口可以保住至少一半掩码。** 上一轮选出的 \(r\) 个惰性素数满足 \(p_i\le r^2\)，每个 \(3\) 阶有一个大于 \(r^{26/25}\) 的私有素因子。在这组素数上，任意位置的连续第三轴偏移菜单，只要含有 \((r+1)(r^2)^{\lfloor r/2\rfloor}\) 个整数，就能保住所有大小至多 \(\lfloor r/2\rfloor\) 的掩码。菜单需要落在实际正残余的高度范围内。反过来，在同一第五轴中和模型中，保住任意固定正比例的掩码，需要窗口宽度至少
\[
\exp\big((13/25-o(1))\,r\log r\big),
\]
即使窗口可以任意平移。这是对第三轴菜单的约束。若还要求第五轴指数两两不同，它也需要独立的菜单空间。素数组的无条件供给沿用上一轮的既约类计数和大因子筛选。[Bombieri 的原论文](https://doi.org/10.1112/S0025579300005313) · [Montgomery–Vaughan 的原论文](https://doi.org/10.1112/S0025579300004708)

### 压缩到模 \(p\) 的阶

保留真实锚点 \(A=3^{t+3}+5^t\)、\(B=3^{t+1}+5^{t+2}\) 和参考标签 \(C=3^{t+3}+5^{t+1}\)。设 \(o_i=\operatorname{ord}_{p_i}(3)\)，而 \(L_5=\operatorname{lcm}_i\operatorname{ord}_{p_i}(5)\)。对已经构造好的同一 \(n\)，写 \(a_i=(n-C)/p_i\bmod p_i\)，其中每个 \(a_i\ne0\)。

为实现掩码 \(J\)，取 \(D_J=\operatorname{lcm}_{i\in J}o_i\)，令 \(E=D_J k\)，测试标签为
\[
S=3^{t+3+E}+5^{t+1+L_5 h}.
\]
对于 \(i\notin J\)，私有素因子 \(q_i\) 不整除 \(D_J\)。排除 \(k\equiv0\pmod{q_i}\) 就让 \(n-S\) 在该处为单位。对于 \(i\in J\)，模 \(p_i^2\) 的二项展开给出
\[
(n-S)/p_i\equiv a_i-\alpha_i k-\beta_i h\pmod{p_i},
\]
其中 \(\alpha_i=3^{t+3}(3^{D_J}-1)/p_i\)，\(\beta_i=5^{t+1}(5^{L_5}-1)/p_i\)，均按模 \(p_i\) 读取。

可以固定 \(h=0\)。若第五轴也必须两两不同，就为各掩码预留各不相交的 \(r+1\) 个连续 \(h\)，先避开至多 \(r\) 个 \(a_i-\beta_i h=0\) 的剩余类。随后每个素数至多再禁一个 \(k\) 类，且所有相关模数均大于 \(r\)。因此任意连续 \(r+1\) 个 \(k\) 中必有一个合格。只需外定的 \(E\) 窗口含 \((r+1)D_J\) 个整数，便能生成这条真残余。若 \(|J|\le k_0\)，则 \(D_J\le(r^2)^{k_0}\)。这一压缩允许在已构造的 \(n\) 上从外定菜单里选标签，且无需对 Wieferich 素数作例外处理。

### 任意平移的窗口也有下界

设 \(Q=\min q_i\)。在含 \(W\) 个连续整数的窗口中，对每个固定的 \(s\) 元素子集，至多有 \(1+\lfloor W/Q^s\rfloor\) 个偏移同时被它的所有私有因子整除。因此实现的、大小至少为 \(k\) 的不同掩码数至多为
\[
\frac{\binom rs}{\binom ks}\left(1+\left\lfloor W/Q^s\right\rfloor\right),
\qquad 1\le s\le k.
\]
这里不同掩码对应不同 \(E\)，因为第五轴模 \(p_i\) 中和后，是否整除由 \(o_i\mid E\) 决定。取 \(s=k=\lfloor r/2-c\sqrt r\rfloor\)，若 \(W<Q^k\)，高权掩码至多 \(\binom rk=O(2^r/\sqrt r)\)。低权掩码的比例由二项分布方差界控制，取足够大的固定 \(c\) 可使它低于任何指定的正比例。于是保住固定正比例需要 \(W\ge Q^{r/2-O(\sqrt r)}\)。

对于**逐条预先锁死的稀疏菜单**，还有一个精确判据。把在 \(p_i\) 处激活的所有预定标签的 \((S-C)/p_i\bmod p_i\) 收集起来，再加入 \(0\)。在锚点坐标选定一个模 \(p_i\) 的单根之后，只要这个禁集没有填满整个域，就能选到一个提升使所有预定行在此处恰为一阶。若禁集填满，换另一单根也无济于事。复验中，\(p=19\) 的 \(E=18,36,\ldots,342\) 已填满全部 19 个数字。

### 外定目标高度与同点复验

令 \(P=\prod_i p_i\)。固定一组模 \(p_i\) 的单根后，沿 \(u=u_*+Pk\) 走，每个 \(p_i\) 恰禁一个 \(k\bmod p_i\)，使 \(n-C\) 在该处保持一阶。于是任意连续 \(r+1\) 步都有可用坐标。只要指定的 \(X\) 高于所用标签和二次式顶点，且 \(X\ge16((r+1)P)^2\)，就能在
\[
X<n<X+4(r+1)P\sqrt X
\]
内找到同一真目标，坐标仍是 \((u,K-u)\) 和 \((u-1,K-u-1)\)，其中 \(K=1+(B-A)/2\)。该区间来自二次式的实际增量，省去了固定模 \(P^2\) 提升类的步长。它保证任意合格区间内存在目标；区间中预先指定的一个整数仍未裁定。

实际复验取 \(p_i=19,31\)、\(t=90\)、\(L_5=9\)、\(X=5^{906}\)，外定 \(E\) 菜单为 \(91,\ldots,360\)。四个 \((E,h)\) 为 \((91,1),(108,4),(120,7),(180,10)\)，赋值依次为 \((0,0),(1,0),(0,1),(1,1)\)。同一个 \(n\) 上若把菜单截到 179，因缺少 \(90\) 的倍数，全集模式严格消失。


Run `python3 -B verify.py` for the actual common target, window contraction countercontrol, and finite saturated sparse-menu obstruction.

The lower bound for any translate uses incidence counting: every distinct mask of size at least \(k\) contributes at least \(\binom{k}{s}\) pairs with an \(s\)-subset of its private primes, while each \(s\)-subset occurs in at most \(1+\lfloor W/Q^s\rfloor\) of the permitted integers. With \(s=k=\lfloor r/2-c\sqrt r\rfloor\), the low-weight mask fraction is at most a constant times \(1/c^2\) by the binomial variance bound. Thus for any fixed positive retained fraction, \(c\) can be chosen once, and the high part has proportion \(O(r^{-1/2})\) whenever \(W<Q^k\). This is not a lower bound on arbitrary nonneutralized fifth axes.

For the actual short integer window, writing \(T=(r+1)P\), the chosen integer \(u\) occurs at distance at most \(T\) past the real crossing. The exact quadratic increment is at most \(2\sqrt{2X}T+2T^2<4T\sqrt X\) since \(X\ge16T^2\). The per-prime simple lift loses one residue along this progression, so the union of at most \(r\) forbidden points cannot block \(r+1\) consecutive steps. The theorem prescribes an output interval, not a preassigned integer within it.
