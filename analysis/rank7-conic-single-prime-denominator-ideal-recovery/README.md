**可以把任意全局域点的分母压到一个辅助素数。** 对原方程 \(x^2+y^2=t-\beta\)，若它有解，则存在解 \(x=X/q,\ y=Y/q\)，其中 \(X,Y\in\mathcal O_E\)，\(q\equiv1\pmod4\) 是一个奇素数。对给定的 \(q\) 和一个次数一素理想，整数分子还必须落在一个指数为 \(q^{53}\) 的显式格里。原 \(C\) 仍为 **UNKNOWN**，因为尚未找到这个格里的全局范数点。

### 单素数分母与整数格

记
\[
G(Y)=Y^{27}-Y^{20}+A,\quad A=3^{540}-3^{113}+7986363,\quad
t=5^{10},\quad u=t-\beta,\quad E=\mathbb Q(\beta),\quad L=E(i).
\]
横线表示 \(L/E\) 的共轭。若 \(z=x+iy\) 满足 \(z\bar z=u\)，则其主理想可写成
\[
(z)=J\,\mathfrak a/\overline{\mathfrak a},\qquad
J\text{ 整},\quad J\bar J=(u)\mathcal O_L.
\]
证明是在每个分裂处把两侧赋值的和固定为 \(v(u)\)，先分配非负的部分给 \(J\)，再把超出部分放进 \(\mathfrak a/\overline{\mathfrak a}\)。非分裂处的赋值已非负，无需修正。本题在 \(2\) 的 \(u\) 是单位，故可令 \(\mathfrak a\) 与 \(2\) 互素。

在 \(\mathfrak a\) 的指定射线类中，取一个绝对次数一的素理想 \(\mathfrak p\)，并避开 \(2G(t)\operatorname{disc}(G)\) 的素因子。这样的素理想有无穷多个。射线类域和切博塔廖夫定理给出正密度，而绝对次数大于一的素理想在 Dirichlet 密度中贡献为零。写 \((w)=\mathfrak p/\mathfrak a\)，则
\[
z'=z\,w/\bar w,\qquad (z')=J\mathfrak p/\bar{\mathfrak p},
\qquad z'\bar z'=u.
\]
由于 \(\mathcal O_L/\mathfrak p=\mathbb F_q\) 含有 \(i\) 的像，\(q\equiv1\pmod4\)。\(qz'\) 整，其实部和虚部在奇素数处也整。在 \(2\) 使用已验证的单位范数整性，得到 \(X,Y\in\mathcal O_E\)。若起始全局点已有指定的二进精度，可提高射线模数使 \(w/\bar w\) 足够接近 \(1\)，从而保持该精度及原四个尖锐掩码中的对应一对。 [Artin 互反律](https://doi.org/10.1007/BF02952531) · [切博塔廖夫定理原文](https://doi.org/10.1007/BF01206606)

对固定 \(q\)，用 \(\beta\equiv r,\ i\equiv\iota\bmod\mathfrak p\) 标记所选分量，并令
\[
e_r(Y)=\frac{G(Y)/(Y-r)}{G'(r)}\pmod q.
\]
它是次数一分量的幂等元。由于 \(qz'\) 在模 \(q\) 下只在 \(\bar{\mathfrak p}\) 分量非零，其分子必满足
\[
X\equiv a e_r,\qquad Y\equiv \iota a e_r\pmod q,
\qquad a\in\mathbb F_q^\times.
\]
这是一条一维线在秩 54 整数格中的原像，故格指数为 \(q^{53}\)。再用 \(r,\iota\) 的 Hensel 提升 \(r_2,\iota_2\)，还须有 \(X(r_2)+\iota_2Y(r_2)\equiv0\bmod q^2\)。全局验收式仍是精确等式 \(X^2+Y^2=q^2u\)。

### 更小的充分输入及其缺口

判定原 \(C\) 实际只需上述一个**整理想** \(J\)，无需先求出其相对范数生成元。若给出整数理想基，并验证 \(J\bar J=(u)\mathcal O_L\)，则可直接收缩到高斯整数：
\[
I=J\cap\mathbb Z[i],\qquad [\mathbb Z[i]:I]=G(t)=441\cdot39929\,C.
\]
因为 \(\gcd(G(t),G'(t))=1\)，每个 \(p\mid G(t)\) 只有已知的次数一分量对 \((u)\) 有贡献，故自然映射给出 \(\mathcal O_L/(u)\simeq(\mathbb Z/G(t))[i]\)。这使收缩保留指数。取 \(I\) 的高斯生成元，再消掉已知范数 \(441\cdot39929\)，即可恢复 \(C\) 的整数坐标。

这个充分输入仍缺失。给定一个 \(J\) 后，若目标是求相对范数点，则可以对有限理想类代表 \(\mathfrak a\) 测试 \(J\mathfrak a/\overline{\mathfrak a}\) 是否主理想。若其生成元为 \(z_0\)，再测试单位 \(u/(z_0\bar z_0)\) 是否在单位范数像中。该测试可在 \(\mathcal O_E^\times/(\mathcal O_E^\times)^2\) 中进行，因为单位范数像包含所有单位平方。**主理想条件本身不足以验收一个域点。**

### 字面复验

原多项式在 \(q=17\) 上有简单根 \(r=5\)；模 \(17^2\) 提升为 \(39\)，\(\iota=4\) 提升为 \(38\)。下方代码验证原 \(u\) 的格约束及模 \(17^3\) 的范数关系。它只验证这个指定格的局部接口，未认定 \(17\) 属于所需射线类。三次域控制则给出真正的全局单素数分母点。

See `verify.py`.

复验通过，字面输出为 `3796 2928 2`。本轮缩小了分母形状，并给出可直接恢复原整数坐标的理想基证书接口。尚未取得原 \(C\) 的该理想基、全局域点或奇赋值惯性素因子。

Independent root replay checked literal polynomial, fixed q=17 local interface and the global cubic control. A supporting auxiliary prime exists only conditional on a global solution; q=17 is not certified as a global solution denominator.
