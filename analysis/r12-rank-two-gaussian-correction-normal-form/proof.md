**秩二修正有一个精确整数正规形。** 它适用于任意整数 \(C\)，并给出两类统一排除：当 \(\det C\ne0\)、\(\|C\|_F\le90\) 时，原冻结轨道上的**定型二次型**和**可在有理数上分解的不定二次型**都不能给出第十项。\(C\) 可以随指数和 79 进深度重新选择。非分裂不定型仍有真实原生的局部通过例。

### 精确判定

保留 \(A=1+30U^2,\ B=5A-4\)。若 \(v_{79}(A)=2h\)，令 \(q=79^h,\ a=A/q^2\)，并写
\[
P=\begin{pmatrix}1&-2\\2&1\end{pmatrix},\qquad
g=qz,\qquad w=(qP+C)z,\qquad z=(x,y)^{\mathsf T}.
\]
把 [#675 的秩一修正](https://github.com/Samsen879/a303656/pull/675) 换成任意整数矩阵后，两个整数范数等价于
\[
x^2+y^2=a,\qquad z^{\mathsf T}Fz=-4,\qquad
F=q(P^{\mathsf T}C+C^{\mathsf T}P)+C^{\mathsf T}C.
\]

若 \(F=\begin{pmatrix}\alpha&\beta\\\beta&\gamma\end{pmatrix}\)，置 \(r=\alpha-\gamma,\ s=2\beta,\ L=-8-(\alpha+\gamma)a\)。用 \(X=x^2-y^2,\ Y=2xy\) 得
\[
rX+sY=L,\qquad X^2+Y^2=a^2.
\]
当 \((r,s)\ne(0,0)\) 时，先检验 \((r^2+s^2)a^2-L^2\) 是否为平方 \(V^2\)。对 \(V\) 的两个符号，回代
\[
(X,Y)=\frac{(rL-sV,\ sL+rV)}{r^2+s^2}.
\]
然后检查整数性、\((a\pm X)/2\) 的平方根和 \(2xy=Y\) 的符号。标量 \(F\) 直接检验 \(\alpha a=-4\)。对非标量 \(F\)，这给出常数次精确平方测试和完整回代，无需分解 \(A\) 或 \(B\)。命中后 \(3gw\) 就是 \(t+9\) 的整数坐标。

### 对有界动矩阵的排除

记 \(M_C=\|C\|_F\)。

- **可分解不定型。** 若 \(-\det F=d^2>0\)，则 \(F\equiv C^{\mathsf T}C\bmod q\) 给出
  \[
  d^2+(\det C)^2\equiv0\bmod q .
  \]
  79 的惰性迫使 \(d\ge\sqrt q\) 且 \(q\le(\det C)^2\le M_C^4/4\)。当 \(\alpha\ne0\) 时，将方程因式分解为
  \[
  (\alpha x+\beta y-dy)(\alpha x+\beta y+dy)=-4\alpha.
  \]
  两个因子的绝对值均不超过 \(4|\alpha|\)。当 \(\alpha=0\) 时用 \(y(2\beta x+\gamma y)=-4\)。两种情况都给出 \(\|z\|\le6+6\|F\|_F/d\)，继而得到 \(\sqrt A<6M_C^7\)。
- **定型。** 正定型无法取值 \(-4\)。若 \(F\) 负定，则 \(P^{\mathsf T}C+C^{\mathsf T}P\) 也负定。其整数行列式和范数界给出 \(q\le6\sqrt5\,M_C^3\)。同理，负定整数矩阵 \(F\) 给出 \(\|z\|^2\le4\|F\|_F\)，故 \(\sqrt A\le210M_C^5\)。

原冻结轨道有 \(A>10^{29}\)。当 \(M_C\le90\) 时，上述两个上界都与此矛盾。退化型还有单独的约束：由 \(\det(qP+C)^2=5q^2(5q^2+\operatorname{tr}F)\) 得 \(q\mid\det C\)。因此在同一范数界内只能有 \(q=79\)，并可用上面的精确回代检查。这里没有统一排除退化型或非分裂不定型。

### 同一原生指数的对照

取原冻结 \(k=47\)，有 \(q=79\)、\(a\equiv8\bmod79\)、\(a\equiv28\bmod31\)。

| 修正矩阵 \(C\) | 二次型类别 | 模 79 的 \((x,y)\) | 模 31 的 \((x,y)\) |
|---|---|---|---|
| \(\begin{pmatrix}17&-5\\-1&-9\end{pmatrix}\) | 可分解不定 | \((13,32)\) | \((15,12)\) |
| \(\begin{pmatrix}-2&-2\\-1&0\end{pmatrix}\) | 非分裂不定，\(-\det F=405661\) | \((7,14)\) | \((7,14)\) |

四个局部根的 Jacobian 均为单位，因此两处都能提升到任意深度。第一行还可以直接逐点否决：其范数差要求
\[
(y-35x)(66y-19x)=-1,
\]
因而 \(2291x=\pm67\)，没有整数解。第二行只证明了局部通过，仍属于未排除的形状。

For the negative definite case, the least eigenvalue of the positive definite integer matrix −(PᵀC+CᵀP) is at least 1/(2√5 M_C) by its determinant and norm. The exact value 4 for −zᵀFz and z≠0 gives q/(2√5 M_C)−M_C²≤4, establishing the stated bound on q.

Run `python replay.py`.
