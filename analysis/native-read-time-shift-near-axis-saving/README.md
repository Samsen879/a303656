# Save the near-read axis in true hard-window shift correlations

**固定四个实际指数后，短移位差分中“至少一条读素数轴仍相近”的交叉项可以严格支付。** 在 #945 的肩部指数盒，取移位上限 \(H=X^{.080}\)、读素数距离上限 \(S=X^{.080}\)，该部分在差分平方预算中有 \(X^{-.015}\) 的节省。估计保留真实硬窗、Vaughan 权和读素数签名。同模 \(4\) 与反号模 \(4\) 的两类对齐都适用。四条轴都远移的带符号相关仍未解决。 [#945 的指数盒](https://github.com/Samsen879/a303656/pull/945/files) [#948 的实际共地址](https://github.com/Samsen879/a303656/pull/948/files)

### 短移位中的同轴 CRT

令 \(F(Z)\) 是固定四个实际指数后，在地址 \(Z\) 上的原带符号四读和。它保留 primitive、长关系及伴随素数门，并在真实硬窗 \(I\) 外置零。设 \(V=|I|\)，\(\mathcal W\) 为一个实际读素数四元组的伴随素数与 Vaughan 绝对权总量上界。正肩部的仿射值非零，因此每个地址只有 \(O(1)\) 个读素数组合。

考虑 \(F(Z+h)\overline{F(Z)}\)，其中 \(0<h<H\)，并在一个指定指数 \(e_i\) 上比较两次读取的 \(p,p'\)。若 \(p=p'\)，同一条本原形式强制 \(p\mid h\)。原盒有 \(H<p\)，故这种情况无命中。若 \(p\ne p'\)，真正的两根要求
\[
Z\equiv z_p(e_i)\pmod p,\qquad
Z\equiv z_{p'}(e_i)-h\pmod{p'}.
\]
因 \(pp'>V\)，给定 \(h,p,p'\) 后，真实交叠窗 \(I\cap(I-h)\) 内至多有一个整数地址。此处保留两端点，无需周期平均。

对 \(|p-p'|\le S\)，这样的读素数对至多 \(O(PS)\) 个。可以附加 \(p'\equiv p\bmod4\) 或 \(p'\equiv-p\bmod4\)。对四个可能对齐的槽位取并，所有短移位中的这类交叉项合计至多为 \(O(HPS\mathcal W^2)\)。

用 \(H\) 个平移作 Cauchy–Schwarz，真实硬窗给出
\[
\left|\sum_I F\right|^2
\le \frac{V+H-1}{H}
\left(C(0)+2\sum_{1\le h<H}(1-h/H)\Re C(h)\right),
\quad
C(h)=\sum_Z F(Z+h)\overline{F(Z)}.
\]
所以对齐部分在平方界中的代价是 \(O(VPS\mathcal W^2)\)。相对 \(V^2\mathcal W^2\)，所需指数不等式为
\[
.4282+\log_X S<.5256.
\]
取 \(S=X^{.080}\)，余量为 \(0.0174\)。对角项另有 \(H^{-1}\) 节省。

一个足够的新输入是：对每个这样的固定指数元组，证明
\[
\sum_{1\le h<H}(1-h/H)\Re C_{\rm far}(h)
\ll_A VH\mathcal W^2(\log X)^{-A},
\]
其中 \(C_{\rm far}\) 只保留**四条轴的读素数都改变超过 \(S\)** 的原交叉项。直接把上述计数扩到所有读素数对，平方预算会多出 \(P^2/V\)，在盒的上界上是 \(X^{.3308+o(1)}\)。可检验的下一条路线是把四条 \(Z,h\) 的配对 CRT 条件联合起来估计这个带符号相关。当前的界只支付对齐部分。


## Replay

Run `node replay.mjs`. Its finite example verifies actual cross-address CRT alignment and both mod-four cases at the specified finite shift. This is a structural control, not a sample in the asymptotically shrinking exponent bands. Fully far-axis signed correlation remains open.
