# A general fixed balanced split-routing theorem with exact original weights

**对任意固定 \(a\ge b\ge2\)，平衡 \(a+b\) 路由都有一个显式的幂次节省带。** 在 \(a\) 素数侧，取一个短轴素数，将另外 \(b-1\) 个素数组成乘积轴，其余 \(a-b\) 个同侧素数固定。证明保留原 Selberg 系数、硬截止和两个实际端点。降模时计入乘积地址的余类重数。

## 定理

令 \(K=a+b\)，固定
\[
 0\le \rho<\frac1{2b+1},\qquad
 \gamma=\min\left\{1-(2b+1)\rho,\,
              \frac{b-1-(3b-1)\rho}{2}\right\}>0 .
\]
取不同的原生标签 \(s,t\le2X\)，\(s\equiv t\pmod {16}\)，设 \(h=(t-s)/4\)。固定 \(432\mid J\)，以及实际单元 \(B\equiv4\pmod {216}\)、\(B-s\equiv4\pmod {16}\)。在任意 \(I=(x_-,x_+]\subseteq(X,2X]\) 内，\(N_B\) 为实际单元大小。取 \(Z=X^\theta\)，其中 \(1/2<\theta<1\) 固定。

取 \(K\) 个不同的好素数，均为 \(7\bmod12\)，大于固定低筛界，且与 \(Jh\) 互素。所有素数均在
\[
 [\,cX^{(1-\rho)/K},\ CX^{(1+\rho)/K}\,]
\]
内，其中 \(0<c<C\) 固定。将同侧排成
\[
 x<y_1<\cdots<y_{b-1}<u_1<\cdots<u_{a-b}
\]
及对侧 \(q_1<\cdots<q_b\)。令 \(Y=\prod y_i,\ U=\prod u_i,\ Q=\prod q_i\)，并要求 \(A_1X<m=xYUQ\le A_2X\)，其中 \(A_1,A_2>0\) 固定。令 \(C_B\) 数 \(xYU\mid n-s,\ Q\mid n-t\) 的实际命中。则对每个固定 \(0<\delta<\gamma/(8K)\)，
\[
 \sum W_h(m)\left(C_B-\frac{N_B}{m}\right)
 =O(X^{1-\delta}).
 \tag{1}
\]
取 \(W_h=1\) 也成立。界对标签、实际单元和两个窗口端点一致。交换标签给出互补路由。保留原指数标签重数再求和，误差只再乘 \(O(M_X^2)\)。

例如 \(4+3\) 取 \(\rho=1/60\) 时，\(\gamma=53/60\)，可取 \(\delta=1/70\)。

## 乘积轴与所有真因子降模

固定 \(Q,U\)，在短轴 \(x\asymp L\)、长轴 \(Y\asymp H\) 的二倍盒工作。排序使每个 \(Y\) 唯一确定其 \(b-1\) 个因子。任意依赖这些因子的有界系数，因而可原样视为 \(\alpha_Y\)。完整模下 \(H\ll X^{(b-1)(1+\rho)/K}=o(Q)\)，所以不同整数地址模 \(Q\) 互异。

对单位频率 \(v\bmod Q\)，两次 Cauchy–Schwarz 加 Parseval 给出
\[
 \left|\sum_{Y,x}\alpha_Y\beta_x e_Q(v\bar Y\bar x)\right|^4
 \ll QH^3 E_Q(O(L)),
\]
其中 \(E_Q(T)\) 为 \([1,T]\) 内单位逆元的差能量。第一次 Cauchy–Schwarz 后按 \(\bar x_1-\bar x_2\) 分组，第二次使用该差的能量，长轴频率平方和为 \(Q\) 乘长轴地址数。

对单位差，复合模点态界给出至多 \(O_\epsilon(X^\epsilon(1+T^{3/2}/\sqrt Q))\) 个表示。非单位差来自 \(x_1\equiv x_2\bmod q_i\) 中至少一种，这些对合计 \(O_b(T+\sum_iT^2/q_i)\)，每个差至多 \(T\) 个表示。这里 \(T<Q\)，故
\[
 E_Q(T)\ll_\epsilon X^\epsilon
 \left(T^2+\frac{T^{7/2}}{\sqrt Q}+\sum_i\frac{T^3}{q_i}\right).
\]
代回后，相对四次方界的三类项分别为 \(Q/(HL^2)\)、\(\sqrt Q/(H\sqrt L)\)、\(Q/(HLq_i)\)，合计 \(O_\epsilon(X^{-\gamma/K+\epsilon})\)。 [Kerr–Shparlinski–Wu–Xi，引理 5.1](https://arxiv.org/pdf/2204.05038#page=19)

对非零非单位频率，令 \(d=Q/\gcd(v,Q)\)。相位精确降至 \(d\)，然后按模 \(d\) 合并两轴系数。两轴的最大地址重数分别为 \(O(1+H/d)\)、\(O(1+L/d)\)。因此 Parseval 的相对界为
\[
 \ll\sqrt{\frac d{HL}+\frac1H+\frac1L+\frac1d}.
\]
这对 **每一个** \(1<d<Q\) 都有效。\(d\) 至多含 \(b-1\) 个素因子，故 \(d/(HL)\ll X^{-[1-(2b-1)\rho]/K}\)，其余三项至多 \(O(X^{-(1-\rho)/K})\)。降模中的碰撞已计入这个界。

## 原硬截止和移动端点

固定 \(x,Y\bmod D\)，其中 \(D=J/4\)。写
\[
 n=s+4xYU(v_0+Dk),\qquad v_0xYU\equiv(B-s)/4\pmod D .
\]
令 \(y_*\) 为 \((h\overline{xYU}-v_0)\bar D\bmod Q\) 的最小代表除以 \(Q\)。实际计数恰为
\[
 C_B=\lfloor L_+-y_*\rfloor-\lfloor L_--y_*\rfloor,\qquad
 L_\pm=\frac{(x_\pm-s)/(4xYU)-v_0}{DQ},\qquad
 L_+-L_-=\frac{|I|}{Jm}.
\]
非零弧段频率就是上面的双线性相位，系数为 \(jh\bar U\bar D\)。零频使用实际配对质量。

原权重中，对每个出现于除子的变化素数 \(\ell\)，精确迭代
\[
 V_{h,d}(y)=V_{h,d\ell}(y)+g(\ell)V_{h,d\ell}(y/\ell),
 \qquad g(\ell)=2/(\ell-2).
\]
这给出有限交错展开，项数由固定 \(K,\rho\) 控制。再展开剩余的正权除子和，每项是 \(x\) 的有界因子、\((y_i)\) 的有界因子及一个单项式截止。除以共同的 \(V_h(Z)\) 后，正权总质量至多一。两个权重的展开相乘仍保持这一性质，至多多一个固定常数。

固定 \((y_i)\) 后，两个权重的硬截止、排序及乘积带相交成一个整数区间 \(\ell(Y)<x\le u(Y)\)。在足够大的循环群上完成两个整数比较指示，精确分成 \(x\) 与有序 \((y_i)\) 的因子，Fourier 系数绝对值和为 \(O(\log X)\)。**分离之后才合并乘积地址。** 因此原来的 \([d,e]=m,\ d,e\le Z\) 全部有序项都保留，包括截止等号和重叠项。

取任意 \(2\delta<\tau<\gamma/(4K)\)。支付固定次数的 Fourier 完成后，弧段误差为 \(O(HLX^{-\tau})\)。将 \(xY\) 分成 \(\lceil X^{\tau/2}\rceil\) 段，每段内两个端点各变化 \(O(X^{-\tau/2})\)。冻结弧段用原加权界，两个端点窄带用未加权界乘一致的 \(|W_h|\) 上界。每盒误差为 \(O(HLX^{-\tau/2})\)，换成实际 \(N_B/m\) 只再付 \(O(HL/X)\)。非空盒有 \(HL\asymp X/(UQ)\)，外轴与二倍盒求和的对数损失由 \(\tau/2>\delta\) 吸收，得到 (1)。

## \(4+3\) 原生复验

取 \(X=2^{49}\)，对侧 \((103,127,163)\)，固定同侧伴随 \(307\)。31 个有序三元组中只有 \((43,67,151)\) 在原方向命中 \(973018912656604\)，互补方向无命中。两余量均为正，且 \(307\nmid n-t\)。完整模下有 22 个唯一乘积地址，模 103 和模 127 下各出现真实二重碰撞。原权重在首个截止获准时为负，在声明的 \(Z=2^{32}\) 时有 210 项且为正。

运行 `python3 verify.py`。这是关于所有固定分组大小及明确指数带的定理，不是关于全部模数组态或整个筛余项的定理。
