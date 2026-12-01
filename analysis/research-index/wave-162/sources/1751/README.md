**得到一个不经配平方中心的整数等价。** 对每个偶整数 \(Z>0\)，令
\[
A=100Z^2+18,\qquad W=100Z^4+36Z^2+5.
\]
则 \(W\) 是两个整数平方之和，当且仅当存在本原整数 \(x,w\)，满足 \(5\mid x,\ N=x^2+w^2\equiv1\pmod{20}\)，并使
\[
f=N(11N+A)-4
\]
成为整数平方。只要 \(W\) 有一组整数坐标，就能恢复这样的 \((x,w)\)，并在同一个 \(Z\) 上生成无穷多组。这个结论把所有高度的归一化平方搜索化为一个固定整数 \(W\) 的两平方判定。

在冻结轨道的实际相位 \(t=205\)，我复验了 \(v_{1439}(W)=1\)，因此该相位没有任何高度的 \(+25\) 坐标。另有一个小整数目标上的真实重构正控。尚未找到冻结保护轨道上的第十项。

### 定行列式重构

若 \(f=c^2\)，则 \(c\) 为奇数，且 \(N(11N+A)=c^2+4\)。在 \(\mathbb Z[i]\) 中，\(c+2i\) 与 \(c-2i\) 互素。按素因子把 \(N\) 分配给 \(c+2i\) 的一个高斯因子，可以得到整数对 \((x,w),(s,t)\)，使
\[
xt-ws=2,\qquad x^2+w^2=N,\qquad s^2+t^2=11N+A.
\]
同时旋转两对坐标即可取 \(5\mid x\)。定义
\[
D=s^2-11x^2,\qquad D'=t^2-11w^2,\qquad H=st-11xw.
\]
于是
\[
D+D'=A,\qquad H^2-DD'=44.
\]
两行的范数差均为正。若其中一个为负，另一个至少为 \(A+1\)，便有 \(H^2<0\)；零值则要求 \(H^2=44\)。原规范与行列式给出 \(D\equiv D'\equiv4\pmod5\)、\(5\mid H\)，于是
\[
\left(\frac{D-A/2}{5}\right)^2+\left(\frac H5\right)^2=W.
\]

**反向的关键是范数符号。** 给定 \(W=u^2+v^2\)，取 \(u\) 奇、\(v\) 偶，置 \(H=5v\)、\(D=A/2+5u\)、\(D'=A-D\)。由于 \(W\equiv5\pmod{16}\)，适当选 \(u\) 的符号可令 \(D\equiv6\pmod8\)、\(D'\equiv4\pmod8\)。

在 \(\mathbb Z[\sqrt{11}]\) 中，Minkowski 界为 \(\sqrt{11}<4\)。素数 \(3\) 惰性，范数 \(2\) 的素理想由 \(3+\sqrt{11}\) 生成，因此类数为一。从 \(H-2\sqrt{11}\) 的理想分解中截取范数为 \(D\) 的理想因子：

- 对奇素数 \(p\mid D,\ p\ne11\)，有 \(H^2\equiv44\pmod p\)，故 \(p\) 分裂。范数绝对值为 \(p\) 的生成元，其范数符号由模 \(11\) 决定。二次互反律给出该符号为 \((-1/p)\)。
- 在 \(2,11\) 处，分歧生成元分别可取 \(3+\sqrt{11},\sqrt{11}\)，范数为 \(-2,-11\)。

所以截取因子的范数符号是
\[
(-1)^{v_2(D)}\left(\frac{-1}{D/2^{v_2(D)}}\right)=+1,
\]
因为 \(D\equiv6\pmod8\)。取范数为 \(D\) 的生成元 \(s-x\sqrt{11}\)，再写
\[
t+w\sqrt{11}=\frac{H-2\sqrt{11}}{s-x\sqrt{11}}.
\]
这就恢复了原整数坐标及行列式 \(2\)。模 \(8\) 的两行分别全奇、全偶。模 \(5\) 若 \(x\ne0\)，对两行同时乘单位 \(10+3\sqrt{11}\) 可令 \(x\equiv0\pmod5\)。此时 \(w^2\equiv1\pmod5\)，故 \(N\equiv1\pmod{20}\)，且行列式保证本原性。继续乘该单位的偶次幂保留规范并使 \(N\) 无界。

这也给出一个全高度的行限制。**两行的 \(D\) 都不能属于 \(10\) 的平方类**，因为 \(D\equiv4\pmod5\)。若某行 \(D=a^2\)，则
\[
20aZ-1\le |a^2(18-a^2)+44|.
\]
右侧常数来自 \(H^2-(10aZ)^2\)，且不为零。这排除了两行中任一固定平方行差在无界高度上的延续。

### 整数对照与离线复验

- **真实整数正控，辅助目标 \(Z=1188\)。** \(W=843217^2+14088230^2\) 恢复出 \((x,w,s,t)=(155,146,8663,8160)\)，给出 \(N=45341,\ c=2534125\)。原 \(+25\) 坐标是 \((-27333243,15774664)\)。这个辅助目标不计入冻结纪录。
- **冻结实际负控，\(t=205\)。** \(Z\equiv1847142\pmod{1439^2}\)，且 \(W\equiv276\cdot1439\pmod{1439^2}\)。由于 \(1439\equiv3\pmod4\)，这排除该目标的全部 \(+25\) 坐标，也排除全部归一化 \(f\) 平方。复验保留原九正、47 负及 \(e=73\)。[冻结轨道](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-150/sources/1717/verify_frozen.py) · [九正与 47 负](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-150/sources/1717/verify_nine.py)

In the reverse direction D,D'>0: neither coordinate in a sum of two squares W≡5 mod 16 is zero, so (5u)^2<25W−44=(A/2)^2 since |v|≥2. An odd split prime dividing D can occur above only one of its two primes in H−2√11 because simultaneous divisibility would require p|2; the ramified cases allow the requisite exponent by their norm. Replay: `python3 -I -B verify.py`.
