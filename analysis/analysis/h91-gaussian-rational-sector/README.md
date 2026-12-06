# Exclude narrow rational-direction sectors for frozen H91 norms

Projects every actual representation onto primitive integer directions of squared norm ≤10^6 and uses a second Pell form to obtain quantitative transverse bounds, stronger on the diagonal. These are narrow sectors and not a global angular exclusion. All controls and 9/47/e73 replayed; independent proof queued. No tenth positive.

得到了一条覆盖**非平方方向范数**的高斯坐标扇区定理。对任何实际冻结表示 \(x^2+y^2=W(Z_e)\)，以及任意原始整数方向 \((u,v)\) 满足 \(1\le u^2+v^2\le10^6\)，都有
\[
\boxed{|uy-vx|>10^{\,10^{198}}.}
\]
特别地，对角线方向有更强的
\[
\boxed{|x-y|>10^{\,10^{204}}.}
\]
这约束的是整数横向投影。对应的角度下界还要除以 \(\sqrt{(u^2+v^2)W}\)，所以这些是围绕指定有理方向的窄排除扇区。它们不覆盖所有方向，也没有给出第十个冻结正项。

### 投影与三类方向

设 \(N=u^2+v^2\)，取
\[
P=ux+vy,\quad Q=uy-vx,\quad X=50Z^2+9 .
\]
则 \(P^2+Q^2=NW\)，而 \(25W=X^2+44\)，给出直接的第二个 Pell 式
\[
(5P)^2-NX^2=44N-25Q^2=:C .
\tag{1}
\]
若用候选 \(P,Q\) 反向重构，还必须检查 \(N\mid uP-vQ\) 和 \(N\mid vP+uQ\)。以下用于否决实际表示，只需要正向恒等式。因 \((u,v)\) 原始，11 不整除 \(N\)，所以 \(C\ne0\)。

1. **\(N\) 是平方。** 换整体符号使 \(P\ge0\)。两整数 \(5P\pm\sqrt N X\) 的乘积为 \(C\)，故 \(|C|\ge\sqrt N X\)。只要 \(Z^2>\sqrt N\)，就有 \(C<0\) 及 \(Q^2>2\sqrt N Z^2\)。
2. **\(N\) 的平方类是 10。** 写 \(T=\gamma^e,\ \kappa=\sqrt N/10,\ \alpha=5P+\sqrt N X\)。令 \(H=\max(2,N,|Q|)\)。假设 \(H\le T/4000\)。由 (1) 得 \(\alpha>\sqrt N T^2/80\)、\(|\bar\alpha|<5600H^2/(\sqrt N T^2)\)，并有
   \[
   \alpha=\kappa(T^2+178+T^{-2})-\bar\alpha.
   \]
   对 \(\beta=\alpha/T^2-\kappa\)，\(10\beta\) 是原 Pell 域的代数整数。两嵌入分别给 \(|\beta|<20\sqrt N/T^2\)、\(|\beta'|<5700H^2/\sqrt N\)。其范数绝对值小于 1，故 \(\alpha=\kappa T^2\)。但同域共轭此时给 \(2\sqrt N X=\kappa(T^2+T^{-2})\)，与确切常数项 \(178\kappa\) 矛盾。因此在 \(N\le T/4000\) 时，\(|Q|>T/4000\)。
3. **其余方向，包括 \(N=2\) 的对角线。** 令 \(J=1+\log(2N)\)。对 \(e\ge1000\)，得到
   \[
   \boxed{e<10^{20}NJ\,\bigl(NJ+1+\log H\bigr)(1+\log(60e)).}
   \tag{3}
   \]
   这允许方向随 \(e\) 改变。证明只须处理 \(\log H\le e\)。此时上述 \(\alpha\) 和 \(\bar\alpha\) 的界仍成立，且
   \[
   0<\bigl|\alpha/(\kappa T^2)-1\bigr|<200/T^2<\exp(-e).
   \]
   非零性来自 \(\mathbb Q(\sqrt N)\cap\mathbb Q(\sqrt{10})=\mathbb Q\) 和 \(T^2\notin\mathbb Q\)。取第二个 Pell 域的范数一单位 \(\varepsilon\)，由连分数状态计数可取 \(\log\varepsilon\le20N\log(2N)\)。写 \(\alpha=\alpha_0\varepsilon^n\)，使 \(1\le\alpha_0<\varepsilon\)。由 \(\alpha<\sqrt N T^2\) 得 \(n<60e\)，且 \(|\alpha_0'|<70H^2\)。对 \((\alpha_0/\kappa)\varepsilon^n\gamma^{-2e}-1\) 用 Matveev 的实数乘积型下界。次数为 4，三个高度参数可取 \(100(NJ+1+\log H),100NJ,200\)，指数上界为 \(60e\)。标准系数乘这些参数，小于 \(10^{20}NJ(NJ+1+\log H)\)。与显式上界比较即得 (3)。

当 \(N\le10^6\) 时，在 \(e=10^{229}<E\) 代入 \(J<20\) 和 \(\log H\le 3\cdot10^{198}\)，(3) 已矛盾。因 \(e/(1+\log(60e))\) 递增，所有冻结相位都被这一阈值覆盖。对 \(N=2\) 用 \(J<3\)，可把阈值提高到 \(10^{10^{204}}\)。前两类给出更大的 \(Z\) 量级下界。

**原式控制。** 同一个真实离轨指数 8 的高斯表示，分别用 \((3,4),(1,3),(1,1),(2,3)\) 投影，直接核对了三种域型的 (1) 及整数逆投影。冻结对照中，对角线候选 \(Q=3\) 的 \(P^2=2W-9\) 在模 5、7、11 都通过，到模 53 则读成非平方 51。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已复验。没有展开冻结大整数或写入 GitHub。

### 完整标准库复验

Run `python3 -I -B check.py` in this directory.

```text
projected exclusions: height 1000000 log10 floor power 198 diagonal 204
literal off-orbit 8 3 4 rational 415
literal off-orbit 8 1 3 matched 415
literal off-orbit 8 1 1 distinct 413
literal off-orbit 8 2 3 distinct 415
diagonal Q=3 passes 5,7,11; fails 53
protected 9/47/e73 checked
```

Reference: [Matveev (2000)](https://doi.org/10.1070/IM2000v064n06ABEH000314).

