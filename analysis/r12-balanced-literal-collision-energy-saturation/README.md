# Saturation of the physical inverse-difference energy

Continues #757. There is a lower bound at original hard support for the unweighted cross-modulus collision energy, plus a contrasting mean-square result for explicit quadratic twists. The actual untwisted sum is not bounded by the twist average.

**原始跨 \(Q\) 碰撞矩的 \(T^2\) 项不能省掉一个幂。** 在完整辅素数硬边界上，即使要求四个大素数互异、四个辅素数互异，且两个有理逆差相隔至少 \(X^{-\kappa}/(UP)\)，仍有 \(\gg T^2/(\log X)^{10}\) 个真正同时模 \(q,w\) 的碰撞。这里 \(T=(UP)^2\)。我也验证了一个 Gauss 加权均方界。它能控制明确的二次相位族中的绝大多数成员，原生无附加相位的成员仍未解决。

## 1. 远离有理重合的原生碰撞

沿用 \(Q=qw\asymp N\)、\(U,V,q,w\asymp X^{\sigma/4}\)，其中 \(16/15<\sigma<12/11\)。取辅素数完整硬边界 \(P\asymp X^{3/5-\sigma/2}\)，记 \(B=UP\)。用四个互不相交的固定比例核心区间，使 \(xy<Q\)，并取原匹配 \(\{xy,Q\}\)。可取 \(p\in[0.65,0.70]X^{3/5-\sigma/2}\)，使每项满足 \(1\le Z/(xyp)<2\) 且 \(Z/Q\ge1\)。因此原第一硬系数精确等于 \(1\)。

设 \(m=xp,m'=x'p'\)，对固定 \(Q\) 取原大差、本原地址
\[
\Delta_Q(m,m')=\bar m-\bar m'\pmod Q.
\]
保留 \(x\ne x'\)、\(p\ne p'\)、\(\gcd(m'-m,Q)=1\) 及上一轮的大差截断。对任意固定充分小的 \(\kappa>0\)，有
\[
\#\left\{(Q,m,m',n,n'):
\begin{array}{l}
\Delta_Q(m,m')=\Delta_Q(n,n'),\\
\text{四个大素数互异，四个辅素数互异},\\
\big|(1/m-1/m')-(1/n-1/n')\big|>X^{-\kappa}/B
\end{array}\right\}
\gg \frac{B^4}{(\log X)^{10}}.
\tag{1}
\]
这也可落实到原加权行。固定合法的 \(y\) 和一个小常数倍自然频带中的素数 \(j\)，使 \(j>p,p'\)。将 \(m\) 限在一个实际模 \(M\) 余类，使原低模相位在该行共同保留。两个真实窗变换的相位都很小，原归一化幅度有固定正下界。因此 (1) 中的碰撞在该加权行里仍给同阶正实部。 [原双非主谱设置](https://github.com/Samsen879/a303656/pull/753) · [固定模素数定理](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/primes-in-arithmetic-progressions-ii/E570686BE17580FCF058DE38AF6F3CAF)

**证明。** 每个 \(Q\) 有 \(\gg B^2/(\log X)^4\) 个可用有序对。共用大素数、共用辅素数、短差及非单位差所删的对数均比这个数量小一个幂。例如模任一 \(q_i\) 的每个乘积余类至多有 \(O(1+B/q_i)\) 个地址。对 \(\varphi(Q)\) 个单位地址做 Cauchy，再用 \(\gg N/(\log X)^2\) 个 \(Q\)，得到 \(\gg B^4/(\log X)^{10}\) 个碰撞。

有理完全重合只有同一有序对，合计 \(O(NB^2)\)，低一个 \(P^2\) 幂。其余碰撞满足
\[
Q\mid (m'-m)nn'-(n'-n)mm'\ne0.
\]
因此固定四元组后，候选 \(Q\) 至多 \(X^\epsilon\) 个。带有任一重复大素数或小素数的四元组至多 \(O(B^4/U+B^4/P)\)。对近有理差，固定前三个地址后，允许的 \(n'\) 落入长 \(O(BX^{-\kappa})\) 的整数区间，因为 \(n'\asymp B\) 且 \(1/n'\) 的导数大小 \(\asymp B^{-2}\)。乘上除子界后，这些删除都低于主下界。这证明了 (1)。

## 2. 双中心化与 Gauss 加权和的区别

令 \(\Pi_Q\) 为两个单位坐标分别去均值的投影。取奇素数 \(\ell>\max m\)，在原列上乘明确的二次相位
\[
\alpha_m(A,C)=e_\ell(Am+Cm^2),\qquad A,C\bmod\ell.
\]
不同有序对 \(m\ne m'\) 的地址 \((m-m',m^2-m'^2)\bmod\ell\) 互异，因为两坐标恢复差与和。故对原加权逆差分布 \(\xi_Q^\alpha\)，有精确均方
\[
\mathbb E_{A,C}\sum_Q\|\Pi_Q\xi_Q^\alpha\|_2^2
=\sum_Q\left(1-\frac1{q-1}\right)\left(1-\frac1{w-1}\right)
        \sum_{m,m'} |b_Q(m,m')|^2
\gg \frac{NB^2}{(\log X)^6}.
\tag{2}
\]
这里 \(b_Q\) 保留该实际行的第一硬权、窗口及低相位。因而即便双中心化，也不能对所有有界列权许诺低于这个量级。上一轮 Cauchy 门若要达到 \(X^{1-\eta}B\)，要求的能量是 \(X^{2-2\eta}B^2/(N^2JV)\)。在完整硬边界上，它低于 (2) 一个 \(X^{9\sigma/4-12/5+2\eta}\) 的幂，略去对数。

同一相位族的**原 Gauss 加权和**却满足更小的均方。把完整第一硬权和实际 \(Q,y,j\) 求和后的双非主交叉系数记为 \(K_{m,m'}\)。则
\[
\mathbb E_{A,C}\left|
\sum_{m,m'}\alpha_m\overline{\alpha_{m'}}K_{m,m'}\right|^2
=\sum_{m,m'}|K_{m,m'}|^2
\ll_\epsilon X^\epsilon B^2(NV)^2 .
\tag{3}
\]
证明固定一对 \(m,m'\)。原窗因子的乘积在频带上总变差有界，第一硬系数与 \(j\) 无关。固定 \(j\bmod M\)，再对 \(p,p'\nmid j\) 作容斥。每个步进因子 \(M d\) 给中心相位 \(a_Q=h d(\bar m-\bar m')\bar y\bmod Q\)，几何界为 \(O(Q/|a_Q|)\)。固定 \(y,d,a_Q\) 后，\(Q\mid a_Qymm'-h d(m'-m)\) 的右边模 \(x\) 非零。对 \(Q\) 用除子界、对 \(a_Q\) 用调和和，得到 \(K_{m,m'}\ll_\epsilon X^\epsilon NV\)。双非主投影中的三个修正项逐项为 \(O(N^{-1/2})\)，总贡献 \(O(NVJ/\sqrt N)\) 也在此界内。再用相位地址的正交性即得 (3)。

所以对任意固定 \(0<\eta<1-3\sigma/4\)，超过 \(X^{1-\eta}B\) 的相位比例至多
\[
O_\epsilon\!\left(X^{-2(1-3\sigma/4-\eta)+\epsilon}\right).
\]
(2) 与 (3) 使用同一族权，说明不能用无权碰撞范数替代 Gauss 加权相关。这里的多数结论没有控制 \((A,C)=(0,0)\)。

## 内联复验

下面是一组 **八个素数全异、同时模 \(q,w\)、有理逆差相隔超过 \(1/\max m\)** 的原生碰撞。两条低模相位不同，不能合并成同一个常数。四条 CRT 进程在这个实际窗内的整数命中均为零；代码核验的是原 Fourier 项的支撑及碰撞。

```python
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, prod

X,Z,M = 2**70,2**42,432*343
q,w,y = 350107,351031,600043
Q = q*w
s,t = 3**5+5**3,3**7+5**5
h,a,j = t-s,436,997
xs = (429727,543679,499267,542719)
ps = (11,19,23,31)
ms = tuple(x*p for x,p in zip(xs,ps))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)

assert len(set((q,w,y,*xs,*ps)))==11
assert all(prime(p) and p%4==3 for p in (q,w,y,*xs,*ps))
assert a%432==4 and (a-s)%16==(a-t)%16==4
assert (a-s)%7 and (a-t)%7 and 0<s<t<X
assert gcd(M*h,prod((q,w,y,*xs,*ps)))==1
assert all(j%p for p in ps) and j<min(q,w,y) and 2*j*y<Q

phases,hits,caps=[],[],[]
for x,p,m in zip(xs,ps,ms):
    core=sorted((q,w,x,y))
    K=prod(core)
    assert core[0]**5>X and prod(core[1:])**15<=X**16<K**15
    assert K*core[0]>Z*Z
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert 1<=cap<11                 # the exact first factor is 1
    caps.append(cap)
    step=M*K*p
    z=crt(crt((a-s)%M,M,0,y*m),M*y*m,h,Q)
    high=F(h*pow(M*y*m,-1,Q)%Q,Q)
    low=F((a-s)*pow(K*p,-1,M)%M,M)
    assert (F(z,step)-low-high).denominator==1
    assert j*F(4*X+1,2)/step<F(1,256)
    phases.append(low)
    hits.append((2*X-s-z)//step-(X-s-z)//step)

m,mp,n,np=ms
d1,d2=F(1,m)-F(1,mp),F(1,n)-F(1,np)
assert min(abs(mp-m),abs(np-n))>X//(Q*y)
delta=(pow(m,-1,Q)-pow(mp,-1,Q))%Q
assert delta==(pow(n,-1,Q)-pow(np,-1,Q))%Q and gcd(delta,Q)==1
num=(mp-m)*n*np-(np-n)*m*mp
assert num!=0 and num%Q==0 and abs(d1-d2)*max(ms)>1

ell=2147483647
assert ell>max(ms) and prime(ell)
addr={((u-v)%ell,(u*u-v*v)%ell) for u,v in permutations(ms,2)}
assert len(addr)==12
print("caps and window hits",caps,hits)
print("collision",delta,"quotient",num//Q,"gap",d1-d2)
print("low phases",str((j*(phases[0]-phases[1]))%1),
      str((j*(phases[2]-phases[3]))%1))
print("twist addresses",len(addr),
      "mixed singleton norm",F(q-2,q-1)*F(w-2,w-1))
```

```text
caps and window hits [3, 1, 1, 1] [0, 0, 0, 0]
collision 112139982395 quotient 6685617420 gap 821651752905642922140/9433631406646146931668802453
low phases 4460/9261 6971/9261
twist addresses 12 mixed singleton norm 24579401609/24579541836
```
