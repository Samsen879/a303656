# Reduce Haar path entry to the high-order-digit core

**原路径的进入性可以归约到一个明确的保留子面板。** 在截止 \(Y\) 的完整原生前缀中，可以剥去所有满足下述条件的行：任一轴的实际阶含素数幂 \(\ell^e\)，且 \(\ell^{e+1}>Y\)。剥除精确保留有限灭绝事件。在原随机目标路径上，把这些行加回去，几乎处处只损失任意小的对数幂。这比只证明某个选定阶盒存活更强，但**保留子面板本身的反复进入仍未解决**。 [原五行种子](https://github.com/Samsen879/a303656/pull/367) · [有限阶盒的私人阶剥除](https://github.com/Samsen879/a303656/pull/1202)

### 完整前缀的确定性剥除

固定原五行种子和相位。令 \(s_Y\) 为读完 \(Y\) 以内所有新增惯性素数后的原 Haar 活质量，\(c_Y\) 为只读保留子面板后的活质量。保留条件是在两轴的实际阶上，对每个素数幂因子 \(\ell^e\) 都有 \(\ell^{e+1}\le Y\)。取 \(Y\ge71\)，种子周期不包含待剥层。

选一条待剥层，把当前读取该层的全部行一起删掉。设块有 \(m\) 行。每行的素数 \(p\) 都满足 \(p\equiv1\bmod 2\ell^e\)，因为惯性素数上的两轴底数都是平方。因此
\[
m\le\frac{Y-1}{2\ell^e}<\frac{\ell}{2}.
\]
冻结块外周期后，这一轴至少留下 \(\ell\) 个相容读值。固定另一轴，每行至多拒绝其中一个，故加回整块时，**每个外部活纤维至少保留 \(1-m/\ell>1/2\) 的质量**。反复剥去所有这种层，恰得到所述保留面板。因此，对每个真实目标记录，
\[
s_Y=0\iff c_Y=0,\qquad
s_Y\ge c_Y\prod_{\text{剥除块 }j}(1-m_j/\ell_j).
\]
特别地，若某个新增素数 \(p\) 是**第一次有限灭绝**的行，则其两轴每个素数幂因子都必须满足 \(\ell^{e+1}\le p\)。否则在截止 \(Y=p\) 时，它会被剥掉，而此前活着的后验必能通过剩下的子面板。

### 对真实路径的对数损失界

剥除顺序只依赖实际阶。先揭示保留行，再按逆序揭示各剥除块的真实目标。若当时活质量为正，记该块加回后的质量比为 \(Z_j\)。上面的逐纤维结论给出 \(1/2\le Z_j\le1\)。另一方面，对每个固定活地址积分新目标，得到精确条件均值
\[
E(Z_j\mid\text{已揭示目标})=\prod_{p\in B_j}(1-1/p).
\]
对任意 \(\lambda>0\)，在 \([1/2,1]\) 上用 \(z^{-\lambda}\) 的割线作上界。逐块取条件期望得到
\[
E\!\left[\left(\frac{c_Y}{s_Y}\right)^\lambda
   \middle|\text{保留行目标}\right]
\le \exp\!\bigl(8(2^\lambda-1)\bigr),
\]
其中 \(c_Y=s_Y=0\) 时比值约定为 1。常数一致于 \(Y\)，因为每个被剥素数都大于 \(\sqrt Y\)，且阶乘估计给出
\[
\sum_{\sqrt Y<p\le Y}p^{-1}\le
\frac{2}{\log Y}\sum_{p\le Y}\frac{\log p}{p}\le4.
\]

由 Markov 与 Borel–Cantelli，对任意固定 \(\varepsilon>0\)，沿所有充分大的二进截止，几乎处处有
\[
c_Y(\log Y)^{-\varepsilon}\le s_Y\le c_Y .
\]
结合已证的 \(\gamma<1\) 小球门，得到对每个固定 \(0<\gamma<1\) 的等价式
\[
\boxed{\quad
\{R_\infty>0\}
=\{c_{2^j}\ge2^{-\gamma j}\text{ 无穷多次}\}
\quad\text{a.s.}\quad}
\]
从右向左只需给 \(\gamma\) 留一段小于 1 的余量，以吸收对数损失。从左向右用 \(c_Y\ge s_Y\) 及原归一化因子的对数下界即可。**因此，真实路径若未进入，小质量已发生在这个保留子面板中。** 本轮没有证明该面板反复进入，也没有找到它的全后验灭绝证书。

### 原生精确对照

取截止 **96** 的完整惯性前缀，原五行种子用 `566731091`、相位 \((0,5)\)，所有新增目标取 3。保留面板只有 43。剥除块分别为
\[
\{23,67\},\quad\{79\},\quad\{47\},\quad\{59\},\quad\{83\},
\]
对应层为 \(11,13,23,29,41\)。按实际 CRT 私人坐标分解后，原 Haar 质量为
\[
c_{96}=\frac{21}{25},\qquad
s_{96}=\frac{176630524372}{237362962837},\qquad
\frac{s_{96}}{c_{96}}=\frac{4415763109300}{4984622219577}.
\]
这核对了加回行确实减少质量，同时保留真地址和共享坐标。下列标准 JavaScript 复验不展开完整指数周期乘积。



Implementation detail of the peeling proof: for each axis and order prime, remove eligible layers in decreasing exponent; when treating exponent e, all remaining readers of the top ℓ-adic digit are in this block. Haar on the frozen lower digits is uniform over that top digit. A row vetoes at most one of its ℓ values by exact multiplicative order.

Independent exact replay: `node prune.js`.
