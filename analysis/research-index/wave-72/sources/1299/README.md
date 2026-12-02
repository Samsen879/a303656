# A thin-band floor-sum certificate for the literal rank-7 positive lift

对原 rank-7 整数，**完整排除了 \(1\le k<2^{8192}\) 的正范数提升**。新的证书只需 22 个区间、44 次整块检验，全部直接返回零候选。由此，若存在
\[
\beta=(a+b\sqrt M)/2,\qquad N(\beta)=C,\qquad M=C-2370^2,
\]
则 \(|a|\) 至少为 **9024 位**、\(|b|\) 至少为 **8608 位**二进制整数。原 \(C\) 仍为 **UNKNOWN**，本轮没有取得两平方坐标或奇赋值惯性素数。

### 非顺序的整块判别

沿用 \(u=2370\) 和前一轮的精确归约：
\[
|a|=Mk+\sigma2u,\qquad b^2=Mk^2+\sigma4uk-4,\qquad \sigma\in\{-1,1\}.
\]
令 \(s=\lfloor\sqrt M\rfloor\)，并设
\[
T_\sigma(k)=\sqrt M\,k+\frac{\sigma2u}{\sqrt M},
\qquad f_\sigma(k)=\sqrt{Mk^2+\sigma4uk-4}.
\]
因为 \(T_\sigma^2-f_\sigma^2=4+4u^2/M\)，在原数上对全部 \(k\ge1\) 都有
\[
0<T_\sigma(k)-f_\sigma(k)<\frac{16}{sk}.
\]
所以在整个块 \(L\le k\le U\) 上，只需检验一条由两条有理直线夹出的窄带。用整数平方根围住斜率和截距，再用 Euclidean floor-sum 计算带内格点数。若计数为零，整块排除；若为正，才细分并在单点用整数平方根验收。正计数只表示有待核对的格点。

这套方法在 \(\sqrt M\,k+B/(2\sqrt M)\) 为正、且 \(B^2/(4M)-D>0\) 的范围内，也适用于 \(b^2=Mk^2+Bk+D\)。其误差随 \(k\) 增长而收窄。对原数，8192 位窗口用指数宽度 384 的块就全部通过，未触发细分或单点检查。实测该次计算墙钟约 **16.44 秒**。

### 标准库复验

```python
from math import isqrt

def floor_sum(n,m,a,b):
    total = 0
    while True:
        q,a = divmod(a,m)
        total += q*n*(n-1)//2
        q,b = divmod(b,m)
        total += q*n
        y = a*n+b
        if y < m:
            return total
        n,b = divmod(y,m)
        a,m = m,a

def check(M,u,K,stride):
    s = isqrt(M)
    assert s*s < M and M > max(4*u+4,u*u)
    blocks = visits = splits = singles = 0
    hits = []
    for e in range(0,K.bit_length(),stride):
        L,U = 1<<e,min(K,(1<<(e+stride))-1)
        S = 1 << (2*U.bit_length()+s.bit_length()+8)
        a = isqrt(M*S*S)
        lo = 2*u*S*S//(a+1)
        hi = (2*u*S*S+a-1)//a
        blocks += 1
        for sign,low,high in ((1,lo,hi),(-1,-hi,-lo)):
            stack = [(L,U)]
            while stack:
                l,r = stack.pop()
                n = r-l+1
                margin = (16*S+s*l-1)//(s*l)
                count = (
                    floor_sum(n,S,a+1,(a+1)*l+high)
                    - floor_sum(n,S,a,a*l+low-margin)
                )
                visits += 1
                assert count >= 0
                if count == 0:
                    continue
                if l == r:
                    singles += 1
                    z = M*l*l+sign*4*u*l-4
                    b = isqrt(z)
                    if b*b == z and (b-l)%2 == 0:
                        hits.append((l,sign,b))
                else:
                    splits += 1
                    mid = (l+r)//2
                    stack.extend(((l,mid),(mid+1,r)))
    return blocks,visits,splits,singles,sorted(hits)

# 小窗逐项对照，包含上一轮确实接受的正控 k=1。
ref = []
for k in range(1,201):
    for sign in (-1,1):
        v = 941*k*k+sign*24*k-4
        b = isqrt(v)
        if b*b == v and (b-k)%2 == 0:
            ref.append((k,sign,b))
assert check(941,6,200,3)[-1] == ref
assert (1,1,31) in ref

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert r == 0 and C%24 == 17 and M%8 == 5

K = 1<<8192
result = check(M,u,K-1,384)
assert result == (22,44,0,0,[])
s = isqrt(M)
assert M-4*u-4 > (s-1)**2
assert ((M*K-2*u).bit_length(),((s-1)*K).bit_length()) == (9024,8608)
print(result,9024,8608)
```

实跑输出 `(22, 44, 0, 0, []) 9024 8608`。界限只覆盖已证的实二次正范数提升范围，原高斯判定仍需坐标或奇惯性因子。

This excludes only the positive real-quadratic norm lift as in #1296, not all routes to the Gaussian norm. The auxiliary prime’s proof is pinned in #1296. Run `python3 -I -S -B verify.py` with the Python standard library. The root independently reproduced all 44 zero upper counts and the positive control.
