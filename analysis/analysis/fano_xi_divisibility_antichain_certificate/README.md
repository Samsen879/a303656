**固定原 \(\Xi\) 的合格普通高度互补范数构成整除反链。** 若 \(E_1,E_2\) 都是合格真分划，且 \(E_1\ne E_2\)，则两者不能互相整除。这个结论使用原生标记、精确高度和 \(E_i\mid C\)，无需分解两个余块。

同时，末两行已接成可直接运行的 `certificate(E)`。它从同一个 \(E\) 解码 \(u\)，检查字面整除 \(E\mid C\)，再检查高度、两头、七个 \(p^2\) 行和六个惯性筛。全部通过才返回目标和两组真坐标。

### 整除互斥

设 \(E_2=kE_1\)，其中 \(k>1\)。若两者都是真分划，则 \(k\mid C\)。写
\[
D_1=uC/E_1,\qquad D_2=vC/E_2,\qquad \alpha=v/u.
\]
于是 \(D_1/D_2=k/\alpha\)。每个物理行都把这个比值限制在四个原生根的商集中。

用两头及 \(73,29,956353,5301533\) 四行合并，得到模
\[
M=1030414080578729568
\]
的 3,888 个比值类。与 81 个已知因子比值 \(\alpha\) 联合后，逐级得到：

| \(1<k<M\) 的检查阶段 | 剩余 \((\alpha,k)\) 对 |
|---|---:|
| 前四行、两头、\(\gcd(k,P)=1\) | 313,638 |
| 再加 \(1181\) | 1,627 |
| 再加 \(5501\) | 4 |
| 再加 \(53\) | 0 |

\(k=M\) 也不可能，因为 \(\gcd(M,C)=1\)。另一方面，两个普通高度点必须满足 \(k\le (H/\ell)\alpha\)。原生精确端点给出：在 \(k>M\) 时，唯一还够大的已知比值是 \(\alpha=P\)。所以最后只检查这一种放法下、至多 18 层的有限 CRT 提升。剩余计数为 **67,839 → 321 → 0**，在 \(5501\) 行已经排空。这里没有枚举互补范数窗口或扫描余块素因子。

原生对照保留了整除前提的重要性：上一轮的形式立方 \(E\) 与 \(353E\) 分别解码为 \(u=1,353\)，给出同一个形式 \(D\)，所以同过高度和全部局部门。两者都在 `C % E` 检查处失败。真坐标正控仍取 \(D=1093\)，它能重构两组整数坐标，但超出普通高度。


## Reproduce

Run `python3 -I -B verify.py` for all exact CRT exhaustion counts, genuine out-of-height dual coordinates and paired formal false controls. `certificate(E)` requires true integer divisibility before returning original exact coordinates. No qualifying original sixth row, numerical factor, or proof of existence is claimed. Dependencies: #1776, #1780, #1784.
