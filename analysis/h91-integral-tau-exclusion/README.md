**字面 \(w_1\) 的 \(d=1\) 支路已全部排除。** 模 59 要求 Pell 指数为奇数，模 103 要求它为偶数。这个矛盾覆盖所有指数、\(\sigma\) 的两个符号，以及非冻结的整数 \(\tau\) 点。

### 范数恒等式与完整量词

在正实薄带 \(\tau>0\) 上，写 \(x=\sigma/\tau=a/b\) 为既约分数，\(b>0\)，令 \(d=a^2-250b^2\)。原圆锥给出
\[
\tau=\frac{b^2}{d},\qquad \sigma=\frac{ab}{d}.
\]
因 \(\gcd(d,b)=1\)，正整数 \(\tau\) 等价于 \(d=1\)。设 \(r=ab+wd,\ Y=dq\)，则原纵坐标方程精确等价于
\[
Y^2=11r^2+(200b^2+36d)r-16d^2,\qquad M^2-11Y^2=N,
\]
其中
\[
M=11r+100b^2+18d,\qquad N=100(5d^2+36db^2+100b^4).
\]
在 \(d=1\) 时，\(Y=q\) 就是原纵坐标。有理 \(Y\) 必为整数。

对 \(d=1\)，全部正 Pell 对由
\[
\beta^n,\qquad
\beta=39480499+2496966\sqrt{250},\qquad n\ge1
\]
给出。理由是 \(19+6\sqrt{10}\) 为 \(\mathbb Z[\sqrt{10}]\) 中最小的正范数一单位 \(>1\)；更小的候选只可能有 \(\sqrt{10}\) 系数 \(1,\dots,5\)，逐一失败。乘其逆幂即可归约任一正单位。模 5 的平方零展开又表明，其幂的 \(\sqrt{10}\) 系数可被 5 整除，当且仅当指数可被 5 整除。第五幂正是 \(\beta\)。反号的 \(\sigma\) 对应逆幂，以下奇偶门同样适用。

| 素数 | 完整指数条件 | 排除证书 |
|---|---|---|
| 59 | \(\beta^2=-1\)，所有偶数 \(n\) 都有 \(b=0\) | \(Y^2\) 的候选余数恒为 \(18\)，且 \(18^{29}=-1\) |
| 103 | \(\beta^4=-1\)，只需看两个奇数类 \(1,3\bmod4\) | 候选余数分别为 \(10,85\)，两者的 51 次幂均为 \(-1\) |

\(\tau=0\) 时 \(\sigma=0\)，也被模 59 的余数 \(18\) 排除。两素数判据还能复用于其他整数偏移：模 \(6077=59\cdot103\) 的 **2,352 个偏移类**被这同一对判据整族排除，字面 \(w\) 属于 \(1179\) 类。


The finite program checks every residue across each full Pisano-style unit period, including the inverse Pell branch. This excludes nonnegative integral tau only, not isolated solutions at other rational tau.

