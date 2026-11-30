# Signed centering on the actual Boolean middle band

Depends on the window and normalization in [#553](https://github.com/Samsen879/a303656/pull/553), the switch in [#780](https://github.com/Samsen879/a303656/pull/780), and the block obstruction in [#782](https://github.com/Samsen879/a303656/pull/782). The #553 divisor-tail proof extends to any fixed polynomial moment of D(h): replace 3^ω(e) by C^ω(e) throughout. The order-group bound becomes a fixed power of log(2T); dyadic division by T remains summable. The short divisor cutoff and the Rankin tail still give o(1). This note controls the model-to-model correction, not the coupled real Boolean remainder. The executable only checks the finite identity.

**可以把遗漏赋值门的负项与重新中心化的正项合在一起，并在增长模数下证明它们的净修正是低阶。** 这个结论对 #553 的真实商窗和原 \(\log p\) 权成立。与此同时，修正的绝对值总量仍可达到两倍模型主项，因此逐门取绝对值会丢掉已经可证的抵消。余下的真实 Boolean 双线性项仍待估计，最佳 \(\pi/2\) 上界未变。

## 1. 精确的有符号中心化

沿用 #553 的真实有序标签对及其重数。每对把较大的标签记作 \(t\)，较小的记作 \(s\)，令 \(h=(t-s)/4>0\)。对固定 \(0<\alpha<\beta<1\)，考虑原商窗
\[
X^\alpha<p\le X^\beta,\quad p\equiv1\pmod4,\quad
\frac{X-t}{4}<pk\le\frac{2X-t}{4},\quad pk\equiv r_{s,t}\pmod{108},\quad k\ge1.
\]
\(p\) 取素数。令 \(\langle f\rangle_X\) 表示在这些行上按 \(b(k)\log p/(2ZM_X^2)\) 求和，其中 \(X=432Z,\ L=\log X,\ M_X=L^2/(\log3\log5)\)。写 \(w=pk+h\)，\(b\) 为真实两平方布尔指示。 [#553 的真实标签与窗口](https://github.com/Samsen879/a303656/pull/553/files)

取 \(Q=108\prod_{\ell\in A}\ell^{2r_\ell}\)，其中 \(A\) 为惯性素数集，\(\ell\ge7\)。给定不交的惯性素数集 \(F\)，置 \(Q^+=Q\prod_{\ell\in F}\ell^2\)，并令
\[
m_D(w)=K_{\rm LR}\beta_D(w)/\sqrt L,\qquad
G_F(w)=\mathbf1_{\{v_\ell(w)\ne1\ \forall\ell\in F\}}.
\]
这里 \(\beta_D\) 是真实两平方的同余首项。由于 \(b\) 和 \(m_{Q^+}\) 在 \(G_F=0\) 处同时为零，有限窗内有精确恒等式
\[
\boxed{\displaystyle
\langle b-m_Q\rangle_X
=\langle G_F(b-m_{Q^+})\rangle_X
+\langle m_{Q^+}-m_Q\rangle_X .}
\tag{1}
\]
最后一项同时包含失败区的负质量与通过区的正补偿。

## 2. 增长模数下的净修正界

设 \(F\) 中所有素数大于 \(Y\ge7\)，允许 \(Q,F,Y\) 随 \(X\) 增长。只要 \(\log Q^+\le (1-\beta)L/4\)，就有
\[
\boxed{\displaystyle
|\langle m_{Q^+}-m_Q\rangle_X|
\ll_{\alpha,\beta}
\left(\frac{\log(2Q^+)+\log(2L)}{L}\right)^{1/5}
+\frac1{\sqrt{\log Y}}
+\sqrt{\frac{\log(2L)}L}.}
\tag{2}
\]
特别地，\(\log Q^+=o(L)\) 且 \(Y\to\infty\) 时，(1) 把原偏差转移到通过区，误差为 \(o(1)\)。

**窗口计数。** 对每个前缀端点 \(y>X/L^3\)，在商 \(k\le y/p\) 上按模 \(Q^+\) 计数。每个非零首项余类先精确除以其强制的惯性平方因子 \(d^2\mid Q^+\)，再对商应用单位余类估计。除法后有效长度至少 \(X^{1-\beta}/(L^3Q^+)\)。Balog–Wooley 引理 2.1 的相对误差、以及将 \(\log(y/(pd^2))\) 换成 \(L-\log p\) 的误差，都被 (2) 的第一项控制。对 \(y\le X/L^3\)，使用 \(\sum_{p\mid u}\log p\le L\) 和 \(\sup\beta_{Q^+}=O(L)\) 直接支付。左右前缀分别处理，裁短窗仍保留其实际长度。 [Balog–Wooley，引理 2.1](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

**有符号的局部因子。** 在上述前缀的主项中，固定 \(h\) 和模 \(Q\) 的目标坐标。按新增坐标平均时，商轴的密度是 \(\beta_{Q^+}(pk)\)。因此从 \(m_Q\) 改成 \(m_{Q^+}\) 给整个主项乘上
\[
\prod_{\ell\in F} C_\ell(h),\qquad
C_\ell(h)=\frac1{\ell^2}\sum_{v\bmod\ell^2}
 \beta_{\ell^2}(v)\beta_{\ell^2}(v+h).
\]
单位、赋值 \(1\)、零类的局部系数为 \(1+1/\ell,0,1\)。直接求和给出
\[
C_\ell(h)=1-\ell^{-2}\quad(\ell\nmid h),\qquad
1\le C_\ell(h)\le 1+\ell^{-1}\quad(\ell\mid h).
\]
这个中心化保留了**两个**首项系数的乘积。只在第一轴以均匀余类平均会把共根项漏掉。

具体地，令 \(D(h)=\prod_{\ell\mid h,\ \ell\ge7,\ \ell\equiv3(4)}(1+3/\ell)\)。将局部乘积作差并望远镜展开，连同旧模 \(Q\) 的局部因子在内，绝对值由常数乘
\[
D(h)\left(Y^{-1}+\sum_{\substack{\ell>Y\\\ell\mid h}}\ell^{-1}\right)
\]
控制。这里两个模型用同一个素数调和权和同一个真实窗口长度。共享标签平均上，\(D(h)^3\) 有界。#553 的除子尾证明可直接用于这一幂次，因展开后每个平方自由除子的权至多 \(C^{\omega(e)}/e\)，其中 \(C\) 固定，原证明按完整乘法阶数分组。另一方面，固定三个指数并数第四个给出
\[
\frac1{M_X^2}\sum_{s,t}\sum_{\substack{\ell>Y\\\ell\mid h}}\frac1\ell
\ll \frac1{\log Y}+\frac{\log(2L)}L .
\]
对 \(\ell\le L^2\)，这里用 \(\operatorname{ord}_\ell(9)\ge\log\ell/\log9\) 与指数计数的 \(O(1/L)\) 端点项。对 \(\ell>L^2\)，用 \(h=O(X)\) 直接数不同素因子。由 Cauchy–Schwarz 和 \(\sum_{\ell\mid h}1/\ell\ll D(h)\) 得到 (2) 的余下两项。全过程按实际标签对求和。 [#553 的完整指数周期与除子尾](https://github.com/Samsen879/a303656/pull/553/files)

## 3. 绝对值反控与剩余目标

取 \(Q=108\)、\(Y=\log L\)，并令 \(F\) 包含 \((Y,L^{1/3}]\) 中全部惯性素数。此时 \(\log Q^+=O(L^{1/3})\)。通过区的**旧模型**质量趋于零：在每个新增坐标，若 \(\ell\nmid h\)，其通过因子为 \(1-(\ell^2-1)/\ell^3\)。共根行的损失仍由一个 \(D(h)\) 支付。故该质量至多为常数乘这些通过因子的乘积，加上 (2) 所用的前缀计数误差；乘积趋于零。

而 \(m_{Q^+}\ge m_Q\) 在通过区成立，失败区则 \(m_{Q^+}=0\)。因此这个**增长族**满足
\[
\langle m_{Q^+}-m_Q\rangle_X=o(1),
\qquad
\langle|m_{Q^+}-m_Q|\rangle_X
=2\langle m_Q\rangle_X+o(1).
\]
旧模型质量趋于正值
\((\sqrt{1-\alpha}-\sqrt{1-\beta})K_{\rm LR}^2/9\)。
这给出了逐门绝对值法在实际归一化下的反控。

剩下的双线性估计可以精确写成对
\[
\frac1{2ZM_X^2}\sum_{s,t}\sum_p \log p
\sum_{\substack{k\ge1,\ pk\in J_{s,t}\\pk\equiv r_{s,t}\ (108)}}
 b(k)\,G_F(pk+h)\bigl[b(pk+h)-m_{Q^+}(pk+h)\bigr]
\]
的**有符号**上界。对于上一轮的宽中段 \((\alpha,\beta)=(\delta,1-\delta)\)，若其上极限在固定模链及 \(\delta\downarrow0\) 的既定顺序下能压到 \(\eta I_*\)，其中 \(I_*=\mathcal H/16\)、\(\eta<\pi/2-1\)，才会严格改善原 Boolean 上界。(2) 支付了中心化修正，未提供这个双线性估计。

## 精确复验

以下以原生全窗和裁短窗检验 (1)。每个素数分别核对，所以恒等式对原 \(\log p\) 权精确成立。输出末两列是去掉共同尺度和对数权后的模型负修正与正补偿。

```python
from fractions import Fraction as F
from math import isqrt

def g(w,q):
    return F(1) if w%q**2==0 else F(0) if w%q==0 else F(q+1,q)

for X,s,t,a,rows in (
    (442368,152,3368,220,(7,11)),
    (1769472,3152,2130272,4,(7,11,19)),
):
    lo,hi = max(0,(X-t)//4),(2*X-t)//4
    h,r = (t-s)//4,((a-t)//4)%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    count,cold,hot = 0,F(0),F(0)
    for p in range(5,hi+1,4):
        if not X<p**4<=X**3 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        first = lo//p+1
        first += (r*pow(p,-1,108)-first)%108
        true,passed,old,new = 0,F(0),0,F(0)
        for k in range(first,hi//p+1,108):
            if not b[k]:
                continue
            w = p*k+h
            m = F(1)
            for q in rows:
                m *= g(w,q)
            assert m or not b[w]
            true += b[w]
            old += 1
            new += m
            passed += (b[w]-m)*bool(m)
            cold -= not m
            hot += max(m-1,0)
        assert true-old == passed+new-old
        count += old
    print(X,(lo,hi),rows,count,cold,hot)
```

```text
442368 (109750, 220342) (7, 11) 428 -100 6184/77
1769472 (0, 352168) (7, 11, 19) 1508 -383 45751/133
```
