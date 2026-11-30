# Exact Gram optimization for a colored Boolean upper sieve

This is an untwisted pivot, not a solution of the double-nonprincipal analytic tail. The gain concerns an exact finite native upper bound on one low-modulus fiber, not the actual count, main conjecture, or global exception rate. The physical support remains at modulus p^2 per prime.

没有得到无附加相位的双非主消除。转向真 Boolean 上筛后，得到一个**支持带颜色的硬截断、能精确计算最优分母**的工具。它直接读取 \(v_p=1\) 的禁例。当 \(v_p(t-s)=1\) 时，加入两根交集会严格提高分母，实际读取仍只到模 \(p^2\)。原生例上，这把同一实际窗口的整数上界降低了 **1,640,876**。

直接配对两条根分配缺少逐点反相关。原 \(X=2^{120}\) 的模 \(432\) 子单元 \(220\) 命中上，\(p=163\) 时两个余量分别为 \(95,75\bmod163\)。两个中心化根项 \(1-p1_{p\mid n-c}\) 都等于 \(1\)，第一硬系数也等于 \(1\)。这个控制排除了逐点配平，整体有符号估计仍然开放。 [双非主问题的原设置](https://github.com/Samsen879/a303656/pull/753)

## 精确分母

固定实际低模纤维 \(n\equiv a\bmod M\)，以及 \(s,t<X\)。对与 \(M\) 互素的惯性素数 \(p\)，定义局部禁例
\[
B_{p,s}=1_{\{v_p(n-s)=1\}},\qquad
B_{p,t}=1_{\{v_p(n-t)=1\}}.
\]
也可选读 \(B_{p,s}B_{p,t}\)。每个读数 \(B_{p,c}\) 的模 \(p^2\) 密度记作 \(\tau_{p,c}>0\)，令 \(Z_{p,c}=1-B_{p,c}/\tau_{p,c}\)。当两个余量确实都是两平方时，所有这些 \(Z\) 都等于 \(1\)，**无需截去惯性平方部分**。

给定任意有限彩色硬支持。每条读法由素数集 \(k\) 及每个素数的一种局部读数 \(f(p)\) 指定。支持须包含空读法，并且删去某个素数后仍在支持中。对相同 \(k\) 的读法组成一块，定义
\[
T_k(f,g)=\prod_{p\mid k}
\left(\frac{\mathbb E(B_{p,f(p)}B_{p,g(p)})}
{\tau_{p,f(p)}\tau_{p,g(p)}}-1\right).
\]
局部期望是精确模 \(p^2\) 计数。合并线性重复的读数后，最小二次主项为 \(1/G\)，其中
\[
\boxed{\displaystyle G=\sum_k {\bf1}^{T}T_k^{-1}{\bf1}.}
\]
空块贡献 \(1\)。最优平方的振幅在块 \(k\) 上取系数 \(T_k^{-1}{\bf1}/G\)。

证明只用 CRT 和一次 Cauchy。删除封闭性使原示性函数基和 \(\prod_{p\mid k} Z_{p,f(p)}\) 生成同一空间。不同素数集的中心化张量正交。同一块的 Gram 正是 \(T_k\)。真两平方对上振幅应为 \(1\)，即所有块的系数总和为 \(1\)。在这个线性约束下最小化分块二次型，便得到公式。

这个分母也有准确的整数窗口接口。将最优振幅的平方展开为带符号 CRT 进程。每条进程用
\[
\left\lfloor\frac{2X-r}{D}\right\rfloor-
\left\lfloor\frac{X-r}{D}\right\rfloor
\]
计数，得到真实整数上的平方和，直接上界 \(\sum b(n-s)b(n-t)\)。实际窗误差可以原符号保留；不需要把实际纤维当成独立样本。

### 同根交集为什么有严格收益

若 \(v_p(t-s)=1\)，两个禁例的密度为 \(\tau=(p-1)/p^2\)，交集密度为 \(\beta=(p-2)/p^2\)。只允许两个单根读数时，单素数块贡献
\[
\frac{2}{\,1/\tau+\beta/\tau^2-2\,}.
\]
加入交集后，局部空间已能表达两个禁例的并集。并集密度为 \(2\tau-\beta=1/p\)，所以块贡献恰为 \(1/(p-1)\)。后者严格更大，因为
\[
1/\tau+\beta/\tau^2-2-2(p-1)
=\frac{p(p-2)}{(p-1)^2}>0.
\]
交集本身只需原来的三个同余读数，即共享模 \(p\) 根减去两个不同的模 \(p^2\) 根。对任一下降封闭的素数集支持，即使只在单素数块加入这一读数，允许的物理模数也未扩大。

## 原生结果

取 \(s=3^5+5^3=368\)、\(t=3^7+5^5=5312\)、\(X=2^{53}\)，以及 \(a=436\bmod(432\cdot343)\)。筛素数为 \(11,19,103\)，允许每一侧至多选一个素数；两素数块只允许异色。这里 \(v_{103}(t-s)=1\)。只在 \(103\) 的单块加入交集，分母增加
\[
\frac{10403}{217547538}.
\]

同一实际窗口有 \(60{,}787{,}166{,}982\) 个整数目标。用有理数 CRT 逐项计数，两个真 Boolean 对计数上界为：

| 振幅支持 | 整数上界 |
|---|---:|
| 两个单根读数 | \(45{,}671{,}967{,}416\) |
| 加入 \(103\) 的交集读数 | \(45{,}670{,}326{,}540\) |

这是固定原生纤维上的可复用筛改进。它尚未给出全局相关常数或例外率的改进。

## 内联复验

```python
from fractions import Fraction as F
from itertools import combinations
from math import prod

M,a,X = 432*343,436,2**53
s,t = 3**5+5**3,3**7+5**5
ps = (11,19,103)
assert a%432==4 and (a-s)%16==(a-t)%16==4
assert (a-s)%7 and (a-t)%7
assert (t-s)%103==0 and (t-s)%103**2!=0

def hit(r,z,p):
    return (r-z)%p==0 and (r-z)%(p*p)!=0

masks = {}
for p in ps:
    for c,z in enumerate((s,t)):
        masks[p,c]={r for r in range(p*p) if hit(r,z,p)}
    masks[p,2]=masks[p,0]&masks[p,1]

def mass(p,c):
    return F(len(masks[p,c]),p*p)
def gram(p,c,d):
    beta=F(len(masks[p,c]&masks[p,d]),p*p)
    return beta/(mass(p,c)*mass(p,d))-1

def solve(T):
    A=[list(row)+[F(1)] for row in T]
    for i in range(len(A)):
        k=next(j for j in range(i,len(A)) if A[j][i])
        A[i],A[k]=A[k],A[i]
        v=A[i][i]
        A[i]=[x/v for x in A[i]]
        for j in range(len(A)):
            if j!=i:
                v=A[j][i]
                A[j]=[x-v*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def optimum(aug):
    blocks=[[()]]
    for p in ps:
        blocks.append([((p,c),) for c in range(3 if aug and p==103 else 2)])
    for p,r in combinations(ps,2):
        blocks.append([((p,c),(r,1-c)) for c in range(2)])
    coeff={}
    for D in blocks:
        T=[[prod(gram(p,c,d) for (p,c),(r,d) in zip(f,g))
            for g in D] for f in D]
        coeff.update(zip(D,solve(T)))
    G=sum(coeff.values())
    return G,{f:v/G for f,v in coeff.items()}

def poly(p,c):
    T=mass(p,c)
    if c<2:
        z=(s,t)[c]
        return [(F(1),0,1),(-1/T,z%p,p),(1/T,z%(p*p),p*p)]
    assert p==103
    return [(F(1),0,1),(-1/T,s%p,p),
            (1/T,s%(p*p),p*p),(1/T,t%(p*p),p*p)]

def pair(f,g):
    d,e=dict(f),dict(g)
    rows=[(F(1),a,M)]
    for p in sorted(d.keys()|e.keys()):
        A=poly(p,d[p]) if p in d else [(F(1),0,1)]
        B=poly(p,e[p]) if p in e else [(F(1),0,1)]
        local=[]
        for u,r,m in A:
            for v,z,l in B:
                if (r-z)%min(m,l)==0:
                    b,k=(r,m) if m>=l else (z,l)
                    local.append((u*v,b,k))
        rows=[(w*u,r+m*((b-r)*pow(m,-1,k)%k),m*k)
              for w,r,m in rows for u,b,k in local]
    return sum(w*((2*X-r)//m-(X-r)//m) for w,r,m in rows)

def actual(coeff):
    return sum(u*v*pair(f,g) for f,u in coeff.items()
                              for g,v in coeff.items())

G0,c0=optimum(False)
G1,c1=optimum(True)
E0,E1=actual(c0),actual(c1)
A=pair((),())
assert G1-G0==F(1,102)-F(2)/(gram(103,0,0)+gram(103,0,1))>0
assert E1<E0
print("G0",G0)
print("G1",G1)
print("gain",G1-G0)
print("targets and integer bounds",A,E0//1,E1//1)

n0=1428056216230616132961699010649753788
s0,t0=3**33+5**41,3**41+5**33
Q0,R0=4304109499*4322983723,4315119463*4326129427
assert 2**120<n0<=2**121 and (n0-s0)%R0==(n0-t0)%Q0==0
assert (t0-s0)%163 and (n0-s0)%163 and (n0-t0)%163
print("root control",n0%432,n0%343,(n0-s0)%163,(n0-t0)%163)
```

```text
G0 71896310627390919469763184593/54018736507718240884080979225
G1 44700433155688838914596497/33584117831487054181480650
gain 10403/217547538
targets and integer bounds 60787166982 45671967416 45670326540
root control 220 306 95 75
```
