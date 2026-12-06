# A logarithmic gcd cutoff for the actual double-switch residual

Follows [#819](https://github.com/Samsen879/a303656/pull/819). The tail estimate is separately nonnegative on each side. For the surviving g≤(log X)^(1/3), the whole g divides R and must divide the native h on both sides. This reduction does not estimate the remaining coprime signed expression or change #553.

**可以把双切换的公因子截止从 \(X^\eta\) 降到 \(Y=(\log X)^{1/3}\)，代价仍为 \(o(1)\)。** 等式侧和面板同余侧可以各自控制，且各保留真实两平方指示与原对数权。留下的每个 \(g=(k,m)\le Y\) 都整除完整面板 \(R\)，所以两侧现在都强制 \(g\mid h\)，并能精确除以 \(g\)，归约到互素商的差值问题。剩余的互素色散尚未估计，\(\pi/2\) 上界未变。

## 定量截断

沿用 #553 的有序标签及其重数，\(X=432Z,\ L=\log X,\ M=L^2/(\log3\log5)\)，\(h=(t-s)/4>0\)。原源行是 \(u=pk>0\)，读原活跃窗的两个端点，并要求 \(u+h\in I=(X/4,X/2]\)。目标行读 \(qm\in I\)。源素数仍在 \((X^{2/3},X^{3/4}]\)，目标素数仍在固定中段 \((X^\delta,X^{1-\delta}]\)，两者均为分裂素数。取上一轮的完整增长面板 \(R\)，补齐纤维大小为 \(T=N/R\)。[ #553 的真实窗口和标签规范](https://github.com/Samsen879/a303656/pull/553/files)

在原双切换和中，对两项
\[
\mathbf1_{qm-pk=h},\qquad T^{-1}\mathbf1_{qm-pk\equiv h\pmod R}
\]
分别限制到 \((k,m)>Y\)。乘原 \(b(k)b(m)(\log p/L)(\log q/L)\) 后，各自的总量在 \(L/(2ZM^2)\) 归一化下均为
\[
\boxed{\displaystyle
O_{Q,\delta}\!\left(\frac{(\log\log(3L))^{C}}{\log(2L)}\right)}
\tag{1}
\]
其中 \(C\) 是绝对常数。这是两项各自的非负上界，未借助它们的符号相消。

### 等式侧

两条 Boolean 权均为 \(1\) 时，\(g=(k,m)\) 本身也是两平方数：每个惯性素数在 \(k,m\) 中的赋值均为偶数，最小值亦为偶数。因此可精确除去 \(g\)，保留 \(b(k/g)b(m/g)\)。

先取 \(Y<g\le X^\eta\)，其中 \(0<\eta<1/4\) 固定。等式强制 \(g\mid h\)。对固定 \(u,w\)，两轴各自的素数权总和至多 \(1\)，因为 \(\sum_{p\mid u}\log p\le\log u\)，目标轴同理。故可用真实 \(b(u/g)b(w/g)\) 上界。放宽窗口仅用于这个正上界，粗仿射对筛给出逐 \(g\) 成本
\[
\ll \frac{X}{gL}D(h),\qquad
D(h)=\prod_{\substack{\ell\mid h\\\ell\ge7,\ \ell\equiv3(4)}}(1+3/\ell).
\]
\(g>X^\eta\) 的旧幂节省仍适用。 [Nowak 的仿射两平方上界](https://arxiv.org/pdf/math/0410010) [#553 的统一粗筛和共享标签尾](https://github.com/Samsen879/a303656/pull/553/files)

### 面板同余侧

令 \(e=(g,R)\)、\(f=g/e\)、\(S=R/e\)。这一侧只强制 \(e\mid h\)。写 \(u=gx,\ qm=gy\)，则 \((f,S)=1\)，所以同余精确变为
\[
y\equiv x+\bar f\,h/e\pmod S.
\]
对 \(Y<g\le X^\eta\)，可用两条**真实**除以 \(g\) 后的布尔轴作正上界。逐余类计数，再除以原面板分母 \(T\)，给出
\[
\ll_Q \frac{X}{L}\frac{e}{g^2}\,D(h)\mathbf1_{e\mid h}.
\tag{2}
\]
这里两边的有效计数长度都可上界为 \(X/g\)，远大于 \(S=X^{o(1)}\)。非单位类先移去强制因子。对 \(x\) 和 \(x+\bar f h/e\) 的首项乘积作 CRT 平均时，惯性素数 \(\ell\nmid h/e\) 的因子为 \(1-\ell^{-2}\)，共根时至多 \(1+1/\ell\)。因而乘积由 \(D(h)\) 控制，模 \(2,3\) 只需固定常数。式 (2) 没有将 \(e\mid h\) 偷换为 \(g\mid h\)。[Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

求和时，\(e/g^2=1/(ef^2)\)。若 \(g>Y\)，则 \(e>\sqrt Y\) 或 \(f>\sqrt Y\)。后一支由 \(\sum_{f>\sqrt Y} f^{-2}\ll Y^{-1/2}\) 支付。前一支和等式侧都归结到实际标签平均
\[
\frac1{M^2}\sum_{s,t} D(h)
          \sum_{\substack{e\mid h\\e>U}}\frac1e
\ll \frac{(\log\log(3U))^C}{\log(2U)}+o(1),
\qquad U=\sqrt Y.
\]
简要地，展开 \(D(h)\) 后按最小公倍数合并，得到权 \(C_0^{\omega(d)}/d\) 的共享除子尾。先剥离 \(2,3\)-幂并用几何衰减支付，余下固定三个指数，第四个的命中比例为 \(O(1/\operatorname{ord}_d(9)+1/L)\)。按阶数分组并用 \(\operatorname{ord}_d(9)\gg\log d\)，得到所示对数尾。\(1/L\) 项先求和至 \(\exp((\log L)^2)\)，再对更远的实际除子用 Rankin 权。对 \(g>X^\eta\)，可直接沿用上一轮逐纤维的 \(X^{1-\eta+o(1)}\) 上界。这给出 (1)。

## 剩余的精确互素问题

每个留下的 \(g\le Y\) 都整除 \(R\)。于是两侧都强制 \(g\mid h\)，并可在保留原窗口与 \(\log p\,\log q/L^2\) 权的前提下，将括号精确写为
\[
\mathbf1_{qy-px=h/g}
-\frac1T\mathbf1_{qy-px\equiv h/g\pmod{R/g}},
\qquad (x,y)=1,\quad p\ne q.
\]
分母仍是原补齐纤维大小 \(T\)。这是对剩余算术的缩减，不是互素区间的色散估计。

## 原生同余反控

在 \(X=442368,\ (s,t)=(32,368),\ R=432\) 的实际窗，存在一条 \(g=29\nmid h=84\) 的**仅面板命中**。把 \(29\) 纳入面板后，这条伪匹配立即消失。它说明为何必须先付尾界，才能在剩余面板侧使用 \(g\mid h\)。

```python
from math import gcd, isqrt, lcm

X,s,t,R = 442368,32,368,432
h = (t-s)//4

def b(x):
    return any(isqrt(x-a*a)**2 == x-a*a for a in range(isqrt(x)+1))

for p,k,q,m in ((5881,29,41,2929),(9929,13,53,2437)):
    u,w,w1 = p*k,p*k+h,q*m
    n = 4*w+s
    assert X < n <= 2*X and n%432 == 4
    assert X//4 < w <= X//2 and X//4 < w1 <= X//2
    assert X**2 < p**3 and p**4 <= X**3 and X < q**4 <= X**3
    assert p%4 == q%4 == 1
    assert all(z%d for z in (p,q) for d in range(2,isqrt(z)+1))
    assert b(k) and b(m)
    g = gcd(k,m)
    print(p,k,q,m,g,w1-w,(w1-w)%R==0,(w1-w)%lcm(R,g)==0)
```

```text
5881 29 41 2929 29 -50544 True False
9929 13 53 2437 1 0 True True
```
