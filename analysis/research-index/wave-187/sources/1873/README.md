# Extend H91 prime support through 811493 with exact order-eleven Jacobi phases

Real cyclotomic trace polynomials and integer pseudoremainder reciprocity reduce order-eleven Jacobi signs to fixed-modulus and dyadic reads. A legal j=66 column repairs the first old incompatibility. Exact 1,025 active primes and 502-column witness replayed, giving a required split prime >811493 if W is two-square. No tenth positive. Independent proof queued.

十一阶分母把已证界推进到 **811493**。若冻结 \(W=hr^2\) 是两平方数，则 \(h\) 必含一个**严格大于 811493** 的分裂素因子。

上一轮 3250 列在活跃素数 811493 首次不相容。加入 **\(j=66\) 的一列十一阶分母**即可解除冲突。新的 502 项证书覆盖截至该点的全部 1025 个实际活跃素数。新工具也把整组十一阶候选的 Jacobi 右端降到了固定模数和精确的 2-adic 读数。未检查下一次失配，未找到第十个受保护正项。

### 十一阶分母与定模复验

令
\[
f(X)=X^5+X^4-4X^3-3X^2+3X+1,\qquad D_j=f(2X_j).
\]
取 \(j\mid d=\gcd(E,S)\) 且 \(11\mid j\)。在模 \(D_j\) 的 Pell 环中，
\[
\gamma^{5j}f(\gamma^j+\gamma^{-j})=\sum_{k=0}^{10}\gamma^{kj}=0,
\]
所以 \(\gamma^{11j}=1\)。冻结常数满足 \(E\equiv99,\ S\equiv0\bmod121\)，故 \(e/j\bmod11\) 是固定的非零类。记其无符号代表为 \(r\in\{1,\ldots,5\}\)。若 \(C_0=2,C_1=X,C_{r+1}=XC_r-C_{r-1}\)，则
\[
10000W(Z_e)\equiv G_r(2X_j)\pmod{D_j},\qquad
G_r\equiv(C_r^2+176)^2+17600\pmod f .
\]
\(D_j\) 为正奇数，且与 5 互素，因为 \(f(2)=11\)、\(f(-2)=-1\)。五个 \(G_r\) 与 \(f\) 的结果式都等于
\(288648974260519822359521\)。复验用五维商环乘法的行列式重新计算它，不依赖结果式分解。

为计算 \((G_r(2X_j)/D_j)\)，取正首项的多项式伪余式链。记实值 \(A,B,C\) 的奇部分为 \(A_o,B_o,C_o\)。每步有
\[
L^{2k}A\equiv cC\pmod B ;
\]
在核准 \(\gcd(B_o,Lc)=1\) 后，
\[
(A_o/B_o)=(c/B_o)(2/B_o)^{v_2(C)-v_2(A)}(C_o/B_o).
\]
再用互反律交换后一项即可递推到常数。系数 \(L,c\) 都是固定整数。每一步只需要读奇部分模这些常数及模 8。336 个候选中有 **309 个**满足本复验采用的单位条件，按 \(r=1,\ldots,5\) 为 \(68,58,56,59,68\)。其余候选未用于证书。

### 单列命中与范围

\(j=66\) 的冻结类为 \(r=4\)，其分母有 2607 位十进制。直接用原 Pell 坐标读取 \(e=j,2j,\ldots,5j\)，Jacobi 符号依次为
\[
(+1,-1,+1,+1,-1).
\]
实际冻结起点给 \(+1\)，与定模读数一致。这也给出了真实的相位切换反控。

旧矩阵在 811493 的不相容依赖含 491 行。\(j=66\) 新列在该依赖上的和为 1，扩充矩阵达到满行秩 1026。811493 的未平方 Pell 步长阶为 18443，完整根地址是 \(8064,13861\bmod18443\)。掩码在 1025 个活跃素数上全为 \(+1\)，混合目标符号为 \(-1\)。若两平方的平方自由核 \(h\) 只含这些素数，将各分母的 Jacobi 关系相乘即矛盾。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已复验，没有写入 GitHub。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.
