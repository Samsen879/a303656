# N4 actual short-window countercontrols

## 1. 真实概率空间与中心

令
\[
b(m)=\mathbf1_{\exists x,y\in\mathbb Z:\ m=x^2+y^2},\qquad
B_W(m)=\prod_{\substack{p\le W\\p\equiv3\ (4)}}\mathbf1_{v_p(m)\ {\rm even}},
\]
\[
D_2(m)=\mathbf1_{\operatorname{oddpart}(m)\equiv1\ (4)},\quad
F_W(m)=B_W(m)D_2(m),\quad
P_W=\prod_{\substack{p\le W\\p\equiv3\ (4)}}\frac p{p+1}.
\]
这里每一个 \(b\) 都是实际整数的 \(0/1\) 指示；零平方坐标允许。写
\[
K=K_{\rm LR}=\frac1{\sqrt2}
\prod_{p\equiv3(4)}(1-p^{-2})^{-1/2},\qquad
\theta_X=\frac{2K}{P_W\sqrt{\log X}}.
\]
\(K_{\rm LR}\) 是一个常数，不能误拆成 \(K_L\) 与另一个 \(R\)。真实偶赋值密度是 \(p/(p+1)\)；#2053 的赋值一幸存因子 \(1-1/p+1/p^2\) 与它不同。

以下概率均是指定有限集合上的均匀计数概率。大惯性素数用于选取窗口位置时，不会被偷偷加入抽样条件。

## 2. 主反控：原模 216 切片上的近对数短窗

### 定理 A

存在整数序列 \(X_j\to\infty\)、\(H_j\to\infty\) 与偶数指数 \(c_j\)，令
\[
s_j=3^{c_j}+1,\qquad t_j=3^{c_j}+25,\qquad t_j-s_j=24,
\]
满足原生矩形
\[
2\sqrt{X_j}\le3^{c_j}\le X_j/2,\qquad 1,25\le\sqrt{X_j},
\]
以及
\[
H_j\sim\frac9{640K^2}\frac{\log X_j}{\sqrt{\log\log X_j}}.
\]
对每一个 \(a\in\{71,179\}\)，在完整实际集合
\[
\Omega_{j,a}=\{X_j<n\le X_j+H_j:\ n\equiv a\pmod{216}\}
\]
上，两余量均为正、奇数部分为 \(1\bmod4\)、在 \(3\) 处为单位，且
\(\gcd(n-s_j,n-t_j)=1\)。因此 \(W=3\) 的全部真实低门自动满足。

若 \(b_1=b(n-s_j),b_2=b(n-t_j)\)，则
\[
\mathbb E_{\Omega_{j,a}}b_1=\theta_{X_j}(1+o(1)),\qquad
\mathbb E_{\Omega_{j,a}}b_2=\theta_{X_j}(1+o(1)),
\]
\[
b_1b_2\equiv0,\qquad
\operatorname{Cov}_{\Omega_{j,a}}(b_1,b_2)
=-\theta_{X_j}^{\,2}(1+o(1)).
\]
以题设中心而非精确有限边际作中心化，也有
\[
\mathbb E_{\Omega_{j,a}}[(b_1-\theta_{X_j})(b_2-\theta_{X_j})]
=-\theta_{X_j}^{\,2}(1+o(1)).
\]
两个切片可使用同一组 \(X_j,H_j,c_j\)。每一边的真实命中个数均趋于无穷。

因此，对任何固定 \(\eta<1\)，声称在上述所有窗口、格和原生标签上统一成立的下界
\[
\mathbb E[(b_1-\theta_X)(b_2-\theta_X)]\ge-\eta\theta_X^2
\]
是假的。这个量词与整段 \((X,2X]\) 或“几乎所有窗口”的量词不同。

### 证明：指定一个真实范数簇

令 \(H\to\infty\)，取素数
\[
D\equiv1\pmod{24},\qquad D\sim160\sqrt{\log H}.
\]
构造奇数 \(y\)，令 \(N=Dy^2\)。对每个惯性素数 \(p\le H+28\)，令 \(a_p\) 是使 \(p^{2a_p}>H+28\) 的最小正整数，并规定 \(p^{a_p}\mid y\)。这部分模数的对数为 \(O(H)\)。对正偏移 \(u\le H\)，若 \(u\) 不是两平方和，则它有一个奇赋值惯性因子 \(p\le H\)，并且
\[
v_p(N+u)=v_p(u)\quad\hbox{为奇数}.
\]
所以这些偏移已经严格排除。

剩下需要修补的，只是 \(-27\le u<0\) 及正两平方偏移 \(u\le H-4\) 中不形如 \(Dj^2\) 的那些。Landau 定理给出修补数
\[
R_H\le(K+o(1))H/\sqrt{\log H}.
\]
对每个修补偏移选取互不相同的惯性素数 \(q_u>H+28\)，使
\[
\left(\frac{Du}{q_u}\right)=-1,\qquad
Dy^2+u\equiv q_u\pmod{q_u^2}.
\]
后一个合同可解：前一个条件加上 \(q_u\equiv3\pmod4\)，使 \(-u/D\) 成为模 \(q_u\) 的非零平方，根可以提升到模 \(q_u^2\)。于是对应的 \(N+u\) 在 \(q_u\) 处精确赋值一。

素数规模并非任意假设。\(Du\) 非正平方，其二次特征与模 \(4\) 的特征要么独立，要么是相容的同一个特征。先在模 \(4D|u|\) 选择一个相容的既约类，再用一个 \(R\asymp H\) 的辅助素数选择互不重复且大于 \(H+28\) 的模 \(R\) 余数。Linnik 定理的安全指数 \(6\) 给
\[
q_u\ll(DH^2)^6,\quad \log q_u\le(12+o(1))\log H.
\]
这一辅助模数保证素数不同及足够大；没有假设某个二次非剩余素数总能在短区间内找到。

设全部关于 \(y\) 的 CRT 模数为 \(Q_H\)。则
\[
\log Q_H\le(24K+o(1))H\sqrt{\log H}.
\]
选择该坐标类中第一个满足
\[
y\ge D^{-1/2}\exp\!\left(\frac{2K^2}{9}DH\right)
\]
的正整数。由于
\[
\frac{320K^2}{9}>24K
\]
（仅用 \(K\ge3/4\) 即可），目标高度严格超过整个坐标模数，故
\[
\log N=\frac{4K^2}{9}DH+o(1).
\]
另一方面，\(D\equiv1\pmod4\) 本身是两平方和，所以全部 \(D(y^2+j^2)\) 都是真实两平方和。由所有排除证书，逐个整数得到
\[
b(N+u)=1\quad\Longleftrightarrow\quad u=Dj^2
\quad(-27\le u\le H-4).
\]

### 模 216、边际与互素核验

取最大的偶数 \(c\le(3/4)\log_3N\)，令 \(k=3^c-3\)、\(X=N+k\)，并把原标签 \(4,28\) 同时平移 \(k\)。\(N\equiv81\pmod{216}\)，而 \(k\equiv78\pmod{216}\)。在平移前，原生切片 \(71,179\) 分别对应 \(209,101\pmod{216}\)。

| 原生切片 | 第一标签要求 \(Dj^2\bmod216\) | 第二标签要求 \(Dj^2\bmod216\) |
|---|---:|---:|
| 71 | 124 | 100 |
| 179 | 16 | 208 |

由于 \(D\equiv1\pmod{24}\)，四个合同各有恰好四个模 \(216\) 的根：模 \(27\) 两个根，模 \(8\) 两个根。因此，若 \(C_a=|\Omega_a|\)、\(m_{i,a}\) 是两边真实命中数，则
\[
C_a=H/216+O(1),\qquad
m_{i,a}=\frac1{54}\sqrt{H/D}+O(1),
\]
\[
\frac{m_{i,a}}{C_a}=\frac{4+o(1)}{\sqrt{DH}}
=\frac{8K}{3\sqrt{\log X}}(1+o(1))=\theta_X(1+o(1)).
\]
两边同时命中会迫使 \(D(j_1^2-j_2^2)=24\)，与 \(D>24\) 冲突。样本中两余量均为奇数且不被 \(3\) 整除，因此其共同因子不可能是 \(24\) 的任何非平凡因子。尺度公式与原生矩形条件直接由上述高度和 \(X/N\to1\) 得到。

### 加强量词：每个充分大的尺度都有许多反控窗

置 \(\kappa=9/(640K^2)\)。存在 \(Y_0\)，使每个实数 \(Y\ge Y_0\) 都有
\[
H=\left\lfloor\kappa\frac{\log Y}{\sqrt{\log\log Y}}\right\rfloor,
\]
一个共同的偶数指数 \(c=c(Y)\)，以及至少 \(Y^{1/20}\) 个整数起点 \(X\in[Y,2Y-H]\)，满足：各 \((X,X+H]\) 互不相交；同一原生标签对 \(3^c+1,3^c+25\) 在两个切片同时满足定理 A；所有 \(o(1)\) 对这些起点和切片一致。

证明只需反转参数。先由 \(Y\) 定义 \(H\)，再选 \(D\sim160\sqrt{\log H}\) 和上述 CRT 类 \(y\bmod Q_H\)。让 \(y\) 遍历
\[
\sqrt{Y/D}\le y\le\sqrt{3Y/(2D)}.
\]
因为
\[
\log Q_H\le\left(\frac{27}{80K}+o(1)\right)\log Y,
\]
可用代表个数至少为
\[
Y^{\delta-o(1)},\qquad
\delta=\frac12-\frac{27}{80K}>\frac1{20}.
\]
严格不等号由 \(K>3/4\) 给出。取最大的偶数 \(c\le(3/4)\log_3Y\)，统一平移 \(X=Dy^2+3^c-3\)。这些起点在 \([Y,2Y-H]\) 中，间距大于 \(H\)，原生矩形条件一致成立。又有
\[
\log X=\log Y+O(1),\qquad
\frac{4K^2}{9}DH\sim\log Y,
\]
故边际校准与主定理相同。这个构造族至多有 \(O(\sqrt Y)\) 个窗口，其总覆盖长度为 \(o(Y)\)；这只描述本构造族，绝不提供所有坏窗口的上界。

## 3. 增长低截断：\(W=\lfloor(\log X)^{1/10}\rfloor\) 也有自然短窗反控

这一结果不用 Linnik，也不需要对超短窗套用 Landau 渐近。

令整数 \(w\to\infty\)、\(L_w=w^{10}+1\)，定义完全有理的截断常数
\[
K_w^2=\frac12\prod_{p\le w,\ p\equiv3(4)}(1-p^{-2})^{-1},\quad
k_w=\left\lfloor\sqrt{\frac{P_w^2L_w}{4K_w^2}}\right\rfloor.
\]
尾乘积可夹为 \(K_w^2\le K^2\le K_w^2(w+1)/w\)。取
\[
A_w=\prod_{7\le p\le w,\ p\equiv3(4)}\frac{p-5}{p-3},\qquad
H_{\max}=\left\lceil24(k_w+1)/A_w\right\rceil.
\]
通过把乘积扩大到全部 \(4j+3\)，再用中心二项式乘积，可证 \(A_w\ge w^{-1/2}\)。又有 \(P_w\ge(3/4)A_w\)，故 \(k_w\to\infty\) 且 \(H_{\max}=O(w^{11/2})\)。

规定 \(N\equiv13\pmod{108}\)，并对每个 \(7\le p\le w\) 的惯性素数，从 \(p-3\) 个非 \(0,4,-4\) 的余数中选取 \(N\bmod p\)。对任意 \(j\equiv8\pmod{12}\)，两数 \(N+j-4,N+j-8\) 在 \(3\) 处都是单位；每个其他低素数最多再排除两个相位。所以有限 CRT 平均保证存在一组低相位，使 \([1,H_{\max}]\) 至少有 \(k_w\) 个实际低素数单位幸存位置。此处有限平均仅用于选择一个构造输入，不被当作最后的整数概率。

对每个 \(-7\le u\le H_{\max}-4\)、\(u\ne0\)，用一个不同的惯性素数 \(q_u>\max(w,H_{\max}+8)\) 强制 \(N+u\equiv q_u\pmod{q_u^2}\)。同时令 \(N=x^2+y^2\)。因为目标 \(N\bmod q_u^2\) 是单位，每一个都能由两个平方坐标实现；在坐标上做 CRT。素数可取为 \(O((w+H_{\max})^2)\)，所以坐标模数满足
\[
\log Q=O(H_{\max}\log(w+H_{\max})+w\log w)=o(L_w).
\]
取 \(x\) 在其坐标类中接近 \(e^{L_w/2}\)，\(y\) 取有界代表，得到 \(\log N=L_w+o(1)\)，且 \(N\) 为真范数、其余指定偏移全部不是范数。

构造完 \(N\) 后，令 \(H\) 是使
\[
\#\{1\le j\le H:\ N+j\equiv1\pmod4,\ B_w(N+j-4)B_w(N+j-8)=1\}=k_w
\]
的最小整数。存在性由低相位选择保证，计数每步只增 \(0\) 或 \(1\)。两个真正命中位置恰为 \(j=4,8\)，都满足全部低门。因 \(k_w\to\infty\)，它们均包含在最终窗口内。

再取奇数 \(c\sim(3/4)\log_3N\)，平移 \(k=3^c-3\)，便得到原生标签 \(3^c+1,3^c+5\)、固定格 \(n\equiv1\pmod4\)、\(X=N+k\)，且严格有
\[
W=\lfloor(\log X)^{1/10}\rfloor=w,
\qquad H\le H_{\max}=O((\log X)^{11/20}).
\]
在自然抽样集合（窗口、模 \(4\) 格、两边实际 \(B_W=1\)）中，
\[
|\Omega|=k_w,\quad\mathbb Eb_1=\mathbb Eb_2=1/k_w,
\quad b_1b_2=0,\quad\operatorname{Cov}(b_1,b_2)=-1/k_w^2.
\]
而 \(\theta_Xk_w\to1\)。所有被抽样的两余量均为 \(1\bmod4\) 的奇数，且差为 \(4\)，故其最大公因子为 \(1\)。因此也得到 \(-\theta_X^2(1+o(1))\) 的校准反控。

同一构造可以精算到更短的上界。模 \(4\) 素数界经部分求和给出常数 \(C_P,C_A>0\)，使
\[
P_w\sim C_P(\log w)^{-1/2},\qquad A_w\sim C_A(\log w)^{-1}.
\]
于是
\[
k_w\sim\frac{C_P}{2K}\sqrt{\frac{L_w}{\log w}},\qquad
H_{\max}\sim\frac{12C_P}{KC_A}\sqrt{L_w\log w}.
\]
因样本只取模 \(4\) 的一个类，\(H\ge4k_w\)。因此严格得到
\[
\boxed{\sqrt{\frac{\log X}{\log\log X}}\ll H
\ll\sqrt{\log X\log\log X}.}
\]
完整常数、收敛乘积与显式部分求和误差见附录 growing_window_refinement.md。这里 \(H\) 是构造后选得的端点，不能替换成“每一个指定的此级窗长”；没有调用该短窗中任何素数或两平方和分布假设。

### 任意大尺度及邻域中的统一量词

同一构造实际上满足以下更强定理。对每个固定
\[
\frac12<\tau\le1,\qquad 0<\eta<\tau-\frac12,
\]
存在 \(Y_0(\tau,\eta)\)，使每个 \(Y\ge Y_0\) 都能在
\([Y,Y+Y^\tau]\) 内找到至少
\[
Y^{\tau-1/2-\eta}
\]
个互不相交的完整坏窗。它们有共同的长度 \(H\)、共同的截断
\(W=\lfloor(\log X)^{1/10}\rfloor\)、共同的原生标签对
\((3^c+1,3^c+5)\)，并使用同一个模 \(4\) 类与真实两边 \(B_W\) 条件。窗长满足上面的双边界，所有边际校准一致成立。

证明可直接在物理起点区间选格。置 \(R=Y^\tau\)，选择最小奇数 \(c\) 使
\(3^c\ge3\sqrt{Y+R}\)，故平移 \(k=3^c-3=O(\sqrt Y)\)。在
\([Y+R/4,Y+3R/4]\) 中，截断 \(W=\lfloor(\log X)^{1/10}\rfloor\)
至多跳变一次，因此可选长度至少 \(R/8\) 的子区间 \(J\)，使 \(W\) 恒定。
取 \(L=\lfloor\log Y\rfloor\)，用前述构造得到同一组
\(Q,x_0,y_0\)，其中 \(0\le y_0<Q\)、\(\log Q=o(\log Y)\)。
让 \(x\equiv x_0\pmod Q\) 遍历满足
\[
x^2+y_0^2\in J-k
\]
的正整数。可用 \(x\) 区间长 \(\asymp R/\sqrt Y\)，故实际起点共有
\(Y^{\tau-1/2-o(1)}\) 个。各自的最小端点 \(H(N)\le H_{\max}\)
只有多对数个可能值，抽屉选一个公共 \(H\) 仍保留同样的幂次。
相邻起点相差 \(\gg\sqrt Y Q\gg H_{\max}\)，窗口互不相交且都留在外层邻域中。
由 \(X\in J\) 直接保证截断精确，无须假设 \(N\) 与 \(X\) 落在同一截断区间。
完整证明见 uniform_scale_countercontrol.md。

例如 \(\tau=1\) 给每个 \([Y,2Y]\) 内 \(Y^{1/2-\eta}\) 个坏窗；
\(\tau=1/2+\varepsilon\) 表明每个长度 \(Y^{1/2+\varepsilon}\) 的大尺度邻域都含坏短窗。后者说的是坏短窗的位置，不能误写成该外层大窗口本身具有负协方差。

