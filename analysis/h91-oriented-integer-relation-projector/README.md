# H91: same-root relation lattice and integer orientation projector

Two actual d-torsion units on one matched root, followed by a rank-four integer projection that tests only the original orientation. The included controls independently reconstruct all 89 native prime factors, the native lattice bases on the auxiliary phase, two original-direction hits, and two wrong-direction terms. The original all-top inventory and H_B remain unknown. Antecedents #2541 and #2542.



沿用原相位下的 \(w=w_i\)、伴随单位 \(b=B_i\)，令 \(G=G_0^9\)、\(\gamma=s_i h_a/9\)。在可能的全顶素幂 \(p^k\) 上，\(G\) 有精确阶 \(d\)。写
\[
w=G^u,\qquad b=G^v,\qquad
\Lambda=\{R\in\mathbb Z^3:R\cdot(u,v,1)\equiv0\bmod d\}.
\]
前一轮的同根等式 \(x^{h_a}=b/w^{c_a}\)、\(y^{h_a}=G^\gamma w^{11}/b\) 给出两个精确库存条件：
\[
v-c_a u\ne0,\qquad \gamma+11u-v\ne0\pmod q
\quad(q\mid d).
\]
所有单位都是 \(d\) 阶单位，模 \(p\) 的关系唯一提升到原共同深度。

格 \(\Lambda\) 的指数是 \(d\)。取其最短非零向量 \(A\)，再在垂直于 \(A\) 的投影格中取最短非零向量并提升为 \(B\)。两者可扩充为 \(\Lambda\) 的一组基，且
\[
\|A\|_2\le\sqrt3\,d^{1/3},\qquad
\|B\|_2<2\sqrt d,\qquad
\|A\times B\|_2<2d^{2/3}.
\]
第一界来自立方盒抽屉原理；后两界来自投影格面积 \(d/\|A\|_2\)，并将提升向量沿 \(A\) 的分量减至至多 \(\|A\|_2/2\)。

设 \(C=A\times B\)，\(\delta=\gcd(C_1,C_2,C_3)\)。基的行列式给出 \(\delta\mid d\)。每个 \(q\mid d/\delta\) 上，关系对秩为二，且
\[
(u,v,1)=C/C_3\pmod q .
\]
这恢复了两个**实际**单位在阶 \(d/\delta\) 上的投影，并保留原精度。因为 \(d/\delta>d^{1/3}/2\)，而字面库存最大的 22 个素数的乘积 \(P_{22}\) 满足 \((2P_{22})^3<d\)，故至少恢复 23 个库存坐标。

### 哪些候选还需要算术信息

对任何给定关系对，下面是精确的阶模型检验，包含“关系对能扩充为基”这一条件。

- 在 \(q\mid d/\delta\) 处，只接受 \(C_3\) 和代入后的两个库存表达式全非零的唯一坐标。
- 在 \(q\mid\delta\) 处，两行恰为秩一。在图表第三坐标为 1 中，它们必须给出一条真实直线，且该线不能是任一库存禁线。删去它与两条禁线的交点，再删去与 \(C/\delta\) 成比例的点（若该点存在）。恰剩 \(q\) 减去不同删点数个补全，至少 \(q-3\) 个。

最后一项保证关系对在所构造的格中是原始的。整数平面 \(\ker((C/\delta)\cdot-)\) 中，\(A,B\) 生成的子格指数恰为 \(\delta\)。要使这对向量在关系格中能扩充为基，每个 \(q\mid\delta\) 上，相位泛函必须在该平面上非零。这恰好排除与 \(C/\delta\) 成比例的记录。其余补全可由 CRT 组合；它们仍需通过固定 Pell 和谱根的**同一嵌入**检验。

这个算术检验可写成一个明确的联合范数。对行 \(R=(r,z,t)\)，设 \(M_R=w^r b^zG^t\)，以固定 Pell、谱单位的原指数式求值。对通过上述 CRT 检验的短关系对，可用
\[
\operatorname{cont}_{X,Y}\operatorname{Nm}\!\bigl((M_A-1)X+(M_B-1)Y\bigr)
\]
作为联合算术模数。真实命中时，同一嵌入中的一个线性因子同时携带两条关系的共同深度。所有合格短对所得模数与物理行的 gcd 取最小公倍数，可覆盖整个实际块。每个联合模数的位长有 \(O(d^{1/3})\) 上界，但短盒仍允许 \(O(d^{5/2})\) 对。尚未得到这些联合模数的全局单位证书。**需要的新输入是对同一嵌入中两条实际混合单位等式的排除，或比上述阶数据更强的真实算术关系。**


## Oriented projector


令 \(R=\mathbb Z[T]/(T^2+356T+49284)\)，沿用原私有谱掩码 \(I\)。在粗匹配深度 \(p^k\) 上，\(I\) 在实际 \(5^a\) 角色的迹根上为 1，在互补迹根上为 0。记
\[
G_0=\lambda^{1152},\qquad (u_0,u_1,u_2)=(G_0,x,y),\qquad
\omega=(\beta^E)^{3d},\quad \eta=\omega-\omega^{-1}.
\]
原方向满足 \(x^{3d}=y^{3d}=\omega\)，而字面指数给出 \(\omega=G_0^{6d}\) 和 \(\eta^2=-3\) 于模 \(p^k\)。

令 \(T_j\) 为 \(u_j\) 的迹，在 \(R\) 中计算
\[
J_j=D_{k_j+1}(T_j)-D_{k_j-1}(T_j),
\qquad (k_0,k_1,k_2)=(6d,3d,3d).
\]
在选定迹根上，\(J_j=\eta(u_j-u_j^{-1})\)。所以在秩四环 \(R[Z]/(Z^2+3)\) 中，\(3T_j-ZJ_j\) 在 \(Z=\eta\) 处等于 \(6u_j\)，在 \(Z=-\eta\) 处等于 \(6u_j^{-1}\)。这一步将三个倒数方向锁在同一个原点选择上。

对关系行 \(A=(r,z,t)\)，令
\[
(e_0,e_1,e_2)=\big(9t-s_i(r+c_az),\ r+11z,\ r+c_az\big)
\]
并取
\[
P_A=\prod_j(3T_j-\operatorname{sgn}(e_j)ZJ_j)^{|e_j|},
\qquad B_A=\operatorname{Tr}_{R/\mathbb Z}\!\bigl(I[Z]P_A\bigr).
\]
其中 \([Z]\) 取模 \(Z^2+3\) 后的线性系数。若 \(M_A=w^rb^z(G_0^9)^t\) 是原方向的字，则在所选根上该系数等于
\[
6^{\sum|e_j|}\frac{M_A-M_A^{-1}}{2\eta}.
\]
\(M_A\) 模 \(p\) 有奇阶，因此 \(M_A+1\) 是单位。于是对每个 \(\ell\le k\)，\(p^\ell\mid B_A\) 当且仅当原嵌入中的 \(M_A=1\bmod p^\ell\)。**给定关系对 \(A,B\)，相应真实子块的精确标量就是 \(\gcd(\Delta_{a,i},B_A,B_B)\)。** 共享迹与偏斜读数后，每行只需固定秩的二进制幂运算。该化简尚未求值全局 gcd。


Run `python3 -I -B check.py`. The original orientation is checked modulo the actual comparison prime; no p² or all-top membership assertion relies on this finite fixture.
