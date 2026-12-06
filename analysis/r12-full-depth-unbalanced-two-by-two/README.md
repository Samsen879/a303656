# Full-depth signed auxiliary cancellation in unbalanced 2+2

Proves a conditional-on-root-products signed bound through the entire physical auxiliary support. Includes conductor-companion audit, exact fixed complete-allocation capacity, and native positive/negative controls. The balanced hard first prime term and global Boolean rate remain open.

封闭了一个全深度区域：在原四核 2+2 路由中，若较大的物理根积至少为 \(X^{7/10+\delta}\)，则原硬支撑上的 **全部 \(\omega(k)\le3\) 辅频、全部辅根分配**都可求和到 \(o(X/\log X)\) 每标签对。这个结论不需要另设 \(k\le X^\eta\)。还有一个更宽的判据可单独处理完整的 \(1+1\) 分配和全部素数辅频。真正平衡的 2+2 中，能封闭素数系数的一项，完整素数辅频仍有缺口。

## 全深度分配定理

保留 \(Z=X^{3/5}\)、原四核 \(K>X^{16/15}\)、核心素数 \(>X^{1/5}\)、原安全素数条件及原筛匹配 \(\{a,b\}\)。写 \(K=RQ\)，其中 \(R=xy\mid n-s\)、\(Q=q_1q_2\mid n-t\)。原模 \(216\) 单元的两个实际 mod \(432\) 子单元分别计算。把低模权和赋值屏蔽写成固定周期 \(M\) 上的权 \(\nu(n)\)。

将 \(k\) 的素数全部分配到两侧，记为 \(k=c_0d_0\)。对每个分配使用它的完整中心化项
\[
\Xi_{c_0,d_0}(n)=
 \prod_{p\mid k}\frac{-p}{p-2}
 \prod_{p\mid c_0}\left(1_{p\mid n-s}-\frac1p\right)
 \prod_{p\mid d_0}\left(1_{p\mid n-t}-\frac1p\right).
\]
求和所有分配恰好得到 \(\eta_k(n)\)。

对任意固定辅阶上限 \(r\)，保留所有满足
\[
\min(Rc_0,Qd_0)\le F_*
\tag{1}
\]
的分配。乘回原 \(A(K)C_k(Z/a,Z/b)\) 后，实际窗口 \(X<n\le2X\) 上的联合有符号和满足
\[
\boxed{\quad
O_{\epsilon,r,M}\!\left(X^\epsilon(F_*\sqrt X+X^{9/10})\right)
\quad}
\tag{2}
\]
每标签对一致。对原核心及匹配再施加固定个数的乘法大小条件，界仍成立。原筛外因子 \(2/V_h(Z)^2\) 可在每标签对乘回。四核与原系数沿用项目的设置。 [#625](https://github.com/Samsen879/a303656/pull/625) · [#690](https://github.com/Samsen879/a303656/pull/690)

取 \(F_*=X^{1/2-\delta}\) 得到三个全深度范围。

- **全部 \(\omega(k)\le3\)**。若 \(R\ge X^{7/10+\delta}\)，硬支撑上 \(Qd_0\le Qk\le QZ^2/K=Z^2/R\le F_*\)。每个匹配的原系数及全部分配均进入 (2)。
- **全部素数辅频**。若 \(QZ/\min(a,b)\le F_*\)，该匹配中 \(C_p\) 的全部素数支撑及两个根分配都进入 (2)。因为 \(C_p\) 有支撑当且仅当 \(p\le Z/\min(a,b)\)。例如较大根侧每个素数都至少比对侧最大素数大 \(X^{1/10+\delta}\) 倍时，所有可行匹配均满足这个判据。
- **严格 \(1+1\)**。对 \(c_0=p,\ d_0=\ell\) 保留完整中心化分配。只要 \(\min(Rp,Q\ell)\le F_*\)，该分配可一直做到原 \(C_{p\ell}\) 的硬边界。这里的分配包含两条一次减项和常数项。

### 证明

按 (1) 选方向，使 \(Qd_0\le F_*\)。先固定低模余类 \(n\equiv a_0\bmod M\)，保留其原权。展开中心化乘积，实际激活的辅因子是 \(c\mid c_0,\ d\mid d_0\)。令 \(f=k/(cd)\)，则这一项的系数大小为 \(O_r(1/f)\)。写
\[
n=s+Rc\,v=s+xz,\qquad z=ycv.
\]
原窗口给出准确的不等式 \(X-s<xz\le2X-s\)。余下命中是 \(xz\equiv t-s\bmod Qd\)。

设 \(J_m(u)=1_{u\equiv t-s\bmod m}\)，\(U_Q(u)=1_{(u,Q)=1}/\varphi(Q)\)。先整体取出 \(U_QJ_d\)，即所有在 \(Q\) 上为主字符的项，**包括全部仅由辅因子诱导的字符**。按 \(Q\) 的四个除子做 Möbius 反演，在 \(v\) 的实际区间上逐条数等差数列，得到
\[
\sum_{\substack{X-s<Rcv\le2X-s\\s+Rcv\equiv a_0\;(M)}}
 U_Q(Rcv)J_d(Rcv)
=\frac{X}{MKcd}+O\!\left(\frac4{\varphi(Q)}\right).
\]
对每个固定的完整分配，主项 \(X/(MKcd)\) 乘上未激活因子的权 \(1/f\) 后，交错求和精确为零。若只保留最深的同余命中，这里会留下 \(X/(MKk)>0\) 的主项。端点误差绝对求和也足够。每核心有至多 \(Z^2/K\) 个 \(k\)，分配数只依赖 \(r\)。在二进框中总端点误差至多 \(X^\epsilon R Z^2/K\ll X^{4/5+\epsilon}\)，因为 \(Q>X^{2/5}\)。

剩下的字符导子 \(F\) 至少含一个 \(Q\) 的核心素数。因而 \(F>X^{1/5}\)。每个可行匹配中 \(x<X^{2/5}\)，因为它须和另一个 \(>X^{1/5}\) 的素数一起进入不超过 \(Z\) 的筛半核。在 \(x\asymp U\) 的框内，\(F^2\gg U\)，且 \(z\le2X/U\)。固定导子的伴随因子 \(j=Qd/F\)，其单位限制分别落在 \(x,z\) 上。乘法大筛对两轴做 Cauchy，导子在二进尺度 \(F_0\) 时给出
\[
\frac{X^\epsilon}{\varphi(j)F_0}
 \sqrt{(F_0^2+U)(F_0^2+X/U)\,X}
\ll \frac{X^\epsilon}{\varphi(j)}
 \left(F_0\sqrt X+\frac{X}{\sqrt U}\right).
\]
这里 \(z=ycv\) 的分解数由固定阶除子函数控制。\(Qd\) 的两个大素因子也唯一恢复 \(Q\)，因为 \(d\le k<X^{2/15}\)。因此同一长地址和同一模数都已计入重数。再用 \(F_0\le F_*\)、\(U>X^{1/5}\) 和固定辅阶下的 \(\sum_j1/\varphi(j)\ll\log^{O_r(1)}X\)，得 (2)。 [Montgomery–Vaughan 的乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

硬权的分离可直接在整数上做。展开
\[
C_k(Y_1,Y_2)=
\sum_{[u,v']=k}\prod_{p\mid (u,v')}(g(p)-1)
  \sum_{\substack{e\ {\rm good}\\ (e,k)=1}}
    g(e)\,1_{aue\le Z,\ bv'e\le Z}.
\]
固定未激活因子 \(f\)、辅除子 \(e\) 及至多 \(3^r\) 个素数归属模式。低模同余通过固定各因子的模 \(M\) 余数分离。其余原约束，包括窗口、根方向选择和两条硬截止，都是固定个数的乘积或比值比较。将比较阈值放在相邻可取有理数之间，用足够细的对数网格量化，再展开有限区间的离散 Fourier 级数。所有分子和分母均为 \(X^{O_r(1)}\)，故可保留每一条严格或非严格边界，系数的 \(\ell^1\) 范数只损失对数幂。\(c,d\) 的交集在非主字符项中自动给零，因为此时 \((xz,Qd)>1\)。剩余互素限制可在冻结 \(f,e\) 后分别施加。最后 \(\sum_f1/f\) 和 \(\sum_e g(e)\) 也只损失对数幂。整个计算保留原 \(C_k\)，无需平滑 \(Z\) 或实际端点。

## 真正平衡区的精确边界

令 \(Y_1\le Y_2\)。素数项有精确拆分
\[
C_p(Y_1,Y_2)
=V_{h,p}\bigl(\min(Y_1,Y_2/p)\bigr)
  +g(p)V_{h,p}(Y_1/p).
\]
第二项的**全部素数深度**可用上轮联合四阶矩处理。在 \(K\asymp X^\sigma\)、两侧同尺度且 \(16/15<\sigma<12/11\) 时，辅素数框 \(p\asymp P\) 的额外 \(g(p)\ll P^{-1}\) 把同侧地址成本 \(P^{1/2}\) 降为 \(P^{-1/2}\)。完整支撑 \(P\ll X^{3/5-\sigma/2}\) 上，频率余量和碰撞条件均成立。第一项没有这个额外因子。即使略去碰撞损失，原四阶上界在完整素数支撑上的指数仍为 \(11/20+7\sigma/16\)，在左端已是 \(1+1/60\)。而真正平衡时两根积都大于 \(\sqrt X\)，(1) 也无法应用。下面最后一行给出该边界处的原生非零项，未对这一剩余项作消除结论。

## 内联复验

纯 Python 标准库。前两行分别在原两个实际子单元中命中不同侧的辅根。接着三行核对完整三素数硬权。程序逐条复算 \(U_QJ_d\) 的实际端点，检查每个完整分配的主项精确归零。

```python
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

M, P0 = 432*343, 134217757
def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))
assert prime(P0)
def cert(p):
    if p < 2**34:
        return prime(p)
    return (P0*P0>p and (p-1)%P0==0 and pow(2,p-1,p)==1
            and gcd(pow(2,(p-1)//P0,p)-1,p)==1)
def crt(a,m,b,d):
    return a if d==1 else a+m*((b-a)*pow(m,-1,d)%d)
def local(z):
    return z%7!=0 or z%49==0 and z%343!=0
def subsets(ps):
    for bits in product((0,1),repeat=len(ps)):
        yield prod(p for p,e in zip(ps,bits) if e), (-1)**sum(bits)

def replay(L,A,B,b,ex,ps,n,ks,mode):
    X,Z=2**L,2**(3*L//5)
    s,t=A**ex[0]+B**ex[1],A**ex[2]+B**ex[3]
    q,w,x,y=ps
    R,Q,k=x*y,q*w,prod(ks)
    K=R*Q
    assert all(cert(p) and p%4==3 and p**5>X for p in ps)
    assert all(prime(p) and p%4==3 and p>7 for p in ks)
    assert prod(ps[1:])**15<=X**16<K**15 and K*q>Z**2 and K>2*X
    assert gcd(K*k,(t-s)*M)==1 and 0<s<X and 0<t<X
    assert s%3==t%3==2 and (b-s)%16==(b-t)%16==4
    low=n%M
    assert low%432==b and local(n-s) and local(n-t) and X<n<=2*X
    assert (n-s)%R==(n-t)%Q==0
    splits=[(q*p,K//(q*p)) for p in ps[1:] if max(q*p,K//(q*p))<=Z]
    cap=max(Z//min(a,b) for a,b in splits)
    if mode=="all":
        assert R**1000>X**701
    elif mode=="prime":
        assert (4*Q*cap)**2<=X
    else:
        assert min(Q,R)**2>X

    def count(c,d,j=1,actual=False):
        rr=R*c*j
        dd=Q*d if actual else d
        a=crt(crt(low,M,s,rr),M*rr,t,dd)
        m=M*rr*dd
        return (2*X-a)//m-(X-a)//m

    phi=(q-1)*(w-1)
    pref=prod(F(-p,p-2) for p in ks)
    raw=projected=F(0)
    for side in product((0,1),repeat=len(ks)):
        left=tuple(p for p,r in zip(ks,side) if not r)
        right=tuple(p for p,r in zip(ks,side) if r)
        ss=sp=ground=F(0)
        for c,mu in subsets(left):
            for d,nu in subsets(right):
                pp=F(sum(sg*count(c,d,j) for j,sg in subsets((q,w))),phi)
                main=F(X,M*K*c*d)
                assert abs(pp-main)<=F(4,phi)
                mult=F((-1)**len(ks)*mu*nu*c*d,k)
                ss+=mult*count(c,d,actual=True)
                sp+=mult*pp
                ground+=mult*main
        assert ground==0
        assert ss==prod(int((n-s)%p==0)-F(1,p) for p in left)*prod(
                        int((n-t)%p==0)-F(1,p) for p in right)
        raw+=pref*ss
        projected+=pref*sp
    eta=prod(F(2,p-2)*(1-F(p,2)*((n-s)*(n-t)%p==0)) for p in ks)
    assert raw==eta

    zmax=max(Z//max(a,b) for a,b in splits)
    tab={1:F(1)}
    for p in range(11,zmax+1,4):
        if prime(p) and gcd(p,k*(t-s))==1:
            tab.update({m*p:g*F(2,p-2) for m,g in tab.items() if m*p<=zmax})
    coeff=[]
    for a,b in splits:
        total=F(0)
        for es in product((0,1,2),repeat=len(ks)):
            u=prod(p for p,i in zip(ks,es) if i!=1)
            v=prod(p for p,i in zip(ks,es) if i!=0)
            g=prod(F(2,p-2)-1 for p,i in zip(ks,es) if i==2)
            total+=g*sum(val for m,val in tab.items() if a*u*m<=Z and b*v*m<=Z)
        coeff.append(total)
    assert any(coeff)
    hist=[0,2,2,1,2,1,1] if A==3 else [0,9,0,0,0,0,0]
    weight=(F(8,7)-F(hist[n%7],9))**-2
    print(A,B,low%432,k,[(int((n-s)%p==0),int((n-t)%p==0)) for p in ks],
          list(map(str,coeff)),weight*eta,projected)

replay(90,3,5,220,(23,27,13,13),(324763,340111,1065576691,1107707371),
       1818063636095755241051492092,(11,),"prime")
replay(90,3,5,4,(5,3,55,29),(332251,340447,1071418771,1100346127),
       2453011349118651345397095796,(43,),"prime")
replay(150,3,5,220,(49,33,43,11),(1075664467,1075742947,4510521136435459,11291664466030567),
       2511135786828215556157974083196264894923037436,(11,19,23),"all")
replay(150,3,5,4,(59,13,1,23),(1080638011,1081441159,4514802146012731,11293975695806107),
       2328565415860246803942605677663192361960531764,(11,19,23),"all")
replay(150,7,13,4,(29,26,3,6),(1077277183,1077292603,4525641572068051,11291830359178219),
       1927087612771911582229272738369391465266636820,(11,19,23),"all")
replay(120,3,5,220,(33,41,41,33),(4304109499,4322983723,4315119463,4326129427),
       1428056216230616132961699010649753788,(19,),"balanced")
```

实跑输出：

```text
3 5 220 11 [(1, 0)] ['11/9', '11/9'] -3969/3364 -1/994093234380
3 5 4 43 [(0, 1)] ['43/41', '43/41'] -3969/4225 -1/257646695750
3 5 220 4807 [(0, 0), (0, 0), (0, 0)] ['2', '2'] 168/71825 -713/1239295292333284171356
3 5 4 4807 [(0, 0), (0, 0), (0, 0)] ['2', '2'] 42/14297 2081/3754860950394161658540
7 13 4 4807 [(1, 0), (1, 0), (0, 0)] ['2', '2'] 7/96 -953/1242941272903520101044
3 5 220 19 [(1, 0)] ['209/153', '209/153', '209/153'] -3969/4225 -29/316312120058513056452
```

(2) 控制的是原加权外尾中满足根积判据的分配。零频抵消以后仍有实际端点项，复验末列保留了它。总体 Boolean 相关常数和例外率没有由此更新。

## Independent conductor audit



设完整辅根分配为 \(k=c_0d_0\)。先固定方向和容量门 \(\min(Rc_0,Qd_0)\le F_*\)，再展开实际激活的 \(c\mid c_0,\ d\mid d_0\)。写
\[
m=Qd=Fj,\qquad f=k/(cd),\qquad n=s+xz,\quad z=ycv.
\]

- **导子重复。** 同一 \(F\) 确实可由不同 \((Q,d)\) 占用。须先固定伴随因子 \(j\)，然后用大筛。固定 \((F,j)\) 恢复 \(m\)，其两个 \(>X^{1/5}\) 的素因子唯一恢复 \(Q\)，因为 \(d\le k<X^{2/15}\)。再由 \(d=m/Q\) 恢复实际对侧辅因子。固定 \(f\) 及其左右归属后，原所有权也能恢复。对 \(j\) 最后以 \(1/\varphi(j)\) 求和，所以这里没有把重复导子当成一次。
- **交轴例外。** 在原 \(Qd\) 上诱导的字符必须保留 \(1_{(xz,j)=1}\)，它分成两轴的单位条件。\(c,d\) 交叠时该字符项为零，因为 \(xz\) 与 \(Qd\) 有公共因子。这个删除只用于字符项，主项仍在原不交支撑上计算。固定 \(e,f\) 后，与它们互素的条件可分别施加。低模按 \((M,Kk)=1\) 固定各因子的余数，原 \(\nu\) 逐纤维保留。所有好素数仍须避开 \(t-s\)。原大小比较可精确分离，因为这里的变量乘积或比值具有有界整数次数，分子分母均为 \(X^{O(1)}\)。这一步没有验证任意跨轴筛选规则。
- **严格 \(1+1\)。** 对 \(c_0=p,\ d_0=\ell\)，容量门是 \(\min(Rp,Q\ell)\le F_*\)，不是 \(\min(Rc,Qd)\le F_*\) 随减项改变。\(U_QJ_d\) 的四个实际端点计数给出 \(X/(MKcd)+O(4/\varphi(Q))\)，四项主系数精确抵消。只由 \(d\) 诱导的字符已在此处理。其余导子至少含一个核心素数，故 \(F^2\gg x\)，上一轮的大筛界仍适用。在复验的原生 \(1+1\) 例中，同一导子 \(332251\) 实际对应伴随因子 \(340447\) 和 \(14639221\)。另一个减项控制显示，若在展开后重开容量门，连素数中心化的主项都会漏掉。 [乘法大筛](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-ii/large-sieve/FB31A4B49C6B5F1DA3050135EE2EF1D5)

