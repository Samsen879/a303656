# Simultaneous inert-panel escape in the protected Pell-250 orbit

The escape result refers to inert primes p with Legendre symbol (31/p)=-1 in its nonsquare-discriminant branch. It addresses finite panels in the specified class, not all primes or actual positive representation. This follows [#1192](https://github.com/Samsen879/a303656/pull/1192) on fixed formula obstruction.

**在原保护 Pell-250 轨道上，我证明了一整类有限惰性素数面板不能统一否决 \(+10\)。** 判据把所有可同时清除的二进阶与真正的奇数阶锁分开。字面控制 \(k\equiv20487\bmod27532\) 同时逃过 #938 的 \(302851\)、一个真实升阶的 \(3583\)，以及无法取标量相位的 \(4259\)，并保住原 47 门和 \(e=73\)。这不是第十个正项。

### 有限面板的精确逃逸条件

沿 #213 写 \(m=R+Mk\)，令 \(\rho=\beta^4\)，并记 \(L_p=\operatorname{ord}_p(\rho)\)。对奇素数 \(p\nmid250\)，因为 \(Z\) 是 \(\beta^{2m}\) 的第二坐标，
\[
Z\equiv0\pmod p
\quad\Longleftrightarrow\quad
\beta^{2m}\equiv\pm1\pmod p
\quad\Longleftrightarrow\quad
L_p\mid m.
\]
在这个相位 \(t+10\equiv10\pmod p\)，所以该惰性素数在**任意深度**都没有否决力。

对有限集合 \(S\)，设 \(L=\operatorname{lcm}_{p\in S}L_p\)。同时取得这些标量相位的充要条件是
\[
\gcd(M,L)\mid R.
\]
它等价于每个 \(p\in S\) 分别满足 \(\gcd(M,L_p)\mid R\)。因此所有逐个可达的标量逃逸相位都能在同一个保护子进程上实现，不存在额外的 CRT 冲突。

原指数满足
\[
\gcd(R,M)=2^5\,3^2\,7\,11\,19\,23\,31,\qquad v_2(R)=v_2(M)=5.
\]
于是二进阶本身永远不造成冲突。具体地，对任意 \(h\ge1\)，选
\[
k\equiv-(R/32)(M/32)^{-1}\pmod{2^h}
\]
就使 \(2^{5+h}\mid m\)。这给出一条嵌套的实际保护子进程，可清除任意有限深度的二进阶。

可以无条件加入两类安全素数：

- #213 的全部原保护素数。24 个赋值一门的素数满足 \(ct+d\equiv0\bmod p\) 且 \(p\nmid10c-d\)，所以 \(t+10\) 为单位。其余固定素数处 \(t\equiv0\bmod p\)。
- \(31\) 为非平方的惰性素数。因为 \((t+10)/10=50(Z^2)^2+18Z^2+1\)，其关于 \(Z^2\) 的判别式为 \(4\cdot31\)。

因此，**任何想统一覆盖的有限惰性面板，至少需要一个不在原安全素数中、\(31\) 为平方、且 \(\gcd(M,L_p)\nmid R\) 的素数**。剩下的是真正的奇数阶锁。这个必要条件并不保证这样的素数能否决任何保护指数。 [#213 冻结证书](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

### 原生控制与复验

- \(302851\) 在 \(k=0\) 有精确赋值一，标量逃逸类是 \(6721\bmod6883\)。 [#938 单素控制](https://github.com/Samsen879/a303656/pull/938/files)
- \(3583\) 的精确阶是 \(896=128\cdot7\)。\(k=0\) 未达到标量相位，升到 \(k\equiv3\bmod4\) 后达到。这是二进升阶的对照。该素数另有 \(31\) 非平方的安全理由。
- \(4259\) 的精确阶为 \(71\)，而 \(71\mid M\)、\(R\equiv40\bmod71\)，所以标量相位不可达。但原 \(e=73\) 门使 \(t+10\equiv2103\bmod4259\)，全程安全。

以下脚本与 #213 冻结的 `verify_nine.py` 同目录运行。它先重放全部九正和 47 负门，再验证三个相位。

The exact [replay](verify.py) uses the frozen #213 `verify_nine.py` (SHA-256 `17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06`) in the same directory.

实跑通过，最后一行为 `20487 27532 [10, 10, 2103] 17108403`。当前的严格停点是：**上述整类有限面板已经证明不能覆盖。未处理的覆盖必须从非原保护、\(31\) 分裂的奇数阶锁取得新算术信息。** 未写 GitHub。
