# Exact signed cross-address energy in the native hard window

**实际交叉差的二阶能量可以精确展开成四读素数 CRT 计数。** 在固定真实 Vaughan 因子和伴随素数窗的子盒中，重复读素数的部分有幂节省，所有含背景的二阶项有一重对数节省。剩下的明确输入是四枚互异读素数在**同一个提升地址**上的带符号同时命中。这个输入尚未证明。 [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files) [#961 的硬窗换元](https://github.com/Samsen879/a303656/pull/961/files)

### 实际硬窗上的交叉能量

固定低模类 \(D'=\rho+CZ\)，在实际整数窗 \(I\) 上工作。左右两侧取不相交的读素数盒，固定真实 Vaughan 素数 \(h_1,h_2\)，保留原 \(e_i=h_iv_i\) 进程。对左行 \(a=(e,p,r)\) 和右行 \(b=(f,q,s)\)，令
\[
I_a(Z)=\mathbf1_{p\mid(\rho+CZ)e+w},\qquad
I_b(Z)=\mathbf1_{q\mid(\rho+CZ)f+w}.
\]
权 \(u_a,v_b\) 保留原符号、Vaughan 对数和伴随素数倒数。所有实际配对门仍施加在 \((a,b)\) 上。定义
\[
F(Z)=\sum_{(a,b)\ {\rm 合格}}u_av_b\,I_a(Z)(I_b(Z)-1/q).
\]
于是 \(\sum_{Z\in I}F(Z)\) 就是该盒的真实占用减背景。

以 \(N_{a,a',b,\ldots}\) 表示在同一个 \(I\) 中同时满足所列根条件的整数个数。对两条合格边 \((a,b),(a',b')\)，它们在 \(\sum_I F^2\) 中的精确核为
\[
N_{a,a',b,b'}
-\frac{N_{a,a',b}}{q'}
-\frac{N_{a,a',b'}}q
+\frac{N_{a,a'}}{qq'}.
\tag{1}
\]
每项都可由实际 CRT 根和两个硬端点直接计算。同一素数读到不同根时，相应计数为零。

**可支付的两部分。** 设 \(J_i=1+J/h_i\)，\(W_i\) 是一条原行权的绝对上界。固定伴随素数时可取 \(W_i=\log h_i/r_i\)。在两条仿射形式非零的肩部，每个指数只读到 \(O(1)\) 枚原尺度素因子。反过来，固定 \(Z,p\) 至多命中一个实际 \(e<p\)，因为 \(p\nmid w\)。

- 在无背景的四根项中，若两条边共享左读素数，两个左命中必须读到同一个指数。右侧同理。故所有重复读素数项的绝对预算为
  \[
  O\!\left(|I|(W_1W_2)^2(J_1J_2^2+J_1^2J_2)\right).
  \]
  对 #958 的独立 Vaughan 分支，\(J_1\gg X^{.2106}\)、\(J_2\gg X^{.2406}\)，相对二阶盒尺度有幂节省。
- 对 (1) 中含背景的项，在每个 \(Z\) 上，背景侧用实际素数盒的 \(\sum_{q\asymp Q}q^{-1}\ll1/\log X\)。另一侧仍用真实根计数。因此这些项合计至多为
  \[
  O\!\left(|I|(W_1W_2)^2J_1^2J_2^2/\log X\right).
  \]
  这一步允许固定伴侣使符号固定的情形。这里没有假设不同素数的命中独立。 [#958 的实际 Vaughan 素数分支](https://github.com/Samsen879/a303656/pull/958/files)

所以一个足够的新输入是，在实际配对门和原权下，对
\[
\sum_{\substack{(a,b),(a',b')\ {\rm 合格}\\
                 p,p',q,q'\ {\rm 互异}}}
u_av_bu_{a'}v_{b'}\,N_{a,a',b,b'}
\]
证明 \(O(|I|(W_1W_2)^2J_1^2J_2^2(\log X)^{-\eta})\)，其中某个固定 \(\eta>0\) 即可。与已支付两部分合并，再用 Cauchy–Schwarz，才会得到原带符号和的对数节省。


## Replay

Run `node replay.mjs`. The finite control directly squares the signed signal over the integer window and checks exact agreement with CRT expansion, including a negative cross-background term with all four two-root occupancies zero. This does not bound four distinct reads at one actual address or the global optimum.
