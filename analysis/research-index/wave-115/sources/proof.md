**真实 Gaussian 原始二阶矩的 \(\eta_{\rm raw}\) 可以显式给出。** 不必从 Chamizo 2022 的 \(X^{3/4}\) 证明中提取一个数值乘数。改用紧支撑的双曲球卷积，可以用较弱的 \(X^{31/32}\) 幂节省换取全程显式的常数。这个版本仍使用真 Gaussian 重数、原标签重数和实际窗口的两个端点。

下面的常数刻意取宽。它们没有实用的计算尺度。本轮给出的是 **原始二阶矩的有效上误差**，没有认证一个数值 \(X_0\)，也没有更新渐近上界。

### 1. Chamizo 常数追踪

| 文献步骤 | 进入 #197 的未指定量 | 本轮处理 |
|---|---|---|
| Proposition 2.2、式 (2.1) | 锐球的平滑宽度误差和球变换包络常数，证明回溯到 1999 年论文 §2 | 直接构造上下卷积核，并显式估计变换 |
| Lemma 3.1、式 (3.3)–(3.5) | 局部谱质量、加 Hecke 热核及行列式点计数的常数 | 只用未加 Hecke 的正热核质量，并用显式 Satake 界控制 Hecke 值 |
| Lemma 3.3 | 常数谱误差、高频 Eisenstein 二阶积分及低频紧区间的界 | 常数谱由卷积质量精确给出；其余离散谱和连续谱一起由正热核质量控制 |
| Propositions 3.4、3.5 与末尾二进递推 | 分段优化和拼接后仍没有报出统一乘数 | 用同一个宽度 \(Y^{-1/16}\) 覆盖整个 \(0\le x\le Y,\ 1\le m\le Y\)，二进递推用几何级数结算 |

原证明的四段指数可以解释 #197 的幂节省，但不能单凭文献所写的 \(\ll\) 恢复一个数值乘数。本轮保留的谱输入是精确前迹公式、显式双曲热核以及 Kim–Sarnak 的 Satake 和无穷处参数界。Theorem 1.4 的进一步优化不进入这里的证明。[Chamizo 2022](https://link.springer.com/article/10.1007/s00009-021-01959-3) · [Chamizo 1999](https://doi.org/10.2969/jmsj/05110237) · [Kim–Sarnak，附录 2，命题 2](https://doi.org/10.1090/S0894-0347-02-00410-1)

### 2. 显式移位估计

令 \(r(n)\) 为有符号有序两平方数，\(r(0)=1\)。取
\[
D=1024^{\,2^{257}},\qquad
S(x,m)=\sum_{0\le n\le x}r(n)r(n+m).
\]
对于实数 \(Y\ge1,\ 0\le x\le Y\) 及整数 \(1\le m\le Y\)，得到
\[
\boxed{\left|S(x,m)-\kappa(m)x\right|
       \le 10^{28}D\,Y^{31/32}},
\qquad
\kappa(2^k u)=\frac{8|2^{k+1}-3|}{2^k}\sigma_{-1}(u)
\quad(u\text{ 奇}).
\]

**几何归一化。** 四个坐标 \((a,b,c,d)\) 对应矩阵
\[
\begin{pmatrix}a+c&b+d\\d-b&a-c\end{pmatrix}.
\]
行列式为 \(m=a^2+b^2-c^2-d^2\)，在 \(i\) 的双曲位移参数是 \((c^2+d^2)/m\)。奇 \(m\) 时，矩阵模 2 为单位阵或交换阵，使用对应的指数 3 子群 \(\Gamma_\theta\)。奇行列式的 Hermite 代表可以在每个模 \(d\) 类选偶数上角元，所以得到同样的奇 \(m\) Hecke 和。对 Chamizo 的 \(A(4x,4m)\)，矩阵条目全偶，除以 2 后得到完整模群的行列式 \(m\) 计数。按 \(\pm I\) 取商时，谱侧前因子为 \(2\sqrt m\)。两个原始球都满足 \(\sinh^2(R/2)=x/m\)。常数谱系数为 \(8\pi\sigma_{-1}(m)/\operatorname{area}(\Gamma\backslash\mathbb H)\)，两群面积分别为 \(\pi,\pi/3\)。

**正热核质量。** 令 \(K_T(r)\) 的谱乘子为 \(e^{-t^2/T^2}\)。显式热核积分中使用 \(\cosh w-\cosh r\ge(w^2-r^2)/2\)，得到
\[
0\le K_T(r)\le \frac{T^2}{4\pi}e^{-T^2r^2/4}.
\]
对行列式 1 矩阵，半径 \(r\) 内的数目至多 \(625(1+\sinh^2(r/2))^2\)。这是对矩阵两组和差坐标分别作方盒计数即可得到的上界。按 \(j/T\le r<(j+1)/T\) 分层，用
\(e^{-j^2/4+2(j+1)}\le3^{10}(8/9)^j\)，前迹公式给出热加权局部谱质量至多 \(10^9T^2\)。因而 \(T\ge1\) 时，\(|t|\le T\) 的局部谱质量至多 \(3\cdot10^9T^2\)，包含离散谱和连续谱。[Grigor’yan–Noguchi 显式热核](https://doi.org/10.1112/S0024609398004780)

**上下平滑。** 取 \(\delta=Y^{-1/16}\)，\(v=\sinh^2(r/2)\)，\(v_0=\sinh^2(\delta/2)\)，用径向概率核
\[
b_\delta(v)=\frac5{4\pi v_0}(1-v/v_0)_+^4.
\]
半径 \(R+\delta\) 的球与它卷积是锐球上界。半径 \(R-\delta\) 的球与它卷积是下界，若 \(R<\delta\) 则用零作下界。上下两侧的常数谱仍只是球面积项。径向 Laplacian 在 \(v\) 坐标是
\(v(1+v)\partial_v^2+(1+2v)\partial_v\)。两次应用后积分给出
\(\|\Delta^2 b_\delta\|_1<10^6\delta^{-4}\)；截点的前三阶导数消失。于是高频乘子有四次衰减。用上面的局部谱质量逐 dyadic 层相加，\(\lvert\widehat b_\delta\rvert\) 加权的非恒定局部谱质量至多 \(2\cdot10^{16}\delta^{-2}\)。

**球变换与结算。** 球函数角积分给出实谱参数时的绝对上界 \(3(1+r)e^{-r/2}\)。例如在角积分中用
\(\cosh r-\sinh r\cos t=e^{-r}+2\sinh r\sin^2(t/2)\) 及 \(\sin(t/2)\ge t/\pi\) 即可。互补谱再乘 \(e^{7r/64}\)。因此球变换绝对值至多 \(200(1+\log(4(1+y)))(1+y)^{1/2+7/64}\)，其中 \(y=\sinh^2(R/2)\)。Kim–Sarnak 与 Hecke 素数幂递推给出 \(|\lambda_m|\le\tau(m)m^{7/64}\)；Eisenstein 用 \(\tau(m)\)。乘上 \(\sqrt m\) 后，球的 \((1+y)^{1/2+7/64}\) 与 \(m^{1/2+7/64}\) 合并为 \((m+x)^{1/2+7/64}\)。

由此非恒定项至多 \(10^{24}\tau(m)Y^{1/2+7/64}\delta^{-2}\log(2Y)\)，两侧常数谱与锐球主项的差至多 \(144\tau(m)Y\delta\)。使用 \(\tau(m)\le Dm^{1/256}\) 和 \(\log(2Y)\le32Y^{1/16}\) 后，每个原始球的总误差至多 \(10^{26}D Y^{31/32}\)。除数界可逐素数验证：\(p\ge2^{256}\) 时 \(j+1\le p^{j/256}\)，其余素数每个付至多 \(1024^2\)。最后按原精确二进递推，把原始球误差在 \(Y/2^j\) 上求几何和，即得到所报的 \(10^{28}D Y^{31/32}\)。这里保留了上下两侧，因此实际窗口相减和二进交替号都能使用。

### 3. 真实原始二阶矩的 \(\eta_{\rm raw}\)

以下继续用 #197 的 \(L\)、带重数标签及 \(M_X=(\log X)^2/(\log3\log5)\)。令 \(C=\log X\ge9\)，\(T=\lfloor\sqrt C\rfloor\)。则
\[
\frac1{\pi^2X}\sum_{X<n\le2X} V_X(n)^2
\le \frac L{\pi^2}+\eta_{\rm raw}^*(X),
\]
其中一个完整的显式上误差是
\[
\boxed{
\begin{aligned}
\eta_{\rm raw}^*(X)={}&10^{30}D X^{-1/32}\\
&+\frac{12}{M_X}\left[288(1+\log(2X))+X^{-1}\right]\\
&+384R_3^*(T)\\
&+\frac{4608T+1080(1+\log T)+19968(1+2\log C)}{C}.
\end{aligned}}
\]
这里 \(R_3^*\) 是已显式认证的 #376 阶数尾。

各项可分别核对：

- **非等值标签对。** 对 \(s<t\)，实际贡献恰为 \(S(2X-t,t-s)-S(X-t,t-s)\)，负端点前缀取空。两次移位误差相加。上面的 \(S\) 已含原点。外指数矩形大小 \(N\le4M_X\)，所以移位误差归一化后可取第一项。
- **等值标签。** 相同数值的有序标签对至多 \(3N\)：给定两个正指数差，分别取 3、5 赋值即唯一决定起始指数，另计相同指数对与两个方向。对正整数 \(a(n)=r(n)/4\)，逐素数幂有 \(a(n)^2\le(a*a)(n)\)，且 \(\sum_{n\le y}a(n)\le3y\)。这给出第二项。
- **小除数。** 对 \(d\le T\)，矩形中两份标签的碰撞概率与最终周期碰撞概率相差至多 \(12d/C\)，由两轴的预周期及不足一周期的尾段计数得到。又 \((N/M_X)^2-1\le45/C\)。乘每个除数的系数上界 \(24/d\)，得到 \(4608T/C+1080(1+\log T)/C\)。
- **大除数。** 对 \(C^2\)-光滑除数，固定三个指数，用第四个指数的真实阶计数，得到 \(384R_3^*(T)\)，以及至多 \(9984(1+2\log C)/C\) 的有限盒误差。对实际非零差 \(h\le2X\)，含 \(p>C^2\) 的除数倒数和至多 \(\sigma_{-1}(h)\sum_{p\mid h,\;p>C^2}1/p\)。这里素数和至多 \(1/C\)，小素数乘积至多 \(13(1+2\log C)\)，大素数乘积小于 2。乘标签与权重预算后再付同样的 \(9984(1+2\log C)/C\)。

所有误差项都趋零。它们可以直接代入上一轮有限窗桥的 \(\eta_{\rm raw}\) 插槽。这个计价非常宽，且固定模数的其余误差预算仍须落实后才能报告具体 \(X_0\)。[#197 原始二阶矩与真实标签](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) · [#376 显式阶数尾](https://github.com/Samsen879/a303656/tree/df3852b31db99d9a601c8759fdbfc0919dbe5885)

### 精确小控

下面独立枚举四格点相关和整数行列式侧。另在实际 3/5 窗口 \(128<n\le256\) 核对原始二阶和、等值标签项及由两个真实端点得到的非等值项。

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

eps,theta = F(1,256),F(7,64)
assert 1-F(1,16)+eps < F(31,32)
assert F(1,2)+theta+eps+F(3,16) < F(31,32)
assert 625*3**10*9 < 10**9
assert 5*(96+576+720+144)*16 < 10**6
assert 9*10**9+F(4,3)*4*3*10**9*10**6 < 2*10**16
assert 12*200*10*2*10**16*32+144 < 10**26

def gauss(n):
    R = isqrt(n)
    return Counter(a*a+b*b for a,b in product(range(-R,R+1),repeat=2))

def matrices(x,m,theta_group=False):
    total = 0
    R = isqrt(4*x)
    for A,B in product(range(-R,R+1),repeat=2):
        n = A*A+B*B
        if n>4*x:
            continue
        z = 4*m+n
        for C in range(-isqrt(z),isqrt(z)+1):
            D = isqrt(z-C*C)
            if C*C+D*D!=z:
                continue
            for d0 in ({D,-D} if D else {0}):
                if (C-A)%2 or (B-d0)%2:
                    continue
                a,b,c,d = (C-A)//2,(B+d0)//2,(B-d0)//2,(C+A)//2
                assert a*d-b*c==m
                if not theta_group or (a-d)%2==(b-c)%2==0:
                    total += 1
    return total

odds = []
for m in (1,3,5,9):
    H = gauss(64+m)
    value = sum(H[n]*H[n+m] for n in range(65))
    assert value==matrices(64,m,True)
    odds.append(value)
assert odds==[532,688,600,708]

evens = []
for m in (1,2,3,4,6):
    R = isqrt(4*(64+m))
    H = Counter((a*a+b*b,(a%2,b%2))
                for a,b in product(range(-R,R+1),repeat=2))
    value = sum(H[n,p]*H[n+4*m,p] for n in range(257)
                for p in product(range(2),repeat=2))
    assert value==matrices(64,m)
    evens.append(value)
assert evens==[1540,2300,2000,2796,3184]

X = 128
labels = Counter(3**c+5**d for c,d in product(range(6),range(4))
                 if 3**c+5**d<=2*X)
H = gauss(2*X)
window = range(X+1,2*X+1)
raw = sum(sum(w*H[n-s] for s,w in labels.items())**2 for n in window)
diag = sum(w*w*sum(H[n-s]**2 for n in window) for s,w in labels.items())

def prefix(y,h):
    return sum(H[j]*H[j+h] for j in range(y+1))

off = sum(2*w*v*(prefix(2*X-t,t-s)-prefix(X-t,t-s))
          for s,w in labels.items() for t,v in labels.items() if s<t)
assert (sum(labels.values()),raw,diag,off)==(22,522741,85317,437424)
assert raw==diag+off
print("odd",odds,"even",evens)
print("native raw",22,raw,diag,off)
```

实跑得到：

```text
odd [532, 688, 600, 708] even [1540, 2300, 2000, 2796, 3184]
native raw 22 522741 85317 437424
```

未向 GitHub 写入。
