# Exact 79-adic root and gaps in the frozen Pell +9 correction

原冻结轨道的唯一 79 进根可以写成**两个代数单位的对数之比**。原范数方程还把深度条件收紧成等式 \(v_{79}(A(k))=2h\)，所以每个整数索引最多对应一个 \(h\)。结合上一轮实高度界，任意两个命中的索引必须相隔近平方量级，因而 \(0\le k\le K\) 至多有 \(O(\log\log K)\) 个可能命中。这个结论不需要继续有限反馈。标准对数下界仍不足以排除所有剩余索引。

### 唯一根与冻结相位

令 \(p=79\)，沿用原 \(m=R+Mk\)、\(\beta=39480499+2496966\sqrt{250}\) 和 \(\lambda=\beta^4\)。在 \(\mathbb Q_p\) 中取 \(\sqrt{250}\equiv31\) 和 \(\sqrt{222}\equiv8\bmod p\)，令
\[
\alpha=-149+10\sqrt{222},\qquad \gamma=\lambda^M,\qquad \eta=\alpha/\lambda^R .
\]
精确模算术给出
\[
\operatorname{ord}_p(\lambda)=39,\quad
\lambda^R\equiv\alpha\equiv10\bmod p,\quad
\gamma\equiv1+54p\bmod p^2,\quad \alpha^{-1}\equiv8\bmod p.
\]
因此 \(\gamma,\eta\in1+p\mathbb Z_p\)，且 \(v_p(\log_p\gamma)=1\)。唯一根为
\[
\boxed{\displaystyle
\kappa=\frac{\log_p\eta}{\log_p\gamma}
=\frac{1}{M}\left(\frac{\log_p(\alpha^{39})}{\log_p(\lambda^{39})}-R\right)\in\mathbb Z_p.}
\]
实际整数指数始终取原 \(R+Mk\)。由于 \(300A(k)=(\lambda^m-\alpha)(\lambda^m-\alpha^{-1})/\lambda^m\)，第二因子在冻结相位上是单位。对数在 \(1+p\mathbb Z_p\) 上保赋值，故
\[
\boxed{v_p(A(k))=v_p(\lambda^m-\alpha)=1+v_p(k-\kappa).}
\]
取另一个平方根嵌入会把相应单位取逆，给出同一个 \(\kappa\)，因此也没有第二个独立的逼近条件。

\(\kappa\) 还是超越数。事实上，\(\gamma^a\eta^b=1\) 会给出 \(\lambda^{Ma-Rb}\alpha^b=1\)。两因子分别在 \(\mathbb Q(\sqrt{10})\) 和 \(\mathbb Q(\sqrt{222})\)，交域为 \(\mathbb Q\)，而两枚单位的非零次幂都不可能是有理数。因此 \(a=b=0\)。对数的单射性给出有理线性无关，再由 Brumer 的定理得到代数线性无关。代数目标的逼近定理不能直接套在这个根上。[Brumer 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784)

### 原范数方程给出的精确条件

在上一轮矩阵分支内，设 \(q=p^h\)、\(F=q(P^TC+C^TP)+C^TC\)。整数命中须满足 \(A=q^2\|z\|^2,\ z^TFz=-4\)。因为 \(A\) 是奇数，而任何公因子 \(g\mid z_1,z_2\) 都满足 \(g^2\mid4\)，所以 \(z\) 本原。每个 \(3\bmod4\) 的素数都不能整除 \(\|z\|^2\)。特别地
\[
\boxed{v_p(k-\kappa)=2h-1,\qquad |k-\kappa|_p=p/q^2.}
\]
这同时锁定深度和奇偶。若 \(v_p(A)>2h\)，即使赋值是偶数，该 \(h\) 也已被排除。

原第二范数还给出一个独立的素数支撑条件。令 \(G=qP+C\)，则 \(B=\|Gz\|^2\)，而退化正规形给出 \(\det G=5(q^2-bq+s^2)\)。对任一惰性素数 \(\ell\equiv3\bmod4\)，若 \(v_\ell(B)=2a\)，则 \(\ell^a\mid Gz\)。乘伴随矩阵并利用 \(z\) 本原，得到 \(\ell^a\mid\det G\)。因此 \(A/q^2\) 的全部素因子必须分裂，而 \(B\) 的惰性平平方根部分必须整除这个明确的二次式。该条件可排除违反支撑的参数，但我没有得到它对所有剩余索引的统一排除。

### 需要的逼近指数与已证间距

把等式代入上一轮 \(q>m/[10^{23}(\log m)^5]\)，任何命中都必须满足
\[
|k-\kappa|_p<
\frac{79\cdot10^{46}(\log m)^{10}}{m^2}.
\]
因而 \( |k-\kappa|_p\gg m^{-2+\varepsilon}\) 对某个固定 \(\varepsilon>0\) 成立，就足以排除充分大的索引。在临界指数 \(2\)，单有 \(c/m^2\) 仍不够，须再赢过上式的对数因子。只对 \(v_p(k-\kappa)\) 为奇数的索引证明这种下界也足够。

我核对了 Yu 1999 年论文首页由定理 1 推出的显式界。直接取 \((\lambda,\alpha^{-1};m,1)\)，合成域次数为 \(4\)，所选 79 处的分歧指数和剩余次数均为 \(1\)，两个底数都是单位，且乘积不等于 \(1\)。两个高度因子可分别用 \(50,5\) 界住。代入给出保守的 \(v_p(A(k))<10^{21}\log m\)。这项估计确实是 \(\log m\) 量级，但归一到 \(\log_{79}m\) 后的系数远大于所需的 \(2\)。这里不依赖 Yu 的数值常数；它不能与实高度下界相交得出矛盾。[Yu 原论文](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii)

**无需改进 Yu 界也能严格得到间距。** 若 \(k_1<k_2\) 都命中，记对应指数 \(m_i=R+Mk_i\) 和深度 \(h_i\)。由超度量不等式，
\[
v_p(k_2-k_1)\ge 2\min(h_1,h_2)-1,
\]
且 \(h_1\ne h_2\) 时取等号。由于 \(m/(\log m)^5\) 在原范围递增，
\[
k_2-k_1>
\frac{m_1^2}{79\cdot10^{46}(\log m_1)^{10}}.
\]
对充分大的 \(m_1\)，这迫使 \(m_2>m_1^{3/2}\)，于是得到 \(O(\log\log K)\) 的计数上界。它排除了每一步都命中的无限等差或多项式增长索引族，仍允许极稀疏的命中序列。

### 短复验

以下直接计算对数比到模 \(79^{15}\)，没有运行索引的逐位反馈。原生 \(k=0\) 的赋值是 \(1\)。新偶深度对照 \(k=12688924378529865643018\) 的赋值恰为 \(12\)，且同一矩阵在 79 处有非奇异根。它和奇深度 \(5,7\) 的对照都使用原冻结指数。三者只作局部对照，均低于已排除的范围。复验额外核对 \(e=73\) 在整个 \(R+Mk\) 上的原赋值一，原 47 门的 CRT 类并未改变。

Run `python3 replay.py`.

因此当前缺口可以精确表述为：在这个特定超越根的**奇赋值**逼近中，控制临界指数 \(2\) 附近的近似，或在那些近似上统一触发原范数的素数支撑障碍。尚未排除全部索引，\(+9\) 仍没有第十个整数范数见证。
