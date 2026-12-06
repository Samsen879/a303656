# Uniform rational-slope height cutoff for frozen H91 Pell covers

Extends the effective two-field method to every rational slope of absolute value <10 in the stated denominator/offset box, including split, same-field and different-field cases. Uniform cutoff e<10^228<E. Does not exclude arbitrary integer coordinates or yield a tenth positive; exact controls replayed, independent proof review queued.

两域方法已推广到**全部有理斜率 \(|a/q|<10\)**，包括首系数为平方、第二个 Pell 域等于原域，以及真正的双二次域三种情形。具体地，冻结轨道上没有下列坐标图的命中：
\[
x=\frac{aZ^2+c}{q},\qquad
1\le q\le10^{48},\quad |a|<10q,\quad |c|\le10^{130}.
\]
即使允许另一坐标 \(Y\) 取值于 \(\mathbb Q(\sqrt{10})\)，仍然无命中。参数可以随冻结相位改变。统一截止是原指数 **\(e<10^{228}<E\)**，无需展开冻结整数或枚举到截止。

### 统一界

令 \(K=\mathbb Q(\sqrt{10})\)、\(T=\gamma^e\)，并记
\[
\begin{aligned}
D&=100q^2-a^2>0,&
b&=36q^2-2ac,&
C&=5q^2-c^2,\\
H&=\max(2,q,|c|),&
L&=1+\log(2000q^2)+\log H.
\end{aligned}
\]
若 \(e\ge1000\) 且 \(W(Z_e)-x^2\) 在 \(K\) 中为平方，则
\[
\boxed{e<10^{26}q^4L^2(1+\log(60e)).}
\]

乘掉分母后，\(q^2(W-x^2)=DZ_e^4+bZ_e^2+C\) 是整数。一个整数在 \(K\) 中为平方，只能是 \(d_0y^2\)，其中 \(d_0=1\) 或 \(10\)，\(y\in\mathbb Z\)。取 \(y\ge0\) 并令
\[
d=Dd_0,\quad X=2DZ_e^2+b,\quad
\alpha=X+2y\sqrt d,\quad
\Delta=b^2-4DC,\quad \kappa=D/250.
\]
原式给 \(X^2-4dy^2=\Delta\)。

只须处理 \(\log H\le e\)，因为另一情形已满足所证上界。由 \(2^{26}<\gamma<2^{27}\) 得 \(T^2>10^8H^4\)。又有 \(|b|\le56H^2\)、\(|\Delta|<10^4H^4\)。代入 \(1000Z_e^2=T^2-2+T^{-2}\)，得到 \(X>T^2/1000\)、\(|X-2y\sqrt d|<1\)、\(1<\alpha<2H^2T^2\)，以及
\[
\left|\frac{\alpha}{\kappa T^2}-1\right|<\frac{10^5H^2}{T^2}<\exp(-e). \tag{1}
\]

- **\(d\) 是平方。** 此时 \(X-2y\sqrt d\) 是整数，绝对值小于 1，故 \(\Delta=0\)。但
  \[
  25\Delta=4q^2\big((50c-9a)^2-44D\big).
  \]
  \(d\) 为平方时，\(D\) 的平方类是 \(1\) 或 \(10\)，所以 \(44D\) 非平方，矛盾。
- **\(\mathbb Q(\sqrt d)=K\)。** 取 \(\beta=\alpha/T^2-\kappa\)。\(250\beta\) 是代数整数。由 (1) 和 \(\bar\alpha=\Delta/\alpha\) 得 \(|\beta|<10^5H^4/T^2\)、\(|\bar\beta|<2\cdot10^7H^4\)。故 \(|N(250\beta)|<10^{18}H^8/T^2<1\)，只能 \(\beta=0\)。这会迫使 \(b=\kappa,\ \Delta=\kappa^2\)，进而 \(C=0\)，与 \(c^2=5q^2\) 不可能矛盾。
- **\(\mathbb Q(\sqrt d)\) 与 \(K\) 不同。** 若 \(\Delta=0\)，则 \(\alpha=0\)，已被 \(X>0\) 排除。对 \(\Delta\ne0\)，(1) 左侧非零，因为两域交于 \(\mathbb Q\)，而 \(T^2\) 不是有理数。

最后一种情形需要统一控制第二个 Pell 单位。对任意非平方整数 \(d\ge2\)，连分数完全商的状态 \((P,Q)\) 满足 \(0\le P\le\sqrt d,\ Q\mid d-P^2\)。用 \(\tau(n)\le2\sqrt n\) 计数，周期长度至多 \(4d\)。Lagrange 的 Pell 构造至多用 \(8d\) 项，且各项至多 \(2\sqrt d\)。用收敛分数递推得到一个范数一单位 \(\varepsilon>1\)，满足
\[
\log\varepsilon\le20d\log(2d)\le20000q^2L .
\]
这是对实际第二域的上界，无须计算盒内任何巨大调节子。

写 \(\alpha=\alpha_0\varepsilon^n\)，其中 \(1\le\alpha_0<\varepsilon\)。则 \(0\le n<60e\)，并且 \(|\alpha_0'|\le10^4H^4\)。在四次实复合域上，对
\[
(\alpha_0/\kappa)\varepsilon^n\gamma^{-2e}-1
\]
应用 Matveev 的实数乘积型下界。由上述两嵌入界，三个高度参数可取 \(10^5q^2L,10^5q^2L,200\)，指数界取 \(60e\)。若有零指数或底数为 1，则删掉该项。标准系数乘这三个参数，小于 \(10^{26}q^4L^2\)。与 (1) 比较即得统一界。盒内 \(L<700\)，代入 \(e=10^{228}\) 已有矛盾，且 \(e/(1+\log(60e))\) 此后递增。

**整数控制。** 原指数 8 的同一组真实高斯坐标，用来校准 \(a/q=6,90/11,7,257/37\) 四条图。四条都在原整数等式中命中，分别检验了平方、同域和异域分支。另有 \((a,q,c)=(-250,30,-23)\) 的真实 \(\Delta=0\) 系数控制。它们均未进入冻结纪录。九个原整数正项、47 个负条件和 \(e=73\) 保护读数已复验。超出所述斜率或预算的整数表示仍开放，第十个冻结正项仍未知。

### 完整标准库复验

Run `python3 -I -B check.py` from this directory.

```text
envelope 34012224000000000000000000 frozen cutoff exponent 228
actual off-orbit control 8 6 1 64 split 124
actual off-orbit control 8 90 11 4000 matched 125
actual off-orbit control 8 7 1 51 distinct 124
actual off-orbit control 8 257 37 70851 distinct 126
zero norm branch 27500 20900 3971 0
protected 9/47/e73 checked
```

Reference: [Matveev (2000)](https://doi.org/10.1070/IM2000v064n06ABEH000314).
