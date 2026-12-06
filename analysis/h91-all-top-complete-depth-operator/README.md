得到一个**保留全部共同深度的全顶 gcd 式**。它把物理负签名与两条谱阶合在一起，再用一次 gcd 剔除非本原部分。给定任意模数 \(M\)，可直接计算截断后的 \(\gcd(M,\Delta_a)\)，无需分解 \(M\) 或展开全顶范数。

### 粗阶 gcd 与精确深度补集

设 \(d=C/275\)、\(F(T)=T^2+356T+49284\)，\(\Psi_m\) 为本原倒数迹多项式。对每个 \(n\mid d\)，定义
\[
\begin{aligned}
U_n&=D_{1728n}(38)-1,\\
A_n&=\operatorname{Nm}_{\mathbb Z[T]/(F)}
       \bigl(\Psi_{3\cdot5^a}(D_{3n}(T))\bigr),\\
B_n&=\operatorname{Nm}_{\mathbb Z[T]/(F)}
       \bigl(\Psi_{33}(D_{3n}(T))\bigr).
\end{aligned}
\]
这里只需次数 \(4,20,10\) 的小迹多项式。置
\[
G=\gcd(U_d,A_d,B_d),\qquad
W=\prod_{q\mid d}U_{d/q}A_{d/q}B_{d/q}.
\]
则原 \(t=r=s=d\) 块恰为
\[
\boxed{\Delta_a=G/\gcd(G,W)}.
\]
而且 \(\gcd(G,W)\) 与留下的 \(\Delta_a\) 互素。

深度证明如下。\(U_d\) 整除原 \(V^-=D_{15gd}(38)-1\)，所以 \(G\) 的素数都通过原坏素数守卫。两条粗谱读数分别要求阶 \(9\cdot5^a r\) 和 \(99s\)，不相容的 5、11 部分把它们固定在不同的实际谱根上。若 \(q\) 在物理标签 \(t\) 中缺失，\(U_{d/q}\) 在该素数处保留 \(U_d\) 的**全部**深度。谱标签 \(r,s\) 各自同理，且另一条谱根无法贡献错误方向的降阶读数。因此，只要三个标签之一缺 \(q\)，就有一个降阶因子的深度至少为 \(v_p(G)\)。三个标签均为 \(d\) 时，所有降阶因子都是单位。每个素数的共同深度由此要么完整留下，要么完整扣除。

将 \(G\) 换为 \(G_M=\gcd(M,U_d,A_d,B_d)\) 后，同一公式按模计算。所有 \(D_{d/q}\) 共用一棵乘积树，利用 \(D_{uv}=D_u\circ D_v\) 每层只需 \(O(\log d)\) 次固定维环运算，总量为 \(O(\log d(1+\log\omega(d)))\)。完整块仍缺一份覆盖全支撑的模数或全局单位证书。


## Replay, scope and implementation

Run `python3 -IB verify.py`. The first signed-depth fixture is real, but its nesting pattern is explicitly outside the literal 5–11 cross stock. Its inflated-address examples test full-depth deletion without asserting a native all-top match. A separate polynomial check verifies the three exact small trace-polynomial degrees and coefficient identities, and the frozen exponent ratio. The formula computes an exact truncation given a modulus M. It does not supply one that covers the full stock.

