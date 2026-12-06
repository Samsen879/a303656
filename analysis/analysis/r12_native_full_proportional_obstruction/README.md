# Exclude the full proportional aligned native Y-affine branch

**\(M\propto D\) 已全部排除，包括实不可约的 \(D\)。** 新证明在 \(v=0\) 取得一条平方恒等式，再用横向最高次项处理剩余低秩情况。它不需要 \(D\) 分裂，也不需要选择两个超平面的相位。

### 完整证明

沿用齐次 \(Y\)-仿射记号 \(F_i=yQ_i+A_i\)，其中 \(Q_1=Q_2=vB,\ Q_0=vC\)，\(B,C\) 为复线性式，\(B\) 不与其共轭相伴。设
\[
h_1=u^2+z^2,\quad h_2=v^2+w^2,\quad r=h_2-h_1,\quad
D=N(B)-N(C),\quad R=v^2D.
\]
假设 \([x^2]D>0\)，且两条原标签恒等式
\[
N(F_i)-N(F_0)=v^2D(y^2+x^2-h_i)
\]
成立。令 \(A=(A_1+A_2)/2\)。在所问分支，早行差为 \(A_1-A_2=iB\kappa D\)，其中 \(\kappa\ne0\) 为实常数。因此
\[
2\kappa\Im(\bar B A)=v^2r.
\]

**实核迫使 \(v\) 进入 \(B\) 的实线性张成。** 在 \(\Re B=\Im B=0\) 的实公共核上，\(v^2r\) 恒为零。因 \([x^2]D>0\)，\(B\) 含 \(x\)，该核向早变量的投影是三维的。签名 \((2,2)\) 的 \(r\) 不可能在三维子空间上恒为零，故 \(v\) 在该核上恒为零。转相后可写
\[
B=b+i\alpha v,\quad \alpha\ne0,\quad
A=BK-\theta vr,\qquad \theta=(2\kappa\alpha)^{-1},
\]
其中 \(b\) 是含 \(x\) 的实线性式，\(K\) 为实二次式。最后一个等式直接来自 \(b\Im A-\alpha v\Re A=v^2r/(2\kappa)\)。模 \(v\) 得 \(v\mid\Im A\)，再取 \(K=\Im A/(\alpha v)\)。

**\(v=0\) 的平方恒等式。** 用下标 \(*\) 表示取 \(v=0\)，并写 \(C_*=c+id\)、\(D_*=b_*^2-c^2-d^2\)。在该截面，锚行与早行等范数，所以
\[
N(A_{0,*})=b_*^2\bigl(K_*^2+\kappa^2D_*^2/4\bigr).
\]
令 \(b_*=0\)，实、虚部平方和为零，故 \(b_*\mid A_{0,*}\)。写 \(A_{0,*}=b_*Z\)。共同实投影给 \(\Re(\bar C_*Z)=b_*K_*\)。令 \(J=\Im(\bar C_*Z)\)，则
\[
\boxed{J^2+D_*K_*^2=\frac{\kappa^2}{4}(c^2+d^2)D_*^2.}
\]

- 若 \(\operatorname{span}(b_*,c,d)\) 维数为三，\(D_*\) 秩三。若维数为二，\(D_*\) 在 \(x\) 轴上为正，在 \(b_*=0\) 的某方向上为负，故秩二且有两个不同实因子。两种情形的 \(D_*\) 都无重因子。方框式先给 \(D_*\mid J\)，再给 \(D_*\mid K_*\)。写 \(K_*=\lambda D_*\)，便有
  \[
  (J/D_*)^2=(\kappa^2/4+\lambda^2)(c^2+d^2)-\lambda^2 b_*^2.
  \]
  三维情形的右侧至少秩二，矛盾。二维情形则已得到 \(K_*=\lambda D_*\)。
- 若维数为一，写 \(c^2+d^2=\rho b_*^2\)，其中 \(0\le\rho<1\)，严格不等式来自 \([x^2]D>0\)。方框式先给 \(b_*\mid J\)，再化为
  \[
  (J/b_*)^2+(1-\rho)K_*^2
  =\frac{\kappa^2}{4}\rho(1-\rho)^2 b_*^4.
  \]
  两次令 \(b_*=0\) 并约去共同平方，得 \(b_*^2\mid K_*\)。这也覆盖 \(C_*=0\)。

**低秩横向最高层给出矛盾。** 剩余情况下，取基坐标为 \(v\) 加上 \(\operatorname{span}(b_*,c,d)\) 的一组线性坐标，并补齐横向坐标。横向空间至少二维，包含在 \(v=0,\ b_*=0\) 中，并单射投影到 \((u,z,w)\)。所以 \(r\) 的横向二次层 \(r_\perp\) 非零，因为 \(w^2-u^2-z^2\) 的全零子空间至多一维。

上面的 \(v=0\) 结论说明 \(K\) 的横向次数至多一。于是 \(A_1,A_2\) 的横向二次层均为 \(-\theta v r_\perp\)。记锚行的横向二次层为 \(E\)。原范数差的横向次数至多二，比较最高层得 \(N(E)=\theta^2v^2r_\perp^2\)。比较共同实投影的二次层又得
\[
\Re(\bar C E)=-\theta vb r_\perp.
\]
取 \(v\ne0,\ r_\perp\ne0\) 的实点，平方并用 Cauchy 不等式，必有 \(b^2\le N(C)\)。但在 \(v=0\) 的 \(x\) 轴上可取 \(b^2>N(C)\)，由 \([x^2]D>0\) 保证。稍微改变基坐标以取 \(v\ne0\)，严格不等式仍成立，矛盾。

### 实不可约整数反控

取 \(P=x^2+8v^2-u^2\)，设
\[
B=6(x+3iv),\qquad C=6(u+iv),\qquad
A_{1,2}=-vr\pm iBP/2.
\]
这里 \(D=36P\) 秩三且实不可约，\(M=P=D/36\)。两条**完整早行**已满足其范数差 \(Rr\)，共同实投影也能由整数式 \(A_0=-ixr\) 达到。定理排除任意锚行补全。以下复验已运行通过。



Replay: `python3 -I -B verify.py`. The argument extends and simplifies #1240 without requiring the quotient D to split. The M = vℓ and real-up-to-phase B branches remain open.
