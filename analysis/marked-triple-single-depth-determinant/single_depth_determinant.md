# A determinant bound for the marked triple with a single deep factor

This complements [#781](https://github.com/Samsen879/a303656/pull/781) and [#783](https://github.com/Samsen879/a303656/pull/783). It bounds candidate (s,k) pairs in the selected regular branch with g|p and |p|≤2√δ, using the actual height inequalities. It does not certify a native hit, exclude the entire branch, or give a practical enumeration. The separate exact difference bound is for p=46g with the specified marks. The replay checks the finite modular and true-integer controls.

单边深赋值可以与真实高度联立，得到一个**无需展开巨幂的整数行列式障碍**。在原选定相位 \((s,k)\equiv(1,4)\pmod5\) 内，令 \(g=5^\nu\)、\(j=\lceil\nu/3\rceil+3\)。在继承的短方向窗 \(|s|\le T/\sqrt\delta\) 中，**每个 \(s\bmod 5^j\) 至多有两个实际候选 \((s,k)\)**。这个结论也适用于另一因子为 \(5\)-adic 单位，且允许深因子在普通尺度内变化。对固定深因子 \(46g\)，六个原生读数与因子条件还共同排除了 \(|q-46g|<32\,599\,088\)。

这两项限制仍留下候选。我没有得到原尺度 \(H<n\le2H\) 的新三真范数，也没有排除整个单深分支。

### 真高度与单深赋值的联合障碍

取原来的
\[
\begin{gathered}
P=103\cdot127\cdot131\cdot151,\quad G=72P^2,\quad
C=20186395111860173428050,\\
U=696150,\quad W=156026934144900,\quad K=C-U(P+1)/2,\\
H=3^C+5^C,\quad h_1=3^{K+U}+5^U,\quad h_2=3^K+5^{U+W},\\
\delta=(H-h_1)/G,\quad T=(h_1-h_2)/G,\quad
b=\sqrt{\delta},\quad \lambda=T/b,\quad \nu=C/2-16 .
\end{gathered}
\]
在原整数图中，
\[
\begin{aligned}
D(k,s)&=\delta+kT+k(k-1)(1+s^2)=pq,\\
V&=(q-p)/2,\qquad Y=p+V-ks,\qquad X=(T-1-s^2)/2-sY .
\end{aligned}
\]
三组归一化坐标为 \((X+k,V),(X,Y),(X+1,Y+s)\)。乘上 \(G\) 得到三个余量 \(n-H,n-h_1,n-h_2\)。若需要未归一化的平方坐标，对每组 \((a,b')\) 取 \(6P(a+b',a-b')\)。

**算术约束。** 模 \(5\) 有 \((\delta,T)=(0,4)\)。在 \((s,k)=(1,4)\) 处，\(D_k=3,D_s=4\bmod5\)。由单位导数逐次解系数，得到收敛于 \(s\in1+5\mathbb Z_5\) 的整系数根 \(k=f(s)\)。其线性系数为 \(2\bmod5\)，二次系数为 \(4\bmod5\)。因此，若三点的 \(s_i\) 两两不同，则
\[
v_5\!\left((s_2-s_1)(f(s_3)-f(s_1))-(s_3-s_1)(f(s_2)-f(s_1))\right)
=\sum_{i<l}v_5(s_l-s_i).
\]
这是二阶差商恒等式：除掉 Vandermonde 乘积后，常数项与一次项消失，二次项给单位 \(4\)，高次项各含至少一个 \(s_i-1\)。

若 \(g\mid p\)，则实际 \(k_i\equiv f(s_i)\pmod g\)。当三点共享 \(s\bmod5^j\) 时，改用实际 \(k_i\) 所产生的行列式误差整除 \(5^{\nu+j}\)。这多出来的 \(j\) 位来自**同一列的真实坐标差**。

**实数约束。** 原参数满足 \(b<77g,\ \lambda>4000,\ \lambda<b/10,\ 2\lambda<5^{3\nu/8}\)。这些界可由
\[
0.99\,5^C/G<\delta<1.01\,5^C/G,\qquad 3^K/G<T<3^C/G
\]
及下方短幂不等式推出。若 \(H<n\le2H\)，则 \(|X|,|Y|,|Y+s|,|V|<2b\)。由 \(T=2X+2sY+1+s^2\) 得 \(|s|>\lambda/5\)。对任意 \(|p|\le2b\)，再由 \(ks=p+V-Y\) 得 \(|k|<30b/\lambda\)。于是短方向窗内三点的整数行列式 \(J\) 满足 \(|J|<240b<5^{3j}\)。另一方面，三个不同 \(s_i\) 的差值绝对值不超过 \(2\lambda\)，所以
\[
3j\le v_5(J)<9\nu/8<\nu+j .
\]
这迫使 \(J\) 非零且为 \(5^{3j}\) 的倍数，矛盾。相同 \(s\) 的两个 \(k\) 同余模 \(g\)，而实际 \(k\) 区间宽度小于 \(g\)，所以也无法绕过此界。

**超过短方向窗时仍有压缩。** 在任一有符号区间 \(a\le |s|<2a\) 中，\(s,k\) 的宽度分别至多为 \(a,12b/a\)，故 \(|J|<24b\)。可以选较短的一列投影。若选 \(k\)，逆根也有单位二次系数，因为 \(f'\) 和 \(f''/2\) 都是单位。令 \(L=\lfloor(\nu+j)/3\rfloor\)。投影列每个模 \(5^j\) 的类，**至多两个模 \(5^L\) 的子类**能被占用，否则三点的行列式赋值落在 \([3j,3(L-1)]\)，再次矛盾。每个子类在宽度 \(w\) 里至多有 \(1+\lfloor w/5^L\rfloor\) 个投影值。另一列对每个投影值至多有 309 个实际取值，由模 \(g\) 的唯一根和 \(|s|<4b\) 得出。对二倍区间求和，得到整个真实高度窗的候选对上界
\[
O\!\left(g^{7/18}+(\log g)g^{1/3}\right).
\]
它是指定规则相位下、所有 \(|p|\le2b,\ g\mid p\) 共用的候选对上界。六处读数可以继续取交集。这个上界在原参数下依然巨大，不能用作全窗枚举。

### 原生正反控

固定 \(p=46g\)。二头与 103、131、151 的原读数强制 \(V\ne0\) 且 \(B=4\cdot103\cdot131\cdot151=8\,149\,772\mid V\)。在 127 处，原读数要求 \((X+k)^2+V^2=73\bmod127\)。\(V=\pm B\) 时，\(73-V^2=96\bmod127\) 是非平方。因此 \(|V|\ge2B\)，即 \(|q-p|\ge4B\)。另一个严格反控是 \(V=0\)：尽管 \(73\) 本身是平方，联立 \(D=pq\) 后，模 127 的全部 \((s,k)\) 均失败。

\(V_0=-2B\) 则通过全部六处和 23 的因子门，并能在规则相位把 \(D\equiv p(p+2V_0)\) 提升到模 \(5^{\nu+1}\)，从而保证 \(v_5(D)=\nu\)。这些选择可在同一 \((s,k)\) 上用 CRT 拼接。进一步用实际 \(q=D/p\) 重构，可保住所有这些读数并得到**原三标签的真整数高点**。具体地，在所得 \(k\) 类中取 \(k>1000g\)，有 \(q>k^2/(46g)\)，故实际 \(V>2b\)，明确落在普通高度窗外。这里 \(V_0\) 是局部读数的代表，重构后的实际 \(V\) 可以变化。

以下标准库复验使用原指数的模幂。最后两组小整数分别核对真实高度成功和失败，使用另外三条实际 3、5 标签。

```python
from math import prod

pr = (103, 127, 131, 151)
P = prod(pr)
G = 72*P**2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K, nu = C-U*((P+1)//2), C//2-16
B = 4*103*131*151

def dif(m):
    M = G*m
    h, a, b = [(pow(3,i,M)+pow(5,j,M)) % M for i,j in
               ((C,C), (K+U,U), (K,U+W))]
    u, v = (h-a) % M, (a-b) % M
    assert u % G == v % G == 0
    return u//G, v//G

def F(k,s,m):
    d,t = dif(m)
    return (d+k*t+k*(k-1)*(1+s*s)) % m

def pm(m):
    return 46*pow(5,nu,m) % m

early = dict(zip(pr, ((85,40), (1,122), (15,70), (30,36))))

def marked(s,k,V,m):
    if (F(k,s,m)-pm(m)*(pm(m)+2*V)) % m:
        return False
    _,t = dif(2*m)
    y = pm(m)+V-k*s
    a = t-1-s*s
    if m == 256:
        assert a % 2 == 0
        x, read = a//2-s*y, 512
    else:
        x = a*pow(2,-1,m)-s*y
        read = 243 if m == 27 else m**3
    want = {256:128, 27:198, 103:0, 127:127**2, 131:0, 151:0}
    if G*((x+k)**2+V*V) % read != want[m]:
        return False
    if m in pr:
        assert (G*(x*x+y*y) % read,
                G*((x+1)**2+(y+s)**2) % read) == tuple(
                    r*m*m for r in early[m])
    return True

assert B == 8149772 and (dif(127),pm(127)) == ((0,70),113)
assert pow((73-B*B) % 127,63,127) == 126
assert pow(73,63,127) == 1
assert not any(marked(s,k,0,127) for s in range(127) for k in range(127))

V = -2*B
for m,s,k in ((256,2,8), (27,0,21), (103,27,94),
              (127,55,32), (131,36,130), (151,16,101)):
    assert marked(s,k,V,m)
assert F(4,0,23) == 0 and 2*V % 5 != 0

assert dif(5) == (0,4)
assert F(4,1,5) == 0
assert (4+2*(2*4-1)) % 5 == 3
assert (-(2*4*3+4*(2*4-1)*2+4*2**2)*pow(6,-1,5)) % 5 == 4

def root(s,e,value=lambda m:0):
    k,m = 4,5
    assert (F(k,s,m)-value(m)) % m == 0
    for _ in range(1,e):
        M = 5*m
        k, = (k+i*m for i in range(5)
              if (F(k+i*m,s,M)-value(M)) % M == 0)
        m = M
    return k

k0,k1,k2 = [root(s,12) for s in (1,26,51)]
J = 25*(k2-2*k1+k0)
assert J % 5**6 == 0 and J % 5**7 != 0
assert F(2*k1-k0,51,5**4) == 0 and F(2*k1-k0,51,5**5) != 0
assert root(1,2,lambda m: pm(m)*(pm(m)+2*V) % m) == 24

assert C > 2000 and 6*K > 5*C and 2*(U+W) < K and C-U > 10
assert (5**11)**2000 > 5**96*(3**16)**2000
assert 36*101*5**32 < 10000*46**2*G < 49*99*5**32
assert 243**1000 > 10**36*G**3*125**1000

H,h1,h2 = 3**8+5**6, 3**6+5**3, 3**3+5**2
for s,k,p,q,n,inside in ((2,15,119,149,22686,True),
                         (4,-13,77,111,350814,False)):
    y,v = (p+q)//2-k*s, (q-p)//2
    x = ((h1-h2)//2-1-s*s)//2-s*y
    assert (n-H,n-h1,n-h2) == (2*((x+k)**2+v*v),
                                2*(x*x+y*y), 2*((x+1)**2+(y+s)**2))
    assert (H<n<=2*H) == inside
print("PASS", B, J, J//5**6 % 5)
```

实跑输出 `PASS 8149772 1644890625 3`。三点模幂正控和强制共线的反控分别在精确的 \(5^6\) 行列式赋值、以及第五位根条件处分开。剩余全局门是从压缩后的实际候选对中取得一个 \(D=pq\) 的真商，同时让重构的两坐标落在原高度窗。
