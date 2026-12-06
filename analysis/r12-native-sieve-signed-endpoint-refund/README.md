# A genuine signed endpoint correction on the native pair family

Continues #769 and compares with the original #553 support. One infinite progression of real windows has a negative lower-order endpoint; the adjacent progression has positive correction. This is not a change in the leading Boolean upper bound or verified exception rate.

**找到了一条真实的多标签有符号端点退款。** 在 #553 的原生有序对族上，用固定的 \(7,11\) 筛，沿
\[
X=432(5929m+1)
\]
取实际窗口，端点余项的每对极限严格为负，约为 \(-0.09855116\)。相邻余类 \(X=432(5929m+2)\) 的极限则为正。有限复验中，第一个窗口的 CRT 主项取整为 \(1{,}249{,}478\)，逐项保留端点后，真实 Boolean 对计数的整数上界为 **\(1{,}249{,}459\)**。这个收益是端点阶，未改变 #553 的主阶常数。 [#553 的原生对族](https://github.com/Samsen879/a303656/pull/553/files)

## 实际窗口的符号公式

保留切片 \(4\bmod216\)、同模 \(16\) 支撑、四个奇指数、两个 \(3\) 幂指数至少为 \(3\)，且两轴指数和标签数值均不同。对每对标签，令 \(a=4\) 或 \(220\) 为它的真实活跃子单元。固定 \(p=7,q=11\)，用原来的禁例
\[
B_p(n;s,t)=1_{\{v_p(n-s)=1\ \text{或}\ v_p(n-t)=1\}},
\]
并保留相同的单素数支持 \(\{\varnothing,p,q\}\)。这里没有加深赋值。

令 \(\rho_p,\rho_q\) 为两个禁例的精确局部密度，记
\[
G=1+\frac{\rho_p}{1-\rho_p}+\frac{\rho_q}{1-\rho_q},
\qquad
W_{s,t}(k)=1-\frac{B_p(a+432k;s,t)}{G(1-\rho_p)}
             -\frac{B_q(a+432k;s,t)}{G(1-\rho_q)}.
\]
两余量都为两平方时 \(W_{s,t}=1\)，故其平方给真实上界。该平方以 \(P=7^2 11^2=5929\) 为周期，CRT 均值为 \(\mu_{s,t}=1/G\)。

若 \(X=432Z\)、\(Z\equiv r\bmod P\)，实际活跃窗口恰是 \(Z\le k<2Z\)。把整周期消去，逐对得到
\[
\boxed{\displaystyle
\sum_{Z\le k<2Z}W_{s,t}(k)^2-Z\mu_{s,t}
=\sum_{k=r}^{2r-1}\bigl(W_{s,t}(k)^2-\mu_{s,t}\bigr).}
\tag{1}
\]
这是实际端点的带符号恒等式。两边都保留原标签、活跃子单元及真实窗口。

设 \(U(X)\) 为对族上的实际平方和，\(U_{\rm CRT}(X)=\sum_{s,t}Z\mu_{s,t}\)。用 \(M_X=(\log X)^2/(\log3\log5)\) 归一化，则沿每条固定余类有
\[
\lim_{Z\to\infty,\ Z\equiv r\;(P)}
\frac{U(X)-U_{\rm CRT}(X)}{M_X^2}=\frac{\mathfrak E(r)}{32},
\quad
\mathfrak E(r)=\sum_{k=r}^{2r-1}
 \left(\frac{\mathbb E W_4(k)^2+\mathbb E W_{220}(k)^2}{2}
       -\mathbb E\mu\right).
\tag{2}
\]
期望使用整个模 \(P\) 上 \(27\cdot9^u+5\cdot25^v\) 的真实周期。模 \(P\) 的两个阶都是奇数，因此模 \(16\) 的支撑选择与这两个完整周期分离。两种活跃子单元等比例出现，同支撑有序对占 \(1/32\)。固定周期内的指数端点及同轴、同值删减合计 \(O_P((\log X)^3)\)，足以证明 (2)。**模 \(49\) 与模 \(121\) 的标签分布始终使用共同指数。**

精确计算给出
\[
-0.0985512<\mathfrak E(1)<-0.0985510,\qquad
0.0203722<\mathfrak E(2)<0.0203724 .
\]
这证明退款在无限多个真实窗口重复出现。在 #553 的主阶归一化下，这一固定面板的收益为 \(O(\log X/X)\)。

## 可迁移的余类投影

若再加互素奇周期 \(P_1\) 的局部读数，令 \(F(k)\) 为完整周期 \(P P_1\) 上的平方振幅，\(\bar F\) 为其在模 \(P\) 纤维上的均值。固定 \(Z\bmod P=r\)，在 \(Z\bmod P_1\) 上平均实际端点余项，结果**恰好等于**用 \(\bar F\) 计算的 (1)。

证明是对周期前缀和 \(H(z)=\sum_{0\le k<z}(F(k)-\mathbb EF)\) 取模 \(P\) 的纤维均值。相邻两个均值之差为 \(\bar F(r)-\mathbb EF\)。端点 \(2Z\bmod P_1\) 仍遍历整纤维，因为 \(P_1\) 为奇数。这个投影只平均窗口的高余位，保留每对标签的共同指数。

例如额外乘有限组互素素数的精确禁例通过指示，且新素数满足 \(\sum 2/p<0.09\)。对每一对标签，高余位投影只在低面板平方上乘一个位于 \([0.91,1]\) 的通过密度。低面板的单点偏差绝对值至多 \(1\)，故 \(r=1\) 的条件平均仍严格为负，至少有一个高余位给出负的实际端点极限。

## 精确复验

下面通过投影直方图的平方计算有序标签对，同时保留共同模 \(P\) 周期。有限窗口部分直接枚举指数标签，整周期和短端点按 (1) 计数。

```python
from collections import Counter
from fractions import Fraction as F

p,q = 7,11
P = p*p*q*q

def orbit(a,b,m):
    row=[a%m]
    v=row[0]*b%m
    while v!=row[0]:
        row.append(v)
        v=v*b%m
    return row

R,S=orbit(27,9,P),orbit(5,25,P)
C=Counter((x+y)%P for x in R for y in S)
den=(len(R)*len(S))**2

def rho(p,i):
    return (F(2*(p-1),p*p),F(1,p),F(p-1,p*p))[i]

tab={}
for i in range(3):
    for j in range(3):
        rp,rq=rho(p,i),rho(q,j)
        G=1+rp/(1-rp)+rq/(1-rq)
        x,y=1/(G*(1-rp)),1/(G*(1-rq))
        d=1-x-y
        tab[i,j]=(1/G,(d*d,2*d*x+x*x,2*d*y+y*y,2*x*y))

def counts(n=None,mask=0):
    T=[[0]*4 for _ in range(4)]
    for i in range(3):
        for j in range(3):
            H=Counter()
            for s,c in C.items():
                if mask&1 and (n-s)%p==0 and (n-s)%(p*p)!=0:
                    continue
                if mask&2 and (n-s)%q==0 and (n-s)%(q*q)!=0:
                    continue
                H[s%(p**i*q**j)]+=c
            T[i][j]=sum(c*c for c in H.values())
    return [[T[i][j]-T[i+1][j]-T[i][j+1]+T[i+1][j+1]
             for j in range(3)] for i in range(3)]

base=counts()
mean=sum(F(base[i][j],den)*tab[i,j][0]
         for i in range(3) for j in range(3))

def exact(n):
    T=[base]+[counts(n,mask) for mask in (1,2,3)]
    return sum(F(T[k][i][j],den)*tab[i,j][1][k]
               for i in range(3) for j in range(3) for k in range(4))

def E(k):
    return (exact(4+432*k)+exact(220+432*k))/2-mean

r1,r2=E(1),E(2)+E(3)
assert -F(985512,10**7)<r1<-F(985510,10**7)
assert F(203722,10**7)<r2<F(203724,10**7)
print("periods and histogram support",len(R),len(S),len(C))
print("signed limits, floors at 10^8",r1*10**8//1,r2*10**8//1)

for r in (1,2):
    X=432*(P+r)
    rows=[(3**c+5**d,c,d) for c in range(3,45,2)
          for d in range(1,45,2) if 3**c+5**d<=2*X]
    main=delta=F(0)
    pairs=0
    for s,c,d in rows:
        for t,C0,D in rows:
            if s==t or c==C0 or d==D or s%16!=t%16:
                continue
            h=t-s
            i=2 if h%(p*p)==0 else int(h%p==0)
            j=2 if h%(q*q)==0 else int(h%q==0)
            mu=tab[i,j][0]
            a=4 if s%16==0 else 220
            for k in range(r,2*r):
                n=a+432*k
                bp=any((n-z)%p==0 and (n-z)%(p*p)!=0 for z in (s,t))
                bq=any((n-z)%q==0 and (n-z)%(q*q)!=0 for z in (s,t))
                w=1-int(bp)*mu/(1-rho(p,i))-int(bq)*mu/(1-rho(q,j))
                delta+=w*w-mu
            main+=(P+r)*mu
            pairs+=1
    print(r,X,pairs,main//1,(main+delta)//1,delta*10**6//1)
```

```text
periods and histogram support 105 1155 4620
signed limits, floors at 10^8 -9855116 2037227
1 2561760 312 1249478 1249459 -19660748
2 2562192 312 1249689 1249708 18852107
```
