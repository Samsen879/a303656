**压力测试后，显式 \(\eta_{\rm raw}\) 可以接上 #1534。** 我在 Chamizo 1999 原文确认了一处二倍归一化冲突，并独立重建了卷积与二进递推。修正后的证明给出一个符号化、可计算的 \(X_0\)。按 #1534 冻结的转移和选择器证书，对每个实数 \(X\ge X_0\)，在 \(X<n\le2X\) 的 **71、179 两个模 216 切片**中，真实无表示比例均严格低于 #1520 的 \(226.891950647694\) ppm。这里给的是这两格的有限窗结论。

### 原文核对与反控

Chamizo 1999 Lemma 2.2、式 (2.1) 和 2022 Lemma 2.1 的逐步递推是
\[
 S(x,m)=
 \begin{cases}
 S(x/2,m/2), &v_2(m)=1,\\
 2A(x,m)-S(x/2,m/2), &v_2(m)\ge2 .
 \end{cases}
\]
\(A\) 要求两对坐标分别同奇偶。1999 原文把末项写在 \(v_2(m)=1\) 的一级，再应用第一式，才得到奇行列式末项。独立验证如下。偶范数可在 Gaussian 整数中除以 \(1+i\)。当 \(m\equiv2\bmod4\) 时，两个奇范数不能同时表示。当 \(4\mid m\) 时，偶范数解全部通过奇偶匹配，奇范数解恰好一半通过，因为交换一对坐标给出配对。这也覆盖 \(x=0\) 和 \(r(0)=1\)。[Chamizo 1999，§2，原版 PDF](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja) · [Chamizo 2022，Lemma 2.1 与 Proposition 2.2](https://link.springer.com/article/10.1007/s00009-021-01959-3)

发现两处发布前值得明确写出的归一化检查：

- **旧卷积的二倍冲突。** 1999 Proposition 2.3 印出的卷积前因子是 \(1/(2\pi\sinh^2(\Delta/2))\)，其 Lemma 2.4 的变换及同页证明使用质量为一所需的 \(1/(4\pi\sinh^2(\Delta/2))\)。取原球半径 \(3\Delta\)，在球心处，按前一个字面因子计算的下卷积值是 \(2\)，锐球值为 \(1\)。以下证明直接使用质量为一的新核。
- **二进主系数须保留 \(A\) 的二进除数因子。** 去掉公共 \(\sigma_{-1}(u)\) 后，\(c_0=8,c_1=4\)，而
  \[
  c_k=12\sum_{j=0}^{k-2}2^{-j}-\tfrac12c_{k-1}\quad(k\ge2).
  \]
  因此 \(c_2=10,c_3=13,c_4=29/2\)。把第一项固定成 \(12\) 会在 \(k=3\) 给出 \(7\)。修正递推给出 \(\kappa(2^ku)=8|2^{k+1}-3|\,\sigma_{-1}(u)/2^k\)，与原文主项一致。[Chamizo 1999，Proposition 2.3、Lemma 2.4 与 Theorem 3.1](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja)

### Hecke 算子与显式移位误差

对四坐标用矩阵
\[
 M=\begin{pmatrix}a+c&b+d\\d-b&a-c\end{pmatrix}.
\]
其行列式为 \(m\)，且 \(u(Mi,i)=(c^2+d^2)/m\)。奇行列式时，逆映射的整数条件恰为 \(M\bmod2\in\{I,S\}\)，其中 \(S\) 交换两坐标。这个模 2 子群固定 \((1,1)\)，故在 \(g=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\) 下共轭到 \(\Gamma_0(2)\)，且 \(g^{-1}i=(i-1)/2\)。

在奇 \(m\) 的每个 Hermite 左陪集，取代表 \(\left(\begin{smallmatrix}a&2j\\0&d\end{smallmatrix}\right)\)，其中 \(ad=m,\ 0\le j<d\)。由于 \(d\) 奇，\(2j\) 遍历模 \(d\)；代表模 2 为 \(I\)，故左乘因子确在 \(\Gamma_\theta\)。共轭后的代表覆盖完整奇行列式 Hecke 算子。对 \(A(4x,4m)\)，矩阵全偶，除以 2 后得到完整模群的行列式 \(m\) 算子。谱侧前因子均为 \(2\sqrt m\)，来自对 \(\pm I\) 取商及 \(T_m\) 的 \(m^{-1/2}\) 归一化。常数谱特征值是 \(\sigma(m)/\sqrt m\)，两群面积分别为 \(\pi\) 和 \(\pi/3\)，因此原始球主项分别为 \(8\sigma_{-1}(m)x\) 与 \(24\sigma_{-1}(m)x\)。在 \(\Gamma_\theta\) 坐标里照搬 \(b=0,\dots,d-1\) 会失败，例如 \((a,b,d)=(1,1,3)\)。行列式 \(9\) 的 **13** 个代表中恰有一个标量类，须保留它才能使用完整 Hecke 递推。[Chamizo 1999，Lemmas 2.1–2.2](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja)

显式结算如下。取 \(Y\ge1,\ 0\le x\le Y,\ 1\le m\le Y\)，令
\[
 D=2^{10\,2^{257}},\qquad \omega=Y^{-1/16},\qquad \vartheta=7/64 .
\]

1. **局部谱质量。** 热时间 \(T^{-2}\) 的核乘 \(e^{1/(4T^2)}\)，谱乘子即 \(e^{-t^2/T^2}\)。在热核积分中用 \(\cosh s-\cosh r\ge(s^2-r^2)/2\)，代入 \(s^2-r^2\) 后做 Gaussian 积分，得到 \(T^2e^{-T^2r^2/4}/(4\pi)\)。位移不超过 \(r\) 的 det \(1\) 矩阵，其四个和差半坐标均在 \([-\sqrt{1+v},\sqrt{1+v}]\cap\tfrac12\mathbb Z\)，其中 \(v=\sinh^2(r/2)\)，故计数至多 \(625(1+v)^2\)。按 \(j/T\le r<(j+1)/T\) 分层，\(T\ge1\) 时
   \[
   e^{-j^2/4+2(j+1)}\le e^{10}e^{-j^2/8}\le3^{10}(8/9)^j .
   \]
   这给出热加权谱质量 \(<10^9T^2\)，以及 \(|t|\le T\) 的谱质量 \(<3\cdot10^9T^2\)，包含连续谱。[Grigor’yan–Noguchi，式 (1.7)](https://www.math.uni-bielefeld.de/~grigor/nog.pdf)
2. **硬截点和平滑尾。** 用质量为一的核 \(b(v)=5(1-v/v_0)^4_+/(4\pi v_0)\)，其中 \(v_0=\sinh^2(\omega/2)\in[\omega^2/4,\omega^2]\)。对 \(a=v(1+v),\,b_1=1+2v\)，径向 Laplacian 的平方系数为 \(a^2,4ab_1,3aa''+2b_1^2,b_1a''\)。在支撑内用 \(a\le2v_0,\ b_1\le3\) 和导数系数至多 \(24\)，积分得到 \(5(96+576+720+144)v_0^{-2}<10^6\omega^{-4}\)。核在外端的零至三阶导数均消失。于是实高频的乘子至多 \(10^6\omega^{-4}|t|^{-4}\)，低频和互补谱用角积分界 \(3\)。逐层求和的系数为 \(9\cdot10^9+(4/3)4(3\cdot10^9)10^6<2\cdot10^{16}\)，另乘 \(\omega^{-2}\)。
3. **球变换和两侧误差。** 角积分以 \(e^{-r}+2\sinh r\sin^2(z/2)\) 为底，使用 \(\sin(z/2)\ge z/\pi\) 可得 \(3(1+r)e^{-r/2}\)。具体地，\(r\ge1\) 时积分上界为 \(\sqrt2e^{-r/2}\operatorname{arsinh}(e^r/\sqrt2)\)，\(r\le1\) 时用 \(e^{r/2}\)。互补谱多乘 \(e^{\vartheta r}\)。对球积分后，变换至多 \(200(1+\log(4(1+v)))(1+v)^{1/2+\vartheta}\)。用半径 \(R\pm\omega\) 的球与概率核卷积夹住闭球，\(R<\omega\) 时用零下界。由 \(v'(R)=\sqrt{v(1+v)}\le1+v\)，两侧 \(v\) 的变化至多 \(3\omega(1+v)\)，故常数谱误差至多 \(144\tau(m)Y\omega\)。非恒定谱由 Satake 参数界和素数幂递推给出 \(|\lambda_m|\le\tau(m)m^\vartheta\)，再用连续谱界 \(\tau(m)\)。球放大后 \(m(1+v')\le6Y\)，对数因子至多 \(10\log(2Y)\)。合并得上界 \(10^{24}\tau(m)Y^{1/2+\vartheta}\omega^{-2}\log(2Y)\)。[Kim–Sarnak，附录 2，命题 2](https://doi.org/10.1090/S0894-0347-02-00410-1)

逐素数用几何级数得 \(\tau(m)\le Dm^{1/256}\)。对 \(p\ge2^{256}\) 用 \(j+1\le p^{j/256}\)，小素数每个付至多 \(1024^2\)。再用 \(\log(2Y)\le32Y^{1/16}\)，每个原始球误差至多 \(10^{26}D Y^{31/32}\)。在二进递推中按实际缩放的 \(Y\) 求和，总乘数小于 \(8\)。因此可以保守地取
\[
 \boxed{|S(x,m)-\kappa(m)x|\le10^{28}D\,Y^{31/32}.}
\]

### 两个真实端点与 \(X_0\)

写 \(C=\log X\ge9\)，\(M=C^2/(\log3\log5)\)，保留所有 \(s=3^c+5^d\le2X\) 的指数标签重数。对 \(s<t\)，真实相关是 \(S(2X-t,t-s)-S(X-t,t-s)\)，负参数前缀定义为空，参数为零时含原点。主项长度为 \((2X-t)_+-(X-t)_+\le X\)。对任意固定整数 \(Z\ge1\)，得到
\[
\begin{aligned}
\eta_{\rm raw}(X)\le{}&
10^{30}DX^{-1/32}
+\frac{12}{M}\bigl[288(1+\log(2X))+X^{-1}\bigr]+384R_3^*(Z)\\
&+\frac{4608 Z+1080(1+\log Z)+19968(1+2\log C)}{C}.
\end{aligned}
\]
这里各常数的来源可以逐项重放：

- 外矩形大小 \(N\) 满足 \(1\le N/M\le(1+3/C)^2\le4\)，且 \((N/M)^2-1\le45/C\)。两端点各付一次移位误差。等值标签对至多 \(3N\)，因为同值异标签按方向及两指数差固定后，3、5 赋值唯一决定起始指数。对 \(a(n)=r(n)/4\) 的正整数部分，逐素数幂有 \(a^2\le a*a\)，且 \(\sum_{n\le y}a(n)\le3y\)，所以 \(\sum_{0\le n\le y}r(n)^2\le1+144y(1+\log y)\)。
- 模 \(d\) 的每轴预周期加最终周期至多 \(d\)，故单标签两轴总变差至多 \(2d\log15/C<6d/C\)。两标签碰撞误差至多 \(12d/C\)。乘 \(16\cdot24/d\) 得 \(4608Z/C\)，外矩形归一化项给出 \(45\cdot24(1+\log Z)/C\)。
- \(C^2\)-光滑除数固定三个指数，第四个的比例至多 \(1/\operatorname{ord}_{d_0}(3)+2/C\)，其中 \(d_0\) 去掉 3 部分。权重不超过 \(24/d\)，外矩形因子至多 \(16\)。小素数 Euler 乘积至多 \(13(1+2\log C)\)，因此得到 \(384R_3^*(Z)\) 和第一个 \(9984(1+2\log C)/C\)。含大素数的除数另付同样一项，因为每个实际非零 \(h\le2X\) 满足 \(\sum_{p\mid h,\,p>C^2}1/p\le1/C\)，且这些素因子的 Euler 乘积小于 \(2\)。小素数 Euler 常数来自 \(\sum_{p\le y}(\log p)/p\le2\log y\)、在 \(1+1/\log y\) 处比较 \(\zeta\)，以及高次项至多 \(1/2\)。[固定版 #197](https://github.com/Samsen879/a303656/tree/9fdecea0dffc32192dba31318407beedea1d32eb) · [固定版 #376](https://github.com/Samsen879/a303656/tree/df3852b31db99d9a601c8759fdbfc0919dbe5885)

对 #1534 的 \(J_{X,q}\)，从最终周期到实际加权标签的 \(\ell^1\) 误差至多 \(69q/C\)。其中 \(48q/C\) 是外矩形内的周期误差，\(9/C\) 是总质量归一化，\(12/C\) 是 \(s>X\) 时真实长度减量，因为至少一轴落在 \((X/2,2X]\)，每轴至多两个幂。由 \(0\le H_q,\nu_q\le q\) 及均值一，混合误差至多 \(138q^2/C\)。直接代入 #1534 的双端点格点界，连同 \(q\|H_q\|_q^2/X\)，可取 \(120q^2/\sqrt X+33q^3/X\)。这三项均使用实际窗口。

具体取
\[
\begin{gathered}
 \delta=\frac{4984780015}{10^{18}},\quad
 \epsilon=\frac{\delta^3}{8\cdot432\cdot217\,((11/10)216)^2\cdot144\cdot2^{235}},
 \quad T=3^{2^{377}},\quad Q=T^T,\quad Z=3^{2^{513}},\\
 M_0=18480+6768Z+138Q^2,\\
 K=\left\lceil\max\left\{
 32(10\cdot2^{257}+100+361),\ \frac{2M_0}{\epsilon},\
 2(59904/\epsilon)^2,\ (120Q^2/\epsilon)^2,\
 \frac{33Q^3}{\epsilon},\ 47088,\ 216+\frac{Q}{2\delta}
 \right\}\right\rceil,\qquad
 \boxed{X_0=2^K}.
\end{gathered}
\]
其中 \(Q\ge q=\operatorname{lcm}(1,\ldots,T)\)，且 \(384R_3^*(Z)\le30240\cdot518\,2^{-512}<\epsilon\)。将原始误差与混合项收拢后，另外五项分别是 \(10^{30}DX^{-1/32}, M_0/C, 59904/\sqrt C,120Q^2/\sqrt X,33Q^3/X\)。由 \(C\ge K/2\) 和 \(2^{-361}\le\epsilon\)，它们各至多 \(\epsilon\)。因此 \(\eta_X\le6\epsilon<\eta_*\)，同时满足 #1534 的总变差门。遗漏能量的独立有理数预算也严格通过。\(X_0\) 以幂表达式给出，未展开其整数表示。[固定版 #1534，`85017e9`](https://github.com/Samsen879/a303656/tree/85017e9e06975689683a3c1632d3874f609cc836) · [#380 有限窗转移](https://github.com/Samsen879/a303656/tree/f8485e63239610e94efaef24d263f73537dad0f9)

### 最小精确复验

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

P = list(product(range(2), repeat=2))
G = Counter((a*a+b*b, a % 2, b % 2)
            for a, b in product(range(-12, 13), repeat=2))

def r(n):
    return sum(G[n, i, j] for i, j in P)

def S(x, m):
    return sum(r(j)*r(j+m) for j in range(x // 1 + 1)) if x >= 0 else 0

def A(x, m):
    return sum(G[n,i,j]*G[n+m,i,j]
               for n in range(x // 1 + 1) for i,j in P)

for m in range(2, 65, 2):
    for j in range(65):
        x = F(j, 2)
        s = S(x/2, m//2)
        assert S(x,m) == (s if m % 4 else 2*A(x,m)-s)

c = [F(8), F(4)]
for k in range(2, 12):
    c.append(12*sum(F(1, 2**j) for j in range(k-1))-c[-1]/2)
    assert c[-1] == F(8*abs(2**(k+1)-3), 2**k)

H = [(9//d, 2*j, d) for d in (1,3,9) for j in range(d)]
assert len(H) == 13
assert all(a % 2 == d % 2 == 1 and b % 2 == 0 for a,b,d in H)
assert sum(a % 3 == b % 3 == d % 3 == 0 for a,b,d in H) == 1

# 真实标签 s=1+1，t=9+25，h=32。t 分别落在上端和下端。
assert S(0,32)-S(-17,32) == 4
assert S(17,32)-S(0,32) == sum(r(j)*r(j+32) for j in range(1,18))

def exp_hi(t):
    return sum(t**i/factorial(i) for i in range(25)) \
        + t**25/factorial(25)/(1-t/26)

assert exp_hi(F(5,2)) < 13 and exp_hi(F(7,2)) < 35
assert exp_hi(F(11,4)) < 16 and F(13,4)**5 < F(9,4)**8
assert 625*3**10*9 < 10**9
assert 5*16*(96+576+720+144) < 10**6
assert 9*10**9 + F(4,3)*4*3*10**9*10**6 < 2*10**16

d = F(4984780015, 10**18)
B = (F(11,10)*216)**2
eta = d**3/(432*217*B*144*2**235)
eps = eta/8
assert F(2943,10**111) < eta < F(2944,10**111)
assert F(1,2**361) <= eps < F(1,2**360)
assert F(30240*518,2**512) < eps
assert 217*B*F(45360*382,2**141) < d**3/432
print(2080, *c[:5], len(H), 361)
```

实跑输出 `2080 8 4 10 13 29/2 13 361`。另独立回放了 \(128<n\le256\) 的全标签 Gaussian 原始二阶和，得到 `522741 = 85317 + 437424`，分别为等值和异值项。两项有限控制核对的是归一化和端点。有限窗结论使用上面的统一证明。GitHub 全程只读。
