# Split Gaussian denominator contents for the native two-difference equations

放松 \(v=mu\) 后，原来的 \(m\mid D_1\) 可替换为一个更精确的门：
\[
\boxed{\frac{m}{\gcd(m,r^2+s^2)}\ \bigg|\ \frac{D_1}{4}.}
\]
它只需一次整数 gcd，无需分解原生幂差。通过后，再做一次高斯除法和一次坐标同余，就能**充要判定指定方向是否给出整数坐标**。实际 \(3,5\) 标签的正控证明这个放松确实增加了整数解；原生 \(t=113\) 的正局部对照则证明，即使允许任意合法高斯分母分配，它仍无法整化。

### 分母分解与完整整数判据

设两个位移为 \(2v,w\)，且
\[
w/v=\alpha/m,\qquad \alpha=r+is,\quad s\ne0,\quad
m>0\text{ 为奇数},\quad \gcd(m,r,s)=1.
\]
记
\[
\gamma=\gcd_{\mathbb Z[i]}(m,\alpha),\quad
g=|\gamma|^2,\quad \ell=m/g,\quad
\eta=\gcd(r,s),\quad \beta=\alpha/(\eta\gamma).
\]

对分母里的惰性素数，原始性禁止它整除 \(\alpha\)。对分裂素数 \(\pi\bar\pi\mid m\)，\(\alpha\) 至多使用其中一个共轭方向，否则该有理素数同时整除 \(m,r,s\)。逐素数比较深度便得
\[
g=\gcd(m,r^2+s^2),\qquad m/\gamma=\ell\bar\gamma.
\]
约去高斯 gcd 后分子分母互素，因此两个位移为整数，当且仅当存在 \(u\in\mathbb Z[i]\) 使
\[
v=\ell\bar\gamma u,\qquad w=\eta\beta u.
\]

两个范数差随即要求 \(\ell\mid D_1/4\) 和 \(\eta\mid D_2\)。通过这两个门后，令
\[
\bar\gamma=a+ib,\qquad \beta=c+id,\qquad
J=ad-bc=s/\eta,\qquad D'=D_1/(4\ell),\quad E'=D_2/\eta.
\]
写 \(z\bar u=X+iY\)，联立式为
\[
aX+bY=D'-m|u|^2,\qquad
2(cX+dY)=E'-\eta|\beta|^2|u|^2.
\]
定义
\[
F=2dD'-bE'+i(aE'-2cD'),\qquad
A=-2dm+b\eta|\beta|^2+i(2cm-a\eta|\beta|^2).
\]
则指定 \(u\ne0\) 的**完整整数判据**是
\[
\bar u\mid F,\qquad F/\bar u+Au\equiv0\pmod{2J}
\quad\text{于 }\mathbb Z[i].
\]
通过后 \(z=(F/\bar u+Au)/(2J)\)，另外两组坐标直接加上位移。六个物理标记及 \(0<|z|^2\le H/G\) 仍要在这个共同 \(z\) 上检查。对固定比例，候选 \(\bar u\) 只需从 \(F\) 的高斯因子中取；计算 \(\gamma\) 本身只需高斯欧几里得算法。

### 实际坐标与原生反控

- **实际整数正控。** 取 \(3,5\) 标签 \((206,2,14)\)，普通目标 \(274\)，三组坐标为 \((-8,-2),(4,16),(-16,-2)\)。此时 \((m,r,s)=(39,-16,24)\)，可取 \(\gamma=3+2i,\ u=i\)。旧门 \(39\mid204\) 失败，而 \(g=13,\ \ell=3\mid204/4\)，完整高斯除法通过。这三组是真整数坐标。
- **原生正局部、负整数对照。** 上一轮惰性正对照取 \(t=113\)。此时 \(41\mid m\)，但 \(r^2+s^2\equiv40\bmod41\)，所以 \(41\mid\ell\)。原生 \(D_1\equiv8\bmod41\)，排除该比例的**全部**整数位移分配。复验用字面幂差重算了原六标记和 \(19427\) 处的精确估值 \(2\)。上一轮的普通实高度构造仍适用。更一般地，该正对照序列的每个 \(t\equiv31\bmod41\) 都遇到同一个障碍，落在原生普通窗内的参数段也包括在内。

这没有扩大任何分母搜索截止。未被新门排除的原生比例，仍须完成高斯因子选择和最终坐标同余。原生普通高度的三组实际整数坐标仍未判定。


## Replay

Run `python3 -I -S -B replay.py`. The true integer positive uses the smaller actual labels, not the original large native target. The original t=113 construction passes the listed local coordinate gates, but its direction fails the necessary integer-content condition at 41 for every Gaussian denominator allocation.
