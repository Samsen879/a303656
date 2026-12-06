# Remove the principal and singly induced spectrum in the primitive far block

Continues #750. The proven saving applies only to the three named components, uniformly in the original auxiliary prime support at the stated natural frequency band. Further cancellation of the double-nonprincipal signed kernel is still required.

在真实大差、本原交叉和里，**主乘法字符及只由一个核心素数诱导的乘法字符可以全部扣除**。按原限制二次矩归一化，这两部分合计为 \(O(X^{-1/6}XUP)\)，覆盖原第一个 \(C_p\) 项的全部辅素数深度。剩余核是两个零均值局部核的乘积，仍须控制它们在同一原生地址上的联合相关。

## 精确分解和估计

沿用原四核 \(K=Qxy\)、\(Q=qw\asymp N\)，其中 \(q,w,U,V\asymp X^{\sigma/4}\)，\(16/15<\sigma<12/11\)。取 \(x,x'\asymp U,\ y\asymp V,\ p,p'\asymp P\)，\(m=xp,\ m'=x'p'\)，\(B=UP\)，实际频带 \(j\asymp J\asymp PNUV/X\)。保留原核心匹配、真实窗、第一硬系数 \(C_p^{(1)}\) 和原低模权。对辅根读 \(s\) 的项，交叉相位的模 \(Q\) 参数是
\[
u=h\overline M\,j(\bar m-\bar m')\bar y,\qquad h=t-s .
\]
在所求的本原大差块中 \(u\) 是单位。设
\[
E_q(u)=e_q(\bar w u),\qquad E_w(u)=e_w(\bar q u).
\]
在单位群上有精确分解
\[
\begin{aligned}
e_Q(u)={}&
 \left(E_q(u)+\frac1{q-1}\right)\left(E_w(u)+\frac1{w-1}\right)\\
&-\frac{E_q(u)+1/(q-1)}{w-1}
 -\frac{E_w(u)+1/(w-1)}{q-1}
 +\frac1{\varphi(Q)}.
\end{aligned}
\]
第一行是两侧乘法字符均非主的谱。第二行前两项分别是单质数诱导谱，最后一项是主乘法字符。这个主字符项仍在真实的非零 \(j\) 频带内。原模 \(M\) 相位乘在各项上。 [原四核及硬权](https://github.com/Samsen879/a303656/pull/690)

在 \(x\ne x'\)、\(|m'-m|>D\)、\(\gcd(m'-m,Q)=1\) 的原交叉和中，三项的绝对总贡献满足

| 谱项 | 对实际 \(Q,y,j,x,x',p,p'\) 求和后的上界 |
|---|---:|
| 主乘法字符 | \(O_\epsilon(X^\epsilon JV B^2)\) |
| 两个单质数诱导谱合计 | \(O_\epsilon(X^\epsilon NU P^2\sqrt{JV})\) |

界对 \(D\)、固定低模余类及有界左轴系数一致。两个实际 mod \(432\) 子单元分别保留各自的权。交换两侧也得到辅根读 \(t\) 的界。

**证明。** 先固定 \(Q,p,p'\)。保留实际 \(j\) 区间及 \(p,p'\nmid j\)；这时二者都只限制 \(j\) 轴。固定各因子及 \(j\) 的模 \(M\) 余数，原低相位随即固定。两个实际窗口变换在该频带上可用对数变量的 Fourier 积分分离，积分范数有统一界。实际窗的尺度化端点有界，且频带内 \(jX/(MKp)\asymp_M1\)，故所需导数一致有界。

第一硬系数按原 \(V_{h,p}\) 展开。固定其中的辅除子 \(e\) 后，两条乘积截止仍是精确的整数不等式。用有限对数网格分离这些比较，阈值放在相邻可取有理数之间，因而保留原边界；每条区间 Fourier 展开只损失对数幂。差条件 \(|xp-x'p'|>D\) 则在整数差上直接展开。原核心的排序和互异条件用有限个有序区域处理。\(\sum_e g(e)\ll\log^3X\)，所以这些步骤可吸收在 \(X^\epsilon\) 中。

以导子 \(q\) 为例。展开 \(E_q+1/(q-1)\) 的非主乘法字符，每个 Gauss 系数模长 \(\sqrt q\)。吸收 \(m,m'\) 的字符扭因子后，左轴只需估计
\[
\Xi_\chi=
\sum_{x,x'} a_x b_{x'}\,
 \chi(p'x'-px)\,1_{w\nmid p'x'-px},
\qquad \chi\bmod q,\ \chi\ne1 .
\]
模 \(q\) 的加法卷积核 \(\chi(v)\) 的算子范数为 \(\sqrt q\)，因为其 Fourier 特征值是 Gauss 和。两条 \(x\) 轴各长 \(O(q)\)，故投影残余类只产生有界重数，给出 \(|\Xi_\chi|\ll U\sqrt q\)。**另一核心素数的单位条件须保留**：减去 \(px\equiv p'x'\pmod w\) 时，按模 \(w\) 的共同值分组，在每组用同一个卷积界，再对组做 Cauchy，总代价仍为 \(U\sqrt q\)。单独减去 \(x=x'\) 的代价为 \(O(U)\)。

在另两轴上，字符正交给出
\[
\sum_{\chi\bmod q}
 \left|\sum_j a_j\chi(j)\right|
 \left|\sum_y b_y\bar\chi(y)\right|
 \ll q\sqrt{JV},
\]
因为 \(J<q\)、\(V\asymp q\)。连同 \(1/(w-1)\) 及 Gauss 归一化，每个 \(Q,p,p'\) 的界为 \(O_\epsilon(X^\epsilon U\sqrt{JV})\)。求和 \(Q,p,p'\) 即得第二行。主字符用 \(1/\varphi(Q)\ll1/N\) 直接求和即得第一行。 [有限字符和 Gauss 和](https://www.cambridge.org/core/books/multiplicative-number-theory-i/contents/79DC447D4459F55A00F0F16D2FEAA07B)

在完整硬边界 \(P\ll X^{3/5-\sigma/2}\) 上，两行分别比预算 \(XB\) 小至多
\[
X^{\sigma/2-4/5+\epsilon},\qquad
X^{3\sigma/8-3/5+\epsilon}.
\]
两者均给出所述的 \(1/6\) 节省。此处剩下的精确有符号核为
\[
\left(e_q(\bar w u)+\frac1{q-1}\right)
\left(e_w(\bar q u)+\frac1{w-1}\right).
\]
局部均值归零已经完成。还缺的是对这个乘积在共同 \(u=h\overline M j(\bar m-\bar m')\bar y\) 上的平均估计。

## 原生复验

下例的实际子单元为 \(220\)，两条第一硬系数均为 \(1\)，且差 \(3562107988\) 在模 \(Q\) 上为单位。代码保留 mod \(M\) 相位及实际窗口积分。约去两个固定列的共同正系数后，原交叉实部大于 \(31/2\)，而整个主字符与单质数诱导部分的绝对值小于 \(1.44\cdot10^{-8}\)。这确认该原生正控制主要落在仍待处理的双非主谱里。

```python
from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,M = 2**120,2**72,432*343
q,w,y = 4304109499,4322983723,4326129427
Q,J = q*w,32*M
s,t = 3**33+5**41,3**41+5**33
h = t-s
n0 = 1428056216230616132961699010649753788
a = n0%M
assert X<n0<=2*X and a%432==220
assert all(z%7!=0 or z%49==0 and z%343!=0 for z in (n0-s,n0-t))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def circ(v):
    v %= 1
    return min(v,1-v)
def branch(x,p):
    core=sorted((q,w,x,y))
    K=Q*x*y
    D=M*K*p
    assert len(set(core))==4
    assert all(prime(v) and v%4==3 and v**5>X for v in core)
    assert prime(p) and p%4==3 and p>7 and gcd(K*p,h*M)==1
    assert prod(core[1:])<=2**128<K and K*min(core)>Z**2
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert cap==1 and D>=1024*J*X
    c=crt(crt((a-s)%M,M,0,y*x*p),M*y*x*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M)%M,M)
    return F(c,D),low,D

x,p,z,p2=4389077131,163,4305279523,167
rho,low,D=branch(x,p)
rhop,lowp,Dp=branch(z,p2)
m,mp=x*p,z*p2
d=mp-m
assert x!=z and p!=p2 and abs(d)>X//(Q*y) and gcd(d,Q)==1
assert 0<circ(rho-rhop)<F(1,128*J)
assert 2*J<min(y,q,w) and 4*J*y<Q
r=next(r for r in range(M) if circ(r*(low-lowp))>=F(3,8))
js=[j for j in range(J+r,2*J+1,M) if j%p and j%p2]
assert len(js)==31

hi=F(4*X+1,2)-s
for j in js:
    u=j*h*pow(M*y,-1,Q)*(pow(m,-1,Q)-pow(mp,-1,Q))%Q
    assert gcd(u,Q)==1
    thetaq=F(u*pow(w,-1,q)%q,q)
    thetaw=F(u*pow(q,-1,w)%w,w)
    theta=thetaq+thetaw+j*(low-lowp)
    assert circ(j*(rho-rhop)-theta)==0
    assert circ(theta)+j*hi*(F(1,D)+F(1,Dp))<F(1,16)

raw_lower=F(len(js),2)
phi=(q-1)*(w-1)
induced_upper=len(js)*(F(1,q-1)+F(1,w-1)+F(1,phi))
print(a,a%432,n0%343,n0%7,r,len(js),d)
print("first factors",1,1)
print("upper and lower",induced_upper,raw_lower)
print("relative upper floor times 10^12",
      induced_upper*10**12//raw_lower)
```

```text
57244 220 306 5 2 31 3562107988
first factors 1 1
upper and lower 267439889851/18606595297559591556 31/2
relative upper floor times 10^12 927
```
