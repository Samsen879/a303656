# A Jacobi sign obstruction for literal rank-7 C-squared seeds

原 rank‑7 的 \(C\) **仍是 UNKNOWN**。本轮得到一个适用于字面 \(C\) 的严格种子筛：**每个可提升到 #925 的 \(C^2\) 证书，其约去公因子后的坐标比都必须有 Jacobi 符号 \(-1\)**。这同时排除原始和奇异的整类平方比种子。反过来，用符号 \(+1\) 的比值做 gcd 测试时，结果若非平凡，就必定能提取一个真、饱和的高斯因子块。

我用 #925 的原三平方见证和约化 Gram 基重建了字面 \(A,\rho\)，得到 \(\rho^2\equiv-A\pmod C\) 且 \((\rho/C)=-1\)。两个原生比值 \(B/H\) 和 \(x/2370\) 的 gcd 均为 \(1\)，所以这次没有找到字面因子。[#925 的 \(C^2\) 证书](https://github.com/Samsen879/a303656/pull/925) · [#930 的种子提升判据](https://github.com/Samsen879/a303656/pull/930)

### 约化后的符号条件

设 \(n\equiv1\pmod8\)，\(\rho\) 为单位且 \(\rho^2\equiv-A\pmod n\)。给定 #925 证书
\[
X^2-AZ^2\equiv-n\pmod{n^2},
\]
置 \(d=\gcd(n,X,Z)\)、\(M=n/d^2\)。由精确赋值可知 \(d^2\mid n\)，且 \(X/d,Z/d\) 在 \(M\) 上都是单位。若 \(M>1\)，则
\[
t=(X/d)(Z/d)^{-1}\pmod M,\qquad r=\rho/t,\qquad r^2\equiv-1\pmod M.
\]
对每个 \(p\mid M\)，有 \(p\equiv1\pmod4\)，并且 \((r/p)=(-1)^{(p-1)/4}=(2/p)\)。由于 \(M\equiv n\equiv1\pmod8\)，所以 \((r/M)=1\)。于是
\[
\boxed{\left(\frac{t}{M}\right)=\left(\frac{\rho}{M}\right)
=\left(\frac{\rho}{n}\right).}
\]
这也是可提升模 \(n\) 种子的必要条件。字面 \(C\) 不是平方，所以 \(M=1\) 不会绕过这个条件。特别地，**所有 \((X,Z)=h(u^2,v^2)\) 的种子都失败**，即使允许任意整数公因子 \(h\)。先约掉 \(u,v\) 的公因子，再约掉 \(d\)，剩余单位比仍是平方。任何由 Jacobi 符号 \(+1\) 的单位生成的乘法族也同样被排除。

### 符号 \(+1\) 的探针有一个可用的停止条件

给定 \((\rho/n)=-1,\ (t/n)=+1\)，计算 \(g=\gcd(n,t^2-A)\)。若 \(g>1\)，在其素因子支撑上，\(\rho/t\) 已是 \(-1\) 的根。这个支撑不能覆盖 \(n\) 的所有素因子，否则逐素相乘会再次推出 \((\rho/n)=(t/n)(2/n)=+1\)，矛盾。

因此反复做 \(g\leftarrow\gcd(n,g^2)\) 必停在一个**真、饱和因子**。同时用单位导数 \(2r\) 提升模根，高斯 gcd 就给出该块的整数两平方坐标。整个过程无需先分解 \(n\)。

- **正控 \(n=242537\)**：\(n=436^2+229^2\)，取 \(A=17,\rho=186226\)。符号 \(+1\) 的平方探针 \(t=81\) 提取出 \(409=20^2+3^2\)。用完整坐标构造的真 \(n^2\) 证书则通过符号 \(-1\) 门。
- **反控 \(n=161\)**：\(A=17,\rho=12\) 也有同一个符号 \(-1\)，但 \(v_7(161)=1\)。因 \(17\) 在模 \(7\) 下非平方，\(X^2-17Z^2\) 在 \(7\) 处只能取偶赋值，故完整证书不存在。符号门是必要条件。


## Replay

Run `python3 -I -S -B replay.py`. This independently reconstructs the native reduced Gram data and its Jacobi sign from C. Two literal +1 probes find no divisor. The exact rank-seven C is not known to be a norm or nonnorm.
