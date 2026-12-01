**固定原 \(\Xi\) 的普通高度分划有一个全范围角度禁区。** 它同时排除靠近实轴、虚轴、两条对角线以及一整族短高斯方向的相位。另有一条分配唯一性：固定余块的真实分划后，四个已知素因子的 16 种放法中，至多一种能同时满足普通高度和二进、三进两头。

### 从 \(D\) 恢复唯一相位

令 \(T=3^{34884}\)、\(c=3^{11305}\)、\(N=N_1N_2\)，已知一次素因子的乘积为 \(P=353\cdot1093\cdot3557\cdot2956614893\)。对任意真实 \(D\mid N\)，设
\[
u=\gcd(P,D),\qquad v=P/u,\qquad E'=\frac{N}{vD}.
\]
原高斯块满足固定相位积
\[
S=(4-i)^2 L_1\overline{L_2}
  =X-iT,\qquad X=\frac{185(T^2-1)}{208}.
\]
\(S\) 本原且范数为奇数，故 \(\gcd_{\mathbb Z[i]}(S,\bar S)=1\)。取
\[
Z=\operatorname{primary}\!\left(\gcd_{\mathbb Z[i]}(S,E')\right),
\qquad W=S/Z .
\]
于是 \(N(Z)=E'\)、\(N(W)=289vD\)。这里 \(Z\) 是互补侧余块的规范高斯相位，\(\arg W\) 正是上轮两个加权选入侧向量的相位差。计算只需要给定 \(D\) 和高斯 gcd。

### 全高度的有向角度筛

对每个落入精确普通高度区间 \([\ell,H]\) 的真实 \(D\)，以及每个满足
\[
0<|\kappa|\le c\sqrt v/64
\]
的高斯整数 \(\kappa\)，令 \(\theta=\arg W-\arg\kappa\)。则
\[
\boxed{\quad |\sin\theta|>\frac{0.74}{|\kappa|\sqrt{E'}}.\quad}
\]
整个闭禁带都可排除，包括方向恰好重合的情况。

证明写 \(\kappa Z=x+iy\)。若 \(y=0\)，本原性迫使 \(Z\mid\bar\kappa\)，与 \(N(\kappa)<E'\) 矛盾。又有
\[
E'\Im(\bar\kappa W)=-Xy-Tx.
\]
原生整数核验给出 \(T|\kappa|\sqrt{E'}<X/4\) 和 \(X/|S|>0.999\)。因此正弦与 \(y\) 异号，且上述下界成立。这里的量词覆盖全部普通高度真分划，也覆盖两侧模长失衡的情形。

**四次字符和二进头还能决定禁带的侧别。** 写 \(D=d_1d_2\)，\(d_i\mid N_i\)，并记 \(v_i\) 为各块的已知互补因子范数。先前的互反律由 \(\chi(D)\) 确定 \(d_1\bmod8\)，再由
\[
N(\beta_1)\equiv d_1v_1,\qquad
N(\beta_2)\equiv5Dd_1v_2\pmod8
\]
确定两个首要互补因子的模 \(4\) 坐标。合成后的 \(Z\bmod4\) 在 \(E'\equiv1,5\bmod8\) 时分别为 \(1,3+2i\)，其中 \(E'\equiv5Dv\bmod8\)。具体方向的横向读数为：

| \(\kappa\) | \(E'\equiv1\bmod8\) 时 \(\Im(\kappa Z)\bmod4\) | \(E'\equiv5\bmod8\) 时 |
|---|---:|---:|
| \(1\) | 0 | 2 |
| \(i\) | 1 | 3 |
| \(1+i\) | 1 | 1 |
| \(1-i\) | 3 | 3 |

对表中四个方向，若相应带符号剩余类的最小非零绝对值为 \(m\)，则该侧禁带提高为 \((m-0.01)/(|\kappa|\sqrt{E'})\)。例如实轴两侧的下界分别为 \(3.99/\sqrt{E'}\) 或 \(1.99/\sqrt{E'}\)，取决于 \(E'\bmod8\)。对角线两侧则有 \(1\) 对 \(3\) 的非对称整数门。

### 同一个余块相位至多留一种已知因子分配

固定余块选入范数 \(D'=D/u\) 后，\(vD=PD'\)，所以 \(Z,W\) 与已知因子的放法无关。二进、三进头恰要求
\[
uD'\equiv5\ \text{或}\ 17\pmod{32},\qquad uD'\equiv1\pmod3.
\]
对每个可用的 \(D'\bmod96\)，检查所有 \(u\mid P\)。同一头状态中两个不同放法的最小大比小为 \(385829/3557\)，严格大于 \(H/\ell\)。因此同一余块相位至多留一种放法。以下是该计数和角度常数的短复验：

Replay: `python3 -I -B verify.py`. This verifies the constants, the actual common phase for two assignments, and the out-of-height control. It excludes a family of angles, not all real partitions.
