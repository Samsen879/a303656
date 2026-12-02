# True prime plus P3 via actual moving complementary-conductor averaging

**按 \(M=168Aq\,\ell d\) 重组，再对实际移动的 \(R=Sr_1\) 作全余类均方，可以无条件越过 #1417 的单纤维障碍。** 在 #1402 的完整原生盒上，额外筛除数水平可取 \(D=X^\kappa\)，任意固定 \(\kappa<.481\)。取 \(\kappa=.470\)，原窗口和原权 \(2\log q/\log X\) 下的「真素数 \(r_2\) 加 \(\Omega(p)\le3\)」计数为 \(\asymp X\log X\)。素因子按重数计。此结果属于 #1402 的放宽计数，原双真素数扇区、Boolean 协方差和例外率仍开放。 [#1402 原盒与参考量](https://github.com/Samsen879/a303656/pull/1402/files) · [#1417 单纤维障碍](https://github.com/Samsen879/a303656/pull/1417/files)

### 1. 实际 CRT 地址与双线性预算

固定一对原生标签 \(s,t\)，令 \(h=(s-t)/9\ne0\)、\(C=Aq\)，保留干净门 \((C,R)=(CR,h)=1\)。将单标记项的额外除数写成 \(e=\ell d\)，普通下筛则直接用 \(e=d\)。原方程和实际端点为
\[
Rr_2-Cp=h,\qquad
\frac{X-t}{9R}<r_2\le\frac{2X-t}{9R}.
\]
原低模地址 \(p_*\bmod168\) 是单位。若 \((e,168R)>1\)，干净门与低模地址排除 \(e\mid p\)。其余情形取 \(P_e\equiv p_*\pmod{168}\)、\(P_e\equiv0\pmod e\)，则原素数进程恰为
\[
M=168Ce,\qquad a\equiv(h+CP_e)R^{-1}\pmod M.
\]
若 \((a,M)>1\)，窗内无命中，因为 \(r_2>M\) 在下述整个应用范围成立。对约化地址，关键是
\[
Ra\equiv h\pmod{Ce}.
\tag{1}
\]
因此，在任意 \(R\asymp Z\) 的二进箱中，**同一个 \(M,a\) 至多读到 \(O(1+Z/M)\) 个实际 \(R\)**。这对同一 \(M\) 下所有 \(A,q,\ell,d\) 分解同时成立，因为投影模数总是 \(Ce=M/168\)。每个 \(R\) 的 \(Sr_1\) 分解唯一，\(S\) 只含分裂素因子。无需估计这些 \(R\) 在进程中的均匀性。 [#1398 原低模地址](https://github.com/Samsen879/a303656/pull/1398/files)

令 \(T\asymp X/Z\) 并取足够大的常数，使实际素数窗含于 \([1,T]\)。设
\[
E_M(a)=\max_{v\le T}\left|\vartheta(v;M,a)-\frac{v}{\varphi(M)}\right|.
\]
同一 \(M\) 的全部 \(C,e\) 分解及标记选择至多贡献 \(\tau(M)^{O(1)}\) 条，允许原筛系数和权随纤维变化。先按 \(M,R\) 取所有相容地址中的最大误差，再作 Cauchy–Schwarz。由 (1)，在 \(M\asymp U\le Z\) 的箱内，总绝对误差至多
\[
\begin{aligned}
&\ll \left(Z\sum_{M\asymp U}\tau(M)^{O(1)}\right)^{1/2}
    \left(\frac ZU\sum_{M\asymp U}\sum_{(a,M)=1}E_M(a)^2\right)^{1/2}\\
&\ll Z(\log X)^{O(1)}
    \left(\sum_{M\asymp U}\sum_{(a,M)=1}E_M(a)^2\right)^{1/2}.
\tag{2}
\end{aligned}
\]
第二步用固定幂除数矩。两个真实端点各付一次最大端点误差，部分求和转为不带对数的真素数计数。这里取的是**原纤维误差的绝对和**，因此也覆盖上下筛的任意符号系数。

为明确所用均方范围，对 \(U\le T\)，经典乘法大筛和 Siegel–Walfisz 给出
\[
\sum_{M\asymp U}\sum_{(a,M)=1} E_M(a)^2
 \ll_B T^2(\log T)^{-B}+TU(\log T)^{O(1)} .
\tag{3}
\]
一个最大端点证明是先把字符按本原导子 \(H=(\log T)^J\) 分开。小导子用 Siegel–Walfisz，任取 \(J\) 后可支付其至多 \(O(H^2)\) 个字符。大导子在每个固定二进子区间上先作余类 Parseval。导子 \(v\) 在 \(M\asymp U\) 中所有倍数的 \(1/\varphi(M)\) 权和为 \(\ll(\log T)^{O(1)}/v\)。故每个导子箱 \(v\asymp V\) 的乘法大筛成本为 \((T+V^2)(\log T)^{O(1)}/V\) 乘该子区间的系数平方和。每一层子区间不交，再以二进前缀分解取最大端点，只损失对数幂。合计得到 \((T^2/H+TU)(\log T)^{O(1)}\)。从诱导字符恢复本原字符，每个素数和只差整除 \(M\) 的素数，点态 \(O(\log M)\)，也在 (3) 的预算内。 [Montgomery–Vaughan，乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

原盒给出 \(C\le X^{.012}\)、\(Z\ge X^{.505}/2\)、\(T\gg X^{.493}\)。当 \(e\le X^\kappa\) 且 \(\kappa<.481\) 时，全部 \(M\le168X^{.012+\kappa}\) 满足 \(U\ll T X^{-(.481-\kappa)}\)。由 (2)–(3)，每个 \(Z,U\) 箱的余项为
\[
\ll_B X(\log X)^{-B}
  +X(\log X)^{O(1)}\sqrt{U/T}.
\]
取足够大的 \(B\) 后，每标签对的总余项为 \(O_B(X(\log X)^{-B})\)，可再对完整原标签求和。这个预算同时覆盖低标记带和用于下筛的未标记项。

### 2. 在完整盒上代入 \(P_3\)

取 \(z=X^{.115},\ y=X^{.380},\ D=X^{.470}\)。保留 #1405 的单标记权形式，惩罚倍数改为 \(38/53\)。对平方自由且 \(\Omega(p)\ge4\) 的 \(p\le X^{.990}\)，有
\[
\frac{38}{53}\left(4-\frac{.990}{.380}\right)=1,
\]
故其权非正。平方因子行仍按 #1405 的整数倍数界删除，代价 \(o(X\log X)\)。下筛取 \(z^4=X^{.460}\)。每个惩罚项使用 \(\ell d\le X^{.470}\)，需要时把上筛界降为 \(D/\ell\)，其最低指数仍为 \(.090\)。这两项都在新余项预算内。 [#1405 权重、短筛界及重复素因子处理](https://github.com/Samsen879/a303656/pull/1405/files)

以原参考量 \(\sum_{\mathfrak f}(2\log q/L)B_{\mathfrak f}V_{\mathfrak f}(z)\asymp XL\) 为单位，再除以 \(2e^\gamma\)，下筛主系数是 \(\log 3/4>1/4\)，标记上筛惩罚至多为
\[
\frac{38}{53}\int_{.115}^{.380}
\frac{1-v/.380}{v\min\{3,(.470-v)/.115\}}\,dv
<\frac4{25}.
\]
净余量严格超过 \(9/100\)。权逐点至多为 \(1\)，所以这给出原权下的 \(\gg XL\) 真素数加 \(P_3\) 计数。因粗筛界 \(z\) 与 #1402 相同，其 \(O(XL)\) 上界也适用。 [Jurkat–Richert 线性筛](https://doi.org/10.4064/aa-11-2-217-240)

### 精确复验

积分核在两个分支都递减，左矩形和给有理上界。第二段是 \(D=1\) 的有限原生 CRT 命中，验证两个真实端点与投影 (1)。有限行用于复验地址，宏观盒的结论来自 (2)–(3)。



Run `python3 -I -B verify.py` for exact constants and native CRT endpoint controls. This is a relaxed prime-plus-P3 lower bound, not a true prime-pair bound.
