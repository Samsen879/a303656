# An exact recovery-discriminant gate and the height-4096 frontier

**在固定高度 \(\max(|m|,n)\le4096\) 内，四次幂下降只恢复出 \(r=m/n=1\)。** 它通过两条有理四次范数平方门，但两个八次零点域的平方门都失败。本轮也得到一个精确的模素数判据，能检验恢复判别式是否有本原零点。素数 \(61\) 提供了严格反控：两个直接的勒让德符号条件都通过，但判别式没有本原零点。

### 恢复判别式的新障碍

写 \(\omega=(1+\sqrt5)/2\)、\(\gamma=u+v\omega\)、\(G=N(\gamma)\)。可把上一轮的单位分支 \(j=3\) 合并到 \(j=1\)，因为
\[
-\overline{\omega^3\gamma^4}=\omega(\omega^{-1}\bar\gamma)^4.
\]
这只改动 \(x\) 的符号，不改变恢复方程。令
\[
X=\operatorname{Tr}(\omega\gamma^4)
=u^4+12u^3v+24u^2v^2+28uv^3+11v^4,\qquad D=15X^2-14G^4 .
\]

对 \(p\notin\{2,3,5,7,37\}\)，本原射影零点 \(D\equiv0\pmod p\) 的**精确判据**如下。取所有满足
\[
15x^2=14,\qquad 75z^2=74
\]
的模 \(p\) 对 \((x,z)\)。每个使
\[
\frac{4+5z-x}{2}
\]
为非零平方的对，恰贡献两个射影零点。

证明是：在模 \(p\) 的二次代数中写 \(g=\omega(\gamma/\bar\gamma)^2\)。若 \(G=0\)，在分裂情形只有一个分量可为零，故 \(X\ne0\)，无法给出 \(D=0\)；惰性情形的本原向量本就有 \(G\ne0\)。于是 \(D=0\) 时可写 \(g=(x+z\sqrt5)/2\)，其中 \(x=X/G^2\)，而 \(N(g)=-1\) 给出第二条平方条件。令 \(h=g/\omega\)，其范数为一，且 \(\operatorname{Tr}(h)=(5z-x)/2\)。\(h\) 在范数一群中有平方根，恰当且仅当 \(2+\operatorname{Tr}(h)\) 为平方；反向可直接取 \((h+1)/\sqrt{2+\operatorname{Tr}(h)}\)。例外 \(h=-1\) 在此不可能，因为它会给出 \(x^2=1\)。每个范数一元素都可写成 \(\gamma/\bar\gamma\)，且这个表示在射影单位类上唯一。

在 \(p=61\)，\(x=\pm26,\ z=\pm21\)，四个测试值为 \(11,28,37,54\)，全为非平方。另有一个精确的赋值障碍：模 \(37\) 的两条零点斜率为 \(u/v=28,32\)，且整条相应的本原剩余类都满足 \(v_{37}(D)=1\)。因为 \(D=3Y^2-74G^4\)，其中 \(y=4^eY\)，而 \(37\) 在 \(\mathbb Q(\sqrt5)\) 中惰性，故 \(G\) 为单位。

### 固定高度实验与唯一候选

令 \(H=4096\)。由原方程得 \(|x|<5H^2,\ |y|<21H^2\)，所以归一化元素的两个实嵌入绝对值均小于 \(8H^2\)。合并到 \(j=1\) 后，\(|\gamma|,|\bar\gamma|<2\sqrt H\)，进而 \(|u|,|v|<2\sqrt H\)。若有素数同时整除 \(u,v\)，恢复后它也会整除 \(m,n\)，故只需检查本原向量。这给出确定的 \(O(H)\) 候选盒。

复验共进入 **12,518** 个下降向量，只有两个的 \(D\) 是平方：
\[
(u,v,|G|,X,\sqrt D)=(1,-2,5,25,25),\quad(1,0,1,1,1).
\]
前者没有本原恢复，后者唯一恢复 \((m,n)=(1,1)\)。另在 \(H=64\) 用直接的分子分母计算独立核对。

对唯一比例 \(r=1\)，任意尺度下的顶层相对范数都为
\[
\frac{A^2}{250}\left(s+\frac1{250s}\right)^2 .
\]
\(250\) 在两个双二次基域中均非平方，因此 **\(L_{10}\) 和 \(L_{50}\) 分别都拒绝**。圆锥与常数门可作独立正控：取 \(A=250,C=1\)，圆锥 \(w^2=250s^2+1\) 有点 \((0,1)\)，该处 \(t+9=9\)。


Run `python replay_recovery_frontier.py` for full bounded frontier, direct height-64 cross-check, 16 finite projective class checks, every mod-37 lift of the two exceptional slopes and both frozen octic field gates. The finite range is explicitly limited.
