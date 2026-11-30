**把模 \(3^{40}\) 与模 \(7^8\) 的局部平方条件压成了 943 个互不相交的单坐标剩余类。** 这一合同适用于任意整数坐标窗口，无需高 \(5\)-深度，也无需使用已知高斯因子的取向。对原字面 \(n=39929C\)，在 \(x\) 的真实右端 65,537 项上，加入 **\(v_5(y)=1\)** 后只留下 388 个候选，全部经精确开平方排除。直接枚举独立复验了这个窗口。其余区间及整个 \(h=81\) 的状态不由本轮推出，**原 \(C\) 仍是 UNKNOWN**。

### 单坐标投影合同

设 \(p\) 是奇素数且 \(p\nmid n\)，写 \(A(x)=n-x^2\)。判定存在 \(y\bmod p^E\) 使 \(y^2\equiv A(x)\) 时，只需以下互不相交的 \(x\) 类：

- 若 \(A(x)\bmod p\) 是非零平方，保留整个模 \(p\) 类。
- 若 \(r\) 是 \(n\bmod p\) 的单位平方根，提升成 \(\alpha^2\equiv n\bmod p^E\)。沿此根考虑 \(x\equiv\alpha+p^ku\bmod p^{k+1}\)，其中 \(1\le k<E,\ p\nmid u\)。此时
  \[
  v_p(A(x))=k,\qquad p^{-k}A(x)\equiv-2ru\pmod p.
  \]
  恰在 \(k\) 为偶数且右侧为平方时保留这个类。
- 终端类 \(x\equiv\alpha\bmod p^E\) 保留，因为它允许 \(y\equiv0\bmod p^E\)。

每个奇异根只有一条继续向深处提升的主支，只需记录旁支，表的规模为 \(O(pE)\)。字面 \(n\) 在 \(3^{40}\)、\(7^8\) 单独需要 41、23 类。加入 \(v_5(A)=2\) 且 \(A/25\) 为 \(5\)-单位平方的 4 类后，CRT 给出 **3,772** 个不交进程。流程只在进程实际进入给定实区间时, 才计算原式 \(A(x)\) 并开平方。

如果还要保留指定方向，设斜率为 \(s\bmod p^e\)，按 \(y\) 的符号合并 \(\pm s\)，并令 \(v=\min(v_p(s),e)\)。在已有精确范数等式时：

- \(x\) 为单位、斜率是 \(y/x\) 时，方向条件等价于 \((1+s^2)x^2\equiv n\bmod p^{e+v}\)。
- \(x\) 为非单位、斜率是 \(x/y\) 时，方向条件等价于 \((1+s^2)x^2\equiv ns^2\bmod p^{e+v}\)。

这是由 \(s'^2\equiv s^2\bmod p^{e+v}\iff s'\equiv\pm s\bmod p^e\) 得到的。尤其零斜率需要模 \(p^{2e}\)。任意有限的符号对称方向并集可以逐类投影到 \(x\)。若需保留各地指定的有向符号，恢复实际 \(y\) 后再检查，避免把每地独立选符号当成同一个整数点。

### 字面低深度结果

令 \(R=\lfloor\sqrt n\rfloor\)。在 \([R-65536,R]\) 上，进程合并与独立逐项局部检验得到完全相同的 388 个 \(x\)。全部非平方。直接逐项检查整个窗口，也没有一组精确表示满足 \(v_5(y)=1\)。

正控保留同一个 \(x=R-65329\)、同一局部平方根数据及同一个 \(R\)，另造 \(n_+=x^2+y^2\)，并核验 \(v_5(y)=1\)。字面全区间 \(0\le x\le R\) 通过这三处门的精确混合 CRT 计数仍约为 \(1.885\times10^{125}\)。所以这里的实质收益是**有限精度的表示压缩与短窗精确验收**，尚未压低全局整数判定的搜索指数。

```python
from itertools import product
from math import isqrt

def val(x,p,cap):
    d = 0
    while d < cap and x%p == 0:
        x //= p
        d += 1
    return d

def square_units(p):
    return {x*x % p for x in range(1,p)}

def lift(n,p,e,r):
    m,h = p,pow(2*r,-1,p)
    assert (n-r*r)%p == 0
    for _ in range(1,e):
        r += m*((n-r*r)//m*h % p)
        m *= p
    assert (n-r*r)%m == 0
    return r

# (x 剩余类, 模数, v_p(n-x²)；E 表示终端类)
def leaves(n,p,E):
    assert p>2 and n%p and E>0
    sq,out = square_units(p),[]
    for r in range(p):
        d = (n-r*r)%p
        if d in sq:
            out.append((r,p,0))
        if d:
            continue
        a,q = lift(n,p,E,r),p
        for k in range(1,E):
            if k%2 == 0:
                out.extend(((a+q*u)%(q*p),q*p,k)
                           for u in range(1,p) if (-2*r*u)%p in sq)
            q *= p
        out.append((a,q,E))
    return out

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q),m*q

def local_square(a,p,E):
    d = val(a,p,E)
    return d==E or (d%2==0 and a//p**d%p in square_units(p))

def local_root(a,p,E):
    d = val(a,p,E)
    if d==E:
        return 0
    assert d%2==0
    b = a//p**d
    r = next(i for i in range(1,p) if (i*i-b)%p==0)
    return p**(d//2)*lift(b,p,E-d,r)

def projected(n,x,p,e,s,unit_x):
    v = val(s,p,e)
    rhs = n if unit_x else n*s*s
    return (x%p!=0)==unit_x and ((1+s*s)*x*x-rhs)%p**(e+v)==0

# 独立有限环对照，包含零平方、奇赋值和非单位坐标。
for p in (3,5,7):
    for E in (1,2,3):
        q = p**E
        squares = {y*y%q for y in range(q)}
        for n in range(1,p):
            ls = leaves(n,p,E)
            for x in range(q):
                assert sum(x%m==r for r,m,d in ls)==int((n-x*x)%q in squares)
    for x,y in product(range(13),repeat=2):
        n = x*x+y*y
        if n%p==0:
            continue
        for e in (1,2):
            q,unit = p**e,bool(x%p)
            s0 = (y*pow(x,-1,q) if unit else x*pow(y,-1,q))%q
            for s in (range(q) if unit else range(0,q,p)):
                assert projected(n,x,p,e,s,unit)==(s0 in (s,(-s)%q))

N = 3**540+5**270+7986363-3**113-5**200
C,rem = divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
n = 39929*C
L3,L7 = leaves(n,3,40),leaves(n,7,8)
L5 = [(r,m,k) for r,m,k in leaves(n,5,4) if k==2]
assert (len(L3),len(L7),len(L5))==(41,23,4)

bins = [(0,1)]
for table in (L3,L7,L5):
    bins = [crt(a,m,b,q) for a,m in bins for b,q,_ in table]
assert len(bins)==3772
R = isqrt(n)
lo = R-65536
got = []
for a,m in bins:
    got.extend(range(lo+(a-lo)%m,R+1,m))
got.sort()
assert len(got)==len(set(got))==388

want,actual = [],[]
for x in range(lo,R+1):
    a = n-x*x
    if (local_square(a,3,40) and local_square(a,7,8)
        and val(a,5,4)==2 and a//25%5 in (1,4)):
        want.append(x)
    y = isqrt(a)
    if y*y==a and val(y,5,2)==1:
        actual.append(x)

assert got==want and not actual
assert all(isqrt(n-x*x)**2 != n-x*x for x in got)
print("literal",len(got),len(actual))
print("global local count",sum(max(0,(R-a)//m+1) for a,m in bins))

# 同一个 x 和同一局部数据，另造真两平方目标。
x = got[0]
a = n-x*x
y,m = 0,1
for p,E in ((3,40),(7,8),(5,4)):
    y,m = crt(y,m,local_root(a,p,E),p**E)
y += m*((isqrt(a)-y)//m)
npos = x*x+y*y
assert R-x==65329 and y>0 and npos<n and (n-npos)%m==0
assert val(y,5,2)==1 and isqrt(npos)==R
assert isqrt(npos-x*x)==y and npos-x*x==y*y
print("positive",R-x,val(y,5,2))
```