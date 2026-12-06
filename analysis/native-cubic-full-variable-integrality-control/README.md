# Full-variable positive cubic control obstructed by native integrality

Continuation of [#1179](https://github.com/Samsen879/a303656/pull/1179) and [#1182](https://github.com/Samsen879/a303656/pull/1182). The construction satisfies the full native-label polynomial identities with Gaussian integral coefficients and a real ordinary-height target, but neither its scalar denominator condition nor its target is integral. It is not an integer counterexample. Here x>u>v>w>z, Y>16x, and xv>16u². Thus 0<q,p<9u² and |r|<4u². For the displayed F₀ the real part normalized by xvY is below 9/16 + 1/64, and the imaginary part below 9/256. Squaring and dividing by 16 yields the stated height bound. These estimates apply to the literal powers, not the polynomial identities themselves.

**\(v^2\mid D\) 边界上有一组全变量、整数系数的严格正号恒等式。** 它保留原来的三个标签，原生实目标也落在 \(H<n<2H\)。但模 \(5\) 排除整数 \(c\)，模 \(3\) 独立排除整数目标。这给出了一个明确界限：全变量范数恒等式与普通高度可以同时通过，剩下的障碍确实涉及整性。

### 补齐上一轮的两个边界

记 \(x=X_0,\ u=X_1,\ v=X_2\)，\(D=N(Q_1)-N(Q_0)\)。

- **实相位且 \(D\) 与 \(x\) 无关。** 旋转后写 \(Q_1=Q_2=q,\ Q_0=r\)，均为实式。若 \(D=(q-r)(q+r)\ne0\) 且 \(\deg_x D=0\)，两因子都与 \(x\) 无关，故 \(q,r\) 都与 \(x\) 无关。这样直接回到已证的 \(X_0\)-自由符号排除，得到 \(D\le0\)。因此原生正号分支为空。**脱离正号条件，\(D(u,0)=0\) 并不成立。** 例如 \(F_0=u^2(Y+ix), F_1=u^2(z+iu), F_2=u^2(w+iv)\) 满足完整原标签的范数差恒等式，且 \(D(u,0)=-u^4\)。
- **非实互素分支的次数。** 两早行对齐为同一 \(Q\)，并有 \(\gcd(Q,\bar Q)=1\) 时，令 \(A_1-A_2=iQ\ell\)，其中 \(\ell\) 为实齐次一次式。设 \(G_i=\Im(\bar Q A_i)\)、\(m=N(Q)\)，则
  \[
  G_1-G_2=m\ell,\qquad
  \ell(G_1+G_2)=D(v^2-u^2).
  \]
  在 \(Q\) 含 \(xv\) 的分支，\(\deg_xm=2\)。若 \(\ell\) 与 \(x\) 无关，和差均至多关于 \(x\) 二次，冻结后 \(G_1^2/m=O(x^2)\)，排除 \(D\) 含 \(x\) 的正增长端。若 \(\ell\) 含 \(x\)，则差恰为三次，和至多一次。若 \(D\ne0\) 且与 \(x\) 无关，两条乘积因子都与 \(x\) 无关，故 \(G_1+G_2\) 为零次，\(G_1\) 的 \(x^2\) 系数恰为 \([x^2]m\cdot\ell/2\)。这正是上一轮 \(v^2\mid D\) 的原生尺寸比较所需的首项。

### \(v^2\mid D\) 的全变量正控

令
\[
h_1=u^2+z^2,\quad h_2=v^2+w^2,\quad S=h_1+h_2,\quad r=h_2-h_1,
\qquad q=2S-v^2,\quad p=2S+v^2.
\]
取
\[
\begin{aligned}
F_0&=Yq+vr+i xp,\\
F_1&=Y(4xv+iq)-xq+i(vr+4x^2v),\\
F_2&=Y(4xv+iq)+xq+i(vr-4x^2v).
\end{aligned}
\]
三式都是原变量上的高斯整数齐次三次式，系数绝对值至多 \(4\)。其纯高位 \(Y\)-线性支撑只用 \(xv,u^2,v^2\)。这里 \(Q_0|_{z=w=0}=2u^2+v^2\ne0\)，早行 \(Q|_{z=w=0}=4xv+i(2u^2+v^2)\) 复不可约，且与共轭不相伴。

利用 \(p^2-q^2=8v^2S\)，直接得到完整恒等式
\[
N(F_i)-N(F_0)=16x^2v^2\bigl(Y^2+x^2-h_i\bigr),\qquad i=1,2.
\]
因此 \(R=D=16x^2v^2>0\) 于原生点。取 \(T=Y,\ c=4xv/Y\)，原生大小 \(xv>16u^2\) 给出
\[
0<n-H=\frac{N(F_0)}{16x^2v^2}
<\frac{181}{4096}Y^2<H.
\]

两道整性门各自失败：

- 任意允许的 \(T=Y+\ell_1z+\ell_2w\) 都被 \(5\) 整除，\(R=16x^2v^2\) 却是 \(5\)-进单位，故整数 \(c\) 无法满足 \(c^2T^2=R\)。
- 原生 \(N(F_0)\equiv1\pmod3\)，而 \(3\mid R\)，故共同目标 \(H+N(F_0)/R\) 非整数。

第一道门可迁移到整个对角子族 \(F_i=YQ_i+A_i\)、\(Q_0=q,\ Q_1=Q_2=d xv+iq\)，其中 \(q\) 为实式、\(d\) 为非零有界整数。比较 \(Y^2\) 就强制 \(R=d^2x^2v^2\)，而系数界给出 \(v_5(d)<348075\le v_5(T)\)。更一般的边界仍需控制 \(R\) 的其余项能否在原生点作 \(5\)-进抵消。

### 可移植精确复验

Run `python3 -I -S -B verify.py` for the exhaustive degree-six interpolation grid (seven values per variable), and the modular and native-size controls.
