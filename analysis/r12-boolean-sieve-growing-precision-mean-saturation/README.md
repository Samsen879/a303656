# Growing odd-valuation precision and saturation of the CRT main term

Compared literally to #553 within its shared-support and original low-modulus normalization. This yields the same main constant, now with a growing valuation depth and a small proved actual endpoint error. The saturation covers local mean under the same support, not an actual signed endpoint improvement or all possible sieve architectures.

**加到完整奇赋值后，#553 的实际 Boolean 上界仍是 \(\pi\mathcal H/32\)**。我复核了同一对族、同一活跃纤维和同一归一化。新结果是可以让奇赋值精度随 \(X\) 增长，同时把真实 CRT 端点误差压到低阶。另有一个饱和定理：在同一素数集支持下，即使允许任意局部函数、允许振幅在通过筛的集合上变号，或用多个平方，CRT 主项也不能再小。 [#553 的原对族与常数](https://github.com/Samsen879/a303656/pull/553/files)

## 移动精度与真实端点

保留 #553 的模 \(216\) 切片 \(4\) 和同模 \(16\) 支撑的有序奇指数对。令 \(t_+=\max(s,t)\)、\(h=|s-t|/4>0\)。每对只有一个活跃模 \(432\) 纤维。写 \(u=(n-t_+)/4\)，则两个布尔读数为 \(b(u),b(u+h)\)。实际区间是
\[
(X-t_+)/4<u\le(2X-t_+)/4,
\]
且 \(u\) 固定模 \(108\)；\(u,u+h\) 均为模 \(3\) 单位和模 \(4\) 的 \(1\) 类。筛只用 \(p\ge7,\ p\equiv3\bmod4\)。

设 \(v=v_p(h)\)。在素数 \(p\) 处禁止两个余量中任一出现 \(1,3,\dots,2r-1\) 的赋值。这个**精确并集**最多用 \(4r\) 条带符号等差进程表达：

- 低于 \(v\) 的赋值在两侧相同，只读一次。
- 若 \(v<2r\) 且为奇数，整个共享模 \(p^v\) 根都被禁止，因为两侧不可能同时超过 \(v\)。
- 若 \(v<2r\) 且为偶数，高于 \(v\) 的奇赋值分别在两侧读，互不重叠。

每个精确赋值用两条嵌套进程表示。这给出了线性于深度的系数成本，包含移动 \(h\) 的共根情况。全部奇赋值下，局部允许密度恰为
\[
D_p(h)=\frac{p-p^{-v}}{p+1},\qquad
\frac{D_p(h)}{D_p(1)}=\sum_{j=0}^{v}p^{-j}.
\tag{1}
\]
有限深度与完整密度之差至多 \(2p^{-2r}/(p+1)\)。

写 \(L=\log X\)，取
\[
r_p=\max\!\left(1,\left\lfloor\frac{\log L}{\log p}\right\rfloor\right),
\qquad K=\left\lfloor\frac{\sqrt X}{L^{52}}\right\rfloor.
\]
平方振幅的素数集支持是平方自由 \(k\le K\)。设 \(\rho_{p,r}\) 为禁止密度，并取 \(g_p=\rho_{p,r}/(1-\rho_{p,r})\)。局部最优中心化函数 \(\psi_p\) 在通过该筛时取 \(1\)，而 \(g_p\psi_p\) 的进程系数绝对和至多 \(8r_p\)。由非负除子展开，
\[
\sum_{k\le K}\prod_{p\mid k}8r_p
\le K\prod_{p\le K}\left(1+\frac{8r_p}{p}\right)
\ll KL^{48}.
\]
这里用到 \(\sum_{p\le z}\log p/p\le2\log z\) 的分部求和推论，以及 \(\sum_{p\ge7}1/(p\log p)\le4/\log7\)。实际每条 CRT 进程的端点误差小于 \(1\)，与模数大小无关。故平方展开在每个活跃纤维上的总误差为
\[
O(K^2L^{96})=O(X/L^8).
\tag{2}
\]
由此可同时提高精度并保持半水平的主项，仍用真实 \(0/1\) 两平方指示。

## 为什么主常数饱和

设 \(G_r(K,h)\) 为上述有限精度最优分母，\(G_\infty(K,h)\) 用 (1) 的完整奇赋值并集定义。取 \(Y=L^2\)，将素数在 \(Y^{1/4}\) 处分开。以下两段密度误差之和均为 \(O(Y^{-1/2})\)：

- 小素数用 \(p^{2r_p}\ge Y/p^2\)，逐项误差 \(O(p/Y)\)。
- 大素数用 \(r_p\ge1\)，逐项误差 \(O(p^{-3})\)。

非负除子展开因此给出 \(G_\infty/G_r=1+O(L^{-1})\)，一致于 \(h\)。

全不共根时，完整奇赋值给 \(g_p=2/(p-1)\)，所以 \(G_*(K)\sim \pi^{-1}\log K\)。Dirichlet 级数除以 \(\zeta(1+z)/L(1+z,\chi_4)\) 后，\(p\ge7\) 的 Euler 修正在 \(z=0\) 都等于 \(1\)；模 \(3\) 因子为 \(1/2\)。对非负系数使用标量 Tauber 定理即可。由 (1)，固定共根素数的 Euler 比正好是 #553 的 \(\Gamma(h)^{-1}\)。 [Karamata 标量形式](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/#S3)

移动 \(h\) 的平均可先冻结有限素数和有限赋值，再恢复尾部。固定三个真实指数、让第四个变化给出
\[
\Pr_X(e\mid h,\ h\ne0)\ll \operatorname{ord}_e(9)^{-1}+L^{-1}.
\]
将 \(p>L^2\) 的共根素数逐点删除后，按阶分组控制 \(\prod_{p\mid h}(1+3/p)\) 的二阶矩；阶至多 \(T\) 的素数只来自 \(\prod_{k\le T}(9^k-1)\)。因此，在平均 \(L/G_\infty\) 时，替换 \(p>W\) 的局部权所付误差在 \(X\to\infty\) 后为 \(O((\log W)^{-1/2})\)。固定 \(W\) 的有限模式使用真实的共同指数周期。#553 的对数比例 \(1/32\) 和活跃比例 \(1/2\) 遂给出同一个主项 \(\pi\mathcal H/32\)。 [#553 的共享周期和尾部计数](https://github.com/Samsen879/a303656/pull/553/files)

**最优性还允许变号振幅。** 对每个 \(p\)，将局部 \(L^2\) 正交分为常数、允许集的中心化对比、允许集内均值零函数、禁止集内均值零函数。把支持 \(k\le K\) 的振幅限制到全部局部允许状态上。在允许集内变化的素数集为 \(S\) 的块，其限制算子范数平方为
\[
\left(\prod_{p\in S}D_p(h)^{-1}\right)
\sum_{\substack{d\le K/\prod_{p\in S}p\\(d,\prod_{p\in S}p)=1}}
\prod_{p\mid d}\frac{1-D_p(h)}{D_p(h)}
\le G_\infty(K,h).
\]
不等式来自 \(D_p^{-1}=1+g_p\)：展开左边后，每项对应一个允许的 \(k\le K\)。空变化块取到等号。因此，任何在全部局部允许状态上逐点支配 \(1\) 的平方和，其 CRT 均值至少为 \(1/G_\infty(K,h)\)。这限定的是**局部主项**。若要在此支持上低于 #553，仍需一条实际有符号余项估计。

## 原生复验

三组都在 #553 的同支撑对族中，分别有 \(v_7(h)=0,2,3\)。代码核对稀疏并集恒等式及实际端点；最后一列是通过该单素数门的实际整数数目。加入 \(v_7=3\) 均有严格作用。

```python
from fractions import Fraction as F

p,X = 7,2**57
cases = ((3,1,5,7),(3,1,9,19),(3,19,17,21))

def val(n,p):
    if n==0:
        return 100
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def ap(a,d,L,H):
    return (H-a)//d-(L-a)//d

def atoms(p,v,r,h):
    out=[]
    def odd(e,b):
        return [(1,b%p**e,p**e),(-1,b%p**(e+1),p**(e+1))]
    for e in range(1,min(v,2*r),2):
        out.extend(odd(e,0))
    if v<2*r:
        if v%2:
            out.append((1,0,p**v))
        else:
            for e in range(v+1,2*r,2):
                out.extend(odd(e,0))
                out.extend(odd(e,-h))
    return out

for c,d,C,D in cases:
    s,t=sorted((3**c+5**d,3**C+5**D))
    assert s%16==t%16 and c!=C and d!=D
    h=(t-s)//4
    v=val(h,p)
    nclass=next(n for n in (4,220) if (n-t)%16==4)
    uclass=((nclass-t)//4)%108
    assert uclass%4==1 and uclass%3 and (uclass+h)%3
    L,H=(X-t)//4,(2*X-t)//4
    target=ap(uclass,108,L,H)
    for r in (1,2,3):
        A=atoms(p,v,r,h)
        assert len(A)<=4*r
        for u in range(p**(2*r)):
            exact=any(val(z,p)%2 and val(z,p)<2*r for z in (u,u+h))
            assert sum(w for w,b,m in A if u%m==b)==int(exact)
        density=sum((F(w,m) for w,b,m in A),F(0))
        full=F(p,p+1)-F(1,(p+1)*p**v)
        assert 0<=1-density-full<=F(2,(p+1)*p**(2*r))
        assert full/F(p-1,p+1)==sum(F(1,p**i) for i in range(v+1))
        removed=sum(w*ap(uclass+108*((b-uclass)*pow(108,-1,m)%m),
                         108*m,L,H) for w,b,m in A)
        if r<=2:
            print(v,r,h,nclass,density,target-removed)
```

```text
0 1 19584 4 12/49 251902019973859
0 2 19584 4 600/2401 250234714822350
2 1 4768371586944 4 6/49 292750996185837
2 2 4768371586944 4 306/2401 291083691034328
3 1 114440950253784 220 6/49 292750996185837
3 2 114440950253784 220 43/343 291778401514123
```
