**在一个原 \(65000\) 惯性素数面板全通过的真实冻结子轨道上，我证实了 \(v_{65267}(W)=1\)。** 这给出一整条新负支。另对**所有**冻结相位证明了一个平方自由核限制：若 \(W=h r^2\) 是两平方数，则 \(h\) 必有大于 \(400000\) 的素因子。两项结论都使用实际 Pell 轨道。本轮没有增加第十个整数正项。

### 一条真实的奇惯性负支

设 \(t_*\) 为原 \(65000\) 面板的共同通过相位，\(P_0=L/\gcd(L,S)\) 为其相位步长。这里 \(L\) 是原面板相关素数的实际 Pell 阶之最小公倍数，下方代码重建 \(t_*,P_0\)。

取 \(p=65267\)。对整个子轨道
\[
t=t_*+P_0\bigl(9559+p(p-1)j\bigr),\qquad j\ge0,
\]
原面板仍没有惯性因子，而实际原读数恒为
\[
Z\equiv359152504\pmod{p^2},\qquad
W(Z)\equiv27111p\pmod{p^2}.
\]
这是奇赋值证书。\(p\) 是 \(3\bmod4\) 的素数，所以该子轨道上的目标全部没有 \(+25\) 整数坐标。复验也核对了同一实际指数的 47 个负控和 \(e=73\)。

### 对所有冻结平方自由核的限制

令 \(d=\gcd(E,S)=600836544\)。对每个 \(j\mid d\)，取
\[
D_j=\frac{Z_j}{2^{v_2(Z_j)}5^{v_5(Z_j)}}.
\]
因为 \(Z_j\mid Z_{E+St}\)，所以 \(W\equiv5\pmod{D_j}\)。若 \(W=h r^2\)，必有 \((h/D_j)=(5/D_j)\)。

我从 \(d\) 的 672 个升序除数中选出了 256 个，以下方位掩码精确指定。令 \(\mathcal D\) 为这些 \(D_j\) 的乘积。证书给出
\[
(5/\mathcal D)=-1,\qquad
(\mathcal D/q)=+1
\]
对每个不超过 \(400000\)、\(1\bmod4\)、且**能在某个冻结相位整除 \(W\)** 的素数 \(q\) 成立。这类素数恰有 543 个。计算只读取 \(D_j\) 的模剩余，不展开巨大乘积 \(\mathcal D\)。

筛选 \(q\) 时，代码对原迹方程的每个根检查它是否落在实际陪集 \(\gamma^{2E}\langle\gamma^{2S}\rangle\)。因此这里的 543 个是实际可达的候选，非仅满足扩大的环面条件。若 \(W\) 是两平方数，且 \(h\) 的素因子均不超过 \(400000\)，它们都必须来自这个集合。二次互反律和乘法性却给出 \((h/\mathcal D)=+1\)，与公共 Pell 因子所迫的 \(-1\) 矛盾。**这是实际整数核的粗糙度下界，与形式剩余类密度无关。** 对含有更大分裂素因子的冻结 \(W\)，这条证书不判定两平方性。


## Reproduce

Run `python3 -I -B verify.py`. For p≠2,5 the Pell norm-one group is cyclic of order p−(10/p), so checking the subgroup order of the shifted exact trace root is sufficient for membership. The hidden inert-prime branch preserves the previous test panel: split inert primes are checked by exact order, inert primes of Q(sqrt(-11)) cannot divide the primitive norm W, and 11 is separately checked. The smoothness result concerns actual squarefree kernels of every genuine positive, not a CRT-frequency heuristic. Dependencies: #1717, #1751, #1758, #1785. The tenth frozen integer positive remains open.
