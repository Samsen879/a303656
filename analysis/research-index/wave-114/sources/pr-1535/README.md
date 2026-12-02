得到一个**有效的双点间隙**。固定 \(h=17\)，令 \(\ell=2(R+Mk)\)。在
\[
|\log r-\ell|\le2\cdot10^7
\]
内，若两个不同的候选都通过实际整数平方测试，且 \(\ell_1\le\ell_2\)，则必有
\[
\boxed{\ell_2>\tfrac75\ell_1.}
\]
这覆盖 \(r=457^{1+2107710m}\) 中取最接近 \(\exp(\ell)\) 的乘子，也说明同一冻结指数在此范围内至多有一个乘子见证。证明不需要知道例外子空间的个数或系数。**单个孤立例外仍未排除。**

### 457 处的 \(r^2\) 节省是尖锐的

在实际 Pell 方程 \(Y^2-250Z^2=1\) 上，若 \(100Z^2+18\equiv0\bmod457\)，则 \(Y^2\equiv-44\bmod457\)。但 \(-44\) 是模 457 的非平方。因此当 \(r=457^a\)、\(a>0\) 时，原整数平方测试
\[
c^2+4=r^2\bigl[17(100Z^2+18)+11\cdot17^2r^2\bigr]
\]
强制 \(v_{457}(c^2+4)=2a\)。令 \(\tau^2=-4\) 且 \(\tau\equiv c\bmod457\)，则另一因子是单位，故
\[
\boxed{v_{457}(c-\tau)=2a.}
\]
所以四坐标证明中的固定形式 \(x_3-\tau x_4\) 本身不能再提供更强的 457 进节省。原轨道 \(k=0,1\) 上，括号的首项模 457 分别为 \(231,143\)，均为单位。

### 有效间隙的证明

记 \(b=\log\beta\)，\(\alpha=\sqrt{250}\)，\(\lambda=10\sqrt{17}\)，并取 \(c_i>0\)。将第 \(i\) 个假定见证的三个整数坐标写为
\[
(u_i,v_i,w_i)=(r_iZ_i,r_iY_i,c_i)
=(u_i,\alpha u_i+e_i,\lambda u_i+f_i).
\]
Pell 等式给出 \(e_i=r_i e^{-b\ell_i}\)。由整数平方测试有 \(0<f_i<210r_i^3/Z_i\)。再用 \(e^{b\ell_i}/64<Z_i<e^{b\ell_i}\)，得到
\[
u_i<r_i e^{b\ell_i},\qquad f_i<20000r_i^3e^{-b\ell_i}.
\]

令 \(J_{ab}\) 为两行整数坐标的三个 \(2\times2\) 子式。代数整数
\[
L=J_{23}-\alpha J_{13}+\lambda J_{12}=e_1f_2-f_1e_2
\]
的一个实共轭很小。设 \(|\log r_i-\ell_i|\le W\) 且 \(\ell_1\le\ell_2\)。代入上述估计即得
\[
\begin{aligned}
|L|&\le 40000e^{4W+(1-b)\ell_1+(3-b)\ell_2},\\
\max|J_{ab}|&\le10^6e^{4W+(3-b)\ell_1+(1+b)\ell_2}.
\end{aligned}
\]
在 \(\mathbb Q(\sqrt{10},\sqrt{17})\) 中，其余三个共轭各小于 \(70\max|J_{ab}|\)。于是
\[
|N(L)|<\exp\!\left(100+16W+(10-4b)\ell_1+(6+2b)\ell_2\right).
\]
若 \(\ell_2\le7\ell_1/5\)，则 \(b>18\) 使最后两项之和小于 \(-16\ell_1/5\)。取 \(W=2\cdot10^7\) 时，原冻结起点已经满足 \(\ell_1\ge2R>6W+100\)。整数范数遂强制 \(L=0\)。由 \(1,\alpha,\lambda\) 的有理线性独立性，三个子式全为零。

两行成比例时，\(Y_1/Z_1=Y_2/Z_2\)。由于 \(Y/Z=\sqrt{250+Z^{-2}}\) 在正 \(Z\) 上严格下降，必有同一个冻结指数。此时 \(c_1/r_1=c_2/r_2\)，而
\[
c^2/r^2=100hZ^2+11h^2r^2+18h-4/r^2
\]
随 \(r>0\) 严格增加，所以乘子也相同。这就证明了间隙。它约束任何例外序列的增长率，但没有给出首个例外或最后一个例外的位置。

### 复验

我复跑了原验证器，得到 `PASS: 9 integer identities +47 coprime negative blocks`，首 48 门也通过。实际 \(e=73\) 仍为 \(2t+73\equiv4259\cdot4017\bmod4259^2\)。以下脚本以两份钉住的源验证器为输入，复核原控制、尖锐尾部及间隙中的数值常数。没有枚举冻结指数或巨大乘子。第十个 \(+25\) 整数见证仍未得到。 [固定 9+47 验证器](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) · [固定首 48 门验证器](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f8859d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py)

运行 `python3 -I -B check.py verify_nine.py verify.py`。

See `check.py`.

Root independently replayed both pinned verifiers, both Pell controls and all numerical gap bounds. The result limits the spacing between actual distinct square-test candidates, not the existence of a single isolated one.
