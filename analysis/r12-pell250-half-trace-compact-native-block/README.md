# Half-trace classification and compact certificates for native Pell blocks

Continues #752. Digit lifting now certifies a designated native block at arbitrary depth with no expansion of the full target. The remaining core is not certified, and no tenth native offset or arbitrary-depth split-prime obstruction is claimed.

得到了一个**精确的半迹相位分类**，以及一个**无需展开 \(AB\) 的任意深度块证书**。在原冻结轨道上，分裂素数 \(6039289\) 的前三层坐标都无法给出四阶单位，第四层可以。这个区别在同一个无限指数类上保持。尚未覆盖该目标的其余平方自由核，因此第十个正项仍未取得。

## 1. 范数一环中的精确分类

沿用 \(m=R+Mk\)、\(\beta^{2m}=Y+Z\sqrt{250}\)、\(U=Z/3\) 和 \(t+9=9AB\)，其中 \(A=1+30U^2,\ B=1+150U^2\)。对 \(q\mid AB\)，从目标点开始计深度：
\[
\xi_j=\beta^{2m/2^j}=y_j+w_j\sqrt{250}\pmod q.
\]
因此 \(j=0\) 是目标点，\(j=1,2,3\) 分别对应指数 \(m,m/2,m/4\)。范数一环是阶为 \(q-(250/q)\) 的循环群。

写 \(q-1=2^s u\)，\(u\) 为奇数。当 \(s\ge2\)，域单位 \(g\) 可通过取幂产生四阶单位，恰当且仅当 \(g^{2u}\ne1\)。从上一层的迹就能精确计算两个检测值：
\[
\boxed{
y_j^{2u}=\left(\frac{y_{j-1}+1}{2}\right)^u,\qquad
w_j^{2u}=\left(\frac{y_{j-1}-1}{500}\right)^u.
}
\]
原生 \(q\mid AB\) 时这些坐标都是单位。目标点有 \(Y^2=-74\) 或 \(-14\)，其中例外素数 37、7 分别被模 37 的二次特征和原 7 保护条件排除，且 \(Y\ne\pm1\)。若某个祖先出现 \(y_j=0\) 或 \(w_j=0\)，继续平方便会使目标迹为 \(\pm1\)。

由此得到两个结构结论。

- **相邻两层保证。** 若 \(2^{2u}\ne1\bmod q\)，任意相邻两层的四个坐标中至少一个可产生四阶单位。因为 \(w_{j-1}=2y_jw_j\)，三个有关坐标若全满足 \(g^{2u}=1\)，就会迫使 2 也满足。特别地，\(q\equiv5\bmod8\) 时相邻两层必命中。
- **固定目标相位后的完整选择。** 设要求保留 \(k_0\) 的目标点模 \(Q\)，其中 \(Q=q\) 或 \(q^2\)，并保留深度 \(d\) 的整数指数。记 \(o_Q=\operatorname{ord}_{Q}(\beta)\)，其中阶在二次环中计算。所有合法 \(k\) 恰为 \(k_0\bmod L\)，其中
  \[
  L=\operatorname{lcm}\!\left(
  \frac{o_Q}{\gcd(o_Q,2M)},\
  2^{\max(0,d-v_2(2M))}
  \right).
  \]
  模 \(q\) 的最深层可选点恰为
  \[
  \beta^{2(R+Mk_0)/2^d}
  \left\langle\beta^{2ML/2^d}\right\rangle .
  \]
  这个陪集的大小至多 \(2^d\)。沿每个候选点逐次平方，再用上面的检测值，就能精确判定哪些合法相位命中、哪些全部失败。这里保留了原始迹符号。符号虽然不影响当层能否产生四阶单位，却能改变下一层的结果。

还能在枚举陪集前判定一些情形。在 \(q\equiv1\bmod4\) 且 250 非平方时，范数一环的 2 主部只有 \(\{\pm1\}\)，所以允许相位的改变至多给最深层坐标变号，不能改善命中状态。在分裂环中，若允许陪集含有四阶旋转 \(i\)，旋转把 \((y,w)\) 变成 \((i\sqrt{250}\,w,iy/\sqrt{250})\)。因此，若初始两坐标都失败且 \((i\sqrt{250})^{2u}\ne1\)，旋转后的相位必命中。

**原生边界。** 对 \(q=6039289,\ k_0=37628\)，精确阶为
\[
\operatorname{ord}_q(\beta)=18\cdot83879,\qquad
\operatorname{ord}_q(\beta^{2M})=83879.
\]
保持目标点模 \(q\) 后，深度 \(0,1,2,3\) 的相位都锁住，两个检测值依次为
\[
(1,1),\ (1,1),\ (1,1),\ (-1,-1).
\]
因此前三层的失败不能靠改同一目标相位绕开。对分裂素数，我没有证明任意给定深度都存在这种反控。

若包含原生惰性素数，则**任意深度**确有无限反控：已核的 \(q=1525331\equiv3\bmod4\) 在
\[
k\equiv18160658398237794025414\pmod{127111q}
\]
上始终满足 \(v_q(B)=1\)。这个周期是奇数，且 \(R\equiv M\equiv32\bmod64\)，所以可用 CRT 再要求任意多次整数减半。模 \(q\) 仍无四阶单位。

## 2. 原生任意深度的紧凑块证书

继续用分裂素数 \(p=6039289\)，令 \(L=83879\)。模 \(p^2\) 的精确步为
\[
\beta^{2ML}\equiv1+3920245p\sqrt{250}\pmod{p^2}.
\]
在 \(k\equiv37628\bmod L\) 上，这给出 \(B\) 的非零提升斜率 \(2147149\bmod p\)。具体地，对 \(j\ge1\)，
\[
B(k+Lp^{j-1}a)\equiv B(k)+2147149p^j a\pmod{p^{j+1}}.
\]
因此对每个 \(e\ge1\)，可逐位选择唯一的 \(k_e\bmod Lp^e\)，使
\[
B(k_e)\equiv p^e\pmod{p^{e+1}}.
\]
在整条类上都有 \(v_p(B)=e\) 且 \(p\nmid A\)。例如
\[
e=3,\qquad
k_3=18219783761171730776198820
\pmod{18476116066171279331353151}.
\]

在同一类上，深度三的 \(y_3\) 模 \(p\) 不变。设 \(u=(p-1)/8=754911\)，则
\[
r_e=y_3^{u p^{e-1}}\pmod{p^e}
\]
满足 \(r_e^2\equiv-1\bmod p^e\)。这是因为 \(y_3^{2u}\equiv-1\bmod p\)，而奇指数 \(p^{e-1}\) 提升到模 \(p^e\)。坐标也可以压缩存储为
\[
p^e=\left|(2280+917i)^e\right|^2.
\]
整除、精确赋值及根都只需模 \(p^{e+1}\) 的 Pell 幂。证书大小随 \(e\log p+\log m\) 增长，验证无需构造 \(A\) 或 \(B\)。

同样，对任意给定块 \(D\)，只须计算 \(B\bmod D^2\) 就能验证 \(D\mid B\) 且 \(\gcd(D,B/D)=1\)。这种压缩解决了**已给块的验证**。完整正证书还须覆盖其余核，或者另证余因子是范数。上一轮的下界
\[
\operatorname{sf}(A)\operatorname{sf}(B)>
\frac{m^2}{8\cdot10^{29}(\log m)^6}
\]
说明：任何固定有限素数表，即使能认证这些素数的任意高幂，也只能让平方余块路线在有限多个冻结指数上成功。因为一旦余块为平方，整个平方自由核就必须整除该素数表的无重复乘积。

## 内联复验

脚本核验阶、半迹检测值、深度 \(1,3,7\) 的紧凑证书、允许任意减半的惰性反控，以及未改动的 47 个负门。\(e=73\) 仍为 \(4259\cdot4017\bmod4259^2\)。

```python
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499,2496966)

def pell(e,n):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%n,(x*v+y*u)%n
    a,b=(1,0),beta
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def point(k,n):
    return pell(2*(R+M*k),n)

def B(k,n):
    z=point(k,n)[1]
    return (1+150*(z*pow(3,-1,n))**2)%n

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

p,k0,L=6039289,37628,83879
u=(p-1)//8
assert prime(p) and prime(2267) and prime(37) and L==37*2267
assert pow(250,(p-1)//2,p)==1
o=18*L
assert pell(o,p)==(1,0)
assert all(pell(o//a,p)!=(1,0) for a in (2,3,37,2267))
assert pell(2*M*L,p)==(1,0)
assert all(pell(2*M*L//a,p)!=(1,0) for a in (37,2267))
assert (2*R)%8==(2*M)%8==0 and pell(2*M*L//8,p)==(1,0)

m=R+M*k0
masks=[]
for j in range(4):
    n=2*m//2**j
    y,w=pell(n,p)
    mask=(pow(y,2*u,p),pow(w,2*u,p))
    masks.append(mask)
    if j:
        prev=pell(2*n,p)[0]
        assert mask==(
            pow((prev+1)*pow(2,-1,p)%p,u,p),
            pow((prev-1)*pow(500,-1,p)%p,u,p))
assert masks==[(1,1),(1,1),(1,1),(p-1,p-1)]

assert B(k0,p*p)==5594443*p
Y,Z=point(k0,p)
assert pell(2*M*L,p*p)==(1,3920245*p)
slope=100*pow(3,-1,p)*Y*Z*3920245%p
assert slope==2147149

for e in (1,3,7):
    k,period,scale=k0,L,p
    for j in range(1,e+1):
        mod=scale*p
        old=B(k,mod)
        assert old%scale==0
        digit=(int(j==e)-old//scale)*pow(slope,-1,p)%p
        k+=period*digit
        period*=p
        scale=mod
    n=p**e
    assert period==L*n and k%L==k0
    assert B(k,n*p)==n and pell(2*M*period,n*p)==(1,0)
    y=pell((R+M*k)//4,n)[0]
    root=pow(y,u*p**(e-1),n)
    assert (root*root+1)%n==0 and 2280**2+917**2==p
    print("exact native block:",e,k,period,root)

q,K,H=1525331,18160658398237794025414,127111
assert prime(q) and q%4==3 and H%2==1
assert B(K,q*q)==19790*q*pow(3,-1,q*q)%(q*q)
assert pell(2*M*H,q)==pell(2*M*H*q,q*q)==(1,0)
assert R%64==M%64==32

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
    v=(c*target(point(0,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta 的第二坐标为偶数，故 64|t。
# 受保护奇素数上 beta^m 为模 p^2 单位元，故 p^4|t。
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
```
