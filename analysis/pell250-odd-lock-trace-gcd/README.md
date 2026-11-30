# Exact trace gcd for odd-order locks in a fixed protected Pell progression

This continues the finite-panel escape criterion in [#1195](https://github.com/Samsen879/a303656/pull/1195). A nontrivial trace gcd means that there is a reachable root modulo p, not that its valuation is odd, not a coverage claim, and not an integer +10 witness. In the reverse implication the norm-one torus over F_p is cyclic of cardinality B_p, and h divides B_p, so its h-th power kernel has exactly h elements and coincides with the index-h block's generating subgroup.

**在 \(k\equiv20487\bmod27532\) 上，真正的奇数阶锁可用一个二次多项式 gcd 精确判定是否有机会否决 \(+10\)。** 我验证了两个非保护锁 \(499,4603\)。前者被五次幂前件否决，后者通过更强的幂前件，却被原生相位拒绝。两者在整条子进程上都没有 \(p\mid t+10\)。没有取得新奇赋值，也没有取得第十个整数范数。

### 精确判据

写原生指数为 \(m=W+Vj\)，其中
\[
W=R+20487M,\qquad V=27532M,\qquad \rho=\beta^4.
\]
对非保护惰性素数 \(p\nmid 2\cdot3\cdot5\cdot31\cdot43\)，令
\[
B_p=p-(10/p),\qquad L=\operatorname{ord}_p(\rho),\qquad
g=\gcd(L,V),\qquad h=L/g.
\]
真正的锁意味着 \(g\nmid W\)。设 \(A=\rho^{Wh}\)。因为 \(v_2(W)\ge v_2(V)=7\)，所以 \(A\) 有非平凡**奇数阶**，特别是 \(A\ne A^{-1}\)。

原式给出 \(2000(t+10)=G(S)\)，其中
\[
G(S)=S^2+356S+19284,\qquad S=\rho^m+\rho^{-m}.
\]
记 \(\tau_n(z+z^{-1})=z^n+z^{-n}\)。则精确等价为
\[
\exists j\ge0:\ p\mid t+10
\quad\Longleftrightarrow\quad
\gcd_{\mathbb F_p[S]}\!\left(G(S),\tau_h(S)-\operatorname{Tr}A\right)\ne1.
\]

这里有一个关键的反向步骤。若 \(S\) 通过右侧，取 \(z+z^{-1}=S\)，必要时反转 \(z\)，使 \(z^h=A\)。Frobenius 把 \(z\) 送到 \(z\) 或 \(z^{-1}\)。因为 \(A\ne A^{-1}\)，这两个选择中只有原 Pell 环面的 Frobenius 符号可能成立。因此 \(z\) 确实在该环面内。其 \(h\) 阶核正是 \(\langle\rho^V\rangle\)，故 \(z\in\rho^W\langle\rho^V\rangle\)，得到真实保护相位。实际运算只需在 \(\mathbb F_p[S]/(G)\) 内用倍增递推，无需解离散对数或枚举指数。

**五次幂前件更便宜。** \(\beta=(3+\sqrt{10})^{10}\)，所以 \(\rho=\delta^{20}\)，其中 \(\delta=(3+\sqrt{10})^2\) 是范数一单位。每个可达根必须满足
\[
\tau_{B_p/\gcd(B_p,5)}(S)=2.
\]
更强的版本把 \(5\) 换成 \(20\gcd(W,V)\)。此前件只用 \(B_p\)，不用先求 \(L\)。本子进程满足 \(\gcd(W,V)=27532\gcd(R,M)\)，故没有额外引入奇数阶锁。

因此，若一个有限惰性面板要覆盖这条子进程，至少要有一个**非保护、\(31\) 分裂、真正锁定且通过上述精确 gcd**的素数。否则所有锁全程安全，所有 31 非分裂及原保护素数也安全，其余可取标量相位的素数仍能同时逃逸。通过 gcd 只证明模 \(p\) 有根，奇赋值仍需另证。

### 两个字面控制

| 素数 | 真锁 | 独立拒绝 |
|---:|---:|---|
| \(499\) | \(L=25,\ h=1\) | 两个迹根 \(219,423\) 都在正确环面，但五次幂迹为 \(224,274\)，均非 \(2\)。 |
| \(4603\) | \(L=767=13\cdot59,\ h=59\) | 迹根 \(1795\) 通过更强幂前件。但两个迹根的 \(\tau_{59}\) 值是 \(2675,913\)，都不等于原生相位要求的 \(453\)。 |

以下与 #213 冻结的 `verify_nine.py` 同目录运行。该文件先重放原九正和全部 47 负门。 [冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

Run the [exact verifier](verify.py) with the #213 frozen verifier beside it.

实跑得到 `499 25 1 14 (219, 423)` 和 `4603 767 59 453 (2675, 913)`，并核验 \(e=73\) 的精确赋值一。必要判据已证，未声称剩余锁不能统一覆盖。未写 GitHub。
