**指定的 457 廊道已在整个冻结轨道上有效排除。** 对 \(h=17,\ r=457^a\)，只要 \(a\equiv1\pmod{351285}\)，整数平方测试就在原保护素数 **463** 处失败。原先的 \(a=1+2107710m\) 全部包含在内。因此这条廊道没有首个孤立例外，无需枚举指数或构造巨大整数。

### 原 \(t+40\) 保护给出的直接否决

设 \(x=17r^2\)，\(C=2c\)。整数见证必须满足
\[
c^2=11x^2+(100Z^2+18)x-4.
\]
463 已用于原 47 个负控中的 \(t+40\)。原验证器给出 \(\beta^M=1\bmod463^2\)，而 \(\beta^{2R}\) 的坐标模 \(463^2\) 为 \((37902,22284)\)。所以对**每个冻结 \(k\)**，
\[
Z^2\equiv359,\qquad 100Z^2+18\equiv267\pmod{463},
\qquad
t+40\equiv463\cdot319\pmod{463^2}.
\]

另一方面，\(457^2\equiv36\bmod463\)，且 \(36\) 的阶恰为 33。若 \(a\equiv1\bmod33\)，则 \(x\equiv17\cdot36\equiv149\bmod463\)。因此
\[
c^2\equiv11\cdot149^2+267\cdot149-4\equiv171\pmod{463}.
\]
实际欧拉判别值为 \(171^{231}\equiv-1\bmod463\)。这已经否决原整数方程。事实上，**整个 \(a\equiv1\bmod33\) 的分支都被排除**。保留原七门中 \(a=1\) 的全部读数所需的最小周期为 \(351285\)，它是 33 的倍数，也是原周期 \(2107710\) 的六分之一。

### 其他 457 相位的边界

我同时算了不固定 \(a\equiv1\) 时的精确相位交集。原七门允许 \(50736\) 个 \(a\bmod351285\) 余类，加入 463 后剩 \(22197\) 个，统计中把零视为模素数的平方。新增约束集中在共享的模 33 相位：7 和 23 联合允许 16 个，加入 463 后精确剩下
\[
0,6,7,18,22,28,30\pmod{33}.
\]

正控取 \(a=40\)。在 \(3,7,11,19,23,31,4259,463\) 八处，标量右端依次为 \(1,4,5,4,12,9,3427,136\)，均为单位平方。这些标量根对实际冻结 \(Z\) 都能提升到任意深度。因此此次排除覆盖原固定廊道，其余相位仍需要整数判别。第十个 \(+25\) 整数见证未得到。

### 复验

我复跑了原验证器，得到 `PASS: 9 integer identities +47 coprime negative blocks`。首 48 门也通过，实际 \(e=73\) 仍为 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。以下脚本以两份钉住的源文件为输入，复现全部新算术。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

运行 `python3 -I -B check.py verify_nine.py verify.py`。

See `check.py`.

Root independently verified all exact orbit and CRT controls. The mod-p phase counts allow zero and are not Hensel-certified for all surviving classes. This effectively closes only the specified prior corridor, not the whole 457 family or tenth witness.
