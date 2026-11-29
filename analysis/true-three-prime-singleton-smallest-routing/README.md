# Finish all balanced 2+1 three-prime routings

**单素数侧持有最小素数 \(q\) 的路由也有幂次节省。** 近等长区间用 Fouvry–Kowalski–Michel 的任意上端点估计，较长区间用 Vaughan–Weil。固定低模条件在近等长区间付出 \(O((1+P/q)\log q)\)，其中 \(P=X/(qr)\)。这个成本与长变量估计在 \(P/q=X^{1/250}\) 处接合，覆盖原来的整个平衡三素数带。

## 定理

沿用原生不同标签 \(s,t\le 2X\)，\(s\equiv t\pmod {16}\)，\(h=(t-s)/4\)。固定 \(432\mid J\) 和实际单元 \(B\equiv4\pmod {216}\)、\(B-s\equiv4\pmod {16}\)。在 \(I=(x_-,x_+]\subseteq(X,2X]\) 上，\(N_B\) 是该单元的实际整数数目。令 \(Z=X^\theta\)，其中 \(1/2<\theta<1\) 固定。

取三个不同的好素数，满足
\[
 X^{8/25}\le q<p<r\le X^{7/20},\qquad
 A_1X<pqr\le A_2X,\qquad
 p,q,r\equiv7\pmod {12},\qquad (pqr,Jh)=1 .
\]
这里 \(A_1,A_2\) 为固定正数，素数均在固定低筛界 \(W\) 以上。令 \(C_B(p,q,r)\) 计数 \(p,r\mid n-s,\ q\mid n-t\)。则
\[
 \sum_{q,p,r}W_h(pqr)
 \left(C_B(p,q,r)-\frac{N_B}{pqr}\right)
 \ll X^{1-1/8000}.
 \tag{1}
\]
\(W_h\) 是原最优 Selberg 平方的最低公倍数系数。取 \(W_h=1\) 也成立。界对标签、单元、两个真实端点以及每个固定 \(q,r\) 的附加内层区间裁剪一致。交换 \(s,t\) 得互补路由。保留原指数标签重数后，总误差为 \(O(X^{1-1/8000}M_X^2)\)。

与上一块合并时，把每一对同侧素数按 \(p<r\) 唯一排序。若单素数 \(q\) 最小，用本定理；若配对侧的 \(p\) 最小，用上一块。因此这条幂次界现在覆盖**该固定幂带内全部 \(2+1\) 路由**。

## 长度超过模数的素数和

固定 \(q,r\)，令 \(P=X/(qr)\)。非空内层有 \(p\asymp P\) 且 \(q<p\)，所以 \(P\gg q\)，常数可依赖乘积带。所需频率形如
\[
 K(p)=e_q(u\bar p+wp),\qquad u\ne0\bmod q .
\]

**近等长 \(P/q\le X^{1/250}\)。** Fouvry–Kowalski–Michel 定理 1.5 的式 (1.3) 对任意上端点 \(Y>2\) 给出
\[
 \sum_{\substack{\ell\le Y\\\ell\ {\rm prime}}}K(\ell)
 \ll Y(1+q/Y)^{1/12}q^{-1/64},
\]
这里取其参数 \(\eta=1/32<1/24\)。对应的是 \(u/x+wx\) 的秩一 Artin–Schreier 中间延拓。在零点有简单极点和 Swan 导数 1，至多再在无穷远有一个简单极点，故导数至多 5。零点的野分歧排除了线性加法特征，也排除了定理所说的 Kummer 与线性 Artin–Schreier 张量例外。该秩一层满足等型、纯权零和 Fourier 层条件，\(u,w\) 可以随模数变化。 [Fouvry–Kowalski–Michel，定义 1.3、定理 1.5、式 (1.3)](https://arxiv.org/pdf/1211.6043#page=3)

固定 \(p\bmod D\)，其中 \(D=J/4\)。展开模 \(D\) 的加法特征后，在每个周期块写 \(p=kq+t\)，\(0\le t<q\)，从而
\[
 e_D(ap)=e_D(akq)e_D(at).
\]
只把 \(e_D(at)\) 作模 \(q\) Fourier 完成，系数绝对值和为 \(O(\log q)\)。随后仍在**原素数 \(p\)** 上应用上述定理，用两个原上端点之差处理周期块的截断。周期数为 \(O(1+P/q)\)，因此固定低模的内层频率和为
\[
 \ll_D P(1+P/q)q^{-1/64}\log q
 \ll_D PX^{-1/1000}\log X.
\]
最后一步用 \(q\ge X^{8/25}\)。这里没有对 \(p-kq\) 施加素数条件。

**长变量 \(P/q>X^{1/250}\)。** 取 \(H=\lfloor P^{1/8}\rfloor\)，对 von Mangoldt 权用 Vaughan 恒等式。Type I 的相对界为
\[
 O\big((q^{-1/2}+P^{-3/4}\sqrt q)\log^C X\big).
\]
固定低模条件只把因子变量截到固定等差数列，可用 Weil 完成界。Type II 写 \(m\asymp M,\ n\asymp N\)，取 \(M\ge N\)，故 \(M\gg\sqrt P,\ N\gg P^{1/8}\)。在长轴作 Cauchy–Schwarz。模 \(q\) 相同的短因子对至多 \(O(N+N^2/q)\) 个。其他对的内和有非零逆元系数，且乘积截断相交后仍是一个区间。于是相对界为
\[
 O\!\left((N^{-1}+q^{-1/2}+\sqrt q/M)^{1/2}\log^C X\right).
\]
其中 \(\sqrt q/M\ll X^{-1/500}\)。去掉素数幂并分部求和后，仍有 \(PX^{-1/1000}\) 乘固定对数幂的节省。 [Weil，完整 Kloosterman 和界](https://pmc.ncbi.nlm.nih.gov/articles/PMC1079093/)

## 真实窗口与原权重

固定 \(p\bmod D\) 后，写
\[
 n=s+4rp(v_0+Dk),\qquad v_0rp\equiv(B-s)/4\pmod D.
\]
令 \(y(p)\) 为 \((h\bar r\bar p-v_0)\bar D\bmod q\) 的最小代表除以 \(q\)，以及
\[
 L_\pm(p)=\frac{(x_\pm-s)/(4rp)-v_0}{Dq}.
\]
那么精确有
\[
 C_B=\lfloor L_+(p)-y(p)\rfloor-\lfloor L_-(p)-y(p)\rfloor.
\]
非零弧段频率的逆元系数是 \(jh\bar r\bar D\ne0\bmod q\)。再付一个 \(\log q\) 完成弧段指示后，两种解析估计都给出 \(O(PX^{-1/2000})\) 的固定弧段误差。零频以实际素数个数作主项。将任意内层前缀分成 \(\lceil X^{1/4000}\rceil\) 段，段内两个端点各变化 \(O(X^{-1/4000})\)。以其极值夹逼，得到 \(O(PX^{-1/4000})\) 的一致前缀余项。均匀积分的区间长度为 \(|I|/(Jpqr)\)，换成 \(N_B/(pqr)\) 只付 \(O(1)\)。内层整除 \(h\) 的素数也只有 \(O(1)\) 个。

原系数由精确交错展开处理。令 \(g(p)=2/(p-2)\)，\(V_{h,d}\) 为排除 \(d\) 的原好平方自由除子和。对 \(d=1,q,r\)，
\[
 V_{h,pd}(Z/(pd))
 =\sum_{j\ge0}(-g(p))^j V_{h,d}(Z/(dp^{j+1})).
\]
这来自按好除子是否含 \(p\) 分解，且 \(V_{h,d}(y)=0\) 对 \(y<1\)，所以包括 \(pd=Z\) 的实际跳变。乘上 \(\lambda_{pd}\) 的原因子后，各项绝对值非增，总变差由几何级数控制。因 \(pqr>Z\)，\(W_h(pqr)\) 的六项展开只涉及这些内层系数和外层常数 \(\lambda_q,\lambda_r,\lambda_{qr}\)。因此可直接用原权重分部求和。最后 \(\sum_{q,r}P\ll X\log^2X\)，给出 (1)。

## 原生复验

两例都满足 \(q<p<r\)，并分别落在长变量和近等长分支。复验同时检查实际命中、互补路由、窗口端点、原系数的符号，以及 \(p^2<Z\) 时确实存在的排除修正。两例的 \(p\bmod q\) 在低模上均不是单位，这也直接反控了丢掉周期指标的做法。

运行 `python3 verify.py`。结合 [#587](https://github.com/Samsen879/a303656/pull/587) 得到指定平衡幂带的所有 2+1 路由。三素数同标签、其它模数带和整个筛余项仍未处理。
