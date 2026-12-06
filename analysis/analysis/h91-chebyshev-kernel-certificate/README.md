# Extend the frozen H91 squarefree-kernel prime certificate to 578692

Splits frozen common Pell divisors into Chebyshev factors. If frozen W is a sum of two squares, its squarefree kernel has a split prime >578692. Direct-W replay independently checks the original 1456-column extension and a one-column repair at 563357. The wider 4928-column fixed mask and first family-only contradiction 578693 were exactly replayed at root; separate direct-W cross-check queued. No tenth positive.

## Wider symmetric family

Use both factors U_k(X_j)−U_{k−1}(X_j) and U_k(X_j)+U_{k−1}(X_j) for q=2k+1 in {3,7,11,19,23,31} and qj|gcd(E,S). The plus factor is also positive and odd. At X_j=1 mod 5 it is q; at X_j=−1 it is (−1)^k; nonzero mod 5 in both cases. Both factors divide the exact Z_{qj} and hence each frozen Z. The same Jacobi relation therefore applies to each new column without coprimality among columns. Their fixed 380-column mask has sign −1 at 5 and +1 at all 767 active split primes through 578692, last 578581. Including the row at 5 gives rank 767; the first incompatible row within this family is 578693, not a restriction on other generators or on the original integer problem.

Run `python3 -I -B direct-check.py` for the direct-W controls including 9/47/e73, then `python3 -I -B wider-check.py` for the symmetric family. These scripts use only modular evaluation and do not construct astronomical Pell values.

## Direct check and one-column repair

独立复验通过。原 \(672+448+336=1456\) 列的 Chebyshev 族在 **563357 首次不相容**。这确实只是该生成元族的界限：加入一列合法的
\[
\boxed{U_5(X_{19})-U_4(X_{19})}
\]
就恢复相容。扩充后的 374 项证书也通过了 563357。因此可进一步断言：**若冻结 \(W=h r^2\) 是两平方数，则 \(h\) 含一个严格大于 563357 的分裂素因子。** 没有检查扩充族的下一次失配，也没有找到第十个受保护整数正项。

| 独立复验项目 | 结果 |
|---|---:|
| 不超过 400000、504820、563356 的活跃分裂素数数目 | 543、676、747 |
| 563356 以下最后一个活跃素数 | 563117 |
| 给定掩码的三段选列数 | 79、119、171 |
| 给定掩码的符号 | 在 5 为 −1，前 747 个活跃素数全为 +1，在 563357 为 −1 |
| 包含 5 的系数秩，加入 563357 前 / 后 | 748 / 748 |
| 加入 563357 后的增广秩 | 749 |
| 加入 \(q=11,j=19\) 一列后的系数秩 | 749 |

563357 的未平方 Pell 步长精确阶为 140839，完整根地址为 \(t=57014,76583\bmod140839\)，对应原坐标 \((260556,517851)\)、\((260556,45506)\)。所以失配发生在实际可达的素数上。

### 为什么这些列给出平方自由核否证

对 \(j\mid d=\gcd(E,S)=600836544\)，剥去 \(Z_j\) 的 2、5 部分所得正整数整除所有冻结 \(Z_{E+St}\)。新增列取 \(q=2k+1,\ qj\mid d\)。第二类 Chebyshev 多项式满足
\[
U_k(X)^2-U_{k-1}(X)^2=U_{2k}(X),\qquad
Z_{qj}=Z_jU_{q-1}(X_j).
\]
所以 \(U_k(X_j)-U_{k-1}(X_j)\mid Z_{qj}\mid Z_{E+St}\)。它为正且奇。模 5 有 \(X_j=\pm1\)，差值分别是 \(1\)、\((-1)^kq\)，所以本次 \(q=3,7,11\) 的列都与 5 互素。新列合法，因为 \(209=11\cdot19\mid d\)。

对每个这样的列值 \(D\)，原式给 \(W\equiv5\bmod D\)，从而 \(\gcd(W,D)=1\) 且
\[
(h/D)=(W/D)=(5/D).
\]
若 \(W\) 为两平方，\(h\) 的素因子都为 \(1\bmod4\)。冻结 \(W\equiv4\bmod5\)，故 5 也不在 \(h\) 中。二次互反律于是把每列的关系写成
\[
\prod_{p\mid h}(D/p)=(D/5).
\]
将掩码选中的关系相乘不需要列值互素。若所有 \(p\mid h\) 均在证书覆盖的活跃素数内，左边为 \(+1\)，右边为 \(-1\)，矛盾。

独立活跃枚举直接解原四次式：先由 \(z^2=(-36\pm8\sqrt{-11})/200\) 取 \(z\)，再取 \(u^2=1+250z^2\)。随后用 \(\gamma^S\) 的**未平方**实际阶判定 \((u,z)\in\gamma^E\langle\gamma^S\rangle\)。在 563357 得到的行依赖涉及 353 行，旧列上的和为零，右端和为一。新列在这 353 行上的和为一，恰好解除依赖。扩充掩码经过全部 749 行复验，SHA-256 为 `67b56e27a7cd9d89a5a40af8e2a42756ccd6c1a63f2063185b23c62ae60322df`。

### 完整标准库复验

矩阵摘要按行序列化，每行 182 字节小端，首行是 5，随后为升序活跃素数。扩充掩码序列化为 183 字节小端。代码同时复验原九正、47 负和 \(e=73\)。

The full direct verifier is in `direct-check.py`.
