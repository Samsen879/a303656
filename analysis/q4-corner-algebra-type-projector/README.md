# Exact corner-algebra extraction of the negative rank-three type

An abstract projector for compatible inertial generators on a geometric semisimple tame representation. It identifies a prescribed local type; its rank on the actual m=18 eight-factor layer is unknown because the compatible matrices are missing. The script below only checks the physical local-address dimensions and does not count actual global membership.



保持 \(w=0\) 和原相位点 \(a,b\)。在原几何半单层中，先取在 \(0,a,b,\infty\) 外惯性平凡、在这四点野惯性平凡的最大商。扭以 \(\chi((w-a)(w-b))\)。取相容惯性生成元 \(S_0,S_a,S_b\)，令 \(S_\infty=(S_0S_aS_b)^{-1}\)。再商掉 \(S_i^2-1\) 和 \((S_\infty-1)^3\) 的像所生成的子模。这里用的是完整几何驯顺群的生成关系。 [SGA 1，Exposé XIII，Corollaire 2.12](https://arxiv.org/abs/math/0206203)

在所得表示 \(L\) 上，令 \(\mathcal A\) 为三生成元的矩阵代数，\(P_i=(1+S_i)/2\)。在 \(P_iL\) 内取
\[
Z_i=\bigcap_{X,Y\in P_i\mathcal A P_i}\ker[X,Y].
\]
只需检查角代数的一组基。投影像是下式解扭后的空间：
\[
\boxed{\mathcal A Z_0\cap\mathcal A Z_a\cap\mathcal A Z_b
       \cap\mathcal A\,\operatorname{im}(S_\infty-1)^2.}
\]

证明按几何简单类分解。若 \(\dim P_iU=r_i\)，相应角代数在该类上是完整的 \(r_i\times r_i\) 矩阵代数。\(r_i=0\) 时该类在 \(P_iL\) 中缺席，\(r_i=1\) 时交换子全为零，\(r_i\ge2\) 时 \([E_{uv},E_{vu}]=E_{uu}-E_{vv}\) 的共同核为零。因此前三项恰好选出三个 \(r_i\) 都等于 \(1\) 的类。三条线的张成在各 \(P_i\) 下稳定，故简单类至多秩三。最后一项要求存在 \(J_3\)，于是恰好得到所需表型。选择条件只依赖各简单类的局部型，因此所得中心投影与 Frobenius 交换。


The arithmetic orbit computations in the control are illustrative and not used to prove the projector. Reproduce with `python3 -I -B check_native_addresses.py`.
