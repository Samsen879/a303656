# Control signed Boolean frequency bands around the full panel grid

Follows [#806](https://github.com/Samsen879/a303656/pull/806). This estimate is unconditional only for the prescribed near-grid bands (including large absolute indices). It does not bound the far-grid pairing or improve #553.

**可以无条件控制完整增长面板两侧的移动频带。** 令 \(R\) 为上一轮的全素数幂面板，\(N\) 为补齐后的窗口长度，\(T=N/R\)。对所有
\[
\nu=kT+j\pmod N,\qquad 0\le k<R,\qquad 0<|j|\le L^{1/8},
\quad L=\log X,
\]
真实 Boolean 余项的归一化贡献合计为 \(O_Q(L^{-1/60}\log L)\)。这些频率全在完整 \(P_R\) 投影之外，且包含索引 \(\asymp X\) 的频率。证明同时使用真实商轴和真实目标轴的进程误差，不需要标签乘子在这些频率变小。频带补集仍未控制，#553 的 \(\pi/2\) 上界未变。

## 精确范围与归一化

固定原中心化模 \(Q\)，取 \(X=432Z\)、\(M=L^2/(\log3\log5)\)、\(Y=L^{1/3}\) 和
\[
R=\operatorname{lcm}\bigl(Q,\operatorname{lcm}(1,\ldots,\lfloor Y\rfloor)^2\bigr).
\]
使用 #553 原有序标签及其重数，原素数带仍为 \(X^{2/3}<p\le X^{3/4}\)，切换权仍为 \(b(u/p)\log p/L\)。\(I=(X/4,X/2]\) 按上一轮规则补零至长度 \(N=R\lceil|I|/R\rceil\)。Fourier 变换不除以 \(N\)。[ #553 的真实标签与活跃窗口](https://github.com/Samsen879/a303656/pull/553/files)

记 \(\mathcal S_H=\{kT+j:0\le k<R,\ 0<|j|\le H\}\)，其中 \(1\le H<T/2\)。若 \(K_I\) 是原真实窗中心化核，所估计的是
\[
\mathcal R(\mathcal S_H)=
\frac{L}{2ZM^2N}\sum_{\nu\in\mathcal S_H}
\overline{\widehat b_I(\nu)}\,\widehat K_I(\nu).
\]
定量地，
\[
\boxed{\displaystyle
|\mathcal R(\mathcal S_H)|
\ll_Q H^2 L^{-4/15}\log(2L)
       +\frac{\log(2L)}{\sqrt L}.}
\tag{1}
\]
取 \(H=\lfloor L^{1/8}\rfloor\) 即得上述结果。这里去掉的完整面板频率是 \(j=0\) 的整条网格，而非某个单独导子的频率。

## 为什么不需要逐载频付误差

先在真实窗口上使用前一轮的压缩：按较大标签相位 \(r\) 写出共同窗源 \(f_r=(1-P_Q^I)A_r\) 和原生三角乘子 \(H_r\)。两轴同变的相位关系依然保留在 \(H_r\) 中，只用粗界 \(|H_r|\ll M^2\)。把真实窗换成共同窗的成本在 (1) 的归一化下为 \(O_Q(\log(2L)/\sqrt L)\)：大标签对用 \(\sum A^2\le\sum b\ll X/\sqrt L\)，小标签对的两个端点各只移动 \(O(X/L^3)\) 行，补零和循环绕回按边界支付。原 \(u\le0\) 行的负中心化项包含在真实窗成本中。

可在这个频带内把目标 \(b_I\) 限制到活跃的 \(w\equiv1\bmod4,\ w\equiv2\bmod3\) 类。这是精确操作：该掩码的 Fourier 平移保持 \(\mathcal S_H\) 不变，而真实核与压缩核均支撑在掩码内。

对这条目标布尔序列，以及每条真实源 \(f_r\)，减去其 \(R\)-周期首项。对每个模 \(R\) 纤维 \(v\)，余项任意前缀的绝对值至多
\[
B_v\ll_Q \frac{X}{R\sqrt L}\,L^{-2/15} W(v),
\qquad
\frac1R\sum_v W(v)^2\ll_Q\log(2L).
\tag{2}
\]
这里可取 \(W(v)=1+\beta_R(v)\) 于相应活跃类。理由是统一进程误差为 \((\log(2R)/L)^{1/5}\ll_Q L^{-2/15}\)。商轴在每个素数 \(p\) 的**两个前缀端点**分别计数，先除去非单位类强制的平方或分裂因子，商长仍为 \(X^{1/4-o(1)}\)。求和保留有限的原 \(\log p/L\) 权。源的旧 \(Q\)-纤维均值可作为周期项一并减去。补位在每条纤维至多增加一个位置。平方均值界来自惯性坐标的局部首项均值 \(1\)、最大值 \(1+1/\ell\)，再乘 Euler 乘积。 [Balog–Wooley，引理 2.1 的统一进程计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

关键是**先对纤维前缀用 Plancherel，再对载频求和**。设某纤维余项为 \(e_v(n)\)，\(0\le n<T\)。减去其实际纤维均值后，前缀 \(S_v(n)\) 满足 \(S_v(T-1)=0\) 且 \(\sup|S_v|\le2B_v\)。这一均值修正只影响 \(j=0\)。于是
\[
\widehat e_v(j)=(1-e(-j/T))\widehat S_v(j),\qquad
\sum_{0<|j|\le H}|\widehat e_v(j)|^2\ll H^2B_v^2.
\]
再对 \(k\bmod R\) 用 Plancherel，结合 (2)，两条实际轴分别满足
\[
\sum_{\nu\in\mathcal S_H}|\widehat g(\nu)|^2
\ll_Q \frac{X^2}{L}H^2 L^{-4/15}\log(2L).
\]
周期首项在这条频带上严格为零。最后对两条轴作 Cauchy–Schwarz，并乘 \(\sup|H_r|\ll M^2\) 和原系数 \(L/(2ZM^2N)\)，即得 (1)。这一步只支付一次纤维误差，没有乘上 \(R\) 个载频的朴素损失。

## 精确复验

下面在实际共同窗内，用一个原生切换素数和真实目标布尔值检查纤维前缀恒等式。有限域运算只用于精确核对 Fourier 多项式；解析估计使用复数 Plancherel。源的单素数行乘回 \(\log p/L\) 即为其原权。

```python
from math import isqrt

X,R,p = 442368,432,5881
lo,hi = X//4,X//2
N,T = hi-lo,(hi-lo)//R
assert N == R*T and X**2 < p**3 and p**4 <= X**3 and p%4 == 1

def prime(n):
    return all(n%d for d in range(2,isqrt(n)+1))

assert prime(p)
s,t,a = 32,368,4
assert (a-s)%16 == (a-t)%16 == 4
r = ((a-t)//4)%108

b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1
target = [int(b[u] and u%4==1 and u%3==2) for u in range(lo+1,hi+1)]
source = [int(u%108==r and u%p==0 and b[u//p]) for u in range(lo+1,hi+1)]

P = next(k*N+1 for k in range(1,100) if prime(k*N+1))
root = next(w for a in range(2,100)
            if (w:=pow(a,(P-1)//N,P))!=1
            and pow(w,N//2,P)!=1 and pow(w,N//3,P)!=1)

def poly(seq,z):
    ans = 0
    for a in reversed(seq):
        ans = (ans*z+a)%P
    return ans

for raw in (source,target):
    e,prefix = [0]*N,[]
    for v in range(R):
        f = raw[v::R]
        total,run,S = sum(f),0,[]
        for n,fn in enumerate(f):
            e[v+R*n] = T*fn-total
            run += e[v+R*n]
            S.append(run)
        assert run == 0
        prefix.append(S)
    values = []
    for k,j in ((0,1),(17,2),(R//2,-1)):
        z = pow(root,-(k*T+j),P)
        w = pow(z,R,P)
        recon = (1-w)*poly([poly(S,w) for S in prefix],z)%P
        assert recon == poly(e,z) == T*poly(raw,z)%P
        values.append(recon)
    print(sum(raw),sum(v*v for v in e),values)
print(N,R,T,P,root)
```

```text
1 65280 [257570, 13599, 147465]
5241 148051200 [62865, 229923, 286317]
110592 432 256 331777 125
```

剩余目标可以删去这整条频带：对离面板网格超过 \(L^{1/8}\) 的频率，仍需估计真实目标布尔变换与带原硬权标签核的有符号配对。这一步尚无界。
