**辅助族 \(V^2-14Z^2=1\) 与原冻结 Pell 轨道没有交点。** 只取模 5 就能排除每个冻结相位，且模 53 给出独立证书。我也把未冻结的正整数交点降为一条精确四次方程，并证明同一分支上相邻交点的原指数至少增长三倍。

这排除的是上一轮由 \(V^2-14Z^2=1\) 产生的两平方构造。它不决定冻结 \(W\) 的其它表示，也没有产生新的冻结 \((g,k)\) 或第十个整数坐标。九个已知正项、47 个负条件和 \(e=73\) 保护读数已复验。

### 全冻结排除

写
\[
U_e+Z_e\sqrt{250}=(39480499+2496966\sqrt{250})^e,\qquad e=E+St.
\]
在模 5 的坐标中，基元为 \((-1,1)\)，且 \((\sqrt{250})^2=0\)。所以
\[
U_e\equiv(-1)^e,\qquad Z_e\equiv e(-1)^{e-1}\pmod5.
\]
冻结参数满足 \(E\equiv2,\ S\equiv0\bmod5\)，并且 \(e\) 为偶数，故 \(Z_e\equiv3\bmod5\)。于是
\[
1+14Z_e^2\equiv2\pmod5,
\]
不可能等于整数平方。独立地，模 53 的起点和步长为 \((13,40)\) 与 \((1,0)\)，所以全轨道上 \(1+14Z_e^2\equiv35\bmod53\)，也是非平方。

### 未冻结交点的精确方程与间隙

任意正整数共同解满足 \(U^2-250Z^2=V^2-14Z^2=1\)，其中 \(U,V,Z>0\)。第一式已迫使 \(Z\) 为偶数，因此 \(U,V\) 都是奇数。又因 \(\gcd(U,V)^2\mid236=4\cdot59\)，故 \(\gcd(U,V)=1\)。两个正整数 \((U+V)/2,(U-V)/2\) 互素，乘积为 \(59Z^2\)。所以它们必为 \(a^2,59b^2\)，次序由大小决定，且 \(Z=ab\)。代回得
\[
\boxed{a^4-132a^2b^2+3481b^4=1.}
\]
反之，任意正整数解 \((a,b)\) 给出
\[
(U,V,Z)=(a^2+59b^2,\ |a^2-59b^2|,\ ab)
\]
并满足两条原方程。原基元恰为 \((19+6\sqrt{10})^5\)，其中 \(19+6\sqrt{10}\) 是最小的正范数一单位。它的 \(n\) 次幂的 \(\sqrt{10}\) 系数模 5 为 \(n(-1)^{n-1}\)，故系数可写为 \(5Z\) 当且仅当 \(5\mid n\)。因此这条四次方程没有把其它正 Pell 支系混入原未冻结序列。

令 \(\alpha=\sqrt{66-5\sqrt{35}}\)、\(\beta=\sqrt{66+5\sqrt{35}}\)。对 \(x=a/b>0\)，四次方程给出
\[
(x^2-\alpha^2)(x^2-\beta^2)=b^{-4}.
\]
故只有 \(x<\alpha\) 或 \(x>\beta\) 两支。在各支，\(x\) 距对应端点小于 \(1/(350b^4)\)，且 \(5<x<10\)。前一界直接来自分母中的 \(\alpha(\beta^2-\alpha^2)>350\)，后一支可用更大的 \(2\beta(\beta^2-\alpha^2)\)。

若同支有两个不同交点，依 \(b\le b'\) 排序，两分数位于端点同一侧，故
\[
\frac1{bb'}\le |a/b-a'/b'|<\frac1{350b^4}.
\]
于是 \(b'>350b^3\)。结合 \(5b^2<Z<10b^2\)，得到 **\(Z'>600Z^3\)**。再用
\[
\frac{\gamma^e}{4\sqrt{250}}<Z_e<\frac{\gamma^e}{2\sqrt{250}},
\qquad \gamma=39480499+2496966\sqrt{250},
\]
即得 \(\gamma^{e'-3e}>3/40\)，从而整数指数满足 **\(e'\ge3e\)**。这是一条同支间隙，并未枚举或排除全部未冻结正交点。

两个整数对照说明范围。辅助正项 \(Z=4,V=15\) 确有 \(W=159^2+30^2\)，但 \(1+250Z^2=4001\) 非平方。反方向，原指数 \(e=5\) 的 \(1+14Z_e^2\equiv1\bmod25\)，通过 5-adic 平方条件，但精确整数开方仍失败。


## Reproduce

Run `python3 -I -B verify.py`. Two independent exact modular contradictions cover all original frozen phases. Off-orbit controls preserve the distinction between the auxiliary Pell norm family and true frozen W. The unfrozen quartic gap is same branch only, not a global no-positive statement. Depends on #1717, #1751, #1822.
