# Construct different Pell pullbacks for a new norm shift and test the native boundary

The two explicit Pell families supply actual +2 norm coordinates but not the original H91 47-gate protection. The p4259 test excludes the specifically assigned e=73 witness, not every possible witness prime. The square-class criterion is for positive D and the stated nonsquare discriminant.

**二次拉回给出了两个真正不同的 \(+2\) 整数范数族，Pell-\(600\) 和 Pell-\(1200\)。但两条曲线都在模 \(4259\) 下排除了原 \(e=73\) 门。** 这是对这两个曲线模型的严格否决，覆盖所有整数曲线点。因此它们没有给原受保护族增加第十项。

### 可移植的二次拉回判据

写 \(U=w^2\)，令 \(y^2-Dw^2=1,\ Z=2yw\)，于是 \(Z^2=4U(1+DU)\)。对偏移 \(a\)，设
\[
q=81-5a,\qquad x=\frac{-9+\sqrt q}{50}.
\]
在 \(q>0\) 且非平方时，\(x\) 是 \(500X^2+180X+a\) 的一个根。拉回根满足 \(4U(1+DU)=x\)，其二次判别平方类为 \(1+Dx\)。

在 \(\mathbb Q(U)\) 中，拉回后的 \(t+a\) 为高斯范数，当且仅当
\[
-1-Dx\in\mathbb Q(\sqrt q)^2.
\]
理由是拉回的每个根域都包含实二次域 \(\mathbb Q(x)\)，再至多加入 \(\sqrt{1+Dx}\)。它恰在上述平方类条件下含 \(i\)。拉回的根都是单根，未分裂的根因子会给高斯范数一个奇赋值。反向可将根因子与高斯共轭配对，首项 \(8000D^2=(80D)^2+(40D)^2\) 已是范数。

写 \(-1-Dx=(u+v\sqrt q)^2\)，比较系数，令 \(b=u+9v\)，得到一个与未知 \(D\) 解耦的构造：
\[
b^2-5av^2=-1,\qquad D=100v(9v-b).
\]
原 \(+1\) 的 \(D=250\) 对应 \((b,v)=(-1/2,1/2)\)。对原 \(+13,+16\)，外层二次式已经分裂：在 \(D=250\) 上两片的平方要求分别是 \(24,64\) 和 \(39,49\)。两组都只有一片通过。这解释了为什么不能把原 \(+13,+16\) 压进仅用 \(U=w^2\) 的公式。旧整数坐标用到了完整 Pell 曲线。 [#213 原坐标与保护门](https://github.com/Samsen879/a303656/pull/213/files)

### \(+2\) 的真坐标及原门反控

取 \((b,v)=(3,1),(-3,1)\)，得到：

| \(D\) | \(t+2\) 的两个整数坐标 |
|---:|---|
| 600 | \(24000U^2+520U+1,\quad 48000U^2-160U+1\) |
| 1200 | \(-96000U^2-560U+1,\quad -48000U^2+920U+1\) |

例如 \(D=600\) 的点 \((y,w)=(49,2)\) 给出 \(Z=196\) 和
\[
t+2=737901442882=386081^2+767361^2.
\]
取 \((49+2\sqrt{600})^{12n}\) 还可使 \(84\mid w\)，从而 \(28224\mid t\)。所以失败并非来自基础整除门。

对原 \(e=73\)，令 \(Q=Z^2\bmod4259\)。方程 \(1000Q^2+360Q+73=0\) 的两根是 \(933,3496\)，只有 \(3496\) 是平方。而曲线关系要求
\[
1+DQ=(y^2+Dw^2)^2\bmod4259.
\]
在 \(Q=3496\) 上，\(D=600,1200\) 分别给出非平方 \(2173,86\)。原 Pell-\(250\) 则给出平方 \(906\)，且冻结坐标确实取 \(Q=3496\)，原 \(e=73\) 的赋值恰为一。这里排除的是**原来指派给 \(e=73\) 的 \(4259\) 门**。其他 \(D\) 或替换见证素数仍需另证。

The [portable verifier](verify.py) replays the integer identities and boundary against the frozen #213 source.

实跑重放了原九正、全部 47 负门及两条新曲线的拒绝证书。新坐标给出了可移植的选曲线方法，但这两个具体模型没有继承原保护面板。未写 GitHub。 [冻结复验入口](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)
