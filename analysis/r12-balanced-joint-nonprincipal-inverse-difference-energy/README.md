# Joint nonprincipal estimate using averaged inverse-difference energy

Continues #753. This is a proved power improvement for the genuine joint spectrum, not the saving needed to control the full original hard boundary. All frequency exclusion terms and actual low-modulus phase are retained.

对真正的**双非主谱**，得到一致上界
\[
\boxed{\displaystyle |S_{\mathrm{both}}|
 \ll_\epsilon X^\epsilon N(UP)^2\sqrt{JV}.}
\]
这里保留第一硬系数、真实窗、大差截断、\(p,p'\nmid j\) 和原 mod \(M\) 相位。相对于上一轮逐对几何界 \(X^\epsilon NV(UP)^2\)，它省下 \(\sqrt{J/V}\)。在完整辅素数硬边界，新指数为 \(1+3\sigma/8\)，仍比目标 \(XUP\) 的指数高 \(5\sigma/8-3/5\)。因此有严格改进，完整边界仍未封闭。

## 联合字符估计

沿用 \(Q=qw\asymp N\)，\(q,w,x,x',y\asymp X^{\sigma/4}\)，\(16/15<\sigma<12/11\)。两条 \(x\) 轴尺度记 \(U\)，\(y\) 轴记 \(V\)。设
\[
m=xp,\qquad m'=x'p',\qquad p,p'\asymp P,\qquad
J\asymp PNUV/X.
\]
这里取实际 \(j\) 频带，\(0<j<y,q,w\) 且 \(2J\max y<Q\)。左对保留 \(x\ne x'\)、\(|m'-m|>D\) 和 \(\gcd(m'-m,Q)=1\)，以及原匹配和全部好素数限制。所估计的是上一轮以 \(J\) 归一化的限制二次矩交叉和。 [原四核及硬权](https://github.com/Samsen879/a303656/pull/690)

写 \(\Delta=\bar m-\bar m'\) 和 \(u=h\overline M j\bar y\,\Delta\)。在原本原支撑上，双非主核的精确展开为
\[
\left(e_q(\bar w u)+\frac1{q-1}\right)
\left(e_w(\bar q u)+\frac1{w-1}\right)
=\frac1{\varphi(Q)}
 \sum_{\substack{\chi=\chi_q\chi_w\\\chi_q,\chi_w\ne1}}
 \tau_Q(\bar\chi)\chi(u).
\]
这些 Gauss 和的模长均为 \(\sqrt Q\)。原低模相位乘在整个表达式上。 [原始字符与 Gauss 和](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/primitive-characters-and-gauss-sums/267951F517AD4E1411297F5AC998CD4F)

先考虑一个已分离的权重项。设左对集合有至多 \(T\) 个有序对，右侧实际 \(j\) 进程另外要求 \(L\mid j\)。分别令
\[
R_Q(\chi)=\sum_{j,y}a_jb_y\,\chi(j\bar y),\qquad
\Xi_Q(\chi)=\sum_{m,m'}c_{m,m'}\,\chi(\Delta).
\]
权重有界，可依赖 \(Q\)。有两条相配的正交估计。

1. **右侧真实地址无碰撞。** 若 \(j\bar y=j'\overline{y'}\bmod Q\)，则大小条件把同余提升为 \(jy'=j'y\)。因 \(y,y'\) 是素数且 \(j,j'<\min(y,y')\)，只能是同一对。因此
   \[
   \sum_{\chi\bmod Q}|R_Q(\chi)|^2\ll\varphi(Q)JV/L.
   \]
   这里 \(J\gg L\) 在所用范围内成立。

2. **左侧逆差碰撞可跨 \(Q\) 计数。** 记 \(E_Q\) 为 \(\Delta\) 的碰撞数，则
   \[
   \sum_{\chi\bmod Q}|\Xi_Q(\chi)|^2\le \varphi(Q)E_Q,\qquad
   \sum_{Q\asymp N}E_Q\ll_\epsilon X^\epsilon(NT+T^2).
   \]
   有理等式 \(1/m-1/m'=1/n-1/n'\) 在这里迫使有序对相同。乘过分母后逐个模大素数 \(x,x'\)，各大素数必须在另一边以相同符号出现，且其小素数因子必须相同。相反符号要求两个小素数之和被该大素数整除，原尺度排除了这种情形。其余碰撞使 \(Q\) 整除非零整数
   \[
   (m'-m)nn'-(n'-n)mm',
   \]
   因而每组地址至多有 \(X^{o(1)}\) 个可取 \(Q\)。

在联合字符 \(\chi_q\chi_w\) 上做 Cauchy，再对 \(Q\) 做 Cauchy，得到
\[
\boxed{\displaystyle
\ll_\epsilon X^\epsilon N\sqrt{JV/L}\,(\sqrt{NT}+T).}
\tag{1}
\]
这使用的是两个物理地址集合的矩，未把两侧局部相关当成独立。

### 硬权和频率排除

第一系数
\[
C_p^{(1)}=V_{h,p}\!\left(\min\left(\frac Z{\max(a,b)},
                                      \frac Z{p\min(a,b)}\right)\right)
\]
按原有限除子和展开。固定其中的除子后，两条硬门都是乘积比较，可用精确整数对数网格分离。阈值取在相邻可取有理数之间，故所有边界保持原值。有限区间 Fourier 系数由统一的调和包络控制。两个真实窗口变换在 \(j\asymp J\) 上用对数变量分离，积分范数一致有界。低模相位通过固定各因子和 \(j\bmod M\) 的余数保留。差截断及本原条件只读左对，可原样留在 \(c_{m,m'}\) 的支撑里。所有分离损失合计为 \(X^\epsilon\)。

对 \(1_{p\nmid j}1_{p'\nmid j}\) 作精确容斥。每项只冻结要求整除 \(j\) 的辅素数，其余辅素数继续参加左侧碰撞矩。在 \(N\asymp U^2\) 下，(1) 给出：

| 容斥项 | 对冻结素数求和后的上界，略去 \(X^\epsilon\) |
|---|---:|
| 无整除条件 | \(NU^2P^2\sqrt{JV}\) |
| 冻结一颗整除 \(j\) 的辅素数 | \(NU^2P^{3/2}\sqrt{JV}\) |
| 冻结两颗不同辅素数 | \(NU^2P\sqrt{JV}\) |
| 两颗相同，由同一个整除条件触发 | \(NU^2P^{1/2}\sqrt{JV}\) |

这里完整硬支撑上 \(P\ll X^{3/5-\sigma/2}\)，所以 \(J/P^2\gg1\)，两颗不同辅素数的进程长度确为 \(O(J/P^2)\)。

全硬边界给 \(J\asymp X^{\sigma/2-2/5}\)，从而联合界为 \(X^{1+3\sigma/8+\epsilon}\)。比上一轮大差几何界省 \(X^{1/5-\sigma/8}\)。达到预算尚缺 \(X^{5\sigma/8-3/5}\) 的节省。若仍沿这条矩估计推进，具体缺口是压低 \(T^2\) 项，或直接利用 \(\tau_Q(\bar\chi)R_Q(\chi)\) 与左逆差谱的相关。

## 原生复验

同一实际子单元里，第一硬系数既有 \(11/9\) 也有 \(1\)。所选频带真实包含同时被 \(19,23\) 整除的频率，故双重减项不能省略。程序用整数核对右侧地址注入和左侧碰撞分子，并用有理数核对原 CRT 低相位。

```python
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod

X,Z,M = 2**120,2**72,432*343
q,w = 4304109499,4322983723
Q,J = q*w,32*M
xs=(4315119463,4389077131,4305279523)
ys=(4326129427,4326129439)
ps=(19,23,163,167)
s,t=3**33+5**41,3**41+5**33
h=t-s
n0=1428056216230616132961699010649753788
a=n0%M
assert X<n0<=2*X and a%432==220
assert (n0-s)%(xs[0]*ys[0]*19)==(n0-t)%Q==0
assert all(z%7!=0 or (z%49==0 and z%343!=0) for z in (n0-s,n0-t))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
assert all(prime(n) and n%4==3 for n in (q,w,*xs,*ys,*ps))
assert gcd(prod((q,w,*xs,*ys,*ps)),h*M)==1

def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)
def V(cap,p):
    terms={1:F(1)}
    for l in range(11,cap+1,4):
        if l!=p and h%l and prime(l):
            terms.update({m*l:g*F(2,l-2) for m,g in terms.items()
                          if m*l<=cap})
    return sum(terms.values())
def branch(x,y,p):
    core=sorted((q,w,x,y))
    K=Q*x*y
    assert min(core)**5>X and prod(core[1:])<=2**128<K
    assert K*min(core)>Z**2
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert cap>=1
    c=crt(crt((a-s)%M,M,0,y*x*p),M*y*x*p,h,Q)
    low=F((a-s)*pow(K*p,-1,M),M)
    high=F(h*pow(M*x*y*p,-1,Q),Q)
    phase=F(c,M*K*p)
    assert (phase-low-high).denominator==1
    return V(cap,p),phase,low

tab={(x,y,p):branch(x,y,p) for x in xs for y in ys for p in ps}
jp=((J+19*23-1)//(19*23))*19*23
r=jp%M
js=list(range(J+(r-J)%M,2*J+1,M))
assert jp in js and max(js)<min(q,w,*ys) and 2*max(js)*max(ys)<Q
addr={j*pow(y,-1,Q)%Q for j in js for y in ys}
assert len(addr)==len(js)*len(ys)
counts=[sum(j%L==0 for j in js) for L in (1,19,23,19*23)]
assert counts[0]-counts[1]-counts[2]+counts[3]==sum(
    j%19!=0 and j%23!=0 for j in js)

pairs=[]
D=X//(Q*ys[0])
for x in xs:
    for xp in xs:
        for p in ps:
            for pp in ps:
                m,mp=x*p,xp*pp
                if x!=xp and abs(mp-m)>D and gcd(mp-m,Q)==1:
                    pairs.append((m,mp,(mp-m)*pow(m*mp,-1,Q)%Q))
for m,mp,d in pairs:
    assert gcd(d,Q)==1
    for n,np,d2 in pairs:
        f=(mp-m)*n*np-(np-n)*m*mp
        assert (f%Q==0)==(d==d2)
        if f==0:
            assert (m,mp)==(n,np)
cnt=Counter(d for m,mp,d in pairs)

m,mp=xs[0]*19,xs[1]*23
_,ph,low=tab[xs[0],ys[0],19]
_,php,lowp=tab[xs[1],ys[0],23]
assert low!=lowp
for j in js:
    u=h*j*pow(M*ys[0],-1,Q)*(pow(m,-1,Q)-pow(mp,-1,Q))%Q
    assert (j*(ph-php-low+lowp)-F(u,Q)).denominator==1

print("slice",a,a%432,n0%343)
print("first factors",*[str(tab[xs[0],ys[0],p][0]) for p in ps])
print("frequencies and ratios",r,counts,len(addr))
print("primitive pairs / collision energy",len(pairs),
      sum(k*k for k in cnt.values()))
```

```text
slice 57244 220 306
first factors 11/9 11/9 1 1
frequencies and ratios 255 [32, 2, 2, 1] 64
primitive pairs / collision energy 96 96
```
