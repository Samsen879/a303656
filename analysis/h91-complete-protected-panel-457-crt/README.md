**原保护素数不能排除整条 \(h=17,\ r=457^a\) 族。** 合入原 47 负控中已有的全部冻结素数后，最小的正指数是 **\(a=19118646\)**。它在全部 30 个保护素数上给出单位平方，对每个冻结 \(k\) 都能提升到任意深度。这是保护面板的全通过相位。第十个 \(+25\) 整数见证仍未找到。

### 完整相位账本

令 \(x=17\cdot457^{2a}\)。各保护素数读取原标量方程
\[
c^2=11x^2+(100Z^2+18)x-4.
\]
取 \(o_p=\operatorname{ord}_p(457^2)\)。全部周期的最小公倍数为
\[
L=1593506301264414461837034206336377125,
\]
而共享周期
\[
G=\operatorname{lcm}_{p<q}\gcd(o_p,o_q)=2650725.
\]

对每个 \(b\bmod G\)，在第 \(p\) 张表中只取与 \(b\bmod\gcd(o_p,G)\) 相符的局部相位。任意所选相位两两相容，因为每个 \(\gcd(o_p,o_q)\) 都整除 \(G\)。广义 CRT 因此给出唯一的 \(a\bmod L\)。每个共享相位的局部计数可以相乘，再对共享相位求和。实际只有 **762** 个共享相位留下，完全无需枚举 \(L\)。

| \(a\bmod L\) 的类别 | 精确个数 |
|---|---:|
| 30 处均为单位平方 | 19462206170743116844641177600 |
| 至少一处为零，且对每个固定 \(k\) 可选同相位指数使全部门真通过 | 643587687985275470083046400 |
| 可产生全部保护处的 \(p\)-进平方，共计 | 20105793858728392314724224000 |

第三行是**可提升的投影相位数**。零相位的原代表不一定通过。最小正投影相位恰好没有零，因此 \(19118646\) 同时是每个冻结 \(k\) 上的最小实际局部通过指数。

### 零节点的处理

- **11 处的零整类删除。** 在 \(a\equiv2\bmod5\) 上，标量右端恒为 \(99\bmod121\)，精确赋值为一。
- **其余零只在完成提升后计入。** 每个涉及的 \(p\) 都满足 \(p\nmid L\)，\((457^2)^L-1\) 的 \(p\)-进赋值为一，且标量关于 \(x\) 的导数在该根处是单位。对任意固定的实际 \(Z_k\)，沿 \(a+Lj\) 改动 \(j\bmod p^2\)，可以令右端等于 \(p^2\bmod p^3\)。不同零素数的选择由 CRT 合并。这样得到的是赋值二、单位部为平方的真实 \(p\)-进平方。

最小含零的剩余相位为 \(a=711277146\)，唯一零处是 479。该代表的右端为 \(10538=22\cdot479\bmod479^2\)，**实际失败**。在 \(k=0\) 取
\[
a'=711277146+152347L
\]
后，右端为 \(479^2\bmod479^3\)，其余 29 处仍为单位平方。这给出了同相位的真实反控和提升控制。

我复跑了原 `9 integer identities +47 coprime negative blocks` 和首 48 门，独立核对了 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。以下脚本复现计数、最小指数及 479 提升。它不生成巨大 \(r,Z\)，也不把保护面板通过当成整数见证。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

运行 `python3 -I -B check.py verify_nine.py verify.py`。

See `check.py`.

Independent root replay passed. The CRT splits off pairwise coupled exponents and treats mod-p zero as conditional until exact p-adic lifting; the derived minimum has only unit squares. This is a finite protected-panel result, not an integer witness.
