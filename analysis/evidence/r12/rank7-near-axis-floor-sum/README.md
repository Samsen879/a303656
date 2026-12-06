**新增一个用实坐标界剪枝的精确方法。** 在原字面 \(n=39929C\) 的近轴区间内，四条指定进程共 **67,108,864 个参数**，经模根与实区间联合计数后，只需检查 **40 个整数坐标对**，全部失败。该截面满足 \(v_3(x)=1\)，目标分支为 \(v_5(y)=1\)，因此也适用于低赋值坐标。排除仅覆盖下述截面，**原 \(C\) 仍是 UNKNOWN**。

### 仿射提升与实区间剪枝

设 \(x_j=x_0+dj\)，\(0\le j<T\)，其中 \(p\) 为奇素数、\(m=p^e\mid d\)，且整个进程位于 \(0\le x\le\lfloor\sqrt n\rfloor\)。取 \(y_0\) 为 \(n-x_0^2\) 模 \(m^2\) 的一个单位平方根，令
\[
\beta=-x_0d\,y_0^{-1}\pmod{m^2}.
\]
因为 \(m\mid\beta,d\)，两种二次项都在模 \(m^2\) 消失，所以每个 \(j\) 的两个根**恰为**
\[
y\equiv\pm(y_0+\beta j)\pmod{m^2}.
\]
这避免了逐参数提升。另一方面，任何非负整数 \(y\) 都必须落在精确实区间
\[
L=\left\lceil\sqrt{n-x_{T-1}^2}\right\rceil,\qquad
H=\left\lfloor\sqrt{n-x_0^2}\right\rfloor.
\]
当 \(H<m^2\) 时，每个模根至多给出一个实际 \(y\) 候选。

对 \(S(T,M,a,b)=\sum_{j<T}\lfloor(aj+b)/M\rfloor\)，模 \(M\) 的仿射进程落入 \([L,H]\) 的次数恰为
\[
S(T,M,a,b+M-L)-S(T,M,a,b+M-1-H).
\]
这个公式逐项取差，包含两端。欧几里得递推每次交换约化后的斜率与模数。令 \(aT+b=kM+r\)，从相反方向数格点，就把约化后的和变成 \(S(k,a,M,r)\)。于是零候选区间可整段跳过，并用前缀计数二分提取 \(K\) 个幸存参数，花费 \(O((1+K\log T)\log M)\) 次整数算术迭代，另计初始提升。相同论证适用于 \(x^2+D y^2=n\) 的 \(p\nmid 2Dy_0\) 分支，将斜率换成 \(-x_0d/(Dy_0)\)。

### 字面截面与对照

取 \(R=\lfloor\sqrt n\rfloor\)、\(m=3^{105}\)、\(d=125m\)、\(T=2^{24}\)。在真实闭区间 \([R-dT+1,R]\) 内，限制 \(x\equiv3\bmod m\)。目标条件 \(v_5(y)=1\) 必须满足 \(n-x^2\equiv25,100\bmod125\)，字面上正好留下 \(x\bmod125=1,26,99,124\) 四条进程，各含 \(T\) 项。每条进程的两个根分别只有 **5、5** 次落入真实虚坐标区间。40 对全部不满足原范数等式。

同尺度正控保留第一条进程、同一个 \(R\) 和相同的模 \(125\) 条件，改变 \(n\) 使进程右端确为整数圆点。剪枝保留该点，精确判定恰恢复它。额外的 \(x\equiv3\bmod3^{105}\) 是本证书的覆盖条件，不能由低 \(5\)-赋值推出。

```python
from math import isqrt

def ceil_sqrt(z):
    r = isqrt(z)
    return r + (r*r != z)

def lift(n,p,e,r):
    assert (n-r*r)%p == 0 and r%p
    m,d = p,pow(2*r,-1,p)
    for _ in range(1,e):
        r += m*((n-r*r)//m*d % p)
        m *= p
    assert (n-r*r)%m == 0
    return r

def floor_sum(n,m,a,b):
    total = 0
    while True:
        q,a = divmod(a,m)
        total += q*n*(n-1)//2
        q,b = divmod(b,m)
        total += q*n
        w = a*n+b
        if w < m:
            return total
        n,b = divmod(w,m)
        a,m = m,a

def positions(T,M,a,b,L,H):
    assert 0 <= L <= H < M
    def prefix(k):
        return (floor_sum(k,M,a,b+M-L)
                - floor_sum(k,M,a,b+M-1-H))
    count = prefix(T)
    stack, out = [(0,T,0,count)], []
    while stack:
        lo,hi,left,right = stack.pop()
        if left == right:
            continue
        if hi == lo+1:
            assert right == left+1
            out.append(lo)
            continue
        mid = (lo+hi)//2
        c = prefix(mid)
        stack.append((mid,hi,c,right))
        stack.append((lo,mid,left,c))
    assert len(out)==count
    return out

def verify(n,x,d,T,p,e,r):
    m = p**e
    Xlast = x+(T-1)*d
    assert d%m==0 and 0<=x<=Xlast<=isqrt(n)
    M = m*m
    y0 = lift(n-x*x,p,2*e,r)
    a = -x*d*pow(y0,-1,M) % M
    assert a%m==0 and (2*y0*a+2*x*d)%M==0
    L,H = ceil_sqrt(n-Xlast*Xlast),isqrt(n-x*x)
    assert H<M
    if L>H:
        return (0,0),set()
    counts,hits = [],set()
    for s in (1,-1):
        js = positions(T,M,s*a,s*y0,L,H)
        counts.append(len(js))
        for j in js:
            X,Y = x+j*d,s*(a*j+y0)%M
            assert L<=Y<=H and (X*X+Y*Y-n)%M==0
            if X*X+Y*Y==n:
                hits.add((X,Y))
    return tuple(counts),hits

# 独立小控件，包含负斜率、负截距与闭端点。
for M in range(2,10):
    for a in (-13,0,5):
        for b in (-9,0,14):
            for L in range(M):
                H=(L+M-1)//2
                assert positions(25,M,a,b,L,H)==[
                    j for j in range(25) if L<=(a*j+b)%M<=H]

N = 3**540+5**270+7986363-3**113-5**200
C,rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C
R = isqrt(n)
p,e,T = 3,105,1<<24
m = p**e
d = 125*m
bins = [r for r in range(125) if (n-r*r)%125 in (25,100)]
assert bins==[1,26,99,124] and R-d*T+1>0

starts=[]
for r in bins:
    a = 3+m*((r-3)*pow(m,-1,125)%125)
    x = R-(R-a)%d-(T-1)*d
    assert R-d*T+1<=x<R-d*T+1+d
    assert x+(T-1)*d<=R<x+T*d and x%m==3 and x%125==r
    counts,hits = verify(n,x,d,T,p,e,1)
    assert counts==(5,5) and not hits
    starts.append(x)
    print("literal",r,counts,len(hits))

# 改变 n，在同一进程的真实右端造整数正控。
x = starts[0]
X = x+(T-1)*d
a = n-X*X
Y = next(y for y in range(ceil_sqrt(a),ceil_sqrt(a)+375)
         if y*y%125==a%125 and y%3)
npos = X*X+Y*Y
assert npos>n and isqrt(npos)==R and npos%125==n%125
assert Y%5==0 and Y%25 and X%m==3
counts,hits = verify(npos,x,d,T,p,e,Y%3)
assert counts==(5,3) and hits=={(X,Y)}
print("positive",counts,len(hits))
```