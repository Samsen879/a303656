# An omitted inert-prime projection refutes the fixed-Q target-kernel norm

Follow-up to [#790](https://github.com/Samsen879/a303656/pull/790). Its proposed sufficient kernel-norm hypothesis is false for fixed Q. This note identifies a genuine nonzero signed projection. The projected contribution is not alone a lower bound on the whole Boolean remainder. Other frequencies may cancel it; [#553](https://github.com/Samsen879/a303656/pull/553) is unchanged.

**上轮提出的目标核平方范数界，对任何固定 \(Q\) 都不成立。** 原因是一个真实的混合项：素数切换轴在惯性素数 \(\ell\) 下的密度偏差，与两端原生标签在同一个 \(\ell\) 下的碰撞相乘。只要 \(Q\) 漏读 \(\ell\)，这个项就给真实目标核留下非零投影。对 \(\ell=7\)，它还给真实 Boolean 双线性和的投影部分贡献一个严格正的主项。其余频率仍可能抵消它，故 #553 的 \(\pi/2\) 上界没有改变。

## 真实核与遗漏素数

沿用 #553 的有序标签及重数。令 \(X=432Z,\ L=\log X,\ M_X=L^2/(\log3\log5)\)，每对中较大的标签为 \(t\)，较小的为 \(s\)，\(h=(t-s)/4\)。在该对的原活跃进程上，设 \(u=(n-t)/4,\ w=u+h\)，并保留切换带 \(X^{2/3}<p\le X^{3/4}\) 的原权
\[
A(u)=b(u)\!\!\sum_{\substack{p\mid u,\ p\equiv1\ (4)\\X^{2/3}<p\le X^{3/4}}}\frac{\log p}{L}
\quad(u>0),\qquad A(u)=0\quad(u\le0).
\]
按每个标签对的**完整实际窗口**及 \(u\bmod Q\) 取平均 \(P_Q\)。目标核为
\[
\mathcal K_X(w)=\sum_{s,t}{\bf1}_{\text{该对的实际活跃窗}}(w-h)
                    \,[A-P_QA](w-h).
\]
这是有符号核，\(A-P_QA\) 在 \(u\le0\) 处仍可为负。 [#553 的实际活跃进程与标签计数](https://github.com/Samsen879/a303656/pull/553/files)

对惯性素数 \(\ell\ge7\)，定义
\[
T_\ell(w)=\mathbf1_{\ell\mid w}-1/\ell,\qquad
\rho_\ell=\Pr\!\left(
3\cdot9^U+5\cdot25^V\equiv
3\cdot9^{U'}+5\cdot25^{V'}\pmod\ell
\right).
\]
四个指数在各自完整周期上取值。设 \(J=1/\sqrt3-1/2\)。对每个固定 \(\ell\nmid Q\)，真实窗满足
\[
\boxed{\displaystyle
\lim_X\frac{\sqrt L}{2ZM_X^2}\sum_w \mathcal K_X(w)T_\ell(w)
=\frac{K_{\rm LR}J}{24}\,\frac{1-\ell\rho_\ell}{\ell^2}.}
\tag{1}
\]

**证明。** 一条 \(u\bmod Q\) 纤维内，\(T_\ell(u+h)\) 每整周期和为零，截断误差至多 \(1\)。所以 \(P_QA\) 部分每对至多贡献 \(O(Q)\)，这里仅用 \(0\le P_QA\le1\)。原 \(A\) 部分仍按实际商窗对 \(k\) 应用两平方进程计数，两个前缀分别计算。商轴模 \(\ell\) 的首项为
\[
\beta_\ell(v)=1+1/\ell-\mathbf1_{\ell\mid v}=1-T_\ell(v).
\]
零类的 \(1/\ell\) 来自 \(b(v)=1,\ \ell\mid v\Rightarrow \ell^2\mid v\)，然后精确除以 \(\ell^2\)。因此固定 \(h\) 后的加权平均恰是
\[
\frac1\ell\sum_{v\bmod\ell}\beta_\ell(v)T_\ell(v+h)
=\frac{1-\ell\mathbf1_{\ell\mid h}}{\ell^2}.
\tag{2}
\]
再对真实标签取平均。模 \(16\) 的指数奇偶与模 \(\ell\) 的完整指数周期分离，因为 \(9,25\) 的阶均为奇数。排序 \(s,t\) 也不改变 \(\ell\mid h\) 事件。于是 (2) 中的命中比例趋于 \(\rho_\ell\)。标签对比例 \(1/32\)、活跃窗比例 \(1/2\)、模 \(108\) 的首项因子 \(8/3\) 和切换带积分 \(J\) 给出 (1)。[Balog–Wooley，单位进程计数与分部求和](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

这里的碰撞偏差严格非零。两个幂轨道分布分别是非均匀有理分布。素数模下，这类分布的非主 Fourier 系数不能为零，否则其有理系数多项式须为 \(\Phi_\ell\) 的常数倍。两个分布卷积的非主系数相乘，故标签和分布也非均匀，\(\rho_\ell>1/\ell\)。用 \(T_\ell\) 测试目标核并作 Cauchy–Schwarz，(1) 即给出
\[
\sum_w|\mathcal K_X(w)|^2\gg_\ell \frac{XM_X^4}{L}.
\]
上轮想要的是 \(o(XM_X^4/L^{3/2})\)。所以仅处理两端均变化的交叉项而保留这个遗漏模投影，无法完成该范数目标。

## 一个增长模的必要条件，以及真实 Boolean 主项

上述障碍有一个可量化的增长版本。若 \(Q\le X^{1/2}\)，遗漏任何一枚
\[
7\le\ell\le L^{1/40},\qquad \ell\equiv3\pmod4
\]
的素数，则一致地有
\[
\sum_w|\mathcal K_X(w)|^2
\gg \frac{XM_X^4}{L\ell^{11}}.
\tag{3}
\]
因此，在这个 \(Q\) 大小范围内，要使上轮的小 \(o\) 范数命题成立，最终必须纳入全部这些素数。纳入它们只是必要条件。

核对 (3) 的统一性时，可在 (1) 中保留有限素数和
\[
J_X=\frac1L\sum_{\substack{X^{2/3}<p\le X^{3/4}\\p\equiv1\ (4)}}
\frac{\log p}{p\sqrt{1-\log p/L}},
\qquad J_X\to J.
\]
商轴计数只需模 \(108\ell\)，零类先除以 \(\ell^2\)。对 \(t\le X/L^3\)，Balog–Wooley 的统一误差在 (1) 的尺度上为 \(O((\log(2L)/L)^{1/5})\)。剩余标签用 \(\sum A\ll X/\sqrt L\) 支付，代价 \(O(\log(2L)/L)\)。按真实指数盒数碰撞，周期至多 \(2\ell\)，端点误差 \(O(\ell/L+\log(2L)/L)\)。\(P_QA\) 部分另付 \(O(\sqrt L Q/X)\)。若两条幂轨道周期的乘积为 \(N\le(\ell-1)^2\)，则正数 \(\ell\rho_\ell-1\) 的分母整除 \(N^2\)，从而 (2) 的平均幅度至少 \(\ell^{-6}\)。上述误差均为 \(o(\ell^{-6})\)；再用 \(\sum_w T_\ell(w)^2\ll X/\ell\) 即得 (3)。 [Balog–Wooley，引理 2.1 的统一误差](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

这也不只是一个范数反例。取共同区间 \(I=(X/4,X/2]\)，按实际 \(w\bmod\ell\) 纤维投影真实 \(b(w)\)，记作 \(P_{\ell,I}b\)。对小标签，换到 \(I\) 只移动至多 \(X/L^3\) 个端点位置；大标签仍用真实单轴和界。这些误差在下面的尺度消失。由 (1)、\(\sum_w\mathcal K_X(w)=0\) 及 \(P_{\ell,I}b(w)\sim K_{\rm LR}(1-T_\ell(w))/\sqrt L\)，
\[
\lim_X \frac L{2ZM_X^2}\sum_{w\in I}(P_{\ell,I}b)(w)\mathcal K_X(w)
=\frac{K_{\rm LR}^2J}{24}\frac{\ell\rho_\ell-1}{\ell^2}.
\]
\(\ell=7\) 时右端为 **\(K_{\rm LR}^2J/3969\)**。将标签碰撞替换成均匀概率 \(1/\ell\)，或在均匀商余类上直接中心化 \(T_\ell\)，都会漏掉这个主项。真正剩余的双线性问题应在扣除这些已识别投影之后研究。

## 短窗审计与精确对照

上轮的纤维重排结论使用的是**完整** \(n\)-窗口。每对有 \(Z\) 个活跃目标，每个非空 \(u\bmod Q\) 纤维有 \(Z/(Q/108)+O(1)\) 行，故固定 \(Q\) 下单轴命中上界仍可统一除以纤维大小。若改成只在 \(u>0\) 的裁短纤维上中心化，纤维可能很短，原来的统一密度结论便不能沿用。\(u\le0\) 恰是 \(n\le t\) 的行。它们的 \(A=0\)，但 \(s<n\le t\) 时仍可有 \(b(w)=1\)。最大重叠的渐近下界只用了两个端点都在大尺度的标签对。

以下复验先算完整周期碰撞，再用原素数对数权的整数乘积比较计算三个实际窗口的投影符号。

```python
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

def cycle(a,q):
    out,x = [1],a%q
    while x != 1:
        out.append(x)
        x = x*a%q
    return out

for q in (7,11,19):
    c = Counter((3*a+5*b)%q for a in cycle(9,q) for b in cycle(25,q))
    rho = F(sum(z*z for z in c.values()),sum(c.values())**2)
    assert q*rho > 1
    print(q,rho,(1-q*rho)/q**2)

for X,s,t,a in ((442368,152,3368,220),
                (442368,32,368,4),
                (1769472,3152,2130272,4)):
    h = (t-s)//4
    assert all((a-v)%16 == 4 for v in (s,t))
    u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
    Z,N,r = len(u),sum((v+h)%7==0 for v in u),u[0]%108
    b = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            b[i*i+j*j] = 1
    c = {}
    for p in range(5,u[-1]+1,4):
        if not X**2 < p**3 or p**4 > X**3:
            continue
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        k = max(1,(u[0]-1)//p+1)
        k += (r*pow(p,-1,108)-k)%108
        rows = [j*p for j in range(k,u[-1]//p+1,108) if b[j]]
        if rows:
            c[p] = Z*sum((v+h)%7==0 for v in rows)-N*len(rows)
    pos = prod(p**z for p,z in c.items() if z>0)
    neg = prod(p**(-z) for p,z in c.items() if z<0)
    print(X,(u[0],u[-1]),sum(v<=0 for v in u),
          len(c),sum(c.values()),(pos>neg)-(pos<neg))
```

```text
7 5/27 -8/1323
11 13/125 -18/15125
19 41/729 -50/263169
442368 (109805, 220289) 0 58 748 1
442368 (110501, 220985) 0 62 -9052 -1
1769472 (-90199, 352061) 836 231 16186 1
```
