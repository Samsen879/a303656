# A positive-part barrier on primitive far-pair terms

Continues #747 on a literal hard-coefficient-one region. This lower bound is for the entrywise positive part after the real frequency band sum, not for the signed aggregate or its spectral norm. The original phase, window, and one actual low-modulus fiber are retained.

**逐对保留 \(j\) 的符号再取正部，仍然超出所需预算。** 在原硬支撑内，可以证明真正的大差、本原交叉项具有正部下界
\[
\boxed{\displaystyle
\sum_{Q,y}\sum_{\rm far,prim}(\Re G_{Q,y}(m,m'))_+
\gg \frac{NV(UP)^2}{(\log X)^7}.}
\]
这里 \(G\) 是先在实际频带内对 \(j\) 求和所得的原加权交叉项。下界甚至只用 \(x\ne x'\)、\(p\ne p'\) 的项。它比所需二次矩预算 \(XUP\) 大 \(X^{\sigma/2-2/5}/(\log X)^7\)。因此剩余估计必须保留不同乘积对之间的符号抵消。

## 精确范围

固定 \(16/15<\sigma<12/11\)，取 \(x,y,q_1,q_2\asymp X^{\sigma/4}\)，记 \(Q=q_1q_2\asymp N=X^{\sigma/2}\)，两轴尺度为 \(U,V\)。设
\[
P=X^{3/5-\sigma/2},\qquad B=UP,\qquad J_0=PNUV/X,\qquad
J=\lfloor J_0/100\rfloor .
\]
使用原匹配 \(\{xy,Q\}\)。四个核心素数分别取在 \(X^{\sigma/4}\) 的常数倍区间 \([1,1.01],[1.02,1.03],[1.04,1.05],[1.06,1.07]\)，令 \(p\in[0.65P,0.70P]\) 取原好素数。对充分大的 \(X\)，所有核心都在原外尾支撑内，且
\[
C_p^{(1)}=V_{h,p}\bigl(\min(Y_1,Y_2/p)\bigr)=1
\]
精确成立，因为 \(Y_1=Z/Q\ge1\) 且 \(1\le Y_2/p=Z/(xyp)<2\)。这里选取的是第一个硬系数本身恒等于 \(1\) 的子块。 [原硬权与外尾支撑](https://github.com/Samsen879/a303656/pull/690)

固定一个实际低模纤维 \(a_0\bmod M\)，其原条件权 \(\nu(a_0)>0\)。可取下面复验中的 3/5 标签和 \(a_0=57244\bmod148176\)，它属于实际子单元 \(220\bmod432\)。对辅根读 \(s\) 的项，令 \(m=xp\)、\(K=Qxy\)、\(D_m=MKp\)，并取实际 CRT 地址
\[
\rho_m=\frac{c_m}{D_m},\qquad
c_m\equiv a_0-s\pmod M,\quad
c_m\equiv0\pmod{ym},\quad c_m\equiv h\pmod Q,\quad h=t-s .
\]
以 \(I_s\) 表示 \(n-s\) 的真实窗口。原 Fourier 项乘统一归一化 \(J_0\) 后，去掉公共负号即为
\[
F_m(j)=1_{p\nmid j}\,
\frac{J_0\nu(a_0)A(K)g(p)C_p^{(1)}}{2MK}
\,\widehat I_s(j/D_m)e(j\rho_m).
\]
取 \(G_{Q,y}(m,m')=\sum_j F_m(j)\overline{F_{m'}(j)}\)，其中 \(J\le j\le2J\)，也可固定任意一个 \(j\bmod M\) 余类。这里 \(j/y\bmod Q\) 是互异的单位地址。下界适用于任意固定 \(0<\delta<1-3\sigma/4\) 下的
\[
{\rm far,prim}:\qquad
x\ne x',\quad p\ne p',\quad
|m'-m|>X^{1-3\sigma/4-\delta},\quad
\gcd(m'-m,Q)=1.
\]

## 证明

把真实 \(\rho_m\) 所在的圆周分为 \(128J\) 个等长区间。对每个 \(Q,y\)，有 \(\gg B/(\log X)^2\) 个不同的 \(m=xp\)。用抽屉原理和 Cauchy，同区间有序对数至少为 \(\gg B^2/(J(\log X)^4)\)，因为 \(B/J\) 按幂增长。实际 \(Q,y\) 选择数为 \(\gg NV/(\log X)^3\)，所以总对数至少为
\[
\gg \frac{NVB^2}{J(\log X)^7}.
\]
所需的素数计数只涉及固定的同余类和固定比例区间。 [固定模素数定理](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/primes-in-arithmetic-progressions-ii/E570686BE17580FCF058DE38AF6F3CAF)

以下删除均低于该计数的量级。

- 对每个 \(Q,y\)，共用 \(x\) 的对和 \(q_i\mid m'-m\) 的对各至多 \(O(B^2/U)\)。后者只用整数乘积地址在模 \(q_i\) 每类至多 \(O(1+B/q_i)\) 个。相对损失由 \(J/U\) 的幂下降控制。
- 差至多 \(D=X^{1-3\sigma/4-\delta}\) 的对，每个 \(Q,y\) 至多 \(O(B(D+1))\)。相对损失由 \(DJ/B\ll X^{-\delta}\) 控制。
- **共用 \(p\)** 也可删除。若 \(x\ne x'\) 且两地址同区间，乘以 \(M\) 消去低模部分后，对应中心代表元 \(a\) 满足 \(0<|a|\ll_M N/J\)，且
  \[
  Q\mid a\,p\,yxx'-h(x'-x).
  \]
  右边模 \(x\) 非零，所以固定 \(x,x',p,y,a\) 后，只有 \(X^{o(1)}\) 个可取 \(Q\)。这类对总计 \(\ll_\epsilon X^\epsilon NVU^2P/J\)，相对总计数省了一个 \(P\) 的幂。

对保留的每一对，\(\|\rho_m-\rho_{m'}\|\le1/(128J)\)。实际窗内的 \(u,u'\) 满足 \(0<u,u'\le 2X+1\)，且所选比例给 \(D_m,D_{m'}\ge1024JX\)。于是整个交叉 Fourier 积分的相位
\[
j(\rho_m-\rho_{m'})-ju/D_m+ju'/D_{m'}
\]
到最近整数的距离小于 \(1/16\)。每个允许 \(j\) 的实部都为正。条件 \(p,p'\nmid j\) 在固定模 \(M\) 的进程中仍留下 \(\gg_M J\) 项。原硬系数和归一化后的正幅度都有固定下界，因此每对贡献 \(\Re G\gg_M J\)。乘回对数即得所述下界。

这还给出一个符号需求。若希望剩余交叉和有上界 \(O(X^{1-\eta}B)\)，负部必须至少补掉正部，允许的相对亏空至多
\[
O\!\left((\log X)^7 X^{-(\sigma/2-2/5+\eta)}\right).
\]
这个结论针对单个真实低模纤维、辅根读 \(s\) 及所述频带。完整有符号和的抵消仍未证明。

## 原生复验

以下用有理数检查两个不同 \(x,p\) 的真实地址。两条原硬系数都是 \(1\)。在 \(j\equiv2\bmod M\) 的同一个实际频带上，保留低模相位时每个交叉项实部为正；删掉该相位时每项实部为负。代码验证的是整个连续 Fourier 积分上的相位界。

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
    core = sorted((q,w,x,y))
    K = Q*x*y
    D = M*K*p
    assert len(set(core))==4
    assert all(prime(v) and v%4==3 and v**5>X for v in core)
    assert prime(p) and p%4==3 and p>7 and gcd(K*p,h*M)==1
    assert prod(core[1:])<=2**128<K and K*min(core)>Z**2
    cap = min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert cap==1 and D>=1024*J*X
    c = crt(crt((a-s)%M,M,0,y*x*p),M*y*x*p,h,Q)
    rho = F(c,D)
    low = F((a-s)*pow(K*p,-1,M)%M,M)
    high = F(h*pow(M*y*x*p,-1,Q)%Q,Q)
    assert circ(rho-low-high)==0
    b = crt((a-s)%M,M,h,Q)
    v = b*pow(y*x*p,-1,M*Q)%(M*Q)
    assert rho==F(v,M*Q)
    return rho,low,high,D,v

x,p,z,p2 = 4389077131,163,4305279523,167
a1,l1,h1,D1,v1 = branch(x,p)
a2,l2,h2,D2,v2 = branch(z,p2)
d = z*p2-x*p
assert x!=z and p!=p2 and abs(d)>X//(Q*y) and gcd(d,Q)==1
assert 0<circ(a1-a2)<F(1,128*J)
assert 2*J<min(y,q,w) and 4*J*y<Q
r = next(r for r in range(M) if circ(r*(l1-l2))>=F(3,8))
js = [j for j in range(J+r,2*J+1,M) if j%p and j%p2]
assert len(js)==31
hi = F(4*X+1,2)-s
for j in js:
    eps = j*hi*(F(1,D1)+F(1,D2))
    assert circ(j*(a1-a2))+eps<F(1,16)
    assert circ(j*(h1-h2))-eps>F(1,4)

print("slot",a,a%432,n0%343,n0%7)
print("primitive far",d,gcd(d,Q),X//(Q*y))
print("address numerators",v1,v2,"difference",v2-v1)
print("band",J,"residue",r,"retained",len(js),"hard coefficients",1,1)
```

```text
slot 57244 220 306 5
primitive far 3562107988 1 16513269
address numerators 2123648367752931556208492 2123648372236322064340780 difference 4483390508132288
band 4741632 residue 2 retained 31 hard coefficients 1 1
```
