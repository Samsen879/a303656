# Per-box upper budgets for the true long-line coprime double switch

Follows [#820](https://github.com/Samsen879/a303656/pull/820). This is a separate positive upper bound for each side of a specified dyadic box, not a signed saving on a positive-area region. The finite control independently counted 40 panel matches (one exact equality), retaining both hard endpoints.

**长线区的每个素数 dyadic 箱，真实等式项和面板同余项都可统一压到归一化 \(O(L^{-2})\)。** 这里 \(L=\log X\)。该区包含正面积的指数区域，且界保留原窗口、两条两平方布尔权和原对数权。因此任意 \(o(L^2)\) 个这样的箱可以直接支付。整个区仍含 \(\asymp L^2\) 个箱，故这个结果没有给出全区有符号节省，#553 的 \(\pi/2\) 上界未变。

## 长线区的双边上界

沿用 #553 的有序标签及其重数。令 \(X=432Z,\ M=L^2/(\log3\log5)\)，\(h=(t-s)/4>0\)，\(R\) 为完整增长面板，\(T=N/R\) 为补齐后的实际纤维大小。取上一轮保留下来的 \(g\le L^{1/3}\)、\(g\mid h\)，写 \(k=gx,\ m=gy,\ (x,y)=1\)。令 \(P,U\) 分别为源素数 \(p\) 和目标素数 \(q\) 的 dyadic 箱底，即 \(P\le p<2P,\ U\le q<2U\)。两个箱仍与各自的原硬截止带相交。 [#553 的实际窗口与标签定义](https://github.com/Samsen879/a303656/pull/553/files)

固定 \(\epsilon,\delta>0\)。在
\[
PU\ge X^{1+\epsilon}
\]
的所有箱中，对每对标签、每个上述 \(g\)，分别用原权 \(b(x)b(y)\log p\log q/L^2\) 计数，有
\[
\boxed{\quad
\text{等式项},\quad T^{-1}\text{面板同余项}
\ \ll_{Q,\epsilon,\delta}\ 
\frac{X}{gL^3}\,\mathscr D(h),\qquad
\mathscr D(h)=\prod_{\substack{\ell\mid h\\\ell\ge7}}(1+3/\ell).
\quad}
\tag{1}
\]
乘上原归一化 \(L/(2ZM^2)\)，再对 \(g\) 和真实标签求和，每箱成本为 \(O_{Q,\epsilon,\delta}(L^{-2})\)。

### 等式侧：固定商后的真实素数线

令 \(h_0=h/g\)。对固定互素 \(x,y\)，方程 \(qy-px=h_0\) 的所有整数解为
\[
p=p_0+yj,\qquad q=q_0+xj,
\]
其中 \(xp_0\equiv-h_0\bmod y\)，\(q_0=(xp_0+h_0)/y\)。两个硬窗口和两个素数箱给出 \(j\) 的一个区间。由真实右轴 \(gqy\in(X/4,X/2]\)，有 \(y\asymp X/(gU)\)，故区间长度至多 \(O(gPU/X)\)。即使原左窗跨过零，这个长度界仍成立。

在 \(\ell\nmid xyh_0\) 的素数处，两条线性形式有两个不同模根。对坏行删筛，保留原窗中的素数命中。取筛水平为 \(gPU/X\) 的平方根量级，低于两个箱内的素数。干净分母的量级是 \(\log^2(gPU/X)\)，来自局部系数 \(2/(\ell-2)\) 的 Euler 乘积。删去坏行的比较代价至多 \(\mathscr D(xyh_0)\)。因此每条真实线的素数对计数至多
\[
O_\epsilon\!\left(\frac{gPU}{XL^2}\mathscr D(xyh_0)\right).
\]
这是对实际长度的上界，未使用素数对渐近式。 [Nowak，引理 1、2 的筛分母及非负 Tauberian 工具](https://arxiv.org/pdf/math/0410010)

接着保留 \(b(x),b(y)\)。对 \(K\) 为 \(X\) 的固定正幂量级，有
\[
\sum_{n\le K} b(n)\mathscr D(n)\ll K/\sqrt{\log K}.
\]
证明是展开平方自由除子权。若除子 \(d\mid n\)，惯性素因子在 \(n\) 中强制再出现一次，故可精确除去一个两平方因子 \(d_* = d\prod_{\ell\mid d,\ \ell\equiv3(4)}\ell\)。小 \(d_*\) 用 Landau 上界，大 \(d_*\) 用收敛的加权除子尾。将此界分别用于 \(x\ll X/(gP)\)、\(y\ll X/(gU)\)，就得到 (1) 的等式侧。原 \(\log p/L,\log q/L\) 均不超过 \(1\)。 [Balog–Wooley，Landau 首项](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

### 面板侧：按实际余类计两条轴

令 \(S=R/g\)。面板条件精确为
\[
qy-px\equiv h_0\pmod S,
\]
分母仍为原补齐纤维的 \(T\)。固定 \(p,q\) 后，对 \(px\) 和 \(qy\) 分别使用两平方进程上界。两素数都与 \(S\) 互素，且分裂素数乘法保留局部首项。非单位类先精确移去强制因子，两个商窗的有效上端均为 \(X\) 的固定正幂，模数为 \(X^{o(1)}\)。在此正上界中可放宽 \((x,y)=1\)，然后将两轴的余类密度配对。惯性局部乘积由 \(\mathscr D(h)\) 控制。

每个箱内 \(\sum_{p}\log p/(pL)\ll1/L\)，目标箱同理。故面板项至多
\[
\frac1T\cdot
O_Q\!\left(\frac{X^2}{g^2SL^3}\mathscr D(h)\right)
=O_Q\!\left(\frac X{gL^3}\mathscr D(h)\right).
\]
这一步只估计同余侧的正量。它没有把面板命中当成真实等式命中。 [Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

最后，\(\mathscr D(h)\sum_{g\mid h}1/g\) 由 \(\prod_{\ell\mid h}(1+C/\ell)\) 控制。其真实标签平均有界。按 #553 的共享除子展开，剥离 \(3\)-幂后，用第四指数的完整乘法阶数计命中即可。由此得到归一化每箱 \(O(L^{-2})\)。[ #553 的共享指数除子尾](https://github.com/Samsen879/a303656/pull/553/files)

## 精确原生对照

取 \(X=442368,\ (s,t)=(32,368)\)，固定互素商 \((x,y)=(13,53)\)，二者均为两平方数。用箱 \([8192,16384)\) 和 \([2048,4096)\)，保留原端点及活跃进程。真实素数线为
\[
p=18+53j,\qquad q=6+13j .
\]
实际等式只命中 \((9929,2437)\)，模 \(432\) 的比较项有 40 个素数对。下面核对线参数化、实际窗口和同余计数。末行的 \(41\) 是原对数权之前的数目，每对仍需各自乘 \(\log p\,\log q/L^2\)。

```python
from math import gcd, isqrt

X,s,t,R = 442368,32,368,432
x,y = 13,53
h = (t-s)//4
assert gcd(x,y)==1 and x==2**2+3**2 and y==2**2+7**2

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

ps = []
for p in range(8192,16384):
    n,w = 4*p*x+t,p*x+h
    if (p%4==1 and prime(p) and X**2<p**3 and p**4<=X**3
            and X<n<=2*X and n%432==4 and X//4<w<=X//2):
        ps.append(p)
qs = [q for q in range(2048,4096)
      if q%4==1 and prime(q) and X<q**4<=X**3 and X//4<q*y<=X//2]

p0 = (-h*pow(x,-1,y))%y
q0 = (p0*x+h)//y
line = [(p,q0+x*((p-p0)//y)) for p in ps
        if (p-p0)%y==0 and q0+x*((p-p0)//y) in qs]
eq = [(p,q) for p in ps for q in qs if q*y-p*x==h]
crt = [(p,q) for p in ps for q in qs if (q*y-p*x-h)%R==0]
assert eq==line and set(eq)<=set(crt)
print(p0,q0,len(ps),len(qs),eq,len(crt))
```

```text
18 6 23 124 [(9929, 2437)] 40
```

这个结果给出了可加的长线箱预算，足以删除任何 \(o(L^2)\) 个选定箱。图景的剩余部分也变得明确：在含 \(\asymp L^2\) 个箱的区域，需要比较真实素数线在其**实际短线段**上的联合命中与 \(R/g\) 同余参考项。式 (1) 将两边都压到了正确尺度，尚未在该尺度上证明它们的差趋零。
