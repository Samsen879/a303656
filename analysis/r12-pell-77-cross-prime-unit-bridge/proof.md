**\(\mathbb Q(\sqrt{77})\) 也可逐点排除，涵盖所有原冻结指数和所有有理嵌入。** 79 处的单位阶迫使单位指数 \(n\equiv2\bmod4\)。原轨道已保护的素数 31 随即使这些指数对应的 Frobenius 范数差成为非平方。此排除无需分解 \(A,B\)，也无需新增素数扫描。

### 单位迹与整数坐标的精确桥

保留原冻结轨道的 \(A=1+30U^2,\ B=5A-4\)。在 \(\mathbb Q(\sqrt{77})\) 中，\(2\) 惰性，故整数域元素不能有范数 \(\pm2\)。范数 \(-1\) 也不可能，因为 \(t^2-77z^2=-4\) 模 7 无解。因此 #653 的四种行列式只剩 \(+1\)。范数一单位由 \(\varepsilon=(9+\sqrt{77})/2\) 和符号生成；这是最小的大于 1 的范数一单位，因为 \(\varepsilon\) 的正根系数已取最小整数值。设
\[
\tau_n=\varepsilon^n+\varepsilon^{-n},\qquad
\xi_n=(\varepsilon^n-\varepsilon^{-n})/\sqrt{77},\qquad n\ge1 .
\]

- **允许选择嵌入。** 对给定 \((k,n)\)，存在迹为 \(\tau_n\) 的整数证书，当且仅当
  \[
  5A-\tau_n^2=\nu^2,\qquad B=x^2+y^2
  \]
  有整数解。两边相应的平方和均为奇数，可以交换 \(x,y\) 使 \(x\equiv\tau_n,\ y\equiv\nu\bmod2\)。随后
  \[
  L=\tfrac12\begin{pmatrix}\tau_n+x&y+\nu\\y-\nu&\tau_n-x\end{pmatrix}
  \]
  是整数矩阵，行列式为 1，Frobenius 范数平方为 \(5A-2\)。其特征判别式为 \(77\xi_n^2\)，因此确实复原该域的嵌入。
- **给定嵌入。** 若 \(\sqrt{77}\) 的像已固定为 \(T=\begin{pmatrix}u&v\\w&-u\end{pmatrix}\)，\(T^2=77I\)，候选矩阵只能是 \((\tau_n I\pm\xi_nT)/2\)，另可取整体负号。此时须检验该矩阵的整数性以及精确等式
  \[
  B=\xi_n^2\left(u^2+\frac{(v+w)^2}{4}\right).
  \]
  这个等式来自矩阵的反迹与非对角和。它保留了预先指定换基所施加的额外约束。

### 79 与 31 的单位阶冲突

原冻结轨道上 \(79\mid A\)。若 \(\nu^2+\tau_n^2=5A\)，则 \(-1\) 在 79 处非剩余迫使 \(\tau_n\equiv0\bmod79\)。计算得 \(\varepsilon^4=-1\bmod79\)，故 \(\varepsilon\) 的阶为 8。迹为零等价于 \(\varepsilon^{2n}=-1\)，所以 \(n\equiv2\bmod4\)。

另一方面，\(\varepsilon^{16}=-1\bmod31\)，故其阶为 32。对每个 \(n\equiv2\bmod4\)，\(\varepsilon^{4n}\) 恰为 4 阶，其迹为零。连续两次使用 \(\tau_{2n}=\tau_n^2-2\)，得到
\[
(\tau_n^2-2)^2\equiv2\bmod31,\qquad
\tau_n^2\equiv10\ \text{或}\ 25\bmod31 .
\]
原保护条件 \(31\mid U\) 给出 \(A\equiv1\bmod31\)。于是 \(5A-\tau_n^2\) 只能为 \(26\) 或 \(11\bmod31\)，两者均为非剩余。这一步与换基无关，且在检查互补范数 \(B\) 之前就已排除候选。

在 [#658 的原生对照](https://github.com/Samsen879/a303656/pull/658/files) \(k=18160658398237794025414\) 上，迹 \(79\) 确实通过原先列出的 \(2,3,5,11,79\) 条件，但在 31 处有 \(5A-79^2\equiv26\)。轨道外的正控 \(A=79^2\) 仍能按上述公式恢复 \(\begin{pmatrix}127&91\\-67&-48\end{pmatrix}\) 和 \(9AB=41475^2+5688^2\)，因为该点没有冻结轨道的 \(A\equiv1\bmod31\) 条件。

Run `python replay.py` for the independent finite order, frozen trace, and ambient coordinate controls.
