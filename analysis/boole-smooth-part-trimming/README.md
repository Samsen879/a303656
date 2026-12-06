# Large smooth-part trimming in the actual complementary residual

保留 [#1370](https://github.com/Samsen879/a303656/pull/1370) 和 [#1372](https://github.com/Samsen879/a303656/pull/1372) 的实际窗口、模 \(216/7\) 单元、完整原生标签、真商 \(b(A)=1\) 和原指数门。写 \(L=\log X,\ K=\sqrt X L^B/9\)。在一条异标签配对上，
\[
n=s+9Aqp,\qquad m=Aqp+(s-t)/9=SI,
\qquad
R_K(m)=\sum_{\substack{d\mid I\\Sd<K}}(-1)^{\Omega(d)},
\]
其中 \(S\) 和 \(I\) 是完整分裂部分和惰性部分。以下配对贡献均带原权 \(2\log q/L\)，并除以 \(\sqrt2 L N_X\)。

### 删去累积了大规模小素因子的行

固定 \(0<\eta<1/2\)，令
\[
u_L=\frac{\log L}{\log\log L},\qquad
y=\exp\!\left(\frac{\eta L}{200u_L}\right).
\]
若 \(m\) 的完整 \(y\)-光滑部分至少为 \(X^\eta\)，则这些行的归一化 **绝对** 贡献为 \(O_\eta(L^{-10})\)。可只读取惰性素因子来施加此门，也可只读取分裂素因子。特别地，任意固定宏观分裂高度 \(S\ge X^\eta\) 中，完全 \(y\)-光滑的分裂部分可以删去。此结论也删去了中间高度上虽有较大素因子、但小素因子已累积到 \(X^\eta\) 的行。

证明是按素因子重数依次相乘，首次越过 \(X^\eta\) 时得到 \(y\)-光滑除子
\(X^\eta\le d\le X^\eta y\)。取 \(z=\tfrac12\log u_L,\ \xi=z/\log y\)。Rankin 界给
\[
\sum_{\substack{d\ge X^\eta\\P^+(d)\le y}}\frac1d
\le X^{-\eta\xi}\prod_{p\le y}(1-p^{-1+\xi})^{-1}
\ll L^{-40}.
\]
其中欧拉积至多 \(\log(2y)\exp(O(ze^z))\)：一次项用
\(p^\xi-1\le \xi e^z\log p\)，高次项一致收敛。于是每条实际目标标签的坏点数为 \(O(XL^{-40}+X^\eta y)\)。在原窗内用 \(|R_K(m)|\le\tau(m)\) 和 \(\sum_{m\le2X}\tau(m)^2\ll XL^3\) 作 Cauchy–Schwarz。每个 \(n,s\) 的原正区分解唯一，故再支付完整标签重数和归一化后仍得到上界。这里可以放宽正区的命中条件，因为支付的是绝对贡献。


## Opposite finite controls

The included checker replays the actual +1 and -3 rows of the middle split-prime sector at X=2^48. The rows are controls, not evidence for a signed average. No macro-sector sieve or signed asymptotic is asserted here.
