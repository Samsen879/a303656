# Blockwise fourth-order root certificates for a Pell offset

Continues #748. The algorithm needs an explicitly represented modulus, and reports UNKNOWN on an uncovered non-square remainder. It does not make the enormous frozen AB explicit. The full-coordinate positive is off-orbit; on the frozen orbit only one exact native prime and its root are certified. Gaussian signs need not match the positive absolute coordinates in the prose.

得到了一种**不用预知平方部分、也不用分解 \(AB\)** 的逐块根证书。它在离轨对照上恢复了完整的 \(t+9\) 两平方坐标。在原冻结轨道上，找到一个确实出现一次的分裂素数 \(6039289\)。十个自然基底的任意乘幂组合都无法在该素数上生成 \(\sqrt{-1}\)，再多取一层半轨迹则能恢复根。原冻结轨道的第十个正项仍未取得。

## 逐块提取与证书的精确覆盖范围

令 \(N=AB\)，其中 \(A=1+30U^2,\ B=1+150U^2,\ t+9=9N\)。选一个正奇指数 \(E\) 和一组基底。对每个基底 \(g\)，计算
\[
x_j=g^{E2^j}\bmod N,\qquad H_j=\gcd(N,x_j^2+1).
\]
若 \(p\mid N\) 且 \(g\) 是模 \(p\) 单位，写 \(\operatorname{ord}_p(g)=2^\alpha d\)，其中 \(d\) 奇。则 \(p\mid H_j\) **当且仅当**
\[
d\mid E,\qquad \alpha\ge2,\qquad j=\alpha-2.
\]
所以可以在未知因数的情况下，按模乘法阶逐块找到四阶单位。

对当前未处理余块 \(N_0\)，用 \(\gcd(N_0,H_j^{\operatorname{bitlen}(N_0)})\) 吸收命中素数在 \(N_0\) 中的全部幂次。设得到的块为 \(C\)。在 \(C\) 上用
\[
x\longmapsto x-\frac{x^2+1}{2x}\pmod C
\]
整体提升，分母是单位，更新后的误差是原误差的平方乘以单位。这样能提升到完整素数幂，且无需拆分 \(C\)。各块根经 CRT 合成。若最终余块为平方 \(s^2\)，设已覆盖部分为 \(D=N/s^2\)，根为 \(r\)，则实际坐标由
\[
t+9=\left|3s\,\gcd_{\mathbb Z[i]}(D,r+i)\right|^2
\]
恢复。高斯 gcd 在每个分裂素数处恰取一个方向，因此范数恰为 \(D\)。

这也给出算法**精确的成功条件**：\(AB\) 中每个奇赋值素数，都须被至少一个基底以过门的奇阶部分和四阶单位命中。未覆盖余块若非平方，程序返回未知。可用 \(E\) 为 \(\operatorname{lcm}(1,\ldots,W)\) 的奇部，逐步增加可覆盖的奇素数幂。算法的成本按显式模数的位长计算。原冻结指数下，完整 \(AB\) 仍过大，当前原生复验只操作可精确生成的局部模数。

## 原生反控与下一层恢复

固定原 \(m=R+Mk\)，取
\[
k=37628,\qquad p=6039289,\qquad E=(p-1)/8=754911.
\]
直接模 \(p^2\) 核得 \(B\equiv5594443p\bmod p^2\)，所以 \(p\) 必在 \(B\) 的平方自由核中。写 \((y_j,w_j)\) 为 \(\beta^{m/2^j}\) 的两个系数。在模 \(p\) 下，以下十个基底全部满足 \(g^{2E}=1\)：
\[
2,3,5,7,U,Y,y_0,w_0,y_1,w_1.
\]
它们生成的**整个乘法子群**的 2 主部指数至多二，即使任意选取负幂、随 \(m\) 变化的幂或按块选择乘积，仍不能生成四阶根。这个障碍在 \(k\equiv37628\bmod p(p-1)\) 的原冻结类上持续，因为 \(\beta^{p(p-1)}\equiv1\bmod p^2\)，且 \(4\mid M\)。

加入下一层后，同一个素数上得到
\[
y_2\equiv1446260,\qquad y_2^E\equiv4590389\pmod p,\qquad
4590389^2\equiv-1\pmod p.
\]
这是真实原生因子上的根证书，尚未覆盖同一目标的其余核。

完整正向对照用离轨 \(U=21680\)。只给基底 2 和测试指数 \(E=7\cdot23\cdot3\cdot625\cdot271^2\)，程序自行分出两块。其中第一块的初始 gcd 为 \(173797\)，饱和后变成 \(2259361\)，实际经历了平方幂提升。余块为 \(79^2\)，得到
\[
9AB=88733003820^2+32768228853^2.
\]
这个测试指数为对照选定，未作为通用阶界。该输入的 \(\Delta\) 非平方，且该输入离开原 Pell 轨道。

## 内联标准库复验

脚本验证完整离轨坐标、原生奇赋值与乘法子群障碍，并逐项复验原 47 个负门。\(e=73\) 的余数仍为 \(4259\cdot4017\bmod4259^2\)。

```python
from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(z, w, d=-1):
    a,b = z
    c,f = w
    return a*c+d*b*f, a*f+b*c

def norm(z):
    return z[0]**2+z[1]**2

def ggcd(z, w):
    while w != (0,0):
        n = norm(w)
        a,b = mul(z,(w[0],-w[1]))
        q = (2*a+n)//(2*n),(2*b+n)//(2*n)
        a,b = mul(w,q)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def recover(n, bases, E):
    mod,root,rem = 1,0,n
    blocks = []
    for g in bases:
        x = pow(g,E,rem)
        for j in range(n.bit_length()):
            if rem == 1:
                break
            h = gcd(rem,x*x+1)
            block = gcd(rem,pow(h,rem.bit_length(),rem))
            if block > 1:
                y = x%block
                while (y*y+1)%block:
                    y = (y-(y*y+1)*pow(2*y,-1,block))%block
                root += mod*((y-root)*pow(mod,-1,block)%block)
                mod *= block
                rem //= block
                blocks.append((j,h,block))
            x = x*x%rem
    assert mod*rem==n and gcd(mod,rem)==1 and (root*root+1)%mod==0
    s = isqrt(rem)
    if s*s != rem:
        return None,blocks,rem
    z = ggcd((mod,0),(root,1))
    assert norm(z)==mod
    return (3*s*z[0],3*s*z[1]),blocks,rem

U=21680
A,B=1+30*U*U,1+150*U*U
assert isqrt(1+2250*U*U)**2 != 1+2250*U*U
assert A%79**2==0 and A%79**3!=0
T=5*A//79**2
Delta=157*T*T+152*T-1
assert Delta-isqrt(Delta)**2==1020795
pair,blocks,left=recover(A*B,[2],7*23*3*625*271**2)
assert blocks==[(0,173797,2259361),(6,70503360001,70503360001)]
assert left==79**2 and norm(pair)==9*A*B
print("off-orbit coordinates:",pair)

def pell(e,n):
    a,b=(1,0),beta
    while e:
        if e&1:
            a=tuple(x%n for x in mul(a,b,250))
        b=tuple(x%n for x in mul(b,b,250))
        e//=2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

p,k=6039289,37628
E=(p-1)//8
m=R+M*k
assert prime(p) and E%2==1 and 8*E==p-1
assert m%4==M%4==0
Y,Z=pell(2*m,p)
U=Z*pow(3,-1,p)%p
assert (Y,U)==(5754230,2553361)
Z=pell(2*m,p*p)[1]
u=Z*pow(3,-1,p*p)%(p*p)
assert (1+150*u*u)%(p*p)==5594443*p
bases=(2,3,5,7,U,Y,*pell(m,p),*pell(m//2,p))
assert all(pow(g,2*E,p)==1 for g in bases)
assert recover(p,bases,E)[0] is None
g=pell(m//4,p)[0]
r=pow(g,E,p)
assert (g,r)==(1446260,4590389) and (r*r+1)%p==0
assert norm(recover(p,[g],E)[0])==9*p
assert pell(p*(p-1),p*p)==(1,0)
print("native split prime, exact quotient, root:",p,5594443,r)

def target(z):
    return 500*z**4+180*z*z

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed=(3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    v=(c*target(pell(2*R,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta's even second coordinate implies 64|t.
# The fixed rows above imply p^4|t at each protected odd prime.
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
```
