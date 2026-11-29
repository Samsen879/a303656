# Directional saturation and rational-function obstructions for H91

The active integer family has nine verified positive identities and all 47 negative forms. These two tools restrict explicitly different kinds of attempts at the seven remaining positive offsets. They do not prove failure outside those classes or settle H91.

**Transferable directional lemma.** Let \(u\ne0\) be a rational plane vector of squared norm \(A\), fix \(a,b\in\mathbb Z\), and let \(D\ge1\) clear the coordinates of \(u\). Suppose \(z\in\mathbb Q\setminus\{0\}\), \(Dz^2A\in\mathbb Z\), and an integer vector \(v\) satisfies \(\|v\|^2=A z^4+2bz^2+a\). Set \(r=v-z^2u\). Direct expansion gives \(2z^2(u\cdot r-b)=a-\|r\|^2\). The left inner difference after multiplying by \(D\) is an integer. Consequently \(D|a-\|r\|^2|<2z^2\) implies \(u\cdot r=b\) and \(\|r\|^2=a\). Decompose \(r=(b/A)u+\lambda Ju\) for a quarter-turn \(J\) to obtain the necessary rational square \(Aa-b^2=(A\lambda)^2\). The application has \(A=500,\ b=90,\ z\in\mathbb Z\). For a fixed finite direction menu this excludes any infinite family with \(r=o(z)\), because it eventually satisfies the strict inequality.

设 \(z=2wy\)、\(t=500z^4+180z^2\)，沿 [#213 的真实 Pell 轨](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) 取 \(z>0\)。固定一个有理方向 \(u\in\mathbb Q^2\)，满足 \(\|u\|^2=500\)，选整数 \(D\ge1\) 使 \(Du\in\mathbb Z^2\)。若
\[
v\in\mathbb Z^2,\qquad \|v\|^2=t+a,\qquad
r=v-z^2u,\qquad D\,|a-\|r\|^2|<2z^2,
\]
则 \(u\cdot r=90\)，因为 \(D(u\cdot r-90)\) 是整数，而展开范数后它的绝对值小于 \(1\)。所以 \(\|r\|^2=a\)。写 \(r=(90/500)u+\lambda Ju\)，其中 \(J\) 为四分之一转、\(\lambda\in\mathbb Q\)，得到必要条件
\[
500a-8100=(500\lambda)^2.
\]
对七个缺失偏移 \(a=2,4,8,9,10,20,25\)，左端依次为 \(-7100,-6100,-4100,-3600,-3100,1900,4400\)，均非有理平方。因此固定方向、给定步长分母的这条管内**没有任何候选点**。它也排除有界分母的有限方向菜单中满足 \(r=o(z)\) 的无限族。该界允许整数坐标随第二参数变化，且区别于 [#214](https://github.com/Samsen879/a303656/pull/214) 的低次多项式障碍。它仍留下偏离达到 \(z\) 尺度或方向分母增长的情况。正控 \(a=17,\ u=(20,10),\ r=(4,1)\) 恰有 \(u\cdot r=90\) 与 \(500a-8100=20^2\)。

另一个精确障碍覆盖原 conic 上的任意有理坐标函数。令 \(s=w/(y+1)\)，则 \(z=4s(1+250s^2)/(1-250s^2)^2\)。下表逐项给出普通整数 \(s\)，使 \(t(s)+a\) 在惰性素数 \(p\) 处赋值恰为 \(1\)。

| \(a\) | \(p\) | \(s\) | \(t(s)+a\bmod p^2\) |
|---:|---:|---:|---:|
| 2 | 31 | 2 | 124 |
| 4 | 19 | 4 | 152 |
| 8 | 31 | 1 | 589 |
| 9 | 11 | 1 | 55 |
| 10 | 23 | 1 | 483 |
| 20 | 11 | 1 | 66 |
| 25 | 179 | 2 | 29714 |

每个反控保持于整个 \(s\bmod p^2\) 的有理邻域，所以坐标函数的有限极点无法避开矛盾。这些反控只排除 \(\mathbb Q(s)\) 中的恒等式；表中 \(s\) 并未被当作原 CRT 轨上的整数参数。

原轨本身有一个可复验的局部存活点 \(k=47\)，其 \(v_{79}(t+9)=2,\ v_{83}(t+9)=0\)。在这一点和原轨的每一个 \(k\ge0\) 上，\(2t+73\equiv4259\cdot4017\bmod4259^2\)。全部 47 条旧负证仍由原周期保护。这个点说明两素数门确实有真实轨道原像；\(t+9\) 的完整全素数范数条件仍待判定。 [#234 的必要门](https://github.com/Samsen879/a303656/pull/234/files)


### Replay

Place the frozen `verify_nine.py` from [#213's exact head](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) beside this script in a writable temporary directory, then run `python3 -B verify_direction.py`. This first replays the inherited nine identities and 47 negative certificates, then the seven literal conic controls and the actual Pell gate. A candidate rational function has only finitely many poles, so it cannot avoid an entire rational p-adic congruence class where the odd inert valuation holds. For rational x,y over an inert prime, their sum of squares has even valuation: divide both by the lower power of p and use nonsquareness of -1 mod p to rule out cancellation. None of that settles a single arbitrary integral parameter in the unrestricted Pell orbit.