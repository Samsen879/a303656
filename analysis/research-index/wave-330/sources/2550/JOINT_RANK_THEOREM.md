# Joint rearrangement of three literal divisor-tail capacities

This exact shared-mass method keeps the actual single and joint orders and does not assume they are independent. It replaces the original nonzero-displacement full omitted tail only. All other window payments, occurrences, signed term, endpoints and the integer denominator stay unchanged. Exact antecedent #2545 head b2dde4f8b091781936c7fc656dcfccc08d8316f8.

固定 \(X_0=2^{2^{30}}\)，新的物理矩整窗上界为 **\(9.8715591044192962\%\)**，比上一轮低 **\(2.8735450338789662\) 个百分点**。安全矩上界为 **\(9.8747708766831993\%\)**。两套标尺均通过严格整数复跑。

| 账项 | 上一轮 | 本轮 |
|---|---:|---:|
| 完整遗漏尾的非零位移项，\(10^{-24}\) 刻度 | 1129187190585705197 | **673005679032534044** |
| 完整遗漏尾付款，\(10^{-24}\) 刻度 | 1161265482257150324 | **705083970703979172** |
| 高导子整窗付款，\(10^{-18}\) 刻度 | 81556328932076456 | **52820878593286794** |
| 安全矩整窗上界分子，分母 \(10^{18}\) | 127483159105621655 | **98747708766831993** |
| 物理矩整窗上界分子，分母 \(10^{18}\) | 127451041382982624 | **98715591044192962** |

结论适用于每个实数 \(X\ge X_0\)。异常率的分母仍为 \(\lfloor2X\rfloor-\lfloor X\rfloor\)，每个带原重数标签仍用 \(X-\sigma,2X-\sigma\) 两端。完整 \(Q,Q_I\)、signed 尾、保留导子行及遗漏尾的其余三个付款保持原值。本轮只替换同一非零位移项的上包，覆盖原来的全部混合余因子与高幂。 See #787 Wave 325 and ancestor #2516 for the frozen original tail interface.

### 三个容量的共同排序

可移植的步骤是以下重排不等式。对同一个有限正测度上的非负函数 \(f_1,\ldots,f_k\)，写 \(f_i^*\) 为递减重排，则
\[
\int\prod_i f_i\,d\mu
\le \int_0^{\mu(\Omega)}\prod_i f_i^*(t)\,dt.
\]
逐层展开乘积后，左侧出现各超水平集交集的质量，至多为各单集质量的最小值。右侧的超水平集都是从零开始的区间，交集达到这个最小值。对无限测度可先穷尽有限子集。这个证明允许各读数完全相关。

对未保留的素数 \(p>Z=2^{26}\)，记
\[
a=\operatorname{ord}_p3,\quad b=\operatorname{ord}_p5,\quad
m=\max(a,b),\quad h=\operatorname{lcm}(a,b),\quad H=27225 .
\]
冻结的非零位移估计给 \( (2407/1000)(mh)^{-2/3}\)。同一碰撞的完整余因子付款小于 \((891/3700)(\log a+3)\)。原来先把 \(m\) 降到 \(H\)，再只按 \(h\) 分桶。本轮用 \(m\ge a\)，保留实际 \(a\)，并对 \(a,h,p\) 三个变量使用**同一个 \(\log p\) 质量参数**。

三个容量如下。

1. \(\sum_{a(p)\le s}\log p\le (17/50)s^2\) 对 \(s\ge H\) 成立。所有这些素数都整除 \(L_3(\lfloor s\rfloor)\)。圆分分解给 \(\log L_3(n)\le\log3\sum_{j\le n}\varphi(j)+n\)。由互素格点计数，
   \[
   \sum_{j\le n}\varphi(j)\le \frac3{\pi^2}n^2+n(\log n+3/2)+1/2.
   \]
   归一化误差从 \(H\) 起递减，冻结有理护栏给 \(17/50\)。

2. \(\sum_{h(p)\le s}\log p<3.91s^{3/2}\)。这个容量也适用于任意两个乘法独立的正整数底数 \(u,v>1\)，常数为 \((6/5)\sqrt{6\log u\log v}\)。取 \(R=\sqrt{6\log u\log v\,s}\)，按高度排列满足 \(i\log u+j\log v\le R\) 的互异整数 \(u^iv^j\)。其个数 \(N\ge3s\)。对每个联合阶至多 \(s\) 的素数，Vandermonde 乘积 \(\Delta\) 的赋值至少为 \(N(N-s)/(2s)\)。另一方面，高度 \(y\) 以下至少有 \(y^2/(2\log u\log v)\) 个格点。积分得到
   \[
   \log\Delta<\frac R2\left[N(N-1)-\frac95s^2+s\right].
   \]
   方括号与 \(\frac65N(N-s)\) 的差额为 \((N-3s)^2/5+N-s>0\)。取 \(u=3,v=5\) 即得所用常数。

3. 冻结素数斜率给
   \[
   \sum_{Z<p\le x}\log p\le (1+\epsilon)x-(1-\epsilon)Z,\qquad
   \epsilon=27/10000 .
   \]

因此第 \(t\) 个质量单位的三个读数下界可取
\[
A(t)=\max\!\left(H,\sqrt{t/(17/50)}\right),\qquad
J(t)=\max\!\left(A(t),(t/3.91)^{2/3}\right),\qquad
p_*(t)=\frac{(1-\epsilon)Z+t}{1+\epsilon}.
\]
其中 \(J(t)\ge A(t)\) 来自实际 \(h\ge a\)。函数 \((\log a+3)/a^{2/3}\) 在该域递减，与 \(h^{-2/3}\)、\(1/p\) 一起使用共同排序，得到完整非零位移付款上包
\[
\frac{891}{3700}\frac{2407}{1000}\frac{Z}{Z-1}
\frac{1+\epsilon}{\log Z}
\int_0^\infty
\frac{(\log A(t)+3)A(t)^{-2/3}J(t)^{-2/3}}
     {(1-\epsilon)Z+t}\,dt.
\tag{1}
\]
这里 \(Z/((Z-1)\log Z)\) 来自把原 \(1/(p-1)\) 权改写为 \(\log p\) 质量下的 \(1/p\) 上包。原来对 \(p^\nu\) 与全部混合余因子的正向求和已包含在 \(1/(p-1)\) 和余因子常数内。

式 (1) 的远段恢复了 \(t^{-7/9}\) 的阶衰减。取左端核值、向上对数和有理端点余项，得到表中的 `673005679032534044`。另用更粗的网格和左矩形分母独立检查，仍得 `676224429065803954`，严格低于 \(6.8\cdot10^{-7}\)。


Reproduce with `python3 -I -B replay_L20_joint_rank.py /path/to/workspace full` using the pinned ancestor and frozen index layout from #2545.
