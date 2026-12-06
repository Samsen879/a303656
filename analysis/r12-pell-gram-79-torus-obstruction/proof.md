**得到一个逐点障碍：第十项的整数矩阵若存在，在实数域必须有两条特征线，在 \(\mathbb Q_{79}\) 却不能有任何特征线。** 原 Pell 乘法矩阵在 \(\mathbb Q_{79}\) 分裂。于是，整个由原 Pell 矩阵生成的有理代数，以及它的任意有理共轭，都不能产生第十项的矩阵。这个结论允许系数和换基随冻结指数变化，也覆盖两种位移奇偶及两个行列式符号。

### 行列式为 4 的精确下降

保留 \(A=1+30U^2,\ B=5A-4\)，令 \(S=5A-2\)。[#649 的窄扇区](https://github.com/Samsen879/a303656/pull/649/files) 中的整数点 \(K+iJ\) 给出
\[
G=\begin{pmatrix}S-K&J\\J&S+K\end{pmatrix},
\qquad \det G=4,\qquad \operatorname{tr}G=2S .
\]
\(G\) 正定。用行列式为 1 的整数剪切和交换，将其化成 \(\begin{pmatrix}a&b\\b&c\end{pmatrix}\)，满足 \(2|b|\le a\le c\)。每次交换前先把 \(|b|\) 降至 \(a/2\)，若再交换，首对角元严格下降。终点由 \(4=ac-b^2\ge3a^2/4\) 决定，只有
\[
\operatorname{diag}(2,2)\quad\text{或}\quad\operatorname{diag}(1,4).
\]
第一种对应偶数 \(S-K\)，第二种对应奇数 \(S-K\)。

还原换基后，分别得到 \(G=2L^{\mathsf T}L\) 或 \(G=L^{\mathsf T}L\)。两种情况统一为
\[
L\in M_2(\mathbb Z),\qquad |\det L|=\delta\in\{1,2\},
\qquad \|L\|_F^2=\delta S .
\]
这是双范数存在的充要证书。为看反向，先翻一行使 \(\det L=\delta>0\)。写 \(L=\begin{pmatrix}a&b\\c&d\end{pmatrix}\)，则
\[
(a+d)^2+(b-c)^2=5\delta A,\qquad
(a-d)^2+(b+c)^2=\delta B .
\]
若 \(\delta=2\)，两个高斯整数分别除以 \(1+i\)。再在第一项除去 \(1+2i\) 或 \(1-2i\)，便得到范数为 \(A,B\) 的完整整数坐标。下降只处理给定的 \(G\)，它不保持迹 \(2S\)，所以不能把一个冻结指数降成另一个。

### 原 Pell 代数为何逐点失败

原冻结轨道满足 \(U\equiv34\bmod79\)，故 \(79\mid A\)，且 \(A\equiv1\bmod5\)。令 \(\tau=a+d,\ \nu=b-c\)。

- **\(\det L=+\delta\)** 时，\(\tau^2+\nu^2=5\delta A\)。79 惰性迫使 \(\tau,\nu\equiv0\bmod79\)。判别式 \(\tau^2-4\delta\equiv-4\delta\bmod79\) 是非剩余，因为 \(-1,-2\) 都是非剩余。又因为 \(v_5(5\delta A)=1\)，\(\tau=0\) 会使 \(5\delta A\) 成为平方，故 \(|\tau|\ge79\)。所以实判别式为正。
- **\(\det L=-\delta\)** 时，\(\tau^2+\nu^2=\delta B\equiv-4\delta\bmod79\)，该右端为非剩余，所以 \(\tau,\nu\not\equiv0\bmod79\)。判别式 \(\tau^2+4\delta\equiv-\nu^2\bmod79\) 仍是非剩余，且实判别式为正。

原 Pell 乘法矩阵由 \(T=\begin{pmatrix}0&250\\1&0\end{pmatrix}\) 生成。因为 \(31^2\equiv250\bmod79\)，\(T\) 在 \(\mathbb Q_{79}\) 有两条不同的特征线。故对**每个**原冻结指数、任意有理 \(u,v\) 和任意可逆有理 \(P\)，矩阵 \(P(uI+vT)P^{-1}\) 都不能满足上述整数证书。只保持其中一条 79 进特征线的构造也被排除。若交换两条线，矩阵的迹为零，同样被上述条件排除。

这给出一个可迁移的选域条件：任何能承载证书的固定二次域必须是实二次域，并在 79 处惰性。取不同域或真正混合原 Pell 特征线的构造仍未排除。

### 复验

同系数的轨道外正控 \(U=21680\) 保留 \(v_{79}(A)=2\)，两个标准形均恢复出完整坐标。例如 \(\delta=2\) 的矩阵给出
\[
9AB=88052981853^2+34553945880^2.
\]
这个 \(U\) 不满足 \(1+2250U^2=\square\)。原冻结反控 \(k=18160658398237794025414\) 的既有惰性奇赋值仍成立。The attached replay checks both Gram normal forms, both determinant signs, and the exact off-orbit norm. No tenth frozen positive is shown.
