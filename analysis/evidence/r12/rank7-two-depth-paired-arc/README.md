**字面 rank‑7 \(C\) 有一个新的非零权重排除：若原始 \(N=441\cdot39929\cdot C\) 有一组两平方坐标，其中一个坐标被 \(5^{90}\) 整除，那么 \(C\) 的分裂素因子中，不可能有截断权重满足 \(v_5(L_{90})=88\) 的素因子。** 轴型和对角型都已完整复验。这一结果约束两个事件的同现，\(C\) 的两平方状态仍是 **UNKNOWN**。

### 两深度同现判据

记 \(S=39929\)。若 \(N=X^2+Y^2\) 且 \(5^h\mid Y\)，则 \(3,7\) 的惰性迫使 \(21\mid X,Y\)。因此有高斯整数 \(\gamma=(X+iY)/21\)，范数为 \(SC\)，虚部被 \(5^h\) 整除。

设 \(p=a^2+b^2\mid C\) 是分裂素数。取 \(\iota^2=-1\bmod 5^h\)，定义权重
\[
L_h=\log_6\!\left(\left(\frac{a+\iota b}{a-\iota b}\right)^4\right)
 \pmod{5^{h-1}}.
\]
若 \(L_h\ne0\) 且 \(v_5(L_h)=e-1\)，则 \(a,b,a-b,a+b\) 中恰有一个被 \(5\) 整除，且其赋值恰为 \(e\)。这是因为两个四次幂之差为 \(8\iota ab(a^2-b^2)\)，而 \(6^\ell-1\) 在该精度内的赋值为 \(1+v_5(\ell)\)。单位和共轭不改变这个深度。

从 \(\gamma\) 中取出 \(p\) 的一个实际高斯因子。轴型用单位转到近实轴，对角型再乘 \(1+i\) 或 \(1-i\)，并在补因子中补偿。令 \(G=5^e\)，便得到
\[
\alpha=u+iGt,\qquad \beta=x+iGv,\qquad
\alpha\beta=\kappa\gamma,\qquad
\kappa=\begin{cases}1&\text{轴型},\\2&\text{对角型}.\end{cases}
\]
这里 \(5\nmid utx\)。高深度条件给出 \(tx+uv\equiv0\bmod 5^{h-e}\)，从而 \(5\nmid v\) 且 \(uv-tx\equiv-2tx\not\equiv0\bmod5\)。所以**翻转这一个因子的取向后，第二个坐标的深度恰为 \(e\)**。对角型的两个归一化因子都具有奇实部和奇虚部，两种乘积都可整除 \(2\)。

这把同现问题压成两个共享参数的整数圆。允许整体变号，取 \(w=ux>0\)、\(j=tv\) 为有符号整数。设
\[
n=\kappa^2SC,\qquad D=5^{2e},\qquad Q=5^{2(h-e)},\qquad
T_0=\frac{n-w^2}{D}.
\]
两取向的实部分别为 \(w-Dj,w+Dj\)，故
\[
 w^2\equiv n\pmod D,\qquad
 w+D|j|\le\lfloor\sqrt n\rfloor.
\]
在 \(e<h\le2e\) 时，\(Q\mid D\)，高深度条件进一步强制
\[
j\equiv-T_0(2w)^{-1}\pmod Q,\qquad 5\nmid j.
\]
对角型另有 \(w,j\) 都为奇数。对每个剩余参数，只需检验
\[
\frac{T_0-Dj^2+2wj}{Q},\qquad T_0-Dj^2-2wj
\]
是否同时为非负整数平方，且第二项是 \(5\)-单位。若通过，这两个平方可直接还原两条圆弧上的坐标。要认定它们来自指定素因子的翻转，还需核对因子身份。本次排除只需要必要方向。该算法从两条 \(w\bmod D\) 根类出发，每个 \(w\) 只访问一条 \(j\bmod Q\) 进程，完全不需要 \(C\) 的因子。

### 字面结果与独立对照

对原 \(C\) 取 \((e,h)=(89,90)\)。下表中的模检验同时作用于两个平方候选。

| 类型 | 圆弧界和深度同余后 | 再过模 \(3^{111}\) | 再过模 \(5\) 幂 | 至少一项为整数平方 |
|---|---:|---:|---:|---:|
| 轴型 | 94,138 | 16,586 | 3,644 | 0 |
| 对角型 | 94,139 | 16,583 | 3,646 | 0 |

- **轴型真正控。** \(C_0=641\cdot881=300^2+689^2\)。从 \(4+25i\) 与 \(-268+5925i\) 得到同范数 \(SC_0\) 的坐标 \((-149197,17000)\)、\((147053,30400)\)，虚部深度分别为 \(3,2\)。
- **对角型真正控。** \(C_1=313\cdot457\)。从 \(13+12i\) 归一化为 \(1+25i\)，补因子归一化为 \(-441+6025i\)。两种乘积除以 \(2\)，得到同范数 \(SC_1\) 的坐标 \((-75533,-2500)\)、\((75092,8525)\)，虚部深度分别为 \(4,2\)。因此也测试了高端深度严格超过阈值的情形。
- **严格负控。** \(C_-=641\cdot11\)，且 \(v_{11}(SC_-)=1\)。它有与轴型正控相同的深度 \(2\) 分裂因子 \(641\)，并有七组参数通过两项模平方检查，最终零组通过整数平方检查。

### 独立复验

```python
from math import gcd, isqrt

S = 39929

def square_mod(n, p, depth):
    n %= p**depth
    if not n:
        return True
    valuation = 0
    while n % p == 0:
        n //= p
        valuation += 1
    return valuation % 2 == 0 and pow(n, (p-1)//2, p) == 1

def dual(C, e, h, kappa, depth3, depth5):
    assert 1 <= e < h <= 2*e and depth5 >= 2*h
    n = kappa*kappa*S*C
    D, Q = 5**(2*e), 5**(2*(h-e))
    R = isqrt(n)
    roots = [r for r in range(1, 5) if (r*r-n) % 5 == 0]
    assert n % 5 and len(roots) == 2
    r, m = roots[0], 5
    inv = pow(2*r, -1, 5)
    while m < D:
        r += m * (((n-r*r)//m)*inv % 5)
        m *= 5

    counts = [0]*4
    hits = []
    for r0 in (r, D-r):
        for w in range(r0, R+1, D):
            if kappa == 2 and w % 2 == 0:
                continue
            T0, rem = divmod(n-w*w, D)
            assert rem == 0
            a = -T0 * pow(2*w, -1, Q) % Q
            if a % 5 == 0:
                continue
            if kappa == 2 and a % 2 == 0:
                a += Q
            step, J = kappa*Q, (R-w)//D
            for j in range(-J+(a+J) % step, J+1, step):
                counts[0] += 1
                T = T0-D*j*j
                A, B = T+2*w*j, T-2*w*j
                assert min(A, B) >= 0 and A % Q == 0 and B % 5
                A //= Q
                if not (square_mod(A, 3, depth3)
                        and square_mod(B, 3, depth3)):
                    continue
                counts[1] += 1
                if not (square_mod(A, 5, depth5-2*h)
                        and square_mod(B, 5, depth5-2*e)):
                    continue
                counts[2] += 1
                x, y = isqrt(A), isqrt(B)
                aa, bb = x*x == A, y*y == B
                counts[3] += aa or bb
                if aa and bb:
                    hits.append((w, j, x, y))
    return counts, hits

C0, C1, Cneg = 641*881, 313*457, 641*11
assert C0 == 300**2 + 689**2
assert 149197**2 + 17000**2 == 147053**2 + 30400**2 == S*C0
assert 75533**2 + 2500**2 == 75092**2 + 8525**2 == S*C1
assert all(all(p % d for d in range(2, isqrt(p)+1))
           for p in (11, 313, 641))
assert S*Cneg % 11 == 0 and S*Cneg % 121 != 0

for c, k, witness in (
    (C0, 1, (1072, -237, 136, 1216)),
    (C1, 2, (441, -241, 40, 682)),
    (Cneg, 1, None),
):
    counts, hits = dual(c, 2, 3, k, 8, 12)
    assert (witness in hits) if witness else not hits
    print("control", c, k, counts, len(hits))

N = 3**540 + 5**270 - 3**113 - 5**200 + 7986363
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832 and gcd(C, 210*S) == 1
for k in (1, 2):
    counts, hits = dual(C, 89, 90, k, 111, 200)
    assert counts[-1] == 0 and not hits
    print("literal", k, counts, len(hits))
```

本轮闭合的是 \(h=90,e=89\) 的非零权重配对。其他权重深度、没有这种因子参与的取向，以及 \(C\) 本身的整数两平方判定仍待解决。