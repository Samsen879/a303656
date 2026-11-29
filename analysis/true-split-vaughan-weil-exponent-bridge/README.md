# A Vaughan–Weil bridge across the split-root exponent gap

**\(1/3\le u\le6/13\) 的整个指数缺口可以闭合。** 在 \(p\asymp X^u,\ pq\asymp X\) 中取较小素数 \(p\) 作模。对较长的素数变量 \(q\) 使用 Vaughan 恒等式，并在双线性项中对较长变量作 Cauchy–Schwarz。这里真正需要的是 \(\sqrt{X/p}\gg\sqrt p\) 的幂次余量。固定低模、实际窗口端点以及原最优 Selberg 系数都可以保留。

## 结论

沿用真实 \(3/5\) 标签 \(s,t\le2X\)、\(s\equiv t\pmod {16}\)、\(h=(t-s)/4\ne0\)。固定 \(432\mid J\)、低模单元 \(B\equiv4\pmod {216}\)、\(B-t\equiv4\pmod {16}\)，以及实际窗口 \(I=(x_-,x_+]\subseteq(X,2X]\)。记 \(N_B=\#\{n\in I:n\equiv B\pmod J\}\)。

取 \(p,q\equiv7\pmod {12}\)，两者均不整除 \(h\)，且
\[
 X^{3/10}\le p\le X^{12/25},\qquad c_1X<pq\le c_2X
\]
其中 \(c_1,c_2>0\) 固定。对每个 \(p\)，允许把 \(q\) 区间再裁剪一次。令 \(C_B(p,q)\) 为 \(p\mid n-s,\ q\mid n-t\) 的真实单元计数。也可固定好惯性素数 \(r>W\)、\(r\nmid Jh\)，指定它跟任一余量，此时令 \(a=r\)，基本情形令 \(a=1\)。则一致有
\[
 \sum_{p,q} W_h(apq)\left(C_B(p,q)-\frac{N_B}{apq}\right)
 \ll X^{1-1/512}.
 \tag{1}
\]
取 \(W_h=1\) 成立。取原最优 Selberg 平方的最低公倍数系数也成立，只要 \(Z=X^\theta\) 且 \(7/10<\theta<1\)。对于所问的 \(X^{1/3}\le p\le X^{6/13}\)，任意固定 \(2/3<\theta<1\) 即可。两种混合根分别成立，交换 \(s,t\) 即得另一种。按原指数标签重数求和后，误差为 \(O(X^{1-1/512}M_X^2)\)。

## 长素数和

按 \(p\asymp P\) 分块，置 \(Q=X/P\)。对固定 \(D\)、单位类 \(b\bmod D\)、\(\alpha\ne0\bmod p\) 和任意 \(\beta\bmod p\)，所需估计是
\[
 \sum_{\substack{q\in\mathcal I,\ q\ {\rm prime}\\q\equiv b\ (D)}}
 e_p(\alpha\bar q+\beta q)
 \ll_D QX^{-1/100}(\log X)^C,
 \qquad \mathcal I\subseteq[cQ,C'Q].
 \tag{2}
\]
常数对频率和两个区间端点一致。这里 \(q\) 是长变量，\(q>p\) 对充分大的 \(X\) 自动成立。

令 \(F(n)=e_p(\alpha\bar n+\beta n)\) 当 \(p\nmid n\)，其余为零。先用 \(\Lambda(n)\) 加权。取 \(H=\lfloor Q^{1/8}\rfloor\)，用恒等式
\[
 \Lambda=\mu_{\le H}*\log+\Lambda_{\le H}
 -\mu_{\le H}*1*\Lambda_{\le H}
 +\mu_{>H}*(1*\Lambda_{>H}).
\]
它由 \(\mu*1=\mathbf1_{\{1\}}\) 及 \(1*\Lambda=\log\) 直接展开。每项都保留 \(mn\equiv b\pmod D\)。固定一轴的单位类后，另一轴只取一个等差数列，且 \(p\nmid D\)。

长度 \(T\) 的固定等差数列上，非零逆元系数的和界为
\[
 O\big((T/p+1)\sqrt p\log(2p)\big).
\]
把数列参数按模 \(p\) 完成即可。完整和经仿射换元成为 Kloosterman 和，非线性系数为零的频点是 Ramanujan 和。这个界同样适用于下述非对角内和。 [Weil, *On Some Exponential Sums*](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

- **Type I。** 短因子至多 \(H^2\)，系数至多对数级。补全及分部求和给出 \((Q/\sqrt p+H^2\sqrt p)(\log X)^C\)。单独的 \(\Lambda_{\le H}\) 项在 \(\mathcal I\) 上为零。
- **Type II。** 分成二倍区间 \(m\asymp M,\ n\asymp N\)，交换两轴使 \(M\ge N\)。非空块有 \(MN\asymp Q,\ M\gg\sqrt Q,\ N\gg Q^{1/8}\)。在 \(m\) 轴作 Cauchy–Schwarz。展开后，\(n_1,n_2\) 决定的两个 \(m\) 区间仍相交成一个区间，固定同余类也仍保留。模 \(p\) 的逆元系数是 \(\alpha(\bar n_1-\bar n_2)\)。只有 \(n_1\equiv n_2\bmod p\) 时它才消失，这些对至多 \(O(N+N^2/p)\) 个。其余用上面的完成界。于是
  \[
   |S_{\rm II}|\ll MN(\log X)^C
       \left(N^{-1}+p^{-1/2}+\frac{\sqrt p}{M}\right)^{1/2}.
  \]
  在声明范围内，\(Q\gg X^{13/25}\)，故 \(\sqrt p/M\ll X^{-1/50}\)。其余两项更小。

去掉素数幂并分部求和得到 (2)。特别是，证明使用实际 \(\alpha\)，对它没有取均匀平均。这个估计也适用于任意固定紧子区间 \(0<u_0\le u\le u_1<1/2\)，幂次节省依赖于区间端点。到 \(u=1/2\) 时，上面 Type II 的 \(\sqrt p/M\) 项可能为常数量级，平衡块仍由已核验的短和路线覆盖。

## 从素数和返回真实计数

置 \(D=Ja/4\)。对固定 \(q\bmod D\)，写 \(n=t+4q(v_0+Dk)\)，其中 \(v_0\bmod D\) 由低模单元和可选的 \(r\) 路由确定。令
\[
 y(q)=\frac{\big[(-h\bar q-v_0)\bar D\big]_p}{p},\qquad
 L_\pm(q)=\frac{(x_\pm-t)/(4q)-v_0}{Dp}.
\]
两个实际端点给出恒等式
\[
 C_B(p,q)=\lfloor L_+(q)-y(q)\rfloor-\lfloor L_-(q)-y(q)\rfloor.
 \tag{3}
\]
对固定弧段，在 \(y(q)\) 上作模 \(p\) Fourier 展开，系数绝对值和为 \(O(\log p)\)。非零频率调用 (2)，其逆元系数为 \(-jh\bar D\not\equiv0\pmod p\)。零频使用实际素数个数。连续弧长与模 \(p\) 的离散弧长之差仅支付 \(O(Q/p)\)。

把 \(q\) 区间分为 \(\lceil X^{1/256}\rceil\) 段。每段中 \(L_\pm\) 各变化 \(O(X^{-1/256})\)，用端点极值夹逼 (3)。吸收 Fourier 的对数后，每个 \(p\) 的误差为 \(O(QX^{-1/256})\)，对每个前缀都成立。删除 \(q\mid h\) 只涉及 \(O(1)\) 个素数。均值的区间长度为 \(|I|/(Japq)\)，换成 \(N_B/(apq)\) 每个 \(p\) 支付 \(O(1)\)。求和得 (1)。

对原系数，\(q^2>Z\)，故 \(\lambda_q\) 的分子精确为 \(V_h(Z/q)\)，而 \(\lambda_{qr}\) 的分子为 \(V_{h,r}(Z/(qr))\)。乘上原有的 \(q/(q-2)\) 等因子后，两个绝对值都是有界单调函数。固定较小的 \(p\) 后，只需对 \(q\) 作分部求和，\(p^2>Z\) 无须成立。\(p,q,pr,qr\le Z<pq\) 时，原系数分别为 \(2\lambda_p\lambda_q\) 和 \(2(\lambda_{pr}\lambda_q+\lambda_p\lambda_{qr}+\lambda_{pr}\lambda_{qr})\)。这保留了 \(V_h\) 中的真实碰撞素数。

## 精确诊断

下面的 \(p=331\) 严格落在原缺口内。15 个候选 \(q\) 中，真实命中为 \(q=1723,\ n=4624564\)，且固定 \(r=11\) 跟 \(q\) 所在的余量。交换两条标签后，三个路由的余项都严格为负。程序也检查命中作为右端点保留、作为左端点删除。

运行 `python3 verify.py`。程序核验实窗诊断；对所有窗口的幂次估计依赖正文证明，不由有限测试推出。仅处理声明的 split-root 模数块。
