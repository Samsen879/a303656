# Protected Pell +25: nineteen further classes excluded

**在原 #213 冻结进程上，\(+25\) 的联合平方类排除界推进到 \(D<4310\)。** 我重跑了 [#1374 的冻结验证器](https://github.com/Samsen879/a303656/blob/576280e/analysis/h91-pell250-sixteen-joint-classes-excluded/verify.py)，独立重建了平方类筛选，并排除了 \(2126\le D<4310\) 的全部 19 个新类。原九正、47 个负式均复验通过，\(e=73\) 仍有余数 \(4259\cdot4017\bmod4259^2\)。首个尚未处理的允许类是 \(4310\)，尚无第十个正项。

### 新工具：用收敛分数完整枚举约化种子

沿用 \(X=50Z^2+9\)。若 \(+25\) 有整数表示，两个互补坐标差 \(e,o\) 满足
\[
e+o=X,\qquad eo=h^2-11=DK^2.
\]
独立核对的筛选条件是：\(e\equiv2\bmod8,\ o\equiv7\bmod8\)。每个整除任一差的奇素数 \(p\ne11\) 满足 \((11/p)=1\)。因为冻结族 \(X\equiv9\bmod11\)，互反律排除 \(11\) 整除任一差，并给出 \((e/11)=(o/11)=-1\)。共同因子 \(g=\gcd(e,o)\) 的素因子都为 \(1\bmod8\) 且在 \(11\) 下分裂，故抽出 \(g\) 和平方后
\[
D=2d_1d_2,\quad d_1\equiv1\bmod4,\quad d_2\equiv7\bmod8,\quad
(d_1/11)=1,\quad(d_2/11)=-1.
\]
此外 \(3\mid X\)，而 \(3\) 整除任一差都会给出 \(h^2\equiv2\bmod3\)。所以 \(D\equiv2\bmod3\)，合并为 \(D\equiv14\bmod24\)。

对每个 \(D>121\)，**每个正的约化种子都必在 \(\sqrt D\) 的连分数收敛分数中**。因为 \(\gcd(h,K)^2\mid11\)，且
\[
0<\frac hK-\sqrt D
=\frac{11}{K^2(h/K+\sqrt D)}
<\frac1{2K^2}.
\]
Legendre 判据遂适用。若取任一正整数范数一单位 \(a+b\sqrt D\)，居中的单位约化给出
\[
K\le\left\lfloor\sqrt{\frac{11(2a-2)}{4D}}\right\rfloor.
\]
因此只枚举这个上界以内的收敛分数，便能完整验收所有种子。对 \(D=2126\)，上界 \(85{,}819{,}709\) 压成 **18 个**收敛分数。对 \(D=3326\)，上界 \(49{,}717{,}745{,}720{,}813\) 压成 **32 个**。整个证明没有扫描这两个整数区间或原 Pell 指数。

### 全轨道否决

给定种子后，只在指定素数上检验 \(X^2-4DK^2\) 的平方性。验证器先证明 \(\beta^{4M}=1\bmod p\)，使 \(X=(\operatorname{Re}\beta^{4R}-1)/10+9\bmod p\) 在整个冻结进程固定，再重放第二轨道的完整有限周期。零也按平方接受。

- \(D=2126\) 只有绝对种子 \((h,K)=(8069,175)\)。模 \(23\) 的轨道周期为 \(2\)，两个位置都失败。
- \(D=2390\) 的两个单素数门各自有存活。模 \(17\) 的指数投影到模 \(6\) 后为 \(\{1,2,4,5\}\)，模 \(211\) 的投影为 \(\{0,3\}\)，所以没有共同指数。
- \(D=3590\) 无约化种子。其余 16 个新类均有单素数全轨道否决。

以下标准库验证器实跑通过。旧区间的轨道证书由 #1374 的冻结验证器重放，下面独立核查新旧允许类的边界，并完整验收 19 个新类。


The standalone verifier checks the class list and new interval. Together with the pinned predecessor this excludes 35 admissible classes below 4310 in the protected Pell family; it does not settle larger classes.
