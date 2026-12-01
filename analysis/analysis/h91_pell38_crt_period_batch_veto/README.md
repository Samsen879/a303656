**原 Pell 第 38 项有真 \(+25\) 整数坐标。** 我还得到一个覆盖所有冻结相位的批量证书：每个冻结目标的 \(W(Z)\) 都与一个 **4990 位的明确整数乘积**互素。这个乘积包含完整的 \(W(Z_8)\)、完整的 \(W(Z_{38})\)，以及来自另外 12 个种子指数的 19 个不同因子。第 38 项不属于冻结类，本轮没有新增冻结第十项。

### 第 38 项和批量证书

令 \(q=W(Z_{38})/113\)。它有 3968 位。对 \(q\) 做 Cornacchia 重构，再乘 \(7+8i\)，得到 \(W(Z_{38})\) 的实际高斯坐标。脚本直接检查整数平方和，再乘 \(1+2i\) 检查原 \(+25\) 等式，**无需假设 \(q\) 为素数**。第 38 项的指数不是 \(0\bmod64\)，且 \(e=73\) 读数为 \(17499215\bmod4259^2\)，与冻结值 \(17108403\) 不同。

批量工具的输入是一组两两互素的模数 \(m_i\) 和各自已验证的 Pell 周期 \(n_i\)。令 \(k_i=n_i/\gcd(S,n_i)\)。对所有冻结相位 \(E+St\)，在模 \(m_i\) 上的 \(k_i\) 次幂都等于 \(\gamma^{Ek_i}\)。因此，若 \(p\mid m_i\) 同时整除实际 \(W(Z)\)，必有
\[
g(\tau)=0,\qquad D_{k_i}(\tau)=2U_{2Ek_i}\pmod p,
\quad g(T)=T^2+356T+49284.
\]
这里 \(\tau=2+1000Z^2\)，\(D_k\) 为 Pell 迹递推。

在乘积模数上，用 CRT 幂等元逐位选择各自的 \(k_i\)，一个二进循环就能同时计算全部迹差值。取其二次范数后与乘积做一次 gcd。这与逐模数计算的证书完全等价。相反，把所有周期换成一个最小公倍数，会用更高的幂折叠原先不同的迹。本次 **22 个模数全部得到单位证书**，而单一公共周期丢掉了 \(23131,11,23\) 三个排除。这个反控说明批量时保留各自周期确有必要。

九个原整数正项、47 个负控及 \(e=73\) 均已复验。批量证书排除的是指定因子的继承，不判定冻结 \(W\) 的其余因子或两平方性。


## Reproduce

Run `python3 -I -B verify.py`. Exact coordinates, all 22 frozen orbit exclusions, independently calculated single-modulus cross-checks, common-period negative control, and the 9/47 original data with e=73 are verified. The 4,990 bits refer to the tested product, not a height coverage or a new position. Dependencies: #1717, #1751, #1770 and #1775.
