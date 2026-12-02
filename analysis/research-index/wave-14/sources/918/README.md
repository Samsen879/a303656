# Isolate the moving cross-side divisibility core in Type II

Depends on the matched interior-window conditions of #914 and the same-side comparison in #917. All three background components for the stated cross-side conductor can be bounded, not the double moving-divisibility score. Run `node verify.js` for the exact literal controls.

**跨侧导子 \(\ell_1\ell_2\) 可以归约到一个双整除项，误差节省任意对数幂。** 在 #914 的原硬带内窗，两个伴随素数都可先用固定模素数定理平均。随后，Ramanujan 乘积展开中凡含有一个背景项 \(-1/\ell_i\) 的分量，合计为 \(O_A(H(E/c)^2(\log X)^{-A})\)。剩下的是两个移动条件 \(\ell_i\mid De_i+w\) 上的符号相关。精确原生地址上，这个剩项可正可负。 [#905 的实际窗口和权](https://github.com/Samsen879/a303656/pull/905/files) [#914 的四素数 CRT 完成](https://github.com/Samsen879/a303656/pull/914/files)

### 跨侧导子的带符号归约

固定原生标签及 \(q,a,g,j\)，沿用 \(e_1=e,\ e_2=e+cj,\ c=qa/g\)，记 \(V_i=De_i+w\)。保留 #914 的单位支撑、\(j\ne0\)、双方实际目标窗 \(X<4gV_i+s\le2X\)、硬带及候选乘积门 \(2\ell_i r_i>(2X-s)/(4qa)\)。在四素数 CRT 展开中，将导子恰为 \(\ell_1\ell_2\) 的全部频率先求和。每个四素数组合的精确贡献是
\[
\prod_{i=1}^2
\frac{\chi_4(\ell_i)}{r_i}
\left(\mathbf1_{\ell_i\mid V_i}-\frac1{\ell_i}\right).
\tag{1}
\]
这里用到了 \(\mathfrak c_\ell(V)=\ell\mathbf1_{\ell\mid V}-1\)。原 \(D\) 相位仍通过两个真实的 \(V_i\) 被读取。

令 \(W\) 为包含原固定低模条件的模数，取 \(4\mid W\)。对第 \(i\) 侧，设 \(C_i\subseteq(\mathbb Z/W)^\times\) 为原门允许的乘积类，\(I_i(\ell)\) 为伴随素数 \(r\) 的**实际**区间。其端点包含原素数限、\(r>\ell\) 和乘积截断除以 \(\ell\) 后的端点。定义
\[
J_i(\ell)=\frac{|C_i|}{\varphi(W)}
\int_{I_i(\ell)}\frac{dt}{t\log t},
\qquad
A_i(V)=
\sum_{\substack{\ell\ \mathrm{prime\ in\ the\ original\ range}\\
                 (\ell,cwW)=1,\ \ell\mid V}}
\chi_4(\ell)J_i(\ell).
\tag{2}
\]
对固定的实际 \((D,e,j)\) 地址，(1) 在原四素数域上的总和等于
\[
\boxed{A_1(V_1)A_2(V_2)+O_A((\log X)^{-A}).}
\tag{3}
\]
误差在 #914 的内窗指数域一致。积分保留两个真实乘积端点。它来自对实际伴随素数求和的有误差估计。

证明分三步。

1. **求和真实 \(r_1,r_2\)。** 对固定 \(\ell_i\)，\(r_i\) 读取 \(\ell_i^{-1}C_i\bmod W\)。这有恰好 \(|C_i|\) 个类，因此固定模素数定理和分部求和给出 \(J_i(\ell_i)+O_A((\log X)^{-A})\)，对区间两个端点一致。四素数互异仍在原和中。暂时容许伴随素数与另一枚 \(\ell\) 相等，或 \(r_1=r_2\)，分别用单枚素数的倒数和 \(\sum_{r>X^{5/12}}r^{-2}\) 支付，至多产生幂小误差。因 \(0<V_i\ll X\)，每个 \(V_i\) 只有 \(O(1)\) 个该尺度的素因子。因此括号的绝对值在 \(\ell_i\) 上的总和为 \(O(\log X)\)，足以支付这些误差。 [#894 的固定模素数输入](https://github.com/Samsen879/a303656/pull/894/files)
2. **支付 \(\ell_1=\ell_2\) 的临时对角。** 同一个允许素数 \(\ell\) 若整除两个 \(V_i\)，则由 \(V_2-V_1=Dcj\) 及 \((\ell,cw)=1\) 得 \(\ell\mid j\)。但在 #914 的范围，\(0<|j|\ll E/c<\ell\)。因此该对角上至少一个括号等于 \(-1/\ell\)，总代价为 \(O(X^{-5/12})\) 乘至多对数因子。
3. **消去背景。** \(J_i(\ell)\) 只依赖连续区间几何和 \(|C_i|\)。其端点是有限个常数、\(\ell\) 及常数除以 \(\ell\) 的分段最值，故 \(J_i\) 有一致有界总变差。再对 \(\ell\) 用固定模素数定理，\(1\) 与 \(3\bmod4\) 的主项相消，得到
   \[
   \sum_{\ell}\frac{\chi_4(\ell)}{\ell}J_i(\ell)
   =O_A((\log X)^{-A}).
   \]
   每条轴只留下 (2) 的真实整除项，两轴相乘即得 (3)。

乘回原 \(B(e)B(e+cj)\)，用 \(0\le B(v)\le\log v\) 支付误差即可。#905 式 (2) 有 \(O(H(1+E/c)^2)\) 个地址。若固定真实 \(m,a\)，原 \(b(m)b(a)\mu(d)\) 及互素门仍可随原地址保留。

**固定模方法的确切边界**是 \(\ell_i\mid V_i\)。移动乘积截断只进入有界变差的 \(J_i\)。要翻转 \(\chi_4(\ell_i)\)，却必须改变被读取的素数，而固定低模上的余类配对不保持它是同一个 \(V_i\) 的因子。伴随素数余类对换也不改变 \(\chi_4(\ell_i)\)。因此仍需对原窗口和原 Vaughan 权下的 \(A_1(De+w)A_2(D(e+cj)+w)\) 作真正的带符号平均。当前结果扣除了三项背景，未给这个剩项的主阶节省。

### 原生复验

两行各有四枚互异真素数、真实硬带及双整除。第二侧的替换候选保留同一个模 \(15120\) 乘积类并翻转 \(\chi_4(\ell_2)\)，但实际整除随之消失。两个真正的双整除核分别为正和负。以下复验只用整数。

