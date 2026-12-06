# Repair the H91 Chebyshev boundary using the underlying Pell generator

Independently reconstructs the #1854 4,928-column matrix from actual W roots in the unsquared orbit. Compresses to 2,800 columns by exact identities and shows composite multipliers give no new columns in that family. One new common divisor from δ=19+6√10 with γ=δ⁵ repairs the incompatible row, giving split prime >578693 in every frozen two-square kernel. Root exact replay passed; no tenth positive.

The malformed 1,175-digit mask discussed below was a copy received by the reviewing thread, not the published #1854 file. Exact readback of `wider-check.py` from #1854 found 1,232 hex digits and the same correct `31b63c…f9b8a` digest as the independent reconstruction. Both published checkers are reproducible.

独立复验确认 **4928 列族在 578693 首次不相容**。但来稿的内联十六进制掩码有转录问题：按原样读入，它在模 5 就给出 \(+1\)。从同一矩阵重新消元得到的 380 项掩码通过全部预期符号。

此外，找到了一列结构上不同的合法公因子，**单列即解除 578693 的依赖**。扩充后的 397 项掩码通过模 5 及截至 578693 的全部 768 个活跃素数。因此，对所有冻结相位，若 \(W=h r^2\) 是两平方数，则 **\(h\) 必含严格大于 578693 的分裂素因子**。扩充族的下一次失配尚未检查，第十个受保护整数正项仍未知。

### 独立复验与转录更正

活跃素数直接从原 \(W(z)=0\) 及**未平方**的 Pell 陪集求出。至 578692 恰有 767 个活跃素数，最后一个是 578581。两条行依赖如下，行数包含首行模 5。

| 加入的素数 | 依赖涉及行数 | 右端和 |
|---:|---:|---:|
| 578581 | 408 | 0 |
| 578693 | 378 | 1 |

最终系数秩为 767，增广秩为 768。578693 的实际步长阶为 144673，完整根地址是 \(44417,109817\bmod144673\)，对应原坐标 \((434687,216816),(434687,361877)\)。

我收到的掩码有 1175 个十六进制字符，固定 616 字节小端 SHA-256 为 `0ab436b27ca9fbe21fdb6f4e0124487c8dc822aabacfa55c3874d67fd24c37bc`，共 391 行符号不符。重新消元得到的掩码有 1232 个十六进制字符，SHA-256 为 `31b63c43ab58363a2c83448a0f976f808996f8b614fb9083d0eac47f019f9b8a`。下方程序从零重建它，并逐行验证模 5 为 \(-1\)、前 767 个活跃素数为 \(+1\)、578693 为 \(-1\)。

### 正列冗余与结构扩充

令 \(q=2k+1\)，\(F_q^\pm=U_k\pm U_{k-1}\)。对原基元 \(\gamma\)，\(F_q^\pm(X_j)\) 都是正奇数。模 5 的值是带符号的 \(1\) 或 \(q\)，故给定的 \(q=3,7,11,19,23,31\) 全部与 5 互素。且
\[
F_q^-F_q^+=U_{q-1}(X_j)=Z_{qj}/Z_j.
\]
因此两列都合法，但正列等于负列和两列原剥离 \(Z\) 的异或。这个等式在全部 769 行逐项复验，故可把 4928 列精确压到 2800 列。复合奇数乘子也无法解除这条依赖：由
\[
F_q^\pm(X_j)=
\frac{\gamma^{qj/2}\mp\gamma^{-qj/2}}
     {\gamma^{j/2}\mp\gamma^{-j/2}}
\]
可得 \(F_{ab}^\pm(X_j)=F_b^\pm(X_j)F_a^\pm(X_{bj})\)。在 \(abj\mid\gcd(E,S)\) 下，沿素因子链分解仍只得到旧列。

实际扩充来自 \(\gamma=\delta^5\)，\(\delta=19+6\sqrt{10}\)。取 \(\delta^9=A+B\sqrt{10}\)，则 \(A=82094249361619\)。新增公因子为
\[
D=U_2(A)+U_1(A)=4A^2+2A-1
 =26957863112990890544619927881.
\]
它为奇数且与 5 互素。由 Chebyshev 因子分解，\(D\) 整除 \(\delta^{45}\) 的 \(\sqrt{10}\) 系数 \(5Z_9\)，故 \(D\mid Z_9\)。又 \(9\mid\gcd(E,S)\)，所以它整除所有冻结 \(Z\)。新增列在上面两条依赖上的读数恰为 \((0,1)\)，保留一致依赖并解除冲突，扩充矩阵秩为 768。按 2800 旧列后接这一列，397 项掩码的 SHA-256 为 `11bf6bca0b2491dda23a69723c6c298a4c2d37a019123aeacc991027d5ccb6e6`。

对任一合法公因子 \(D_i\)，有 \(W\equiv5\bmod D_i\)，且 \(\gcd(W,D_i)=1\)。若 \(W=hr^2\) 是两平方，\(h\) 的素因子全为 \(1\bmod4\)，冻结 \(W\equiv4\bmod5\) 又排除 5。二次互反律给
\[
\prod_{p\mid h}(D_i/p)=(D_i/5).
\]
对扩充掩码乘这些关系，若所有 \(p\mid h\) 都不超过 578693，左侧是 \(+1\)，右侧是 \(-1\)。列值之间无须互素。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已复验，没有写入 GitHub。

### 完整标准库复验

代码以 616 字节小端序列化完整掩码，以 351 字节小端序列化压缩扩充掩码。传入来稿十六进制字符串可直接检查其符号，无参数时重放正确矩阵与扩充证书。

Run `python3 -I -B check.py` in this directory.
