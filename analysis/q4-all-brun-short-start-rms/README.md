# All-Brun native Q4 start-average RMS in the smooth wide box

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a short **start-average RMS** estimate for the literal smooth wide-layer sum with all Brun divisors recombined at each physical matrix. It is not an every-start bound or a Boolean proof. The independent root replay checks both physical finite fibre controls, actual Brun inclusion, and the literal half-open endpoint atoms.

在原 $g=6$ 正角向光滑宽层上，**全部 Brun 除子合成后的原带符号和**，在宽度 $S=X^{33/40}$ 的起点区间上满足
$
\operatorname{RMS}_{Z\in[Z_0,Z_0+S]}\mathcal E_\alpha(Z)
\ll_\epsilon H X^{-1/160+\epsilon}.
$
取稍宽的 $S=X^{5/6}$，节省为 $X^{-1/80+\epsilon}$。连续起点和整数起点都成立，分别保留 $73,181\bmod216$、原 $q$ 带、$v=X^{1/2000}$、$K=X^{1/5}$ 及 $H=CX^{2/3}$。这是均方根结论。逐起点只有下述 $O_\epsilon(HX^\epsilon)$ 包络，逐起点幂次节省和完整 Boolean 目标仍待证。

### 全 Brun 合成与均方估计

令 $R=X^{-1/40}$ 和 $W_0=XR/K=X^{31/40}$。用原物理频率乘子逐除子 Poisson，再在每个实际矩阵上合成有符号权
$
w(m)=\sum_{d\mid m(m+24)}\rho(d)y_0(d).
$
两个字面端点的核先相减，再取绝对值。宽层半径为 $\asymp R$，两端点的半径差为 $O(H/(XR))$。因此每个矩阵的贡献由
$
|w(m)|\,\frac{H}{W_0}\left(1+\frac{|m-Z|}{W_0}\right)^{-N}
$
控制，任意固定 $N$ 均可。此时才用除数界 $|w(m)|\ll_\epsilon X^\epsilon$，没有逐除子的 $D$ 损失。原相位的无筛累计计数误差为 $O(X^{2/3})$，所以宽度至少 $W_0$ 的局部壳可按壳宽上界。对物理核尾部分层求和，得到逐起点包络 $O_\epsilon(HX^\epsilon)$。[物理核与原权重合成](https://github.com/Samsen879/a303656/pull/2426) · [无筛累计计数](https://github.com/Samsen879/a303656/pull/2276)

起点平均另有一项几何节省。对在区间内活跃的行，只需数 $|m-Z_0|\ll S$ 的矩阵。其余核尾可忽略，因为 $S/W_0$ 有幂次增长。每个保留矩阵的归一化起点积分至多 $O(W_0/S)$，整数起点求和也有同一界。固定 $a,b$ 时，底行参数落在两个长度 $O(S/(XR))$ 的闭弧内，中心由真实半径和投影位移决定。正 Fejér 多项式在闭弧上作上界，取截断 $T\asymp XR/S$，系数为 $O(1/T)$。角向支撑长度为 $O(aR^2)$，其第 $h$ 个移动中心权的 Fourier $\ell^1$ 为 $O(\sqrt{1+|h|R})$。此时可以放宽相位和 sieve 门槛来数非负包络，模 $a$ 的逆元完成对 $a$ 求和给出 $O_\epsilon(X^{3/4+\epsilon})$，因为频率退化因子 $(a,4h)^{1/2}$ 可按除数展开平均。故壳计数至多为
$
O_\epsilon\!\left(X^\epsilon\left[SR+X^{49/40}S^{-1/2}\right]\right).
$
于是绝对值的一阶平均为 $O_\epsilon(HX^\epsilon[R+X^{49/40}S^{-3/2}])$。和逐起点包络相乘即得二阶平均。一般地，$S=X^\sigma$、$49/60<\sigma\le5/6$ 都给出幂次节省。

字面半开区间 $(Z,Z+H]$ 另加精确的 **上端 $+\tfrac12$、下端 $-\tfrac12$** 原子，权仍为该矩阵的原 Brun 合成权。每个高度的原子总量逐点为 $O_\epsilon(X^\epsilon)$，所以上述均方界包含该修正，整数起点处也保留它。[原端点约定](https://github.com/Samsen879/a303656/pull/2431)

### 可移植复验

以下 Python 已运行通过。它用实际满足 $13\le v<17$ 的原生行，逐参数比较物理 Brun 乘积和各原周期的有符号提升。两相位的计数均为 `[130, 78, 40, 24]`，并分别用参数 $70,178$ 检验同一实际原子移到上、下端时的归属。代码还复核两个均方节省指数。


Run `python3 -I -B replay.py`. Dependencies: #2276, #2426, #2431, #2434, #2448.
