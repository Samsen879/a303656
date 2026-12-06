# Exclude irreducible common real pole strata with the native rank pencil

**原生共同实二次极点的一整个分支已排除。** 对公分母 \(cY_0^2\)、分子总次数至多三、系数绝对值至多 \(2^{18000}\) 的公式，若三组极点共享一个不可约实二次因子，余下是非实一次因子，且该二次因子不整除余因子范数，则原 \(H,h_1,h_2\) 的两条差式不能同时成立。排除发生在形式恒等式层，因而覆盖要求六标记的普通高度整数解。

### 共同实因子判据

记 \(Y=Y_0\)，把三个高斯分子写成
\[
F_i=RL_i+YB_i+Y^2C_i+Y^3D_i,
\]
其中 \(R\in\mathbb Q[\mathbf x]\) 不可约、次数为二，\(L_i\) 为非实一次式，且 \(\gcd(L_i,\bar L_i)=1\)。这里 \(\mathbf x\) 是除 \(Y\) 外的五个形式变量。共同极点范数给出 \(L_i\bar L_i=L_0\bar L_0\)，所以各组经常数旋转及必要的共轭后，可统一取 \(L_i=L\)。这些变换只用于形式范数等式。

模 \(Y^4\) 的范数一致性，在 \(Y\) 层给出
\[
B_i=B_0+iM_iL,\qquad M_i\text{ 为实仿射式}.
\]
令 \(T=\Im(\bar L B_0)\)，\(N_L=L\bar L\)。比较 \(Y^2\) 层并模 \(R\) 约化，得到
\[
M_i(2T+M_iN_L)\equiv0\pmod R.
\]

- **若有非零 \(M_i\)**，由于 \(R\) 不可约且 \(R\nmid N_L\)，所有非零 \(M_i\) 必相同。因此三个 \(B_i\) 至多取两个值，必有一对相同。对这一对继续比较 \(Y^2,Y^3\) 层，先得 \(\Delta C=itL\)，再得
  \[
  R\Re(\bar L\Delta D)+t\,\Im(\bar L B_i)=0.
  \]
  两组的 \(\Im(\bar L B_i)\bmod R\) 分别为 \(\pm M_iN_L/2\)，均非零。故 \(t=0\)，也有 \(\Delta D=0\)。两个完整分子相同，与它们对应不同标签矛盾。
- **若所有 \(M_i=0\)**，比较同样两层可得
  \[
  F_i=F_0+t_i(iY^2L+Y^3D_*),
  \]
  其中 \(D_*\) 是同一个高斯常数。这里用到 \(L,\bar L\) 不相伴，所以映射 \(\delta\mapsto\Re(\bar L\delta)\) 在高斯常数上单射。取 \(Y^4\) 层的最高二次项，消去公共交叉项后，
  \[
  t_2q_1-t_1q_2
  \]
  必为 \(|L|^2\) 的齐次二次项的常数倍，秩至多 \(2\)。但原生 \(q_1=X_0^2-X_1^2-Y_1^2\)、\(q_2=X_0^2-X_2^2-Y_2^2\) 的每个非零线性组合秩至少为 \(3\)。其对角线正比于 \((t_2-t_1,-t_2,-t_2,t_1,t_1)\)。矛盾。

同一层比较还排除**共同不可约实三次极点**：对齐后写首层为 \(R+Y(U+iV_i)\)。\(Y^2\) 层迫使 \(V_i=\pm V_0\)，共轭可统一符号。若 \(V_0\ne0\)，\(Y^3\) 层迫使二次层一致，最终两条差式在 \(Y=0\) 处都正比于同一个 \(V_0\)。若 \(V_0=0\)，首个差式的二次项是两个一次式平方之差。两种情况均与原生秩数据冲突。


## Replay

Run `python3 -I -S -B replay.py`. The checker verifies sparse monomial separation, the four exact rank-pencil cases, and a genuinely smaller integer boundary with a common real factor. Other repeated, reducible and hyperplane-degenerate strata remain open.
