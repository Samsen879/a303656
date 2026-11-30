# A norm-budget obstruction for unit-frequency completion

Native balanced first hard prime term; the lower bound applies to per-modulus separated completed Hölder budgets, not the actual signed sum. Includes exact native endpoint and unit Gram controls.

**导子分离复审通过，范围须按完整分配固定。** 真正平衡 2+2 的第一个 \(C_p\) 项仍未封闭。我证明了一个针对当前算子方法的下界：即使先把 \(p\) 合入乘积轴，并且只在单位频率上完成四阶矩，逐模 Hölder 的范数预算在原硬边界仍超过 \(X\) 的幂次。这个下界允许任意可分离展开，保留真实窗口、原权和一个实际 mod \(7\) 纤维。

## 导子分离复审

设完整辅根分配为 \(k=c_0d_0\)。先固定方向和容量门 \(\min(Rc_0,Qd_0)\le F_*\)，再展开实际激活的 \(c\mid c_0,\ d\mid d_0\)。写
\[
m=Qd=Fj,\qquad f=k/(cd),\qquad n=s+xz,\quad z=ycv.
\]

- **导子重复。** 同一 \(F\) 确实可由不同 \((Q,d)\) 占用。须先固定伴随因子 \(j\)，然后用大筛。固定 \((F,j)\) 恢复 \(m\)，其两个 \(>X^{1/5}\) 的素因子唯一恢复 \(Q\)，因为 \(d\le k<X^{2/15}\)。再由 \(d=m/Q\) 恢复实际对侧辅因子。固定 \(f\) 及其左右归属后，原所有权也能恢复。对 \(j\) 最后以 \(1/\varphi(j)\) 求和，所以这里没有把重复导子当成一次。
- **交轴例外。** 在原 \(Qd\) 上诱导的字符必须保留 \(1_{(xz,j)=1}\)，它分成两轴的单位条件。\(c,d\) 交叠时该字符项为零，因为 \(xz\) 与 \(Qd\) 有公共因子。这个删除只用于字符项，主项仍在原不交支撑上计算。固定 \(e,f\) 后，与它们互素的条件可分别施加。低模按 \((M,Kk)=1\) 固定各因子的余数，原 \(\nu\) 逐纤维保留。所有好素数仍须避开 \(t-s\)。原大小比较可精确分离，因为这里的变量乘积或比值具有有界整数次数，分子分母均为 \(X^{O(1)}\)。这一步没有验证任意跨轴筛选规则。
- **严格 \(1+1\)。** 对 \(c_0=p,\ d_0=\ell\)，容量门是 \(\min(Rp,Q\ell)\le F_*\)，不是 \(\min(Rc,Qd)\le F_*\) 随减项改变。\(U_QJ_d\) 的四个实际端点计数给出 \(X/(MKcd)+O(4/\varphi(Q))\)，四项主系数精确抵消。只由 \(d\) 诱导的字符已在此处理。其余导子至少含一个核心素数，故 \(F^2\gg x\)，上一轮的大筛界仍适用。在复验的原生 \(1+1\) 例中，同一导子 \(332251\) 实际对应伴随因子 \(340447\) 和 \(14639221\)。另一个减项控制显示，若在展开后重开容量门，连素数中心化的主项都会漏掉。 [乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

## 先合并 \(p\) 的完成范数下界

固定 \(16/15<\sigma<12/11\)，取 \(x,y,q_1,q_2\asymp X^{\sigma/4}\)，\(Q=q_1q_2\asymp N=X^{\sigma/2}\)。记 \(U,V\asymp X^{\sigma/4}\) 为两轴尺度，\(H=NUV/X\)。保留第一个硬系数
\[
C_p^{(1)}=V_{h,p}\bigl(\min(Y_1,Y_2/p)\bigr),\qquad
Y_1=\frac{Z}{\max(a,b)},\quad Y_2=\frac{Z}{\min(a,b)}.
\]

存在一个原支撑内的直积块，使以下结论同时成立。取四段互不重叠的小常数倍区间，中心分别在 \(1.005,1.025,1.045,1.065\) 倍的 \(X^{\sigma/4}\)，依次放 \(x,y,q_1,q_2\)。选择原匹配 \(\{xy,Q\}\)，并取 \(p\in[0.65,0.70]X^{3/5-\sigma/2}\)。此时每个条目都满足 \(1\le Y_2/p<2\)，且 \(Y_1\ge1\)，所以 **完整的第一个硬系数恰为 \(1\)**。记 \(P=X^{3/5-\sigma/2}\)。

固定一个原生 \(s,t\) 和一个 \(\nu(a_0)>0\) 的实际低模纤维。考察辅根读 \(s\) 的项，令 \(m=xp\)，在右轴用 \(b=(j,y)\)，地址 \(\lambda_b=j\bar y\bmod Q\)。取 \(J\asymp PH\)、\(J\le j\le2J\) 且 \(M\mid j\)，其中比例常数足够小。于是 \(j<y,q_1,q_2\)，\(2J\max y<Q\)，地址互异且均为单位。滤掉 \(p\mid j\) 后，原低模字符为 \(1\)，余下相位为
\[
e_Q\!\left((t-s)\overline M\,\lambda_b\,\bar m\right).
\]

把实际窗口在 \(n-s\) 坐标上的 Fourier 变换记为 \(\widehat I_s\)。可将端点移到给出相同整数集的半整数位置。忽略一个公共负号，精确系数矩阵是
\[
D_Q(m,b)=
 1_{p\nmid j}\,
 \frac{\nu(a_0)A(K)g(p)}{2MK}
 \widehat I_s\!\left(\frac{j}{MKp}\right).
\]
小比例常数保证有效条目的实部 \(\gg J^{-1}\)。每个 \(p\) 只删去 \(O(P^{-1})\) 比例的频率。因此若 \(\mathcal D,\mathcal B\) 分别是两个地址集，
\[
\Re\sum_{m,b}D_Q(m,b)\gg |\mathcal D|\,|\mathcal B|/J.
\]

现在允许**任意**可分离展开 \(D_Q=\sum_i u_i\otimes v_i\)，其中左轴已经包含 \(p\)。所审计的完成法按模数采用预算
\[
\sum_i\|T_Qu_i\|_{\ell^4((\mathbb Z/Q)^*)}
       \|v_i\|_{\ell^{4/3}(\mathcal B)},\qquad
(T_Qu)(\lambda)=\sum_{m\in\mathcal D}u(m)e_Q((t-s)\overline M\lambda\bar m).
\]
这里有一个与相位无关的单位频率下界。\(m=xp\) 唯一且 \(m\ll UP=o(Q)\)，故全频 Parseval 给 \(Q\|u\|_2^2\)。删掉非单位频率的损失至多
\[
O(q_1+q_2+UP)\|u\|_2^2.
\]
证明是分别投影到两个素因子模数，每个余类的 \(m\) 重数至多 \(1+O(UP/q_i)\)。因此 \(\|T_Qu\|_4\gg Q^{1/4}\|u\|_2\)。对 \(D_Q\) 用常数向量测试，再在两轴做 Hölder，得到任何此类预算均至少为
\[
\gg \frac{Q^{1/4}|\mathcal D|^{1/2}|\mathcal B|^{3/4}}{J}.
\]
在合法素数框上用固定模素数定理，求和所有 \(Q\) 后的下界为
\[
\boxed{\displaystyle
\gg \frac{X^{\,2/5+9\sigma/16}}{(\log X)^{15/4}}.}
\]
指数在 \(\sigma=16/15\) 达到 \(1\)，每个固定 \(\sigma>16/15\) 都严格超过 \(1\)。换用完成后的 \(L^v\)、\(2\le v\le4\)，也无法减小这个下界，因为 \(QV^0/(JV)=Q/(JV)\) 趋于无穷。这个障碍已排除零频，也已把 \(p\) 合在绝对值里面。它约束的是上述逐模完成预算，实际有符号和、两根联合抵消和对真实地址的限制型矩仍有余地。 [固定模素数定理](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/primes-in-arithmetic-progressions-ii/E570686BE17580FCF058DE38AF6F3CAF)

一个明确可检验的后续接口是，在分离后的有界系数上直接控制
\[
\sum_Q\sum_{(j,y)\in\mathcal B_Q}
 \left|\sum_{x,p}\alpha_{xp}\,
 e_Q\!\left((t-s)\overline M\,j\,\overline{yxp}\right)\right|^2
 \ll X^{2-2\delta}\frac{J}{NV}.
\]
这样的限制型二次矩足以通过 Cauchy 给出 \(X^{1-\delta}\)；真实地址上的对角规模 \(NVJUP\) 与此目标相容。这里没有证明该估计。

## 内联复验

第一部分核对同导子重复及完整所有权门。第二部分在实际子单元 \(220\) 核对第一硬系数、两个单位地址和精确 Ramanujan Gram，计算不使用浮点数。

```python
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

M = 432*343
def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a if d==1 else a+m*((b-a)*pow(m,-1,d)%d)
def local(z):
    return z%7!=0 or z%49==0 and z%343!=0
def cnt(X,r,m):
    return (2*X-r)//m-(X-r)//m

X,Z = 2**90,2**54
q,w,x,y = 332251,340447,1071418771,1100346127
Q,R = q*w,x*y
K = Q*R
s,t = 3**5+5**3,3**55+5**29
n = 2453011349118651345397095796
a,p,l = n%M,11,43
assert all(prime(v) and v%4==3 for v in (q,w,x,y,p,l))
assert X<n<=2*X and a%432==4 and local(n-s) and local(n-t)
assert (n-s)%R==(n-t)%Q==0 and (n-t)%l==0 and (n-s)%p!=0
assert gcd(K*p*l,(t-s)*M)==1 and K>2*X
assert x*q*p<=Z and y*w*l<=Z
gate = 2*Q
assert Q<gate<Q*l<R*p and gate**2<X
phi = (q-1)*(w-1)

def activated(c,d,extra=1,raw=False):
    left = R*c*extra
    right = Q*d if raw else d
    r = crt(crt(a,M,s,left),M*left,t,right)
    return cnt(X,r,M*left*right)

rows=[]
rest=ground=F(0)
for c,d in product((1,p),(1,l)):
    raw = activated(c,d,raw=True)
    pp = F(sum(sign*activated(c,d,v)
               for v,sign in ((1,1),(q,-1),(w,-1),(Q,1))),phi)
    main = F(X,M*K*c*d)
    assert abs(pp-main)<=F(4,phi)
    scale = (F(1) if c==p else F(-1,p))*(F(1) if d==l else F(-1,l))
    rest += scale*(raw-pp)
    ground += scale*main
    rows.append(raw)
    companion = w*d
    big = [v for v in (q,w,l) if q*companion%v==0 and v**5>X]
    assert big==[q,w] and q*companion//prod(big)==d
wrong = sum((F(1) if d==l else F(-1,l))*F(X,M*K*d)
            for d in (1,l) if min(R,Q*d)<=gate)
assert ground==0 and rest!=0 and wrong==-F(X,M*K*l)
print("audit",rows,rest,(w,w*l))

X,Z = 2**120,2**72
q,w,x,y = 4304109499,4322983723,4315119463,4326129427
Q,R = q*w,x*y
K = Q*R
s,t = 3**33+5**41,3**41+5**33
n = 1428056216230616132961699010649753788
assert all(prime(v) and v%4==3 for v in (q,w,x,y))
assert X<n<=2*X and n%432==220 and local(n-s) and local(n-t)
assert (n-s)%R==(n-t)%Q==0 and gcd(Q,t-s)==gcd(M,Q)==1
Y1,Y2 = sorted((Z//R,Z//Q))
ps = [v for v in range(163,240,4) if prime(v) and (t-s)%v]
assert all(min(Y1,Y2//v)==1 for v in ps)
js = (M,2*M)
assert 2*max(js)*y<Q and max(js)<min(q,w,y)
assert all(gcd(j,p)==1 and 32*j*X<=M*K*p for j in js for p in ps)
addresses = [j*pow(y,-1,Q)%Q for j in js]
assert len(set(addresses))==2 and all(gcd(a,Q)==1 for a in addresses)
ms = [x*p for p in ps]
assert max(ms)<Q and all(gcd(m,Q)==1 for m in ms)

def ram(d):
    return prod(v-1 if d%v==0 else -1 for v in (q,w))

wts = [F(1,p-2) for p in ps]
inv = [pow(m,-1,Q) for m in ms]
unit = sum(a*b*ram(i-j) for a,i in zip(wts,inv) for b,j in zip(wts,inv))
ratio = unit/(Q*sum(v*v for v in wts))
assert F(999999,1000000)<ratio<1
native = sum(F(2,p-2)*(1-F(p,2)*((n-s)*(n-t)%p==0)) for p in ps)
print("units",Y1,Y2,ps,addresses,ratio*10**9//1)
print("raw C_p first pieces",native)
```

```text
audit [1, 1, 0, 0] -527861522999/5944726199500 (340447, 14639221)
units 252 253 [163, 167, 179, 191, 199, 211, 223, 227, 239] [13874917618283183185, 9143239930379681593] 999999999
raw C_p first pieces 426450566320678/4609072480787775
```
