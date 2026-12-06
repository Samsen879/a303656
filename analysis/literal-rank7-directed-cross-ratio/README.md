# Generate rank-seven seed candidates by directed rather than pairwise Gram data

原 rank‑7 的 \(C\) **仍是 UNKNOWN**。本轮得到两条互补结果：只用不同三平方见证的两两内积，任何消去各见证缩放的乘积比都无法通过 #982；加入**有向三重行列式**后，可以生成通过 Jacobi 门的真实候选。这个构造在小正控上产生了完整 \(n^2\) 证书。对字面 \(C\)，同一组四个三平方见证的六个交比中有四个通过符号门，但六个的 \(\gcd(C,t^2-A)\) 都是 \(1\)。

### 两两内积的平方类障碍

设 \(n\) 为奇数，\(v_i\cdot v_i\equiv0\pmod n\)，并记 \(d_{ij}=v_i\cdot v_j\)。考虑只使用单位内积的乘积比
\[
F=\prod_{i<j}d_{ij}^{e_{ij}},\qquad e_{ij}\in\mathbb Z.
\]
若每个顶点的指数和 \(\sum_{j\ne i}e_{ij}\) 为偶数，则 \(F\) 的平方类为 \(2^{\sum e_{ij}}\)。特别地：

- 若各顶点指数和为零，即各见证独立缩放都能消去，则 \(F\) 本身是模 \(n\) 的平方。
- 若 \(n\equiv1\pmod8\)，偶指数和已经足以推出 \((F/n)=+1\)。

证明可在每个 \(p^e\parallel n\) 上进行。取一条单位内积边 \(a,b\)，记 \(d=a\cdot b\)。基 \(a,b,a\times b\) 可逆，且第三个基向量的范数为 \(-d^2\)。每个参与乘积的原始各向同性向量，在这组基中可写成
\[
\lambda_i\left(u_i^2,\frac d2 w_i^2,u_iw_i\right)
\]
，其中 \(\lambda_i\) 为单位。事实上，第一或第二坐标必为单位，任选其一归一即可。两向量的内积为
\[
d_{ij}=\frac{d^2}{2}\lambda_i\lambda_j(u_iw_j-u_jw_i)^2.
\]
顶点指数为偶数时，所有 \(\lambda_i\) 都消入平方因子。再用 CRT 即得结论。证明不需要不参与乘积的那些边也是单位。

因此，对字面 \(C\) 的 #982 要求，**任意条数的这类纯内积不变量都不能作约化种子比值**。这不限制由内积做加法的构造。

### 有向行列式给出一个真正可用的候选

若四个见证的六个内积都是单位，记 \(\Delta_{ijk}=\det(v_i,v_j,v_k)\)，取
\[
t=\frac{\Delta_{123}d_{14}}{\Delta_{124}d_{13}}\pmod n.
\]
由 \(\Delta_{ijk}^{\,2}\equiv2d_{ij}d_{ik}d_{jk}\) 得
\[
t^2\equiv\frac{d_{14}d_{23}}{d_{13}d_{24}}\pmod n.
\]
也就是说，有向数据直接给出一个内积交比的平方根，无需平方根预言机。这一根可以有 Jacobi 符号 \(-1\)。

- **真正控 \(n=65\)**。下方四个见证给 \(t=22\)。取 \(A=29,\rho=6\)，有 \(t^2\equiv A\pmod{65}\) 且 \((t/65)=-1\)。一次线性提升得到完整 \(65^2\) 证书，高斯 gcd 恢复 \(65=4^2+7^2\)。
- **真反控 \(n=161\)**。四个见证给 \(t=12\)，也有 Jacobi 符号 \(-1\)。取 \(A=17,\rho=12\)，却有 \(\gcd(161,t^2-A)=1\)。独立地，\(v_7(161)=1\)，严格排除其高斯范数。
- **字面 \(C\)**。使用原 \((x,y,2370)\)、沿 \((1,-1,\pm1)\) 的两个整数反射见证，以及 \((y,x,2370)\)。六个交比分别得到
  \[
  (\operatorname{Jacobi},\gcd)=(-1,1),\,(-1,1),\,(-1,1),\,(-1,1),\,(+1,1),\,(+1,1).
  \]
  有向数据跨过了纯内积的障碍，但没有给原 Gram 系数 \(A\) 的根或任何新因子。


## Replay

Run `python3 -I -S -B replay.py` for the independent exact finite controls. The original unrestricted conjecture remains unresolved.
