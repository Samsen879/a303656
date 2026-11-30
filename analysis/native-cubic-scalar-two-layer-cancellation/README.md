# Separate genuine native 5-adic cancellation from three-row realizability

This is a general scalar/fibre separation, not an integer-target construction. Both independent lattice bases were regenerated and their exact checks passed. The narrower fixed-parent necessity from [#1204](https://github.com/Samsen879/a303656/pull/1204) uses only the first basis, whereas this draft establishes the scalar two-layer feasibility and distinguishes the missing full three-row equations.

**混合 \(T\) 的 \(5\)-进抵消有三个不同结论。** 原系数界内，若 \(R\) 的零权块没有三次项，非零的 \(v^2D_2\) 无法被抵消。允许三次项后，有界**标量**可以通过混合 \(T\) 的整个 \(5\)-进平方门。若放开系数界，还能让这种抵消与完整三行范数恒等式、原生普通高度同时成立。

### 有界排除：零权块必须有三次项

记 \(x=X_0,u=X_1,v=X_2\)，\(a=v_5(z)=348075\)，以及
\[
R_0=R|_{Y=z=w=0},\qquad M_*=4\cdot84^2\,2^{37962}.
\]
在原模型中，比较范数差的 \(Y^4,Y^3,Y^2\) 系数给出 \(\|R\|_1\le4M_*<2^{38020}\)。因为 \(v_5(T)\ge a\)，整数 \(c\) 必须满足
\[
R_0(X_{\rm nat})\equiv0\pmod{5^a}.
\]

我复验了一个 **16 维实读数证书**，深度为 \(280000<a\)。读数是十个次数至多二的 \(X\)-单项式，加上六个 \(v^2X_iX_j\)。在这个支撑上，模 \(5^{280000}\) 的核中没有非零向量落在系数盒 \(|b_j|\le2^{38020}\) 内。因此，当四次部分 \(D=v^2D_2\ne0\) 时，任何原模型候选都必须在 \(R_0\) 中有真正的三次项。

这排除了整个齐次三次分子类，也排除了三行都缺少齐次二次部分的分子类。后者的范数差没有五次部分，故 \(R\) 没有三次部分。这一排除适用于所有允许的 \(\ell_1,\ell_2\)。

### 有界标量：两层抵消确实存在

当 \(\ell_1\ne0\) 时，\(v_5(T)=a+v_5(\ell_1)\le a+2\)。写 \(R|_{Y=w=0}=\sum z^k Z_k(X)\)，则精确必要同余为
\[
Z_0+zZ_1+z^2Z_2\equiv0\pmod{5^{2a+2v_5(\ell_1)}}.
\]

第二个已复验的证书在深度 \(330000<a\) 分离 **19 个低次读数**：十个次数至多二的单项式和除 \(v^3\) 外的九个三次单项式。用该支撑分别承载 \(U,V\)，考虑
\[
R=D+U+zV,\qquad D\in v^2\langle x^2,xu,xv,u^2,uv,v^2\rangle.
\]
令 \(L=\lfloor4M_*/440\rfloor\)。精确计数给出
\[
(L+1)^{44}>5^{2a+4}.
\]
两个系数向量在模 \(5^{2a+4}\) 下碰撞。其差的 \(D\) 必非零：若 \(D=0\)，先模 \(5^a\) 用低次证书推出 \(U=0\)，再除以 \(z\) 推出 \(V=0\)，与碰撞向量不同矛盾。

原生四次项严格压过 \(U+zV\)，所以可以选整体符号使原生值和 \(D\) 同为正。再乘至多 \(10\)，即可把估值调为偶数、把单位调为模 \(5\) 的平方，同时保住 \(\|R\|_1\le4M_*\)。因此存在有界标量 \(R\)，使 \(R_{\rm nat}/T^2\) 对**所有允许的 \(\ell_1\ne0\)** 都是 \(\mathbb Z_5\) 中的平方。

这里证明的是标量存在性。它没有构造三行范数，也没有保证四次项含 \(x^2v^2\)。在首层模 \(5^a\)，只让三个含 \(x\) 的四次读数参加，同样用 \(22\) 个坐标的计数可强制碰撞后的 \(D\) 含 \(x\)。

### 无界全变量对照：实际混合 \(T\) 上的抵消

令 \(g=v-\kappa\)，保留原标签 \(h_1,h_2\)，并置
\[
s=h_1+h_2,\quad r=h_2-h_1,\quad q=2s-g^2,\quad p=2s+g^2.
\]
全变量三行取
\[
\begin{aligned}
F_0&=Yq+gr+i xp,\\
F_1&=Y(4xg+iq)-xq+i(gr+4x^2g),\\
F_2&=Y(4xg+iq)+xq+i(gr-4x^2g).
\end{aligned}
\]
精确恒等式为 \(N(F_i)-N(F_0)=16x^2g^2\Delta_i\)。

在原生点取 \(\kappa=(v\bmod z)+z\)。模幂复验给出 \(v/z\) 的商个位为 \(0\bmod5\)，且 \(\kappa\equiv0\pmod3\)。因此 \(v_5(g)=a\)，而
\[
R=16x^2v^2-32\kappa x^2v+16\kappa^2x^2
\]
的估值恰为 \(2a\)。取真正混合的 \(T=Y+z+w\)，则 \(c=4xg/T\) 是 \(5\)-进单位。实目标严格位于 \(H<n<2H\)，因为 \(v/2<g<v\)、\(xv>16u^2\)，且 \(N(F_0)\le181Y^2u^4\)。

这个对照的早行 \(xY\) 实系数为 \(-4\kappa\)，超出原系数界。它也有一道独立的整数目标否决：\(N(F_0)\equiv1\pmod3\) 而 \(3\mid R\)。因此下一步需要的是**有界三行范数恒等式对这些抵消系数施加的约束**，或真正的整数平方判据。


## Reproduction

For n=16 and 19, compile `g++ -O2 -std=c++17 -DDIM=$n gen.cpp -lgmpxx -lgmp -o gen$n`, then `./gen$n > basis$n.txt` and `python3 -I -S -B verify.py $n basis$n.txt`. Run `python3 -I -S -B native_checks.py` for independent arithmetic controls (the large modular power may take a few minutes). The ten low coordinates are 1,x,u,v,x²,xu,xv,u²,uv,v²; append x²v²,xuv²,xv³,u²v²,uv³,v⁴ for 16D; append x³,x²u,x²v,xu²,xuv,xv²,u³,u²v,uv² for 19D. The generator verifies exact kernel membership and determinant, and floating estimates only select integer row operations.
