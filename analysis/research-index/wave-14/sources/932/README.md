# Internal signed squares for synchronized fixed-gcd Type II

Depends on #918 and #921. The factorization is applied before trimming purely pairwise short-gap/high-denominator restrictions; those require the separate stated bounds. The exact signed one-sided D-average remains unproved. Run `node verify.js` for the integer identity controls.

**固定真实 \(D\) 后，指定公因子的跨侧和可以精确写成带符号余类平方和。** 这个分解保留 \(e_2-e_1=cj\)，无需第二个相位。只保留前 \(R\) 个 Möbius 层时，每个 \(D\) 的截断误差为
\[
O\!\left(\frac{J^2(\log X)^4}{v^2R}\right),\qquad
J=E/c,\qquad v=\frac{(k_1,k_2)}{(D,w)}.
\]
这里的误差无需对 \(w\) 作除子估计，也无需平均标签。它提供了一个控制小公因子核心的工具，主项的符号节省仍未证明。 [#918 的双整除核心](https://github.com/Samsen879/a303656/pull/918/files) [#921 的公因子公式](https://github.com/Samsen879/a303656/pull/921/files)

### 内部余类分解

固定原生标签、\(q,a,g,D\)。令 \(\delta=(D,w)\)、\(D_0=D/\delta\)，取 \(e_0\) 满足 \(De_0+w\equiv0\bmod c\)。写
\[
e=e_0+cz,\qquad
K(z)=\frac{De+w}{c},\qquad
L(z)=\frac{K(z)}{\delta}=L_0+D_0z.
\]
由 \((D,c)=1\) 得 \((L_0,D_0)=1\)。全部 \(z\) 都取自原盒和实际窗口，逐点保留原硬带及低模门。两侧的同步现在就是 \(j=z_2-z_1\)。由 #921，在非对角双整除支撑上，
\[
\frac{(k_1,k_2)}{\delta}=(L(z_1),L(z_2)).
\]

设 \(F(z)\) 为这一点的原单侧带符号质量。它对真实候选 \((\ell,r)\) 求和，每项权为 \(B(e)\chi_4(\ell)/r\)，并施加 \(\ell\mid K(z)\) 及原伴随素数门。固定 \(f\)，若 \((f,D_0)>1\)，则 \(f\mid L(z)\) 无解。否则命中恰在一个余类
\[
z\equiv -L_0\overline{D_0}\pmod f.
\]
在同侧窗上，令
\[
Q_f=
\left(\sum_{f\mid L(z)}F(z)\right)^2-
\sum_{f\mid L(z)}F(z)^2.
\]
对角按**整个地址 \(z\)** 扣除。若两侧盒不同，用左右两和的乘积及对应的交叉对角，证明相同。

四枚素数互异也可以精确保留。对素数集合 \(C\) 定义 \(Q_{f,C}\)，其中左右质量只计包含 \(C\) 的候选素数对。以 \(\sum_{|C|\le2}(-1)^{|C|}Q_{f,C}\) 替代 \(Q_f\)，就是对两侧素数集合不相交的精确容斥。以下 \(Q_f\) 指经此修正的量。

于是具有**精确约化公因子** \(v\) 的原非对角带符号和为
\[
\boxed{\quad S_v(D)=\sum_{u\ge1}\mu(u)\,Q_{vu}.\quad}
\]
这是对每个原生地址对应用 \(\mathbf1_{(L_1,L_2)=v}=\sum_{u:\,vu\mid L_1,L_2}\mu(u)\)。当 \(vu\) 超过 \(z\) 窗的跨度时，同一余类至多有一个地址，故 \(Q_{vu}=0\)。在其余层，单个余类有 \(O((J/(vu))^2)\) 个有序非对角对。每个 \(K(z)\) 只有 \(O(1)\) 枚原尺度读素数，真实伴随素数的倒数和至多 \(O(\log X)\)，且 \(B(e)\le\log e\)。对 \(u>R\) 求和即得上述 \(1/(v^2R)\) 截断误差。整个计数可保留固定 \(D\) 的原 Boolean 与 Möbius 权。

这给出了一个具体的后续输入。在同侧窗上，若对前若干内部类的**真实单侧签名和**
\[
\sum_{z:\,f\mid L(z)}F(z)
\]
取得足够的 \(D\)-平均平方节省，则可直接控制相应公因子层。原长间隔和高分母限制可以在因式分解后扣回，分别使用原短间隔代价和 #923 的短有理比邻域界。这里没有把某一个 \(Q_f\) 的符号当成整个 Möbius 和的符号。 [#905 的短间隔代价](https://github.com/Samsen879/a303656/pull/905/files) [#923 的邻域界](https://github.com/Samsen879/a303656/pull/923/files)

### 原生复验

第二行是新的 \(v=11\) 地址。它通过原掩码，四枚素数互异，且 \(j=1188\)。在 \(v=1\) 层，两个地址同在 \(f=11\) 的内部余类，恰由 \(\mu(11)=-1\) 撤销。两行分别保留负、正符号。复验里的 \(Q_1,Q_{11}\) 只除去了同一地址对的正因子 \(B(e_1)B(e_2)/(r_1r_2)\)。

