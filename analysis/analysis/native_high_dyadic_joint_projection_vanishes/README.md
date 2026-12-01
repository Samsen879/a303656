**固定模 \(8\) 后，高 \(2\) 进位没有留下主阶投影能量。** 这在真实 \(71/179\bmod216\) 短窗上成立，并且可以同时读取增长的 \(3\) 进位和惯性导子。关键是每个高 \(2\) 进本原频率只保留 \(2\) 部导子至少为 \(16\) 的非实乘法特征，因此可以用无例外实零点的零点自由区。

## 真实窗上的联合结论

令 \(L=\log X\)，取原窗口 \(I\subset[X/2,X]\)、\(|I|\ge X/L^A\)，目标为 \(n=r+216u\)，\(r=71,179\)。内积按实际目标数 \(T\) 归一化。令 \(P_{J,K,Z}\) 为目标索引上联合本原导子 \(2^j3^k m\) 的实际窗正交投影，其中 \(0\le j\le J,\ 0\le k\le K\)，\(m\le Z\) 为原惯性导子。\(P_{0,K,Z}\) 保留相同的奇数坐标。

存在绝对常数 \(\eta,c>0\)，使得只要
\[
2^J3^K Z\le \exp(\eta\sqrt L),
\]
就有
\[
\sum_{s,t}
\left|
\left\langle
(P_{J,K,Z}-P_{0,K,Z})J_s,\,
(P_{J,K,Z}-P_{0,K,Z})J_t
\right\rangle
\right|
\ll_A e^{-c\sqrt L}.
\tag{1}
\]
这里 \(J_s(n)=\mathbf1_{n>s}b_2(n-s)\) 是真实两平方指示，和遍历完整指数标签并保留同值重数。因而 (1) 也限制**任意大间距异值对掩码**上的扣量。它控制加读高 \(2\) 进位引起的真实投影变化，仍留下投影外的配对问题。

## 为什么联合高位也消失

标签 \(s=3^c+5^d\) 总为偶数，实际正剩余 \(v=n-s\) 总为奇数。固定一个奇数目标索引模 \(d=3^k m\) 的余数类后，\(v\) 落在模 \(27d\) 的一个字面类。按惯性赋值抽出强制奇平方 \(g\)，得到商 \(y=v/g\) 的一个奇模单位类。若原类强制奇赋值则整类为空。抽取 \(g\) 时严格保留原正值截止，并在两个实际端点分别除以 \(g\)。由于 \(g\equiv1\bmod8\)，商仍处在固定模 \(8\) 的奇数类。

考虑本原目标测试 \(e(au/2^j)\)，\(j\ge1\)，\(a\) 为奇数。在商的固定模 \(8\) 类上，把模 \(2^{j+3}\) 的单位余数配成
\[
y,\quad y+2^{j+2}.
\]
此配对使 \(u\bmod2^j\) 增加 \(2^{j-1}\) 的奇数倍，测试恰好变号。所有经模 \(2^{j+2}\) 因子化的乘法特征因此精确消失。这也消去了主特征和 \(\chi_4\) 主分量。奇数目标坐标在配对中固定，所以同样的消去适用于与全部已选 \(3\) 进位及惯性坐标的联合测试。

剩下的特征在 \(2\) 部都是本原的。因为 \(5^{2^j}\equiv1+2^{j+2}\bmod2^{j+3}\)，它们在 \(5\) 上的值的 \(2^j\) 次幂为 \(-1\)，所以不是实特征。乘上 \(\chi_4\) 后仍然如此。

## 锐端点和实际二阶

对保留下来的特征，真实两平方扭曲级数仍为
\[
L(s,\chi)^{1/2}L(s,\chi\chi_4)^{1/2}G_\chi(s),
\]
其中 \(G_\chi\) 在 \(\Re s\ge3/4\) 一致有界。两个 \(L\) 函数都没有例外实零点。取 Perron 高度 \(e^{\sqrt L}\)。对于 \(Q\ll e^{\sqrt L}\) 的字符模，经典零点自由区给出统一移线 \(1-c_0/\sqrt L\)。在矩形内用特征部分和的周期界截取 \(L\) 级数，得到 \(L(s,\chi)\ll\sqrt L\)。[Tenenbaum，§II.4 与 §II.8](https://doi.org/10.1090/gsm/163)

对归约后的端点 \(y\ge X^{1/2}\)，先换成保持锐整数和不变的半整数，再作截断 Perron。移线和截断合计为 \(O(Xe^{-c_1\sqrt L})\)。对 \(y<X^{1/2}\)，直接用 \(X^{1/2}\) 的绝对界。这就覆盖了**在原窗中途才启用的标签**，无需丢掉晚进入标签。

在每个奇数类的字符展开中，归一化字符权的绝对和至多为 \(2^j\)。对 \(d\) 个奇数类相加后，单标签的高频系数至多为
\[
O_A\!\left(L^A\,2^j d\,e^{-c_1\sqrt L}\right).
\]
令 \(M=2^J3^K Z\)。至多有 \(O(M^2)\) 个频率，且实际窗 Gram 误差为 \(O(M^2\log(2M)/T)\)。取绝对 \(\eta\) 足够小，单标签新增投影的平方范数为 \(O_A(e^{-c_2\sqrt L})\)。再对 \(O(L^4)\) 个有序标签对用 Cauchy–Schwarz，即得 (1)。这一步同时处理了原窗口两个端点和真实投影的有限窗交叉项。

## 完整整数复验

第一段检查各高位配对的精确符号、共同奇模相位，以及存活特征的非实性。第二段用真实两平方布尔计数验证有限窗口端差确实可能非零。在 \(179\) 切片的联合模 \(3,7\) 子单元，得到高 \(2\) 进带符号和 \(-1\)。

Run `python3 -I -B verify.py`. This validates the exact dyadic signed pairing and finite real endpoint controls. The asymptotic argument is separate.

结论是，在上述增长范围内，继续读取 \(2\) 进高位也不能从已扣 \(3\) 进与惯性投影后的大间距余项中再扣出主阶。剩余真实异值对仍缺带符号估计，实际零率没有改进。

Dependencies: #1771, #1774, #1782. In comparing nested actual-window projections, use the same Gram error also for leakage from low coefficients into the high complement; all coefficients are uniformly bounded (absolute value at most 1), so this leakage is exponentially smaller than the displayed bound. No nonlocal signed pair estimate or zero-rate improvement.
