# Three-axis sparse menu obstruction attaining the joint counting bound

**构造了一个达到计数下界的三轴阻断。** 在模 \(3,7,11\) 的非零提升数字域上，任取两轴、任取这两轴的允许数字，30 行中的每一行都留有选项。三轴合并后，120 个相位却各被恰好一行挡住。删去任意一行，均可在同一高度区间内构造实际整数，使两条平方和锚点和其余 29 行同时成立。

### 可复用判据

把每个选项写成它在各轴上禁止的数字向量。一行失败恰当且仅当所选相位在至少一个坐标上命中该行的每个选项。这就是一个坐标顶点覆盖问题。

若一行的禁值在**每条轴内**都两两不同，则一个轴至多挡一个选项。把轴 \(i\) 与选项 \(j\) 连边，当且仅当该选项在轴 \(i\) 的禁值属于允许数字域。一行存在失败相位，当且仅当这个二分图有覆盖全部选项的匹配：失败相位提供互异的阻断轴；反过来，按匹配设置坐标即可挡住所有选项。若有 \(d\) 条轴、恰有 \(d\) 个选项，失败相位数精确等于这个 \(0\)-\(1\) 邻接矩阵的永久量，因为每个失败相位恰好为每个选项分配一条轴。

因此，在 \(2\times6\times10\) 数字域内，一行三个逐轴不同的选项最多挡住四个相位：固定第一轴后，另外两轴至多有两种分配。该类菜单至少需要 **30 行**才可能盖满。这个下界针对逐轴禁值不同的三选项菜单。

### 真 \(3,5\) 菜单

对 \(b=1,2,3\)、\(c=1,\ldots,10\)，令一行的三个禁值向量为
\[
(0,b,c),\qquad
(1,\,4+(b\bmod3),\,1+((c+1)\bmod10)),\qquad
(2,\,b+3,\,1+(c\bmod10)).
\]
当第一轴数字为 \(1\) 时，第一、第三选项留下两个交叉失败点；当它为 \(2\) 时，第一、第二选项留下两个。每个切片内，前半区由 \(b=1,2,3\) 和循环平移后的 \(c\) 各覆盖一次，后半区由 \(b\) 的置换和原 \(c\) 各覆盖一次。因此 30 行恰好分割全部 120 个相位。所有行的需求掩码都是 \(\{3,7,11\}\)，90 个数值标签互异。

取 \(t=30\)，锚点和参考标签为
\[
A=3^{t+3}+5^t,\qquad B=3^{t+1}+5^{t+2},\qquad C=3^{t+7}+5^{t+1}.
\]
用标签 \(S=3^{t+7+E}+5^{t+1+h}\) 实现每个禁值向量 \((a,b,c)\)，即令 \(S-C\equiv pa_p\pmod{p^2}\)，其中 \((a_3,a_7,a_{11})=(a,b,c)\)。取 \(h=10k\)，\(0\le k<33\)。\(5^{10}\) 在模 \(9\) 和 \(121\) 上的阶分别为 3 和 11，故可独立设定这两处数字。再取 \(E=5j\)，\(0\le j<42\)。这保持模 \(121\) 的第三轴项，因为 \(3^5\equiv1\pmod{121}\)；又因 \(3^5\) 在模 \(49\) 上的阶是 42，可设定模 \(7\) 的数字。所需的模 \(49\) 右端是单位：模 \(7\) 下，\(5^h\in\{1,4,2\}\)，相应右端分别是 \(3,2,5\)。

令 \(K=1+(B-A)/2\)、\(f(u)=A+u^2+(K-u)^2\)。\(f(u)\equiv C\) 在 \(3,7,11\) 上的单根分别可取 \(0,0,5\)。逐素数提升和 CRT 可实现任意指定数字。所得同一个 \(n=f(u)\) 还满足 \(n-B=(u-1)^2+(K-u-1)^2\)，所以两条锚点都是真平方和。

### 最短整数复验

下面从原始幂重建菜单，并核验两个实际边界。第一个在 \(X<n<2X\)、\(X=5^{702}\) 内通过 29 行；第二个允许 \(\delta_3=0\)，在同一区间内通过全部 30 行，且参考残余恰有 \(v_3(n-C)=2\)。


Run `python3 -B verify.py` for reconstruction of 90 actual distinct labels, all two-axis projection cases, all 30 literal deletion targets with their exact anchors, and the depth-two reference boundary. The support criterion's permanent formula is injective because a fixed selected coordinate can hit at most one option; with exactly as many options as axes, every failure has one bijection between its chosen coordinates and its blocked options. The sharp count here allows repeated demand masks but requires 90 distinct original label values and operates only at the prescribed reference valuations.
