# Equal-marginal opposite-sign countercontrol across four native CRT addresses

**真实 \(N_{mq}-N_m/q\) 的符号无法由逐读素数的单侧计数决定。** 我核对了一个横跨四个原生交叉地址的反控。两块等长的提升硬窗使用同一个外层目标窗、低模类、字面 \(w\)、伴随素数和 Vaughan 权。四条单侧计数在两块窗里都等于 \(2\)，所以原背景完全相同，但真实带符号差分别为正和负。这个反控排除了仅用单侧边际的退耦。整体带符号占用和仍未得到节省。 [#961 的硬窗换元](https://github.com/Samsen879/a303656/pull/961/files) [#958 的实际占用与背景](https://github.com/Samsen879/a303656/pull/958/files)

取 \(X=10^{11}\)、\(w=4075500\)，两侧实际指数为 \(24739=143\cdot173\) 和 \(40183=143\cdot281\)。第一侧读素数及其伴随素数依次为 \((48533,57349)\)、\((45131,69067)\)，符号为 \(+,-\)。第二侧为 \((48857,55837)\)、\((49201,50789)\)，符号均为 \(+\)。两侧分别保留同一个实际 Vaughan 分支 \(\log173\)、\(\log281\)。

四个 CRT 根按这个顺序排成
\[
\begin{pmatrix}
5241564 & 1980583197\\
1972175527 & 7623097
\end{pmatrix}.
\]
在两个等长硬窗 \((5146264,5243564]\)、\((7533797,7631097]\) 上，实际 \(N_{mq}\) 矩阵分别为
\[
\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad
\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]
两个子窗都落在所有四对素数共同允许的有限肩部。原物理目标窗和硬带保持相同。除去共同的正因子 \(\log173\log281\)，原背景在两窗精确等于
\[
2\left(\frac1{57349}-\frac1{69067}\right)
 \left(\frac1{55837\cdot48857}+\frac1{50789\cdot49201}\right).
\]
因此原带符号差的变化量恰是
\[
\frac1{57349\cdot55837}+\frac1{69067\cdot50789}.
\]
任何只读取这些单侧计数、窗长和原权的近似，在两窗至少有一窗会错过上述变化量的一半。这个有限结论不限制使用实际 CRT 地址的估计，也不构成渐近下界。


## Replay

Run `node replay.mjs`. This is a finite countercontrol against estimating the native signed hard-subwindow signal solely from one-side marginal counts, not an asymptotic lower bound or a counterexample to the full signed Type II estimate.
