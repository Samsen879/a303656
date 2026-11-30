# The six actual deep cofactors force a short direction strip at true height

Combines [#793](https://github.com/Samsen879/a303656/pull/793) and [#796](https://github.com/Samsen879/a303656/pull/796). The directional bound is unconditional for true integer solutions in the six cofactor branches of this specific chart. It does not demonstrate that such a solution exists or bound charts outside the stated factor scale.

**The six cofactors have no long-direction solutions at ordinary height.** Any actual integer triple in the original chart with \(H<n\le2H\) and \(|p|/5^\nu\in\{2,12,14,22,46,104\}\) must satisfy
\[
\boxed{\frac7{20}\lambda<|s|<\frac{51}{100}\lambda},
\qquad \lambda=\frac{T}{\sqrt\delta}.
\]
The proof combines the true quotient with the height of both norm coordinates. It removes the entire direction range of size \(\sqrt{\delta}\), without a new CRT test. The earlier all-eight-phase \(O(g^{1/3})\) count, which assumed \(|s|\le\lambda\), now applies to **every direction of these six cofactor branches**. It remains a candidate count. I did not find an integer hit or eliminate any cofactor inside the surviving strip.

### Exact height argument

Write \(g=5^\nu\), \(b=\sqrt\delta\), \(\delta=(H-h_1)/G\), and \(T=(h_1-h_2)/G\). In the original chart,
\[
\begin{aligned}
D(k,s)&=\delta+kT+k(k-1)(1+s^2)=pq,\\
V&=(q-p)/2,\qquad ks=p+V-Y,\\
T&=2X+2sY+1+s^2,\qquad
Y^2-V^2=b^2+2kX+k^2 .
\end{aligned}
\]
The last equality uses the difference of the **actual** norms of \((X,Y)\) and \((X+k,V)\) at the same \(n\).

The native constants give \(69g<b<69.5g\), \(\lambda>10^4\), \(\lambda^2<b/100\), and \(h_1/H<10^{-4}\). Thus the true window gives \(|X|,|Y|<1.42b\), \(|V|<1.001b\), and the six cofactors give \(|p|\le104g<1.51b\).

1. **Too short.** If \(|s|\le 7\lambda/20\), the expression for \(T\) is bounded above by \(0.994T+4b<T\). Hence \(|s|>7\lambda/20\). The quotient relation then gives \(|k|<12b/\lambda\), so the norm difference forces \(|Y|>0.99b\).
2. **Intermediate directions.** If \(0.51\lambda\le |s|\le1.9b\), the two terms \(T/(2s)\) and \(-s/2\) have opposite signs, giving
   \[
   |Y|\le \max\!\left(\frac{T}{2|s|},\frac{|s|}{2}\right)
           +\frac{|X|+1/2}{|s|}
       <0.99b.
   \]
   This contradicts the first step.
3. **Long directions.** If \(|s|\ge1.9b\), the quotient relation and the equation for \(T\) give
   \[
   \left|k-\frac12\right|
   \le\frac{|p|+|V|}{|s|}+\frac{T+1+2|X|}{2s^2}<\frac32.
   \]
   The only integer choices are \(k=0,1\). For these, \(D\) is respectively \(\delta\) and \(\delta+T\). The native reads \(v_5(\delta)=4\) and \(T\equiv4\bmod5\) rule out both because \(g\mid pq\).

There is also a sign reduction for \(r=|p|/g\in\{2,12,14,22\}\). In the surviving strip \(sY>0\), and the norm difference gives \(|Y|-\operatorname{sgn}(s)V>0.41b\). Consequently
\[
k|s|<|p|-0.41b\le (22/69-0.41)b,
\qquad k<-\frac{b}{6\lambda}.
\]
All these reductions hold before intersecting with the six original physical reads, which remain imposed.

### Native real-height countercontrol

The integrality step in the long-direction argument is essential. Set \(p=46g,\ k=X=0,\ q=\delta/p\), and take
\[
Y=(p+q)/2,\qquad V=(q-p)/2,\qquad s=-Y-\sqrt{Y^2+T-1}.
\]
This satisfies the exact quotient and all three norm identities over the reals. It has \(|s|>2b\) and \(b<Y<1.1b\), so the resulting \(n=h_1+GY^2\) lies strictly in \(H<n<2H\). The quotient is not integral because \(v_5(\delta)=4<\nu\). This control isolates the integer obstruction using the original labels. It does not supply the physical residue reads.

### Standalone compressed replay

```python
from fractions import Fraction as Q
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    h,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (h-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

assert dif(5**5)[0] == 1875
assert dif(5)[1] == 4 and dif(2)[1] == 1
assert C>100000 and nu>100 and C-U>100 and K+U<=C
assert 2*(U+W)<K and 1000*K>=999*C
assert 100000*3**100<5**100 and 100000<5**100

# Delta lies between .99999 and 1.00001 times 5**C/G.
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
# Together with 3**K/G < T < 3**C/G, these give
# g**(9/25) < lambda < g**(37/100).
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)

x,v,p = Q(142,100),Q(1001,1000),Q(151,100)
assert 1+Q(10000,9999)<x*x and Q(10000,9999)<v*v
assert Q(104,69)<p
assert 2*x*Q(7,20)+Q(4,10000)<1
assert (p+x+v)/Q(7,20)<12
assert 1-24*x/10000>Q(99,100)**2
assert Q(50,51)+Q(192,100)/(Q(51,100)*10000)<Q(99,100)
assert (p+v)/Q(19,10)+Q(1,10)/(2*Q(19,10)**2)<Q(3,2)
assert (1-24*x/10000)/(x+v)>Q(41,100)
assert Q(41,100)-Q(22,69)>Q(51,600)
assert 0<Q(92,139)<Q(46,69)<1
assert (Q(92,139)+Q(139,92))/2<Q(11,10) and Q(11,10)**2<2
print("PASS", dif(5**5)[0], dif(5)[1], "7/20 < |s|/lambda < 51/100")
```

Verified output: `PASS 1875 4 7/20 < |s|/lambda < 51/100`.
