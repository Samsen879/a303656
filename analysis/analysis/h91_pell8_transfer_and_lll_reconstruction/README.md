**第 8 项的高斯因子能传入 \(e\equiv0\pmod{64}\) 的原 Pell 指数类，但不能传入完整冻结轨道。** 令 \(m=W(Z_8)\)，它是一个已知两平方坐标的 827 位整数。我验证了
\[
\boxed{\gcd\!\bigl(m,W(Z_{E+St})\bigr)=1\quad\text{对每个冻结相位 }t.}
\]
因此，连第 8 项范数的非平凡整数子因子也不能沿这条路移入冻结目标。证明无需假设 \(m\) 为素数。

另一个新增结果是：**给定任意偶 \(Z>0\) 和 \(W(Z)\) 的一组真实高斯坐标，可以不分解 \(W\)，用一个四维格恢复整数相对范数坐标。** 这个工具适用于冻结轨道，但仍需要输入真实高斯坐标。它不会把局部通过变成两平方证书。

### 无分解的非仿射重构

写 \(\beta_Z=A+B\omega\)，其中 \(A=-4Z^2-2,\ B=6Z^2+1\)，并设已知 \(\pi=x+iy\) 满足 \(\pi\bar\pi=W\)。因为 \(3A+2B=-4\)、\(B\) 为奇数且 \(W=A^2+AB+3B^2\)，有 \(\gcd(B,W)=1\)。取
\[
r=-AB^{-1}\pmod W.
\]
于是 \(r^2-r+3\equiv0\pmod W\)，且在 \(\mathbb Z[i,\omega]\) 中
\[
(\pi,\beta_Z)=(\pi,\omega-r).
\]
右侧是求值映射 \(\omega\mapsto r\) 到 \(\mathbb Z[i]/(\pi)\) 的核，故理想指数为 \(W\)。它的相对范数理想恰为 \((\beta_Z)\)：其绝对范数为 \(W\)，并且整除 \((\beta_Z)^2\)。上一轮的单取向性质保证 \(\beta_Z\) 的每个有贡献的有理素数只落在一个范数为 \(p\) 的素理想上，因此绝对范数已唯一确定各赋值。

在基 \((1,\omega,i,i\omega)\) 中，四个格基向量为
\[
(x,0,y,0),\quad(-y,0,x,0),\quad(-r,1,0,0),\quad(0,0,-r,1).
\]
对二次型 \(a^2+ab+3b^2+c^2+cd+3d^2\) 做精确 LLL。类数一、范数为 \(-1\) 的单位和上一轮的平衡步骤保证存在生成元，其二次型值至多 \(10\sqrt W\)。任一非零格向量的二次型值至少为 \(\sqrt W\)，因为其绝对范数是 \(W\) 的正整数倍。对 \(\delta=3/4\) 的 LLL 基，Gram–Schmidt 下界和逐位回代将该生成元的基系数绝对值依次限制为 \(18,13,10,8\)。所以约化后只需固定大小的整数检查。第 8 项实测在 \([-2,2]^4\) 内就恢复了原相对范数坐标。

### 为什么第 8 项因子进不了冻结轨道

取 \(n=(m+1)/5\)。直接模幂验证了
\[
\gamma^n=1\pmod m,\qquad
\gcd(S,n)=78,\qquad E\equiv30\pmod{78}.
\]
实际指数 \(8+4n\equiv0\pmod{64}\)，且在模 \(m\) 上与第 8 项同一个 Pell 元素，故该目标的 \(W\) 含有因子 \(m\)。这只证实因子传递，未判定余因子的两平方性。

对冻结轨道则令 \(k=n/78\)。每个相位都满足
\[
(\gamma^{E+St})^k=\gamma^{30k}\pmod m.
\]
设 \(\tau=2+1000Z^2\)，\(g(T)=T^2+356T+49284\)，并用 \(D_j\) 表示 Pell 迹递推。若某个 \(p\mid m\) 也整除该目标的 \(W\)，则在模 \(p\) 上必同时有
\[
g(\tau)=0,\qquad D_k(\tau)=C,
\]
其中 \(C=4U_{30k}^2-2\bmod m\)。我在 \((\mathbb Z/m\mathbb Z)[T]/(g)\) 中计算了 \(D_k(T)-C\) 的二次范数，结果与 \(m\) 互素。这给出单位证书，排除了上述共同根，因而证明了所有相位上的互素结论。


## Reproduce

Run `python3 -I -B verify.py`. The script checks the exact 827-bit Gaussian input, relative reconstruction on that fixture, entire frozen orbit coprimality certificate, and original control at t=205. No primality assumption on the 827-bit input is used. This is not a tenth frozen positive. The lattice routine is conditional on actual Gaussian input, independent of its factorization. Dependencies: #1717, #1751, #1767, #1770.
