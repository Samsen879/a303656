**单独加深 \(11\) 进精度没有增量，但完整惯性投影严格超过单个 \(11\) 位。** 在上一轮的同一空掩码和两个标签块上，真正的混合导子 \(11\cdot23\) 已给出一个额外的正交混合项，下界为
\[
\kappa_H\kappa_L\,\frac{2}{53\,247\,486\,875}.
\]
完整固定导子投影可以写成一个绝对收敛的共享指数级数。把全部相容掩码纳入、再增加掩码素数时，投影首项恰好趋于相应块的空线参考。实际占线项是否完成补偿，仍取决于正交余项。 [#553 的真实窗口与归一化](https://github.com/Samsen879/a303656/pull/553/files)

### 完整固定导子的绝对总量

沿用 \(Q=432\cdot5\cdot49\)、空掩码、高块 \(X^{1/2}<t\le X^{3/4}\) 和低块 \(s\le X^{1/4}\)。两轴仍用原分裂素数带、对数权、真实布尔指示及 \(\sqrt{\log X}/M_X\) 归一化。记
\[
\kappa_H=5KJ_H/21,\qquad \kappa_L=KJ_L/21.
\]
令 \(r\) 在原切片的 \(Q\) 类上均匀，\(\lambda,\lambda'\) 为两条独立标签地址。**每条地址内部在所有素数上共用同一对指数**。令 \(I_r(\lambda)\) 表示通过活跃支撑和空掩码，并定义
\[
\rho(d)=\mathbb E\!\left[I_r(\lambda)I_r(\lambda')\,
                 \mathbf1_{d\mid\lambda-\lambda'}\right],
\qquad \mathcal I=\{p\ge11:p\equiv3\bmod4\}.
\]
先令 \(X\to\infty\)，再遍历所有固定惯性导子和精度。两轴条件均值混合积的总首项为
\[
\boxed{\displaystyle
\kappa_H\kappa_L
\prod_{p\in\mathcal I}(1-p^{-2})
\sum_{\substack{d\ge1\\p\mid d\Rightarrow p\in\mathcal I}}
\frac{\rho(d)}d .}
\tag{1}
\]
模 \(Q\) 已付的首项是 \(\kappa_H\kappa_L\rho(1)\)。两者相减给出全部新增惯性投影的绝对量。

固定导子上，换元 \(b(pz)=b(z)\) 和真布尔固定模首项给出相同地址剖面，高低两轴只差 \(\kappa_H,\kappa_L\)。对新增惯性素数 \(p\)，规范化首项为 \((1+1/p)\mathbf1_{v_p(u)\ {\rm even}}\)，它与平移 \(h\) 的自相关为
\[
g_p(h)=(1-p^{-2})\sum_{a\le v_p(h)}p^{-a}.
\]
先对目标坐标做 CRT 积分，再展开分母，即得 (1)。标签平均一直保留在乘积之外。 [Balog–Wooley 固定模计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf) [#553 的惯性局部相关](https://github.com/Samsen879/a303656/pull/553/files)

还有一个统一尾界。只保留 \(p\le Y\)、精度 \(p^{k_p}\) 时，去掉 \(\kappa_H\kappa_L\) 后的误差为
\[
O\!\left(
\frac{\log\log(3Y)}{\log(3Y)}
+\sum_{\substack{p\le Y\\p\in\mathcal I}}\frac{p^{-k_p}}{p-1}
\right).
\]
固定其余三个指数给出 \(\rho(d)\le1/\operatorname{ord}_d9\)。阶数至多 \(T\) 的 \(d\) 只含 \(\prod_{j\le T}(9^j-1)\) 的素因子，因此其倒数和为 \(O(\log(2T))\)：在 \(T^2\) 以下用 Mertens 乘积，以上用该整数的 \(O(T^2)\) 对数预算。按阶数二分，再用 \(d>Y\Rightarrow\operatorname{ord}_d9\gg\log Y\)，得到素数界尾项。对精度尾，模 \(p^{k_p}\) 的相关核就是 \(g_p\) 对该位深的平均；只有 \(a>k_p\) 的项变化，逐点误差至多 \(\sum_{a>k_p}p^{-a}\)。把这项乘其余正因子后取平均，仍由同一个收敛级数控制。

### 为什么 \(11\) 塔饱和，混合导子仍有增量

单独添加 \(11^k\) 时，\(d\) 轴旧周期 \(126\) 与 \(11\) 互素，而 \(\operatorname{ord}_{11^k}(25)=5\cdot11^{k-1}\)。固定旧地址和模 \(11\) 的指数地址后，\(5^d\) 均匀遍历其所有更高位提升。再固定 \(c\)，标签也有同样的均匀提升。因此整个 \(11\) 进剖面只读第一位，加深 \(11\) 塔的增量精确为零。

混合情形不同。在旧目标 \(r=4\) 中，模 \(11\) 的地址计数有两行相差 \(4116=2^2\cdot3\cdot7^3\)。添加任意惯性 \(p\notin\{3,7,11\}\) 时，可把两个完整指数周期分别扩展 \(o_c=\operatorname{ord}_p9\)、\(o_d=\operatorname{ord}_p25\) 倍。令 \(N_{xy}\) 为通过旧掩码、标签模 \(11,p\) 分别为 \(x,y\) 的联合地址计数。上述两行的行和相差 \(4116\,o_co_d\)，不被 \(p\) 整除。如果双中心项为零，则两行逐列之差恒等于行和差除以 \(p\)，与整数计数矛盾。故**每个这样的 \(11p\) 混合导子都有严格正的混合投影**。不同 \(p\) 的这些项在固定 CRT 极限中正交。

取 \(p=23\) 可直接复验，且两个底数模 \(23\) 的阶都是 \(11\)，确实读到共享指数坐标。对 \(r=4\) 的联合表双中心化后，精确平方均值为 \(196/10\,649\,497\,375\)。乘旧纤维比例 \(216/Q=1/490\)，得到开头的下界。


Run `python -I -S check.py` for the mixed original shared-address certificate. The result is an iterated fixed-modulus limit and absolute summation, not a claim uniform in simultaneous arbitrary growth of the full projection modulus with X. The constant multiplies the true joint projection, not the complete signed covariance. The same 11 tower alone has no extra digit contribution, whereas the mixed 11·23 term is strictly positive.
