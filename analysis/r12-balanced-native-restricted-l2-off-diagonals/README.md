# Three controlled off-diagonal blocks in the balanced restricted second moment

Continues #744. All bounds are for the stated actual frequency band/support and unsigned contribution per named block. The distinct-x primitive large-gap block remains open; the result does not prove cancellation of the complete first hard prime coefficient.

在真实 \(j/y\) 地址上的限制二次矩，可以扣掉三类非对角项：**共用大素数 \(x\)、相位降到一个核心素数模数、以及不同 \(x\) 但 \(xp\) 与 \(x'p'\) 接近**。三类在原辅素数全深度都低于所需预算。剩下的具体对象是两个大素数不同、相位模 \(q_1q_2\) 本原、且乘积差大的交叉项。

## 限制二次矩的分块界

保留原四核 \(K=Qxy\)、原筛匹配 \(\{a,b\}\)、两个实际 mod \(432\) 子单元及条件 mod \(7\) 权和赋值屏蔽。只取
\[
C_p^{(1)}=V_{h,p}\bigl(\min(Y_1,Y_2/p)\bigr),\qquad
Y_1=\frac Z{\max(a,b)},\quad Y_2=\frac Z{\min(a,b)},\quad Z=X^{3/5}.
\]
[原四核及硬权](https://github.com/Samsen879/a303656/pull/690)

写 \(Q=q_1q_2\asymp N\)，其中 \(q_i\asymp N^{1/2}\)，并令
\[
x\asymp U,\quad y\asymp V,\quad p\asymp P,\quad
B=UP,\qquad J_0=PNUV/X.
\]
固定实际标签 \(s,t<X\)，记 \(h=t-s\ne0\)，所有核心和辅素数均为原好素数。以下对辅根读 \(s\) 的项成立，交换两侧得到读 \(t\) 的界。

固定低模纤维 \(n\equiv a_0\bmod M\)。令 \(W_s(u)\) 为 \(n-s\) 的实际窗口的 Fourier 变换除以 \(X\)，自变量按 \(X\) 缩放。可用半整数端点给出完全相同的整数集合。对原 Fourier 系数乘统一归一化 \(J_0\)，得到左和
\[
S(Q,y,j)=\sum_{x,p}\alpha_{xp}\,1_{p\nmid j}
 \frac{J_0X\,\nu(a_0)A(K)g(p)C_p^{(1)}}{2MK}
 W_s\!\left(\frac{jX}{MKp}\right)
 e_M\!\left(j(a_0-s)\overline{Kp}\right)
 e_Q\!\left(jh\overline{Myxp}\right),
 \qquad |\alpha_{xp}|\le1.
\]
各项保留全部原支撑约束。取实际频率区间 \(I\)，其中 \(0<|j|<\min(y,q_1,q_2)\)；自然尺度 \(j\asymp J_0\) 满足此条件。以下是 \(\sum_{Q,y,j\in I}|S(Q,y,j)|^2\) 展开中各组的绝对贡献上界。允许 \(X^\epsilon\) 损失，常数对原生 \(s,t\) 一致。

| 展开项，\(m=xp,\ m'=x'p'\) | 上界 |
|---|---:|
| \(m=m'\) | \(X^\epsilon NVJ_0B\) |
| \(x=x',\ p\ne p'\) | \(X^\epsilon N^2P^2\) |
| \(x\ne x',\ \gcd(m'-m,Q)>1\) | \(X^\epsilon N^{1/2}VB^2\) |
| \(x\ne x',\ \gcd(m'-m,Q)=1,\ 0<|m'-m|\le D\) | \(X^\epsilon NVB(D+1)\) |

在真正等尺度 \(U,V\asymp X^{\sigma/4}\)、\(N\asymp X^{\sigma/2}\)、\(16/15<\sigma<12/11\) 上，原硬支撑给 \(P\ll X^{3/5-\sigma/2}\)。自然频带上所需的二次矩预算是 \(XB\)，因为
\[
\frac{NV}{J_0}\,XB=X^2.
\]
对角相对预算至多 \(X^{5\sigma/4-7/5+\epsilon}\)，第二、三行均至多 \(X^{\sigma/4-2/5+\epsilon}\)。第四行可取任意
\[
1\le D\le X^{1-3\sigma/4-\delta}
\]
并获得固定幂节省。因而还需控制的是
\[
x\ne x',\qquad \gcd(m'-m,Q)=1,\qquad
|m'-m|>X^{1-3\sigma/4-\delta}.
\]
这是原二次矩里的有符号交叉和。对该块直接取几何上界只得到 \(X^\epsilon NVB^2\)，在辅素数硬边界比预算大 \(X^{\sigma/2-2/5}\)。

### 证明

固定 \(Q,y,x,p,x',p'\)。第一硬系数、核心权以及实际低模权都与 \(j\) 无关。\(C_p^{(1)}\ll\log^3 X\)，证明中保留其原值直到取上界。实际窗口给
\[
|W_s(u)|+|W_s'(u)|\ll(1+|u|)^{-1}.
\]
因此两个窗口因子乘积在任意频率区间的上确界与总变差之和为 \(O(1)\)。这允许先对 \(j\) 做分部求和，且无需移动整数窗。

将 \(j\) 分到其实际模 \(M\) 余类，低模相位差在每类恒定。再对 \(p\nmid j,\ p'\nmid j\) 作容斥。每项仍是实频率区间内公差 \(M\ell\) 的等差数列，其中 \(\ell\mid\operatorname{rad}(pp')\)。设 \(a_Q\) 为
\[
h\ell(\bar m-\bar m')\bar y\bmod Q
\]
的中心代表元。几何和的界为 \(O(Q/|a_Q|)\)。当 \(m\ne m'\) 时 \(a_Q\ne0\)，因为 \(0<|m'-m|\ll B=o(Q)\)，且 \(h,\ell,m,m',y\) 均为单位。这个步骤只使用实际 \(j\) 进程。

- **共用 \(x\)。** 对固定 \(Q,p,p',\ell\)，步进相位是 \(h\ell(\bar p-\bar p')\overline{xy}/Q\)。乘子是单位，且 \(xy=O(Q)\) 的每个模 \(Q\) 地址有 \(O(1)\) 重数。这里用到 \(x,y\) 为素数，整数乘积分解至多有两种次序。故对 \(x,y\) 的几何界之和为 \(O(Q\log Q)\)。再求和 \(Q,p,p'\) 得第二行。
- **不同 \(x\)，乘积差短。** 写 \(d=m'-m\)。固定 \(m,m',y,\ell,a_Q\) 后，每一个可取 \(Q\) 都整除
  \[
  F=a_Qymm'-h\ell d.
  \]
  这是非零整数。模大素数 \(x\) 时，第一项为零，第二项非零，因为 \(x\ne x'\)、\(x>p'\) 且 \(x\nmid h\ell\)。因此每组参数只有 \(X^{o(1)}\) 个模数。对中心代表元的几何界求和为 \(O(N\log N)\)，而整数乘积地址唯一，满足 \(0<|d|\le D\) 的有序对至多 \(O(B(D+1))\)。得到第四行。
- **降到单素数模数。** 若 \(q_1\mid d\)，固定 \(m,m'\) 后 \(q_1\) 只有 \(X^{o(1)}\) 种选择。写 \(a_Q=q_1 a\)，几何界降为 \(O(q_2/|a|)\)。此时
  \[
  q_2\mid aymm'-h\ell(d/q_1).
  \]
  右端仍模 \(x\) 非零。对 \(q_2\) 再用除子界，对中心代表元求和只付 \(O(N^{1/2}\log N)\)。交换 \(q_1,q_2\) 覆盖另一情况。得到第三行。

对角直接求 \(\sum_j(1+|j|/J_0)^{-2}\ll J_0\) 即得。固定模 \(M\) 的余类数为常数，两个实际子单元分别使用各自的 \(\nu\)。

## 原生复验

同一 3/5 实际窗口包含三种控制。短差为 \(452\)，第三组差虽大，却恰被第一个核心素数整除。代码保留第一硬系数，用有理数核对 CRT 步进相位，实际使用的频率余类是 \(17\bmod M\)，其低模相位差非零。

```python
from fractions import Fraction as F
from math import gcd, isqrt, prod
from collections import Counter

X,Z,M = 2**120,2**72,432*343
q,w,x,y = 4304109499,4322983723,4315119463,4326129427
Q = q*w
s,t = 3**33+5**41,3**41+5**33
h = t-s
n = 1428056216230616132961699010649753788
a,D = n%M,X//(Q*y)
assert X<n<=2*X and a%432==220
assert (n-s)%(x*y)==(n-t)%Q==0
assert all(z%7!=0 or z%49==0 and z%343!=0 for z in (n-s,n-t))

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def V(T,p):
    tab={1:F(1)}
    for v in range(11,T+1,4):
        if v!=p and prime(v) and h%v:
            tab.update({m*v:g*F(2,v-2) for m,g in tab.items() if m*v<=T})
    return sum(tab.values())
def branch(z,p):
    core=sorted((q,w,z,y))
    K=Q*z*y
    assert len(set(core))==4
    assert all(prime(v) and v%4==3 and v**5>X for v in core)
    assert prime(p) and p%4==3 and p>7 and gcd(K*p,h*M)==1
    assert prod(core[1:])<=2**128<K and min(core)*K>Z**2
    cap=min(Z//max(Q,z*y),Z//(min(Q,z*y)*p))
    assert cap>=1
    c=crt(crt((a-s)%M,M,0,z*y*p),M*z*y*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M),M)
    high=F(h*pow(M*z*y*p,-1,Q),Q)
    phase=F(c,M*K*p)
    assert (phase-low-high).denominator==1
    hit=(2*X-s-c)//(M*K*p)-(X-s-c)//(M*K*p)
    return V(cap,p),phase,low,hit

freq=[17+M*i for i in range(2048)]
assert max(freq)<min(q,w,y) and 2*max(freq)*y<Q
assert len({j*pow(y,-1,Q)%Q for j in freq})==len(freq)

for name,z,p,p2 in (("shared-x",x,19,23),
                     ("near",4392520711,227,223),
                     ("nonunit-far",4419120683,139,163)):
    c,ph,low,hit=branch(x,p)
    cp,php,lowp,hitp=branch(z,p2)
    m,mp=x*p,z*p2
    d=mp-m
    G=gcd(d,Q)
    assert 0<abs(d)<Q
    if name=="near": assert 0<abs(d)<D and G==1 and x!=z
    if name=="nonunit-far": assert abs(d)>D and G==q
    counts=Counter()
    for step,sgn in ((1,1),(p,-1),(p2,-1),(p*p2,1)):
        aa=h*step*(pow(m,-1,Q)-pow(mp,-1,Q))*pow(y,-1,Q)%Q
        if aa>Q//2: aa-=Q
        assert gcd(aa,Q)==G and aa
        F0=(aa//G)*y*m*mp-h*step*(d//G)
        assert F0 and F0%(Q//G)==0
        js=[j for j in freq if j%step==0]
        for j in js: counts[j]+=sgn
        if len(js)>1:
            assert js[1]-js[0]==M*step
            assert ((js[1]-js[0])*(ph-php)-F(aa,Q)).denominator==1
    assert all(counts[j]==int(j%p!=0 and j%p2!=0) for j in freq)
    print(name,d,G,str(c),str(cp),hit,hitp,sum(counts.values()),
          str((17*(low-lowp))%1))
print("D",D)
```

```text
shared-x 17260477852 1 11/9 11/9 1 0 1855 8690/9261
near 452 1 1 1 0 0 2029 6823/9261
nonunit-far 120515065972 4304109499 1 1 0 0 2021 1157/1323
D 16513269
```

这给出了真实地址上三个严格低于预算的块。大差、本原的交叉和仍未取得所需节省，因此完整的第一 \(C_p\) 项仍未封闭。
