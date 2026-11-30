**原 rank‑7 的 \(C\) 仍是 UNKNOWN。** 上一轮只认证了系数 \(t=1\) 附近的两个窗口。本轮认证了 \(t=2,3\) 的三个新窗口，并得到两个统一排除区：一个覆盖 **\(1\le |t|\le32768\)**，另一个覆盖**任意非零 \(t\)** 的比例带。三种检查都没有枚举 \(C\) 的候选素因子。

### 字面排除范围

令 \(F=5^{90}\)、\(D=F^2\)。若 \(p\mid C\) 是一个 \(h=90\) 零权重奇素因子，其高斯坐标中有一个轴向或对角线性量被 \(F\) 整除，因此
\[
\kappa p=Dt^2+u^2,\qquad
\kappa=1\ \text{（轴向）},\quad \kappa=2\ \text{（对角）}.
\]
这里 \(t\ne0,\ u\ne0\)。对角型的 \(t\) 必为奇数，因为奇素数的两个高斯坐标奇偶相反。

实算以下三个闭区间都**不含 \(C\) 的任何整数因子**：

| 系数与方向 | 区间左端 \(B\) | 右端 |
|---|---:|---:|
| \(t=2\)，轴向 | \(4D+1\) | \(B+2^{176}\) |
| \(t=3\)，轴向 | \(9D+1\) | \(B+2^{176}\) |
| \(t=3\)，对角 | \((9D+1)/2\) | \(B+2^{176}\) |

因此这三个分支中 \(|u|\le2^{88}\) 的零权重素因子全部排除。\(t=2\) 的对角分支由奇偶性直接排除。

**连续系数范围。** 一个齐次格同时排除了
\[
1\le |t|\le2^{15},\qquad |u|\le2^{73}
\]
中的两种方向。它只做一次行约化，不逐一处理 \(32768\) 个系数。

**任意系数的比例带。** 对所有 \(t\ne0\)，另有独立排除
\[
|u|\le256|t|.
\]
这条不依赖格约化。

### 两个统一证书

齐次格使用
\[
P_i(U,T)=C^{\max(4-i,0)}(DT+U)^iT^{7-i},\qquad 0\le i\le7.
\]
在 \(U=u^2,T=t^2\) 处，若 \(p\mid C\) 且 \(p\mid DT+U\)，每行求值都被 \(p^4\) 整除。按 \(|u|\le2^{72}, |t|\le2^{14}\) 加权后，约化最大行和为 **1644 位**。同时将两个坐标界翻倍，行和至多乘 \(2^{14}\)，仍小于 \(((D+1)/2)^4\le p^4\)。于是所有约化行都得求值为零，与它们张成 \(C^4T^7\ne0\) 矛盾。

比例带令 \(K=C/p,\ J=Kt^2\)。若 \(|u/t|\le256\)，则
\[
J\in I_\kappa=
\left[
\left\lceil\frac{\kappa C}{D+256^2}\right\rceil,\,
\left\lfloor\frac{\kappa C}{D}\right\rfloor
\right].
\]
字面 \(I_1,I_2\) 分别有 **3864、7727** 个整数，且都不含平方。一次计算得到
\[
\gcd\!\left(C,\prod_{J\in I_2}J\right)=1.
\]
由于 \(2I_1\subset I_2\) 且 \(C\) 为奇数，这也证明 \(I_1\) 中每个整数与 \(C\) 互素。又因 \(K\mid J,C\)，必有 \(K=1\)，于是 \(J=t^2\)，矛盾。若这个批量 gcd 在其他输入上非平凡，可以二分乘积定位真因子。

### 独立复验

新正控 \(812513=748^2+503^2=13\cdot62501\) 含轴向 \(t=2\) 的素因子 \(62501=250^2+1\)，区间证书不会误排它，批量 gcd 给出 \(13\)。反控保留 \(63791\)，同一批量判据给出 \(7\)，而 \(v_7=1\) 给出严格的非范数证书。

```python
from fractions import Fraction as F
from math import comb, gcd, isqrt

def reduce_rows(rows):
    A = [r[:] for r in rows]
    O, D, mu = [], [], []
    for row in A:
        v, c = list(map(F, row)), []
        for w, s in zip(O, D):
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

# For the homogeneous case L bounds T and W bounds U.
# For a sliding interval use L=1.
def height(n,B,W,k,d,L=1):
    rows = [
        [n**max(k-i,0)*comb(i,j)*B**(i-j)*W**j*L**(d-j)
         if j<=i else 0 for j in range(d+1)]
        for i in range(d+1)
    ]
    return max(sum(map(abs,row)) for row in reduce_rows(rows))

def interval(n,k,f,R):
    a, b = f*f+R*R, f*f
    return (k*n+a-1)//a, k*n//b

def batch(n,I):
    a,b = I
    product = 1
    for j in range(a,b+1):
        product = product*j%n
    return gcd(n,product)

pos,neg = 812513,63791
assert 62501 == 250**2+1 and pos == 13*62501 == 748**2+503**2
assert all(62501%d for d in range(2,isqrt(62501)+1))
assert height(pos,62501,16,2,3) == 62501**2
assert batch(pos,interval(pos,1,125,256)) == 13
assert neg == 7*13*701 and neg%49 != 0
assert batch(neg,interval(neg,2,125,256)) == 7
assert height(neg,7813,16,2,3) == 599625 < 7813**2

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
f = 5**90
D = f*f
for t,kappa in ((2,1),(3,1),(3,2)):
    B = (D*t*t+kappa-1)//kappa
    H = height(C,B,2**176,4,7)
    assert H.bit_length() == 1658 and H < B**4

H = height(C,D,2**144,4,7,L=2**28)
assert H.bit_length() == 1644 and H*2**14 < ((D+1)//2)**4

I1,I2 = (interval(C,k,f,256) for k in (1,2))
assert [b-a+1 for a,b in (I1,I2)] == [3864,7727]
assert I2[0] <= 2*I1[0] <= 2*I1[1] <= I2[1]
assert batch(C,I2) == 1
assert all(isqrt(a-1)==isqrt(b) for a,b in (I1,I2))

print("three new sliding windows and both uniform ranges excluded")
print("positive and odd-inert controls verified; literal C UNKNOWN")
```

这些排除没有给出字面 \(C\) 的奇赋值惰性因子或两平方坐标。