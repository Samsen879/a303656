# Inert odd-valuation obstruction under all regular Pell self-maps

**排除了七个缺失偏移在所有非恒定 Pell 正则自映射后的范数恒等式。** 这包括任意有理平移、任意整数幂，以及这些映射之后的任意奇次有理下拉。结论允许用任意有理函数作两平方坐标，比固定方向管和原 conic 上的恒等式排除更广。原整数轨的九条正恒等式和全部 47 条负证已复验，包括 \(e=73\)。本轮没有取得孤立整数参数上的第十条表示。 [#213 的原整数轨](https://github.com/Samsen879/a303656/pull/213) · [#242 的原 conic 障碍](https://github.com/Samsen879/a303656/pull/242)

### 为什么平移和平方下拉都不能解除障碍

记 \(\mathcal T:Y^2-250W^2=1\)，写 \(U=Y+W\sqrt{250}\)、\(Z=2YW\)、\(T(U)=500Z^4+180Z^2\)。对每个 \(a\in\{2,4,8,9,10,20,25\}\)，下表给出一个 \(p\equiv3\pmod8\)，使 \(250\) 在模 \(p\) 下为非平方。令
\[
U(s)=\frac{1+250s^2+2s\sqrt{250}}{1-250s^2}.
\]
所有表项都满足 \(T(U(s))+a\equiv p\lambda\pmod{p^2}\)，且 \(0<\lambda<p\)。

| \(a\) | \(p\) | \(s\) | \(\lambda\) |
|---:|---:|---:|---:|
| 2 | 211 | 103 | 114 |
| 4 | 19 | 9 | 4 |
| 8 | 251 | 103 | 180 |
| 9 | 11 | 1 | 5 |
| 10 | 139 | 20 | 65 |
| 20 | 131 | 13 | 21 |
| 25 | 179 | 2 | 166 |

关键恒等式是
\[
1000Z^2=U^4+U^{-4}-2.
\]
因此乘四阶扭点不改变 \(T\)。在模 \(p^2\) 的范数一群中，模 \(p\) 的约化落在阶 \(p+1\) 的群内，约化核是奇阶 \(p\)-群。因为 \(p\equiv3\pmod8\)，其 2-主部分的指数至多为 4。

现在任取 \(\delta\in\mathcal T(\mathbb Q)\) 和 \(N=2^e\)。由于 \(250\) 在模 \(p\) 下非平方，范数为一强制 \(\delta\) 的两个坐标均为 \(p\)-进整数，故可模 \(p^2\) 约化。将表中见证的 2-主分量换成 \(\delta\) 的 2-主分量，得到 \(\widetilde U\)。这个替换只乘了一个四阶扭点，故仍有 \(T(\widetilde U)+a\equiv p\lambda\)。而 \(\delta^{-1}\widetilde U\) 属于奇阶部分，必有一个 \(N\) 次根。这个根的 \(Y+1\) 是单位，可用参数 \(s=W/(Y+1)\) 实现其模 \(p^2\) 类。整个有理同余类都给出精确奇赋值，有限个有理函数极点无法避开它。惰性素数处的两平方和只能取偶赋值，所以 \(T(\delta U^{2^e})+a\) 不是函数域中的两平方和。

若幂指数还含奇因子 \(q\)，沿 \(U\mapsto U^q\) 取域范数。假如拉回后的值是高斯范数，取域范数会使原值的 \(q\) 次幂成为高斯范数。再除去原值的 \(q-1\) 次幂这个平方，便得到原值也是高斯范数，矛盾。同一论证适用于任意奇次有理下拉。最后，在 \(\mathbb Q(\sqrt{250})\) 上，\(\mathcal T\) 分裂为 \(\mathbb G_m\)，其坐标环的单位只有常数乘 Laurent 单项式。因此每个非恒定正则自映射恰有 \(U\mapsto\delta U^N\) 的形式，负指数也由反演覆盖。

### 复验与实际整数边界

模 \(11^2\) 的直接反控是 \(a=9,\ \delta=-1,\ N=2,\ s=87\)，此时 \(T(-U(87)^2)+9\equiv55\pmod{121}\)。相反，已知偏移 \(17\) 的恒等式
\[
T+17=(20Z^2+4)^2+(10Z^2+1)^2
\]
在所有这些下拉后仍成立。

原整数轨独立保有 \(2t+73\equiv4259\cdot4017\pmod{4259^2}\)。实际 \(k=47\) 仍满足 \(v_{79}(t+9)=2,\ v_{83}(t+9)=0\)，甚至 \(v_{11}(t+9)=0\)。因此表中的模 \(11\) 障碍确实裁定的是**恒等式**，没有否决这个实际整数点。


Run `python3 -B verify_morphisms.py` with the exact #213 verify_nine.py beside the script; the latter import rechecks all nine original identities and 47 coprime negative blocks. The root code also checks the full four-point torsion orbit in each of the seven finite obstructions and the additional valuations at \(k=47\).

For an odd-degree rational function field pullback, the constant extension by \(i\) remains a field and commutes with base change. Transitivity and compatibility of the determinant norm therefore send a Gaussian norm in the larger field to a Gaussian norm downstairs. Since the extension degree is odd, the extra even power of the original function is itself a Gaussian norm. This is why arbitrary odd-degree pullbacks, but not arbitrary even-degree rational maps with finite poles, are covered.
