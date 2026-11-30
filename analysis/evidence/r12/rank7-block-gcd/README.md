**同一个 rank‑7 \(C\) 的乘积区间 gcd 已改成平方根规模的分块算法。** 在字面输入上，长度 **1,978,330** 的区间只需块长 **2048** 的多项式求值。用块长 4096 独立重算，得到完全相同的模 \(C\) 乘积，gcd 为 **1**。这把已证比例带从 \(|u|\le256|t|\) 推进到 **\(|u|\le4096|t|\)**，仍覆盖任意非零 \(t\)。没有得到字面 \(C\) 的新因子或两平方坐标，**\(C\) 仍是 UNKNOWN**。

### 加速方法和适用范围

要算长度 \(L\) 的区间乘积，取二次幂块长 \(B\ge\sqrt L\)，令
\[
f_d(x)=\prod_{i=0}^{d-1}(a+Bx+i).
\]
从 \(f_1\) 开始，在等距节点保存求值，倍增时用
\[
f_{2d}(x)=f_d(x)f_d(x+d/B).
\]
每次倍增的两组移点，用拉格朗日公式化成卷积。具体地，从 \(f(0),\dots,f(d)\) 求 \(f(s+j)\) 时，
\[
f(s+j)=
\prod_{i=0}^{d}(s+j-i)
\sum_{i=0}^{d}
\frac{(-1)^{d-i}f(i)}{i!(d-i)!}\frac1{s+j-i}.
\]
内层和一次卷积即可求出，外层积沿相邻节点滚动更新。最后乘完整块值，余段不到 \(B\) 项。这是等距移点评估在本区间上的应用。 [Bostan、Gaudry、Schost 的原始论文](https://doi.org/10.1137/S0097539704443793)

**合数模数也可安全运行。** 要求 \(n\) 为奇数、\(2B^2<n\)。移点分母乘回 \(B\) 后都是绝对值小于 \(2B^2\) 的非零整数。每批逆元先查 gcd；若有非单位，就能返回 \(n\) 的真因子。代码不会把不可逆分母当作插值成功。

标量模乘为 \(O(B)=O(\sqrt L)\)，批量求逆为 \(O(\log B)\) 次。卷积用无进位整数打包实现，每层两次；若 \(w=\lceil\log_2 n\rceil\)，大整数乘法的总成本由 \(O(\log B)\) 次、每次至多 \(O(B(w+\log B))\) 位的乘法控制。字面的 2048 块复验使用 **22 次打包乘法**。

### 同一比例带的实算

令 \(D=5^{180}\)。若 \(p\mid C\) 且 \(\kappa p=Dt^2+u^2\)，其中 \(\kappa=1,2\)，置 \(K=C/p,\ J=Kt^2\)。在 \(|u|\le4096|t|\) 时，
\[
J\in I_\kappa=
\left[\left\lceil\frac{\kappa C}{D+4096^2}\right\rceil,
      \left\lfloor\frac{\kappa C}{D}\right\rfloor\right].
\]
加速复验给 \(\gcd(C,\prod_{J\in I_2}J)=1\)。因 \(2I_1\subset I_2\) 且 \(C\) 为奇数，这也覆盖 \(I_1\)。因此任何候选都须有 \(K=1\)，进而 \(J=t^2\)。两个区间均不含整数平方，故整条比例带排除。没有检验其余比例带或据此判断 \(C\) 的范数状态。

### 内联复验

正控 \(2929=48^2+25^2\) 走完整乘积路径并提取 \(29\)。反控 \(707=7\cdot101\) 在插值分母上提前提取 \(7\)，且 \(v_7(707)=1\)。旧字面窗口用逐项积交叉复验，新窗口只用两种块长复验。

```python
from hashlib import sha256
from math import gcd, isqrt

class Factor(Exception):
    pass

def inverses(xs,n):
    pref = [1]
    for a in xs:
        pref.append(pref[-1]*a%n)
    g = gcd(pref[-1],n)
    if g != 1:
        if g < n:
            raise Factor(g)
        for a in xs:
            h = gcd(n,a)
            if 1 < h < n:
                raise Factor(h)
        raise ValueError("zero interpolation denominator")
    u = pow(pref[-1],-1,n)
    out = [0]*len(xs)
    for j in range(len(xs)-1,-1,-1):
        out[j] = u*pref[j]%n
        u = u*xs[j]%n
    return out

def convolution(a,b,n):
    w = (2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def pack(v):
        return int.from_bytes(
            b"".join(x.to_bytes(w,"little") for x in v),"little"
        )
    z = (pack(a)*pack(b)).to_bytes((len(a)+len(b)-1)*w,"little")
    z = memoryview(z)
    return [int.from_bytes(z[i:i+w],"little")%n
            for i in range(0,len(z),w)]

def fast_product(n,a,L,B=None):
    assert n>1 and n%2 and L>=1
    if B is None:
        B = 1 << isqrt(L-1).bit_length()
    assert B>0 and (B&(B-1))==0 and L<=B*B and 2*B*B<n

    fac = [1]
    for u in inverses(list(range(1,B+1)),n):
        fac.append(fac[-1]*u%n)
    invB = pow(B,-1,n)

    def shift(v,s,count):
        d = len(v)-1
        ds = [(s-d+j)%n for j in range(d+count)]
        inv = inverses(ds,n)
        coeff = [(-y if (d-j)&1 else y)*fac[j]*fac[d-j]%n
                 for j,y in enumerate(v)]
        cor = convolution(coeff,inv,n)
        P = 1
        for a in ds[:d+1]:
            P = P*a%n
        out = []
        for j in range(count):
            out.append(P*cor[d+j]%n)
            if j+1<count:
                P = P*ds[d+j+1]*inv[j]%n
        return out

    v,d = [a%n,(a+B)%n],1
    while d<B:
        left = v+shift(v,d+1,d)
        right = shift(v,d*invB%n,2*d+1)
        v = [x*y%n for x,y in zip(left,right)]
        d *= 2

    q,r = divmod(L,B)
    result = 1
    for x in v[:q]:
        result = result*x%n
    for j in range(r):
        result = result*((a+q*B+j)%n)%n
    return result,B

def slow(n,a,L):
    p = 1
    for j in range(a,a+L):
        p = p*j%n
    return p

assert 2929 == 48**2+25**2
p,_ = fast_product(2929,28,10)
assert p == slow(2929,28,10) and gcd(2929,p) == 29
try:
    fast_product(707,28,50)
except Factor as e:
    assert e.args == (7,) and 707%49 == 21
else:
    raise AssertionError("the nonunit denominator must expose 7")

C,rem = divmod(
    3**540+5**270+7986363-3**113-5**200,441*39929
)
assert rem == 0 and C.bit_length() == 832
D = 5**180

for R,L0,B0,digest in (
    (256,7727,128,
     "3954559ef417465a13e33c5f993b027f5227895ec4ea1e23cfbfdc83a549ba25"),
    (4096,1978330,2048,
     "f1ec8f57e67fe61b2fa9d934e3dfe1602164b680aa2785c43a4bb0a5d8e986f7"),
):
    a,b = (2*C+D+R*R-1)//(D+R*R),2*C//D
    a1,b1 = (C+D+R*R-1)//(D+R*R),C//D
    assert a <= 2*a1 <= 2*b1 <= b
    assert isqrt(a-1)==isqrt(b) and isqrt(a1-1)==isqrt(b1)
    L = b-a+1
    p,B = fast_product(C,a,L)
    assert (L,B,gcd(C,p)) == (L0,B0,1)
    assert sha256(str(p).encode()).hexdigest() == digest
    if R == 256:
        assert p == slow(C,a,L)
    else:
        assert p == fast_product(C,a,L,B=4096)[0]
    print(R,L,B,1)

print("literal C UNKNOWN")
```

实测输出为 `256 7727 128 1` 和 `4096 1978330 2048 1`。

发布端另逐项复算了新窗口的 1,978,330 个整数，得到与两个块长相同的模 C 乘积摘要和 gcd=1。
