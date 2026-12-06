# Why absolute values on separate valuation blocks lose the main term

This is scoped to the original Boolean middle band in [#780](https://github.com/Samsen879/a303656/pull/780), using the [#553](https://github.com/Samsen879/a303656/pull/553) label and divisor averages. The order of limits matters: Q, F and the band are fixed for each X-limit. The obstruction rules out a specific separate absolute-error method, not an upper bound on the combined signed error. The executable checks the exact local factor at 7, the shared collision fractions and finite true-window controls.

**中段切换存在一个主阶的分块障碍。** 在 #553 的真实模 \(216\) 第 \(4\) 单元，固定不读 \(7\) 的模型 \(Q=108\) 时，单是第一轴 \(v_7=1\) 的商窗子集，就贡献中段模型主项的 \(362/3087\)，约 \(11.73\%\)。这个子集的真实 Boolean 贡献恒为零。对任意固定 \(Q\)，继续加入模型未读的惯性素数，可以把几乎全部负模型主项从通过区分离出来。对足够宽的固定中段，通过区仍有严格正的真实主阶。因此，**先按这些赋值门分块、再分别取绝对值**的路线会损失主阶。这没有给出两块合起来的有符号节省。

## 真实窗口里的精确分解

沿用 #553 的有序 \(3/5\) 标签对及其重数。令 \(X=432Z\)、\(L=\log X\)、\(M_X=L^2/(\log3\log5)\)。每对标签将较大值记为 \(t\)，较小值记为 \(s\)，并令 \(h=(t-s)/4>0\)。商轴仍读
\[
pk\in J_{s,t}=\big((X-t)/4,(2X-t)/4\big],\qquad
pk\equiv r_{s,t}\pmod{108},\qquad k\ge1 .
\]
固定 \(0<\alpha<\beta<1\)，素数取 \(X^\alpha<p\le X^\beta,\ p\equiv1\bmod4\)。记 \(\langle f\rangle_X\) 为对这些真实行求和，权为 \(b(k)\log p/(2ZM_X^2)\)。这里 \(b\) 是实际两平方布尔指示。 [#553 的标签和实际窗口](https://github.com/Samsen879/a303656/pull/553/files)

固定 \(Q=108\prod_{\ell\in A}\ell^{2r_\ell}\)，其中 \(A\) 是有限惯性素数集，\(\ell\ge7\)。写 \(w=pk+h\)、\(m_Q(w)=K_{\rm LR}\beta_Q(w)/\sqrt L\)。对任意与 \(Q\) 互素的有限惯性素数集 \(F\)，令
\[
G_F(w)=\mathbf1_{\{v_\ell(w)\ne1\ \forall \ell\in F\}} .
\]
因为 \(b(w)\le G_F(w)\)，下面是在**未改权重、未改端点**的实际商窗上成立的有限恒等式：
\[
\begin{aligned}
\Delta_{\rm fail}
  &=\langle (1-G_F)(b-m_Q)\rangle_X=-\langle(1-G_F)m_Q\rangle_X,\\
\Delta_{\rm pass}
  &=\langle G_F(b-m_Q)\rangle_X=\langle b\rangle_X-\langle G_Fm_Q\rangle_X.
\end{aligned}
\tag{1}
\]
第一式的符号逐行成立。第二式保留完整的真实命中总量。

## 固定模主项与分块障碍

记 \(J=\sqrt{1-\alpha}-\sqrt{1-\beta}\)，\(I_Q\) 为 #553 的固定模投影常数。先固定 \(Q,F,\alpha,\beta\)，再令 \(X\to\infty\)。通过区的模型主项是
\[
\lim_X\langle G_Fm_Q\rangle_X=J I_Q(F),\qquad
I_Q(F)=\frac{K_{\rm LR}^2}{9}\,
\mathbb E_{\rm sh}\!\left[
 \prod_{\ell\in A}\mathcal C_\ell(h)
 \prod_{\ell\in F}(1-\theta_\ell(h))
\right].
\tag{2}
\]
\(\mathcal C_\ell(h)\) 是模 \(\ell^{2r_\ell}\) 的两个真实首项系数的自相关，\(\mathbb E_{\rm sh}\) 使用四个完整共享指数周期。空 \(F\) 给出 \(I_Q\)。

新增的局部因子是
\[
\boxed{
\theta_\ell(h)=
\begin{cases}
(\ell^2-1)/\ell^3,&\ell\nmid h,\\
1/\ell^2,&v_\ell(h)=1,\\
0,&v_\ell(h)\ge2.
\end{cases}}
\tag{3}
\]
证明时，对 \(pk\bmod Q\prod_{\ell\in F}\ell^2\) 使用固定模两平方计数。乘分裂素数 \(p\) 保留局部首项系数，故可在商 \(k\) 上计数，分别处理窗口的两个前缀。低于 \(X/L^3\) 的前缀由总对数权 \(\le Lb(pk)\) 支付。其余区间的素数调和权给出 \(J=\tfrac12\int_\alpha^\beta(1-v)^{-1/2}dv\)。在每个新增的 \(\ell^2\) 坐标，商轴首项在单位类、赋值 \(1\) 类、零类分别为 \(1+1/\ell,0,1\)。在 \(v_\ell(pk+h)=1\) 上求和即得 (3)。CRT 只分解固定 \(h\) 后的目标余类，最后仍对同一组原生标签取平均。 [Balog–Wooley，引理 2.1 和固定模商计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

还有一个与 \(Q,F\) 无关的常数 \(C\)，使
\[
\boxed{\quad
I_Q(F)\le C\prod_{\ell\in F}
       \left(1-\frac{\ell^2-1}{\ell^3}\right).
\quad}
\tag{4}
\]
事实上，\(\mathcal C_\ell(h)\le1+1/\ell\) 总成立，因为局部首项均值为 \(1\)、最大值为 \(1+1/\ell\)。当 \(\ell\nmid h\) 时，两条非单位根分离，用局部首项的总质量直接算出 \(\mathcal C_\ell(h)=1-1/\ell^2\)。对 \(F\) 中整除 \(h\) 的行，从乘积中移除对应因子至多损失 \(1+3/\ell\)。由于 \(A,F\) 不交，全部损失只需 #553 已控制的一个共享除子权 \(\prod_{\ell\mid h,\ \ell\ge7,\ \ell\equiv3(4)}(1+3/\ell)\)。这给出 (4)。因此对每个固定 \(Q\)，在取完 \(X\) 极限后穷尽遗漏惯性素数，\(I_Q(F)\to0\)。 [#553 的共享指数除子尾](https://github.com/Samsen879/a303656/pull/553/files)

现在取 \((\alpha,\beta)=(\delta,1-\delta)\)。令 \(I_*=\mathcal H/16>0\)。上一轮的切换尾界和 #553 的真实下界给出 \(\liminf_X\langle b\rangle_X\ge I_*-C_1\sqrt\delta\)。结合 (1)–(2)，得到
\[
\begin{aligned}
\lim_X \Delta_{\rm fail}&=-J\big(I_Q-I_Q(F)\big),\\
\liminf_X \Delta_{\rm pass}&\ge I_*-C_1\sqrt\delta-JI_Q(F),\\
\liminf_X\big(|\Delta_{\rm fail}|+|\Delta_{\rm pass}|\big)
 &\ge I_*-C_1\sqrt\delta+JI_Q-2JI_Q(F).
\end{aligned}
\]
选足够小的固定 \(\delta\)，再选足够大的固定 \(F\)，两块都有相反符号的主阶。这排除了先分块取绝对值再期待低阶总误差的办法。对**合并后的** \(\Delta_{\rm fail}+\Delta_{\rm pass}\) 仍须保留跨块抵消；这里没有改善 \(\pi/2\) 常数，也没有使用增长模的等分布估计。

## 原生精确对照

\(Q=108,F=\{7\}\) 时，完整共享指数周期给出 \(\Pr(7\mid h)=5/27\)、\(\Pr(49\mid h)=5/189\)。代入 (3) 得到被阻断的中段模型份额
\[
\frac{48}{343}\left(1-\frac5{27}\right)
 +\frac1{49}\left(\frac5{27}-\frac5{189}\right)=\frac{362}{3087}.
\]
下面用标准库复算该分数，并直接检查两个实际窗口。第二个窗口有 \(t>X\)，商的左端确实裁到零。输出的整数是带权求和之前的行数，符号断言对每一行成立，因而也适用于原 \(\log p\) 权。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt

def cycle(a,m):
    x,out = a % m,[1]
    while x != 1:
        out.append(x)
        x = x*a % m
    return out

def collision(m):
    c = Counter((3*x+5*y)%m for x in cycle(9,m) for y in cycle(25,m))
    return F(sum(n*n for n in c.values()),sum(c.values())**2)

r,s = collision(7),collision(49)
print(r,s,F(48,343)*(1-r)+(r-s)/49)
for h in range(49):
    def profile(u):
        return F(8,7) if u%7 else F(int(u%49==0))
    bad = sum(profile(u) for u in range(49)
              if (u+h)%7==0 and (u+h)%49)/49
    assert bad == (F(48,343) if h%7 else F(1,49) if h else 0)

for X,s,t,a in ((432*1024,152,3368,220),(432*4096,3152,2130272,4)):
    assert s%16 == t%16 and (a-t)%16 == 4
    lo,hi = max(0,(X-t)//4),(2*X-t)//4
    h,r = (t-s)//4,((a-t)//4)%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    total=blocked=hits=0
    for p in range(5,hi+1,4):
        if not X < p**4 <= X**3 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        k = lo//p+1
        k += (r*pow(p,-1,108)-k)%108
        for k in range(k,hi//p+1,108):
            if not b[k]:
                continue
            w = p*k+h
            bad = w%7==0 and w%49!=0
            assert not bad or not b[w]
            total += 1
            blocked += bad
            hits += b[w]
    print(X,(lo,hi),total,blocked,hits)
```

```text
5/27 5/189 362/3087
442368 (109750, 220342) 428 72 243
1769472 (0, 352168) 1508 205 790
```
