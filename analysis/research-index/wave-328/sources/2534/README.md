# Fixed d=65: exact shared-prime-power zeros in the actual moving reflection label

This local theorem keeps each side's full valuation and applies to Poisson × Poisson on that diagonal, including the off-center frequencies of that same diagonal. It does not remove independent zero-frequency or high-denominator truncation deductions and does not settle all Q4. Antecedent #2531.

Run `sha256sum -c SHA256SUMS` then `python3 -I -B check_shared_full_powers.py`.

在指定的 \(J(r)\) 上得到了一个新的**精确零项**。CRT 合并可推广到任意共享素数的完整幂次。特别是，共享素数 \(59\) 的两侧次数为 \((2,2)\) 或 \((3,2)\) 时，原 \(J(r)\equiv0\bmod59\) 的完成对角线逐频率消失。两原相位都通过了这个控制。固定 \(\gcd(Q_+,Q_-)=29\) 的分支仍维持上一轮预算。

### 完整共享幂次与精确消去

写 \(Q_i=s_i u_i\)，其中 \(s_i\) 保留每个共享素数在**该侧**的完整幂次，\(u_+,u_-\) 互素。令 \(Q=u_+u_-\)、\(c_i=\overline{Ms_i}\bmod Q\)。在指定反射对角线 \(n,J-n\) 上，剥去共享因子后的乘积精确等于
\[
 K_Q\!\left((u_-c_+-u_+c_-)n+u_+c_-J,\,
             -4h'(u_-c_++u_+c_-)\right).
\]
原 Poisson 权及所有原角频留在乘子中。共享素数 \(\rho\) 的因子使用 \(e_i=v_\rho(Q_i)\) 和 \(a_i=\overline{M(Q_i/\rho^{e_i})}\)，其两个局部和为
\[
 K_{\rho^{e_+}}(a_+n,-4h'a_+),\qquad
 K_{\rho^{e_-}}(a_-(J-n),-4h'a_-).
\]
共享因子的周期应取 \(\rho^{\max(e_+,e_-)}\)。原生 \((3,2),\,J\equiv1\) 的非零例还说明了为何不能降到 \(\rho^2\)：沿 \(n+t\rho^2\) 对 \(t\bmod\rho\) 求和，三级因子的和为零，二级因子恒定，而初始乘积非零。

令 \(k=v_\rho(h')\)，假定两侧 \(e_i\ge k+2\)。先按两参数的公共估值降阶。剩余模 \(\rho^E\) 若 \(E\ge2\)，沿单位变量的最高位求和，迫使两参数均为单位且其积为平方。因此两个局部和同时非零必须满足
\[
 v_\rho(n)=v_\rho(J-n)=k.
\]
于是有两种逐频率消去：

- \(v_\rho(J)<k\) 时，两估值条件不可能同时成立。
- \(\rho\equiv3\bmod4\)、\(\rho^{k+1}\mid J\) 时，两侧降阶后的平方条件相反。

这是在实际指定 \(J(r)\) 上的零。它消去该对角线的 **Poisson×Poisson 项，包括同一对角线的窗外频率**。零频及一般大分母投影的独立扣项仍保留。

### 原生范围与两相位控制

旧种子已有 \(v_{59}(p)=1\)。在同一原生构造中，将种子参数 \(J_{\rm seed}\) 沿 \(29\,\mathrm{force}\) 的倍数调整到 \(J_{\rm seed}\equiv59^2\bmod59^3\)，即可得到 \(v_{59}(p)=2\)，同时保留原 \(29\) 同余。此时 \(59^2\mid Q_+,Q_-\) 给出一个 \(r\bmod59^2\) 类。实际 \(J(r)\equiv0\bmod59\) 再选出平台。固定 \(59\nmid h'\) 的原 CRT 类后，这部分在每个 \(T\le r<2T\) 块有
\[
 T/59^3+O_{59}(TX^{-1/4}+X^{1/4})
\]
个移位。还可筛去其余公素因子，留下 \(\gcd(Q_+,Q_-)=59^2\) 的原生子族，数量 \(\gg_\varepsilon TX^{-\varepsilon}\)。

两相位的实际回放如下。表中余数的模数是 \(59^{e_++1}\)。

| 共享层 \((e_+,e_-)\) | 实际 \(J\bmod59\) | 相位 73 的 \(r\) 余数 | 相位 181 的 \(r\) 余数 | 局部结果 |
|---|---:|---:|---:|---|
| 旧种子 \((2,1)\) | 0 | 3128 | 223 | 有非零频率 |
| 新种子 \((2,2)\) | 0 | 2566 | 3142 | 整条消失 |
| 新种子 \((3,2)\) | 0 | 40857 | 180673 | 整条消失 |
| 新种子 \((3,2)\) | 1 | 40857 | 180673 | 有非零频率 |

这些样本保留了原 \(53/77\) 扭转、实际硬 \(q\) 前缀和字面上下端点。还在两相位的 \((3,2)\) 样本上用有理数逐项核验了上面的互素余模 CRT 指数。**剩余范围**是其它对角线、未触发估值或平方条件消去的指定标签、以及独立扣项。特别是 \((2,1),J\equiv0\) 和 \((3,2),J\equiv1\) 都有真实的非零局部对照，不能套用这条零项定理。

