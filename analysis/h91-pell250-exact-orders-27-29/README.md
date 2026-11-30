# Exact exhaustion of eligible target orders 27 and 29

**固定目标阶 \(H=27\) 和 \(H=29\) 已完整排除。** 对每个可能的素数，原 #213 进程的**所有**指数都无法命中 \(\operatorname{Re}(\beta^{4m})=-89\bmod p\)。\(H=27\) 由赋值排除，\(H=29\) 的两枚候选素数则确实通过等阶检验，随后败在相位。候选来自精确圆分分解，没有扩大 [#1392](https://github.com/Samsen879/a303656/pull/1392) 的素数面板。

### 只投影所需的素数幂

设 \(\gamma=\beta^4\)、目标 \(\lambda=-89+12\sqrt{55}\)，且目标在 \(p\) 上的阶恰为 \(H=\ell^n\)。令
\[
N=p-(250/p),\quad E=N/\ell^{v_\ell(N)},\quad G=\gamma^E.
\]
\(G\) 的阶为某个 \(\ell^e\)，可通过连续 \(\ell\) 次幂测出，无需分解 \(N\) 的其余部分。若原指数 \(R+Mk\) 命中任一目标方向，则
\[
\lambda^{\pm E}=G^{R+Mk}.
\]
当 \(r=v_\ell(R)<s=v_\ell(M)\) 时，所有原指数都有赋值 \(r\)，所以必须 \(e=r+n\)。特别地，若 \(v_\ell(N)<r+n\)，直接排除。阶通过后，令 \(J=\ell^{\max(0,e-s)}\)。再比较
\[
\operatorname{Re}(G^{RJ})\quad\text{与}\quad
\operatorname{Re}(\lambda^{EJ}).
\]
实部比较同时处理两个互逆方向。相等恰好验收投影后的相位；不等则排除原轨道的所有指数。这一步无需为原轨道选择 CRT 代表。

### 完整候选表

用 \(\eta=3\sqrt5+2\sqrt{11}\) 和 \(\eta^j+\eta^{-j}=2\sqrt5\,A_j\)（\(j\) 为奇数）。圆分恒等式给出
\[
\Phi_{\ell^n}(\lambda)
=\eta^{(\ell-1)\ell^{n-1}}\frac{A_{\ell^n}}{A_{\ell^{n-1}}}.
\]
因此每个目标精确阶为 \(\ell^n\) 的候选素数都整除右侧的整数商。这里的两个商都有完全认证的分解：
\[
\frac{A_{27}}{A_9}
=3\cdot53\cdot163\cdot1511\cdot4579388174771,
\]
\[
\frac{A_{29}}{A_1}
=929\cdot505861907\cdot67796508477719149643.
\]

去掉恒有因子 \(3\) 和不符合 \(p\equiv3\bmod8\) 的素数后，证书如下。

| 目标阶 | 候选 \(p\) | 精确否决 |
|---:|---:|---|
| \(27\) | \(163\) | \(v_3(N)=4<5=r+n\) |
| \(27\) | \(4579388174771\) | \(v_3(N)=3<5=r+n\) |
| \(29\) | \(505861907\) | 投影阶为 \(29\)，实部 \(501874561\ne205116182\) |
| \(29\) | \(67796508477719149643\) | 投影阶为 \(29\)，实部 \(45927252442992823997\ne67793678297661016434\) |

**范围是这两个精确目标阶。** 其他阶仍需各自的圆分候选证书或更强的联合阶定理。原九正和 47 个负式已重跑通过，\(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。没有据此计入新的 \(+25\) 正项。

### 标准库复验


Candidate prime factors are independently certified by the provided checker. Applying this to two exact target orders does not settle any other target order or establish a new positive witness.
