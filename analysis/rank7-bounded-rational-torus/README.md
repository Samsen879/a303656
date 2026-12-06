# Bounded rational torus residues and 79,085 excluded rank-7 intervals

**原 rank‑7 \(C\) 仍为 UNKNOWN。** 在原来的 \(B=1024\) 下，把加法指数窗换成了**有界分子／分母的余商筛**。两棵迹乘积树在字面 \(C\) 上均返回 gcd 1。由此可排除 **79,085 个两两不交的惯性素因子区间**。这些区间也给出了旧整数偏移筛覆盖不到的区域。

### 精确排除

设 \(p\equiv3\bmod4\) 是 \(C\) 的任一素因子。对每个 \(1\le j\le v_p(C)\)，令 \(h=C/p^j\)。实算证书给出
\[
\boxed{\quad
 |bh-k(p+\sigma)|>1023
 \qquad
 (1\le b\le1024,\ k\in\mathbb Z,\ \sigma\in\{-1,1\}).
 \quad}
\]
这里允许 \(j<v_p(C)\)。结论因此同时约束一次除去 \(p\) 的余商和除去整个 \(p\)-幂的余商。

**证明。** 取 \(S=5^{35}\)、\(d=1-S^2\)，在判别参数分别为 \(d,-d\) 的二次代数中使用范数一元
\[
w_+=\frac{1+\sqrt d}{S},\qquad w_-=S+\sqrt{-d}.
\]
程序核验 \(\gcd(C,2Sd)=1\)。在每个惯性素因子 \(p\) 处，\(d,-d\) 恰有一个是平方。分裂侧范数一群的阶为 \(p-1\)，非分裂侧为 \(p+1\)。在阶为 \(p+\sigma\) 的一侧，\(C=p^jh\) 给出 \(bC\equiv(-\sigma)^jbh\pmod{p+\sigma}\)。若盒内出现 \(bh-k(p+\sigma)=a\)，则
\[
\operatorname{Re}(w^{bC})=\operatorname{Re}(w^{|a|})\pmod p.
\]
迹消除了符号，因为范数一元的逆元是共轭。对每一侧，程序构造 \(\prod_{a=0}^{1023}(X-\operatorname{Re}(w^a))\)，在所有 \(\operatorname{Re}(w^{bC})\) 处求值，再对求值乘积取 gcd。两侧 gcd 均为 1，故任一所述碰撞都不可能。证书只需两次多点求值，指数 \(C\) 在每侧只做一次快速幂。

### 字面因子区间

对每对 \(2\le b<a\le511\)、\(\gcd(a,b)=1\)，令 \(x>0\) 满足 \(x(x-1)=bC/a\)。则 **\([x-1,x+1]\) 不含任何惯性素因子 \(p\mid C\)**。若含有，取 \(h=C/p\)，便有
\[
 |bh-a(p-1)|=a|x-p|\frac{x+p-1}{p}\le2a\le1022.
\]
所有中心两两相距至少 \(\sqrt C/(3\cdot511^2)>2\)，因为不同约分比值相距至少 \(1/511^2\)，且所有中心小于 \(\sqrt C+1\)。因此 79,085 个区间互不相交，每个至少含一个奇整数。

这些区间的新增覆盖可直接量化。区间内有 \(\big|C/p-(a/b)(p\pm1)\big|\le4a/b\)。由于 \(b>1\) 且 \(a/b\) 已约分，\(C/p\) 到任意整数倍 \(k(p\pm1)\) 再偏移 \(\pm1\) 的距离至少为 \((p-1-4a)/b-1\)。在上述全部字面区间内，这个下界大于旧筛的 \(1024^2-1\)。

真负对照 \(239\cdot359\) 也区分两种证书。取 \(B=4\)，旧双端点、双符号筛的八个 gcd 都为 1。新筛从分裂参数 \(d\) 对应的多点乘积读到两个因子，再从单一迹差 \(\operatorname{Re}(w_+^{2n})-\operatorname{Re}(w_+^2)\) 单独取回 239。两素数均为 \(3\bmod4\)，且估值均为 1。字面 \(C\) 的计算则没有提取到因子，故二平方状态未定。

### 独立复验

以下 Python 仅用标准库。字面两树在本次运行中约耗时 3 秒。

`python3 -I -B verify.py` runs the exact controls. The theorem and native scale bounds are separate from these executable controls.
