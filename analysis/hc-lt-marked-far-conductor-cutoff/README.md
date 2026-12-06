### 远端标记素数与全部混合导子

固定真正的全精度前缀目标，令 \(\mu=w_Y/m_Y\) 为归一化的共享指数后验，\(K_\mu=\int(w_Y/m_Y)^2\)。以下导子 \(d\) 都平方自由，且只含 \(p>Y\) 的惯性素数。记其真实相对投影能量为 \(E_d(\mu)\)。对任意 \(Z>Y\ge 7\)，有
\[
\boxed{\displaystyle
\sum_{\substack{d:\ \exists p\mid d,\ p\ge Z}}E_d(\mu)
\ll K_\mu\,\frac{1+\log Z/\log Y}{\sqrt Z\log Z}.}
\tag{1}
\]
估计同时包含单素数与多素数导子。

关键是保留导子的粗糙性。对 \(b=3,5\)，
\[
\sum_{\operatorname{ord}_e(b)\le T}\frac1e
\ll 1+\frac{\log(2T)}{\log Y}.
\tag{2}
\]
所有这样的 \(e\) 都整除 \(\prod_{j\le T}(b^j-1)\)，其对数为 \(O(T^2)\)。取 \(S=\max(Y,T^3)\)。素因子在 \((Y,S]\) 的 Euler 乘积为 \(O(\log S/\log Y)\)，大于 \(S\) 的素因子倒数和为 \(O(T^2/(S\log S))\)。这里保留了 \(\log Y\) 分母。 [Mertens 乘积估计](https://doi.org/10.1016/0022-314X(74)90032-8)

固定标记 \(p\)，写 \(d=pe\)，令 \(t=\operatorname{ord}_p(3)\)。固定一条标签后，均匀指数中另一条标签的碰撞比例至多 \(1/\operatorname{ord}_{pe}(3)\)。对称性及 Cauchy–Schwarz 给出带真实权的碰撞上界 \(K_\mu/\max(t,\operatorname{ord}_e(3))\)。因此 Parseval 和 (2) 给出
\[
\sum_{p\mid d} E_d(\mu)
\ll \frac{K_\mu}{p\,t}\left(1+\frac{\log(2t)}{\log Y}\right).
\]
在 \(P\le p<2P\) 上，阶至多 \(D\) 的素数有 \(O(D^2/\log P)\) 个，因为它们的乘积整除 \(\prod_{j\le D}(3^j-1)\)。以 \(D=\sqrt P\) 分段，小阶按二进阶数求和，大阶用 \(\pi(2P)\ll P/\log P\)，得到 \(\sum 1/t\ll \sqrt P/\log P\)。再对 \(P\ge Z\) 求和即得 (1)。多次标记只会增大这个非负上界。

当 \(m_Y\ge Y^{-\beta}\) 时，\(K_\mu\ll Y^\beta\sqrt{\log Y}\)。对固定 \(1/2<\beta<3/4\) 和 \(0<\epsilon<1\)，取
\[
Z=\frac{Y^{2\beta}}{(\log Y)^{1-\epsilon}}
\]
就得到开头的结论。特别地，幂区间 \(p\ge Y^{1+\delta}\) 在 \(\delta=2\beta-1\) 的边界也能支付。

**共同小阶的混合项。** 再设导子整体满足 \(\operatorname{ord}_d(3),\operatorname{ord}_d(5)\le T\)，并含一个 \(p\ge Z\) 满足 \(h_p=\operatorname{lcm}(\operatorname{ord}_p(3),\operatorname{ord}_p(5))\le U\)。这类导子的总能量至多
\[
\ll \left(1+\frac{\log(2T)}{\log Y}\right)\frac{U^{3/2}}{Z\log Z}.
\tag{3}
\]
确实，\(h_p\le U\) 迫使 \((\lceil\sqrt U\rceil+1)^2\) 个 \(3^i5^j\bmod p\) 地址发生碰撞。差分给出一个非零整数，候选差的总对数为 \(O(U^{3/2})\)。故所有这种 \(p\ge Z\) 的倒数和为 \(O(U^{3/2}/(Z\log Z))\)。对每个标记，用 \(E_{pe}\le1/(pe)\) 并对 \(e\) 使用 (2)，包括了该标记参与的全部混合项。取 \(U=Z^{2/3-\sigma}\)、\(T=Y^{O(1)}\)，即得 \(O(Z^{-3\sigma/2}/\log Z)\)。

**仍未支付的范围。** 去掉此前可删的 \(Y^{1+o(1)}\) 窄段后，(1)–(3) 留下的可能主项来自这样的共享低阶导子：所有素因子都低于 \(Y^{2\beta}/(\log Y)^{1-\epsilon}\)，且其中没有共同阶足够小的远端标记。当 \(0<\delta<2\beta-1\) 时，\(p\ge Y^{1+\delta}\) 仍可能落在这个缺口内。现有界未证明这部分 \(o(1)\)，因此局部进入门仍未关闭。


Run `python3 -I -S -B replay.py` for the exact native controls.
