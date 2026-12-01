# Use order-five Pell phases to require an H91 split prime above 806177

Phase-dependent Pell traces yield a fixed-modulus Jacobi reduction and a new legal denominator that repairs the 806177 incompatibility. Exact 1,020 active primes and the 506-column mask replayed at root, including two literal phase controls and 9/47/e73. No new tenth positive or global zero-rate change. Independent proof queued.

五阶 Pell 关系把已证界推进到 **806177**：若任一冻结 \(W=hr^2\) 是两平方数，则 \(h\) 必含一个**严格大于 806177** 的分裂素因子。

原 3249 列族恰在 806177 首次不相容。加入一个新的五阶分母 \(D_3\) 就消除了这条依赖。扩充后的 506 项证书通过截至 806177 的全部 **1020 个实际活跃素数**。没有检查下一次失配，也没有找到第十个受保护整数正项。

### 五阶分母与固定模 Jacobi 读数

令 \(d=\gcd(E,S)\)。对每个 \(j\mid d\)，冻结读数 \(E\equiv2,\ S\equiv0\bmod5\) 固定了 \(r=e/j\bmod5\)，且 \(r\ne0\)。设
\[
\tau=(-1)^{j+1}2X_j,\qquad D_j=\tau^2+\tau-1 .
\]
因为 \(X_j\equiv(-1)^j\bmod5\)，所以 \(D_j\equiv1\bmod5\)，且 \(D_j\) 为正奇数。在模 \(D_j\) 的 Pell 环中，取 \(\eta=(-1)^{j+1}\gamma^j\)。其迹为 \(\tau\)，满足
\[
\eta^4+\eta^3+\eta^2+\eta+1=\eta^2(\tau^2+\tau-1)=0.
\]
故 \(\eta^5=1\)。令
\[
u=\begin{cases}
\tau,&r=\pm1,\\
-1-\tau,&r=\pm2 .
\end{cases}
\]
这是 \(\eta^r\) 的迹模 \(D_j\) 的代表，并且 \(D_j=u^2+u-1\) 作为整数等式仍成立。由原恒等式
\[
10000 W=(4X_e^2+176)^2+17600
\]
得到
\[
10000W\equiv48930-355u=5(9786-71u)\pmod{D_j}.
\]

设 \(\ell=9786-71u\)、\(R=96455561=9786^2+9786\cdot71-71^2\)。关键的定模约化是
\[
71^2D_j\equiv R\pmod{\ell}.
\]
复验确认全部 672 个 \(D_j\) 都与 \(R\) 互素，因而也与 \(\ell\) 互素。写 \(|\ell|=2^v m\)，\(m\) 为奇数。两次二次互反律把新右端化为
\[
(W/D_j)=
(\operatorname{sgn}\ell/D_j)(2/D_j)^v
(-1)^{((D_j-1)/2)((m-1)/2)}(m/R).
\]
这里用了 \(D_j\equiv1\bmod5\)、\(R\equiv1\bmod4\) 和 \(\gcd(71,\ell)=1\)。只需读 Pell 坐标模 \(8\)、模 \(R\)，并提取 \(\ell\) 的 2-adic 赋值以读 \(m\bmod4R\)。不必构造巨大列值。

### 单列修复与原式控制

取 \(j=3\)，即得
\[
D_3=242368275551395491826437665464375700519447053001,\qquad
(W/D_3)=+1.
\]
旧矩阵到 805517 的 1019 个活跃素数，加目标符号行，秩为 1020。加入 806177 后出现一条 499 行的依赖，右端和为 1。\(D_3\) 在该依赖上的和也为 1，所以加入这**一列**便恢复满行秩。806177 的未平方 Pell 步长阶为 134363，完整根地址是 \(86991,104670\bmod134363\)。

复验还用 \(j=1,2\) 直接构造整数分母、原式余数和 Jacobi 符号，分别覆盖 \(r=\pm2,\pm1\) 两种读法。若 \(W=hr^2\) 为两平方，\(h\) 的素因子只能是活跃的 \(1\bmod4\) 素数，且冻结 \(W\equiv4\bmod5\) 排除 5。对旧分母和新分母分别使用各自正确的目标符号，再乘掩码中选定的关系。若 \(h\) 的素因子全不超过 806177，素数端全为 \(+1\)，目标端为 \(-1\)，矛盾。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已重跑。没有写入 GitHub。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.
