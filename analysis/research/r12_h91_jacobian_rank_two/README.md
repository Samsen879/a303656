# Exact rank two for the H91 recovery Jacobian

**秩恰为 \(2\)**。对 \(K=\mathbb Q(\sqrt5)\)、\(\omega=(1+\sqrt5)/2\) 和
\[
E:\ y^2=x^3-60\omega x^2-210\omega^2x,
\]
我得到
\[
\operatorname{rank}E(K)=\operatorname{rank}J_B(\mathbb Q)=2,
\qquad
\Sha(E/K)[2]\cong(\mathbb Z/2)^2.
\]
原来的 \(16\) 和 \(4\) 个二同源候选**全部在每个地方可解**。秩界从 \(4\) 降到 \(2\) 用的是一个非零 Cassels–Tate 配对。

### 证明

记 \(\alpha_E,\alpha_{E'}\) 为两条二同源下降的横坐标平方类映射。上轮的必要局部检验给出候选集
\[
S_E=\{\pm1,\pm2,\pm3,\pm6,\pm7,\pm14,\pm21,\pm42\},
\qquad S_{E'}=\{1,6,37,222\}.
\]
下方回放对每一类在 \(2,3,5,7,37\) 给出四次式的局部平方见证。实处，\(E\) 侧可选一个正的端点系数，\(E'\) 侧可取首项。其余地方是好约化，Hasse 界给出光滑点。因此这两张表是**完整的同源 Selmer 表**。

两同源的 Selmer 正合序列给出 \(\#\operatorname{Sel}_2(E/K)\le16\cdot4/2=32\)。分母 \(2\) 来自 \(E'(K)[\hat\phi]/\phi(E(K)[2])\)。这里 \(E(K)[2]\) 只有 \(O,(0,0)\)，因为其余两个根的判别式 \(4440\omega^2\) 在 \(37\) 处的赋值为奇数。

配对证书使用下方三个二元四次式 \(g_1,g_2,g_3\)。公共不变量为
\[
I=67680\omega^2,\qquad J=34905600\omega^3.
\]
Fisher 模型 \(Y^2=X^3-27IX-27J\) 通过 \(X=36(x-20\omega),\ Y=216y\) 与 \(E\) 同构。回放核对了三次不变量乘积的精确平方根，并按 Fisher 定理 3.1 算出所需的二次式
\[
\gamma(X,Z)=
\frac{(1876+3516\omega)X^2-(14768+19968\omega)XZ+
      (18760+44280\omega)Z^2}{513}.
\]
三个 \(g_i\) 均全地方可解，且
\[
\langle[g_1],[g_2]\rangle_{\rm CT}
=\prod_v\bigl(746+860\omega,\gamma(X_v,Z_v)\bigr)_v=-1.
\]
唯一负号来自 \(2\) 处。具体地，取 \((X_v:Z_v)=(0:1)\)，两项赋值分别为 \(1,3\)。将第二项除以 \((-(746+860\omega))^3\) 后，其模 \(8\) 单位代表为 \(1+5\omega\)。它不在二次扩张的 \(24\) 个单位范数剩余类中，而 \(1\) 在其中。其余有限坏处全部列在回放里。有限表之外，判别式、系数分母、首项范数和 \(\gamma\) 的内容均为单位。Hasse 界给出的点数大于 \(4\)，足以避开 \(\gamma\) 的至多两个根纤维。两实处的首项均为正。 [Fisher 定理 3.1 与好素数删项条件](https://doi.org/10.1007/s40993-022-00376-z)

非零交替配对使 \(\operatorname{Sel}_2(E/K)\) 的根空间维数至多 \(3\)，而 \(E(K)/2E(K)\) 包含在根空间内，故秩至多 \(2\)。下方两个严格四次式恒等式实现了平方类 \(3,-6\)。它们与扭点类 \(-42\) 独立，故秩至少 \(2\)。配对又给出两个独立的 \(\Sha[2]\) 类，因此 \(\#\operatorname{Sel}_2(E/K)=32\)，并得到上述 \(\Sha[2]\) 结论，无须假定 \(\Sha\) 有限。

实际有理点的两张平方类表也随之确定：
\[
\operatorname{im}\alpha_E=\langle 3,-6,-42\rangle,\qquad
\operatorname{im}\alpha_{E'}=\{1,222\}.
\]
例如 \(E\) 侧的 \(2\) 和 \(E'\) 侧的 \(6\) 都通过每一处局部检验，但相应四次式没有 \(K\) 点。对 \(B\) 而言，上一轮只分类了已知的一条有理方向。秩二说明还有一个方向需要处理，因此平凡扭曲的全局分类仍未完成。


Reproduce all explicit local Hilbert symbols and the independent lower-bound classes with `python rank2_replay.py`. The arithmetic certificate applies [Fisher's theorem 3.1](https://doi.org/10.1007/s40993-022-00376-z). This result does not classify the curve's rational points or yield a new H91 Pell integer.
