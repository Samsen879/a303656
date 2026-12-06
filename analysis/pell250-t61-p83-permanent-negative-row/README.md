# Exact p=83 protected Pell veto for t+61

This repairs one distinct missing negative row in each of three certificate-template shifts of [#1209](https://github.com/Samsen879/a303656/pull/1209). It is not a t+10 permanent lock, a certificate for an entire shift, or a universal decision for t+61. The old nine positive and all 47 negative gates still apply to the original unshifted protected orbit.

**找到原保护轨道上 \(t+61\) 的真实负证：对每个 \(k\equiv7\pmod{41}\)，都有 \(v_{83}(t+61)=1\)。** 全部 47 个原负门和 \(e=73\) 保留。这个证书分别补上平移 \(25,27,29\) 中原来缺失的 \(36,34,32\) 行。三种平移仍各有其他待证行，不能据此验收整个平移。

### 从小种子搬运到原轨道

取 \(\eta=19+6\sqrt{10}\)，则 \(\beta=\eta^5\)。若 \(m=R+Mk\)，原目标的迹变量是 \(S=\eta^{20m}+\eta^{-20m}\)，且
\[
2000(t+61)=G_{61}(S),\qquad G_{61}(S)=S^2+356S+121284.
\]
在小种子 \(S=\eta^{12}+\eta^{-12}\) 上，\(83\mid G_{61}(S)\)。模 \(83\) 的 \(\eta\) 精确阶为 \(41\)，所以把两个方向搬回保护轨道，只需解 \(20(R+Mk)\equiv\pm12\bmod41\)，分别得到 \(k\equiv27,7\bmod41\)。

**两个方向的原生高位不同。** 模 \(83^2\)，原保护步长满足 \(\beta^{4M\cdot41}=1\)。但 \(k=7\) 给出 \(t+61\equiv83\cdot42\)，而 \(k=27\) 给出零。方法上应先搬运模 \(p\) 的相位，再独立计算原生高位；小种子的高位不能替代原生高位。

模 \(83\) 只有这两个根类。对第二类写 \(k=27+41u\)，则
\[
(t+61)/83^2\equiv44+32u\pmod{83}.
\]
步长在模 \(83^3\) 下的首个变化是 \(83^2\cdot59\sqrt{250}\)。二项式展开在每个更深位保留同一个单位斜率 \(32\)，因而存在唯一 \(83\)-进根 \(u_*\)，满足 \(v_{83}(t+61)=2+v_{83}(u-u_*)\)。实际 \(u=0\) 给赋值二，\(u=9\) 给赋值三。故 \(83\) 在整个原保护轨道上的奇赋值密度恰为
\[
\frac1{41}+\frac1{41\cdot84}=\frac{85}{3444}.
\]
其余相位逃过这个素数，整数范数状态仍需另证。

### 精确复验

与 #213 冻结的 `verify_nine.py` 同目录运行。冻结脚本先复验九个整数正恒等式和全部 47 负门。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

The [exact replay](verify.py) uses the frozen #213 verifier beside it.

实跑输出 `t+61 veto 83 k=7 mod 41 all-depth density 85/3444`，并核验原 \(e=73\) 的精确赋值一。未写 GitHub。
