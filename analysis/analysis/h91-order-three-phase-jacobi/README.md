# Extend frozen H91 prime support with an exact order-three phase residue

A genuine phase-dependent Pell-Jacobi argument supplies 448 legal new columns, using 48929/10000 instead of 5. Root exact replay of 806 active rows and 425-column mask implies a split squarefree-kernel prime >610000 for any frozen positive. First limit of expanded family was not searched, no new tenth positive. Independent audit queued.

新的三阶 Pell 关系把冻结平方自由核的已证素因子下界推进到 **严格大于 \(610000\)**。新增分母使用 \(W\) 的原余数 \(48929/10000\)，因此它们无须整除当前 \(Z\)。虽然余数原则上随指数类切换，冻结条件 \(E\equiv9,\ S\equiv0\bmod27\) 使新关系在**每一个冻结相位**都成立。

旧的 2800 个压缩列加上此前的第五幂根基元修复列，在活跃素数 **585413** 首次失配。加入 448 个新列后，截至 610000 的全部 **806 个活跃素数**及一条目标符号行线性无关。最后一个活跃素数是 609337。425 项证书中有 126 项来自新列。未检查 610000 以后，也未找到第十个受保护整数正项。九个原整数正项、47 个负条件和 \(e=73\) 保护读数均已复验。

### 三阶关系与实际余数

记 \(\gamma^j=X_j+Z_j\sqrt{250}\)，\(d=\gcd(E,S)\)。对每个 \(j\mid d\) 且 \(v_3(j)=2\)，同时取
\[
D_j^- = 2X_j-1,\qquad D_j^+=2X_j+1.
\]
它们是正奇数，且与 5 互素。在模 \(D_j^\pm\) 的 Pell 环中，\(2X_j=\mp1\)，所以三倍公式给出 \(\gamma^{3j}=\pm1\)。若 \(j\mid e\)，便有下列**精确原余数**：
\[
10000W(Z_e)\equiv
\begin{cases}
50000,&3\mid e/j,\\
48929,&3\nmid e/j
\end{cases}
\pmod{D_j^\pm}.
\]
第二支中 \(4X_e^2\equiv1\)，代入原恒等式 \(10000W=(4X_e^2+176)^2+17600\) 即得 \(48929=113\cdot433\)。

冻结指数全满足 \(v_3(e)=2\)，故上述 224 个 \(j\) 都落在第二支。113、433 在实际冻结起点和步长上均读为 \((1,0)\)，故 \(W\equiv5\) 于这两处。它们若整除任何一个新分母，就会与 \(10000W\equiv48929\) 矛盾。因此全部 448 个分母都与 \(48929\) 互素，无须剥除素因子。

若 \(W=hr^2\) 是两平方数，则 \(h\) 的素因子全为 \(1\bmod4\)，且冻结 \(W\equiv4\bmod5\) 排除了 5。二次互反律给出每个新分母的关系
\[
\prod_{p\mid h}(D_j^\pm/p)
   =(48929/D_j^\pm)
   =(D_j^\pm/113)(D_j^\pm/433).
\]
旧公因子的右端仍是 \((D/5)\)。因此程序使用的是一条**混合目标符号行**。把所有右端统一换成模 5 会改变证书。

在旧族的首次冲突 585413，旧行依赖含 347 行。448 个新列中有 217 个在该依赖上读到 1，首个是 \((j,-)=(36,-)\)。最终掩码逐行验证了：所有活跃素数列乘积为 \(+1\)，混合右端为 \(-1\)。所以若 \(h\) 的素因子全不超过 610000，就会矛盾。

**原式对照。** 对 \(D=2X_9-1\)，实际冻结起点 \(E\) 给 \(10000W\bmod D=48929\)。用同一分母读取离轨指数 27，则得到 \(50000\)。两次都直接计算原 Pell 坐标和原 \(W\)，验证了相位读数确实不同。

### 完整标准库复验

按矩阵列顺序，先是 672 个剥离的 \(Z_j\)，再是 \(q=3,7,11,19,23,31\) 的负列，随后是旧修复列及本轮 448 列。掩码按固定 407 字节小端序列化。

Run `python3 -I -B check.py` in this directory.

```text
baseline 585413 extended 806 609337 807 425
order-three controls 48929 50000
protected 9/47/e73 checked
```
