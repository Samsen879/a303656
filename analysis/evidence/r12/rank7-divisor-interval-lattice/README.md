**排除了字面 \(C\) 的两整段因子区间。** 令 \(F=5^{90}\)。任何整数
\[
p\in\left[\frac{F^2+1}{2},\frac{F^2+1}{2}+2^{176}\right]
\quad\text{或}\quad
p\in[F^2+1,F^2+1+2^{176}]
\]
都不整除原 \(C\)。这是两个实际区间的无条件证书，不需要先得到部分因子，也没有逐个试除。

因此，若 \(p=a^2+b^2\mid C\) 是 \(h=90\) 的零权重奇素因子，则下列两类都不存在：

- \(|a|\) 或 \(|b|\) 恰为 \(F\)，而另一个坐标绝对值至多 \(2^{88}\)。
- \(|a+b|\) 或 \(|a-b|\) 恰为 \(F\)，而另一个对角坐标绝对值至多 \(2^{88}\)。

零权重要求 \(F\mid ab(a-b)(a+b)\)，而四项至多一个被 \(5\) 整除。第一类给 \(p=F^2+v^2\)，第二类给 \(2p=F^2+v^2\)。由于 \(p\) 是奇素数，\(v\ne0\)，所以两类分别落入上面的两个区间。这使原先的尺寸下界有了**字面算术禁区**。其宽度远小于区间起点，不能排除更远的零权重素因子。原 rank‑7 的 \(C\) **仍是 UNKNOWN**。

### 一次格证书排除整段

对目标模数 \(n\)、区间 \([B,B+W]\)，使用多项式
\[
P_i(u)=n^{\max(k-i,0)}(B+u)^i,\qquad 0\le i\le d,\quad d\ge k.
\]
如果 \(p=B+u\mid n\)，那么每个 \(P_i(u)\) 都被 \(p^k\) 整除。将第 \(j\) 次系数乘 \(W^j\)，对整系数行做整数减法和交换。若约化后每行的绝对值和都小于 \(B^k\)，则在 \(0\le u\le W\) 上，所有约化行的求值都是绝对值小于 \(p^k\) 的 \(p^k\) 倍数，只能全为零。这与原行仍张成非零常数 \(n^k\) 矛盾。

字面复验用 \(k=4,d=7\)。对角区间的最大行和为 **1659 位**，低于 \(B^4\) 的 **1668 位**。轴向区间分别为 **1658 位**和 **1672 位**。证明只使用精确行操作和最终整数比较，不依赖浮点格约化。

### 独立复验

正控 \(101621=311^2+70^2\) 在小窗口内确有零权重因子 \(7817=61^2+64^2\)，故排除证书拒绝签发，并能用 gcd 提取该因子。反控 \(63791=7\cdot13\cdot701\) 的同一小窗口被整体排除，且 \(v_7=1\) 独立证明它不是高斯范数。

```python
from fractions import Fraction as F
from math import comb, gcd, isqrt

def reduce_rows(rows):
    A = [r[:] for r in rows]
    O,D,mu = [],[],[]
    for row in A:
        v,c = list(map(F,row)),[]
        for w,s in zip(O,D):
            a = sum(x*y for x,y in zip(row,w))/s
            c.append(a)
            v = [x-a*y for x,y in zip(v,w)]
        O.append(v)
        D.append(sum(x*x for x in v))
        mu.append(c)

    k = 1
    while k < len(A):
        for j in range(k-1,-1,-1):
            q = round(mu[k][j])
            if q:
                A[k] = [a-q*b for a,b in zip(A[k],A[j])]
                mu[k][j] -= q
                for i in range(j):
                    mu[k][i] -= q*mu[j][i]
        t = mu[k][k-1]
        B = D[k]+t*t*D[k-1]
        if B >= F(3,4)*D[k-1]:
            k += 1
            continue
        A[k],A[k-1] = A[k-1],A[k]
        for j in range(k-1):
            mu[k][j],mu[k-1][j] = mu[k-1][j],mu[k][j]
        u = t*D[k-1]/B
        mu[k][k-1] = u
        D[k],D[k-1] = D[k]*D[k-1]/B,B
        for j in range(k+1,len(A)):
            v = mu[j][k]
            mu[j][k] = mu[j][k-1]-t*v
            mu[j][k-1] = v+u*mu[j][k]
        k = max(1,k-1)
    return A

def height(n,B,W,k,d):
    rows = [
        [n**max(k-i,0)*comb(i,j)*B**(i-j)*W**j if j<=i else 0
         for j in range(d+1)]
        for i in range(d+1)
    ]
    return max(sum(map(abs,row)) for row in reduce_rows(rows))

p = 7817
assert all(p%d for d in range(2,isqrt(p)+1))
assert p == 61**2+64**2 and 61+64 == 125
pos,neg = p*13,7*13*701
assert pos == 311**2+70**2 and neg == 63791 and neg%49 != 0
assert 7813 <= p <= 7813+16
assert height(pos,7813,16,2,3) >= 7813**2
assert gcd(pos,p) == p
assert height(neg,7813,16,2,3) == 599625 < 7813**2

C,rem = divmod(
    3**540+5**270+7986363-3**113-5**200,441*39929
)
assert rem == 0 and C.bit_length() == 832
F90 = 5**90
for B,bits in (((F90**2+1)//2,1659),(F90**2+1,1658)):
    H = height(C,B,2**176,4,7)
    assert H.bit_length() == bits and H < B**4
    print(H.bit_length(), (B**4).bit_length())

print("both literal divisor intervals excluded; C UNKNOWN")
```

本证书没有得到字面 \(C\) 的真因子或两平方坐标。