**锁定的 \(k=40,a\) 候选已严格排除。** 最短证书只需模 \(104425\) 的一次 Pell 计算和一次 Jacobi 判别。没有扫描新素数，也没有检查 \(k>40\)。

令 \(b=457\)，\(r=b^a\)，并写 \(D=34r^2\)。原整数平方测试的右端为
\[
F=11(17r^2)^2+(100Z^2+18)\,17r^2-4.
\]
锁定的 \(a\) 是偶数。由于 \(N=(b^2+1)/2=104425\) 且 \(b^2\equiv-1\bmod N\)，必有 \(r^2\equiv1\bmod N\)。在实际冻结点 \(k=40\)，我复算得到
\[
Z\equiv61483,\qquad
F\equiv3481+1700Z^2\equiv48856\pmod{104425},
\qquad
\left(\frac{48856}{104425}\right)=-1.
\]
因此 \(F\) 不可能是整数平方。此前这个模数只用于奇指数的 \(r^2\equiv-1\) 分支。本次否决来自偶指数分支。

另有两个由锁定指数直接强制的独立复核：

| 结构 | 模数 \(N\) | \(r^2\bmod N\) | \(F\bmod N\) | Jacobi |
|---|---:|---:|---:|---:|
| \(9\mid a\)，用 \(\Phi_9(b)=b^6+b^3+1\) | 9109555895228043 | \(1\) | 8879332060407913 | \(-1\) |
| \(v_2(a)=2\)，用 \(\Phi_{16}(b)/2=(b^8+1)/2\) | 951260809614549424801 | \(-1\) | 497684799426695279485 | \(-1\) |

我复跑了原 9+47 和首 48 门，确认该候选仍通过原 30 个保护素数，并重验了实际 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。结合上一轮证书，指定窄廊的 \(k=0,\ldots,40\) 现已排除。保护轨道上的第十个 \(+25\) 整数见证仍未得到。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0d40319296216/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

用固定的 `verify_nine.py` 运行下列最小复验：

See `check.py`.

Independent root replay verified the literal candidate against three exact Jacobi vetoes. Together with #1544 this closes k=0–40 only in the stated h=17, base-457 narrow corridor; no k>40 claim.
