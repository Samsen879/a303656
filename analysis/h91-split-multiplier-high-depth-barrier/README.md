**Matveev 原文复核通过。** 上轮的加权 \(B\) 和 \(h=17\) 排除界仍成立。对七门留下的 \(r\approx\exp(\ell)\) 族，我算出了模 \(r^6\) 的显式根，并证明了一个适用边界：任意固定层的 \(r\)-进平方测试都会通过，模 \(r^{19}\) 加粗略实高度也不够。这个族最终可由 Subspace Theorem 排除，但本轮没有得到有效起点，因而不能宣布它在整个冻结轨道上已经排除。

### Matveev 原文核对

原文 §1 的 (1.3) 定义
\[
B=\max\!\left(1,\max_j |b_j|A_j/A_n\right).
\]
第 1219 页的 Corollary 2.3 使用这个 \(B\)，要求对数式非零及每项满足 (2.4) 的高度下限。线性独立条件属于 Theorem 2.1。Theorem 2.2 和 Corollary 2.3 覆盖依赖情形。第 1266 页的证明末尾说明，若改用未加权 \(B^*=\max_j|b_j|\)，可把最大的 \(A_j\) 放在最后，从而 \(B\le B^*\)。[Matveev 原文，第 1218–1219、1266 页](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng)

本案把 \(\log(\gamma/a)\) 放在最后，最后一项的系数为 \(1\)。其高度参数 \(20V\) 大于另外两项的 \(2\rho,40\)，所以也满足上述排序。由 \(2n\rho<40\ell\)，确有 \(B\le\max(1,2\ell/V)\)。若线性式恰为零，原方程会给出 \(L=a^2\)，与 \(L>a^2\) 矛盾。原文的实三项常数可用 \((e^3/2)30^6 3^{3.5}\) 上界，再乘 \(4^2\log(4e)\) 仍小于上轮所用的 \(10^{16}\)。因此 \(\log r\le10^{-22}\ell\) 的排除无需修改。

### \(r^2\) 与四次项能给出的限制

写
\[
c^2=-4+B_Zr^2+A_hr^4,\qquad
B_Z=h(100Z^2+18),\quad A_h=11h^2.
\]
若 \(r\) 的素因子都为 \(1\bmod4\)，则在每个 \(p\mid r\) 处，两支 \(c^2\equiv-4\bmod p\) 都是单位简单根。因而对任意 \(j\)，原标量式在模 \(r^j\) 下有恰好 \(2^{\omega(r)}\) 个根。令 \(\sigma^2\equiv-4\bmod r^6\)，每支的精确读数是
\[
c\equiv\sigma\left[
1-\frac{B_Z}{8}r^2-
\left(\frac{A_h}{8}+\frac{B_Z^2}{128}\right)r^4
\right]\pmod{r^6}.
\]
分母均为单位。平方展开就能复核这个公式。

在真实的 \(h=17,r=457\) 上，我用同一个根方向 \(c\equiv2(21/4)\bmod457\) 检查了两个冻结点：

| 冻结 \(k\) | \(c\bmod457^2\) | \(c\bmod457^4\) | \(c\bmod457^6\) |
|---:|---:|---:|---:|
| 0 | 166587 | 28259524777 | 2522364458357005 |
| 1 | 166587 | 37398548168 | 1508475400281151 |

模 \(r^2\) 完全相同，模 \(r^4\) 已读到实际 \(Z\) 的变化。因此可以省掉逐次求根，但不能把这两个冻结点的四次层读数合并。

进一步看上轮的未决族 \(r=457^{1+2107710m}\)，选 \(m\) 使 \(\log r=\ell+O(1)\)。令 \(c_0=10\sqrt{17}\,rZ\)。由于 \(18<\log\beta<19\)，有
\[
c_0/r^{19}\longrightarrow\infty,\qquad c_0/r^{20}\longrightarrow0.
\]
所以，对任意固定的七门精度，即使合并模 \(r^{19}\) 的读数，所得每个兼容 CRT 类也有代表落在 \([0,c_0]\) 内。模 \(r^{20}\) 才开始可能凭这个高度区间压到至多一个代表。另一方面，**准确整数方程**要求 \(c>c_0\)，且
\[
c-c_0
=\frac{11h^2r^4+18hr^2-4}{c+c_0}
=O_h(r^3/Z)\longrightarrow0 .
\]
即真正需要命中的是一个迅速缩小的实区间。上述结果给出了同余加粗高度的严格适用边界，未排除利用高位同余与这个窄区间联合定位。

该族还有一个非有效的渐近排除。对整数向量 \((rZ,rY,c)\)，上轮的三个实线性形式的积为 \(O(r^5/Z)\)。在 457 处加入三个坐标形式，乘积再取得 \(r^{-2}\) 的因子，于是总积为 \(O(r^3/Z)\)，按向量高度以固定负幂衰减。若有无穷多个见证，\(p\)-adic Subspace Theorem 会给出一个有无穷多点的真有理子空间。除以 \(rZ\) 取极限，就得到 \(1,\sqrt{250},10\sqrt{17}\) 的有理线性关系，矛盾。这证明该族最终无解。它没有给出能与原始 \(R\) 比较的有效阈值。[\(p\)-adic Subspace Theorem 原文](https://www.degruyterbrill.com/document/doi/10.1515/crll.1976.288.86/html)

### 完整复验

运行 `python3 -I -B check.py verify_nine.py verify.py`。脚本钉住两份源文件，复跑原 9+47 和首 48 门，并核对原始 \(e=73\) 与上表。两份源验证器和新增高位读数已复验通过。[固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

See `check.py`.

目前缺口是把窄实区间与高位同余联合成**有效**的全族证书。第十个 \(+25\) 整数见证仍未得到。

Root independently replayed the exact pinned verifiers and both high-depth rows. The Subspace Theorem statement is non-effective and separate from the numeric replay.
