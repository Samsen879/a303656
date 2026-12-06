# Native truncated-quotient failure and an exact integer-norm escape condition

This is an alternative to the integer quotient completion in [#796](https://github.com/Samsen879/a303656/pull/796) and [#824](https://github.com/Samsen879/a303656/pull/824). All six native relaxed middle-height lifts are strictly nonintegral; none is a witness. The separate cancellation criterion is exact. Its only literal realized example here uses different small labels.

I found a different route through the ordinary-height window. It gives two results for the original labels:

- **All six cofactors pass the six physical reads and a long truncated quotient test simultaneously at middle height.** For every \(1\le e\le\lfloor13\nu/50\rfloor-40\), there are integer \(s,k\) with \(v_5(D)=e\), the exact rational quotient \(q=D/p\), all six reads in \(\mathbb Z[1/5]\), and
  \[
  \frac25(H-h_1)<n-H<\frac45(H-h_1).
  \]
  These targets are strictly nonintegral. Thus that truncated quotient precision, even combined with the exact real height and all six reads, leaves every cofactor alive in the relaxed problem.
- **A nonintegral quotient can still lead to an integer target by a precise cancellation.** I derived the exact criterion and verified a smaller actual \(3,5\) example with all three integer square-coordinate pairs. The cancellation criterion remains unsolved at the original labels.

### Native middle-height construction

Retain \(b=\sqrt\delta,\ \lambda=T/b,\ g=5^\nu\), and fix \(p=rg\) for any of the six positive cofactors. The finite quotient lifts in the replay below give an \(s,k\) residue pair modulo \(M_r<5^{30}\), with \(5\nmid M_r\). They ensure the **actual** quotient \(D/p\) belongs to \(\mathbb Z[1/5]\), permit division by \(2\) in the coordinate formulas, and give all six physical reads in that ring. In particular, the ternary read for \(r=12\) is taken after dividing at the extra input depth.

Choose an integer \(s\equiv1\bmod5\) in its physical residue class with \(0.399<s/\lambda<0.401\). This is possible because \(\lambda>g^{9/25}\) and the step is \(5M_r\). Set \(A=1+s^2\), \(C_s=(T-A)/2\), and \(Y_*=C_s/s\). The native bounds give \(1.2b<Y_*<1.3b\). With \(X_*=0\), the anchor condition becomes
\[
V_*^2+\left(\frac{p+V_*-Y_*}{s}\right)^2=Y_*^2-b^2.
\]
At \(V_*=0\) the left side is smaller, and at \(V_*=b\) it is larger. A root gives \(k_*=(p+V_*-Y_*)/s\) with \(|k_*|<10b/\lambda\). The norm identity gives \(D(k_*,s)=p(p+2V_*)\) exactly.

For the chosen integer \(s\), lift \(k\equiv4\bmod5\) to
\[
D(k,s)\equiv5^e\pmod{5^{e+1}},
\]
using \(D_k\equiv3\bmod5\). Join this class to the physical class and take its nearest member \(k\) to \(k_*\). The displacement is at most \(M_r5^{e+1}/2<b/(50000\lambda^2)\), using \(\lambda<g^{37/100}\) and \(b>69g\).

Now use the exact rational \(q=D(k,s)/p\), \(Y=(p+q)/2-ks\), \(X=C_s-sY\). On \(|k|\le11b/\lambda\), differentiation gives \(|Y'|<500\lambda\) and \(|X'|<500\lambda^2\), using \(p>b/35\). Thus \(|X|<0.01b\), \(1.19b<Y<1.31b\), proving the stated middle-height bounds. Both early norm identities and the anchor identity hold exactly. Finally \(v_5(Y)=e-\nu\), and \(A\) is a unit since \(s\equiv1\bmod5\). In \(X^2+Y^2=AY^2-2sC_sY+C_s^2\) the quadratic term has strictly lowest valuation. Hence \(v_5(n)=2(e-\nu)<0\).

### The exact integer-target escape condition

Suppose instead the finite reads and divisions outside \(5\) hold, and \(q\) has a \(5\)-adic pole of depth \(m=\nu-v_5(D)>0\). Put \(a=v_5(1+s^2)\). Then
\[
\boxed{\quad n\in\mathbb Z\ \Longleftrightarrow\
 a=m\quad\text{and}\quad
 \frac{A}{5^m}\frac{D}{5^{\nu-m}}\equiv4rsC_s\pmod{5^m}.\quad}
\]
Indeed \(v_5(Y)=-m\). If \(a<m\), the quadratic term has lowest valuation. If \(a>m\), the linear term does, because \(s,C_s\) are units when \(5\mid A\). At \(a=m\), integrality is exactly \(AY-2sC_s\equiv0\bmod5^m\), which gives the displayed congruence.

If this holds, the three rational sums of two squares are integers. Each is then a sum of two **integer** squares, since every prime \(3\bmod4\) has even valuation in a nonzero rational sum of two squares. This route gives an integer target with the original marks if the cancellation can be attained, while allowing a fractional \(D/p\) in the auxiliary chart. In the short sector \(|s|<0.51\lambda\), the criterion requires \(5^m\le1+s^2<g^{0.74}\), so it can only operate above the \(0.26\nu\) depth reached by the truncated construction.

### Standalone replay

The first part verifies the six native physical lifts using the correct quotient input moduli. The second verifies the cancellation route on smaller actual labels. There the quotient is \(832/5\), yet the integer \(n=20142\) has all three explicit square pairs.

```python
from fractions import Fraction as Q
from math import prod

pr = (103,127,131,151)
P = prod(pr)
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

# Entries are (s,k) for the dyadic, ternary, and four reserve reads.
rows = {
  2: ((2,0),(0,9),(26,55),(0,65),(35,119),(15,75)),
 12: ((4,2),(0,16),(9,13),(3,68),(51,61),(30,122)),
 14: ((2,0),(0,4),(48,26),(3,84),(56,116),(19,35)),
 22: ((2,0),(0,22),(29,39),(5,32),(24,41),(26,55)),
 46: ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
104: ((4,6),(0,6),(2,89),(3,23),(9,96),(17,58))}
extra = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}

for r,row in rows.items():
    period = 1
    for m,l,N,(s,k) in zip((64,27,*pr),(2,3,*pr),
                             (16,2,0,73,0,0),row):
        e = 1
        while r%(l*e)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        period *= M
        d,t = dif(M)
        p = r*pow(5,nu,M)%M
        A = 1+s*s
        D,z = divmod((d+k*t+k*(k-1)*A)%M,e)
        assert z==0
        q = D*pow(p//e,-1,R)%R
        if l==2:
            assert (q-p)%2==(t-A)%2==0
            V,c = (q-p)//2,(t-A)//2
        else:
            V,c = (q-p)*pow(2,-1,m),(t-A)*pow(2,-1,m)
        assert ((c-s*(p+V)+A*k)**2+V*V)%m==N
    if r in extra:
        l,k = extra[r]
        d,t = dif(l)
        assert (d+k*t+k*(k-1))%l==0  # s=0
        period *= l
    assert period<5**30

assert dif(5)==(0,4) and (4+(2*4-1)*2)%5==3
assert Q(1,5**9)<Q(69,50000)
assert Q(119,100)**2>Q(7,5)
assert Q(131,100)**2+Q(1,100)**2<Q(9,5)

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,T = (H-h1)//2,(h1-h2)//2
s,k,p = 2,58,250
A = 1+s*s
c = (T-A)//2
D = d+k*T+k*(k-1)*A
q = Q(D,p)
V = (q-p)/2
Y = p+V-k*s
X = c-s*Y
n = h1+2*(X*X+Y*Y)
assert q==Q(832,5) and n==20142 and H<n<2*H
assert (A//5*(D//25)-4*2*s*c)%5==0
for h,(x,y) in zip((H,h1,h2),((40,54),(68,122),(67,125))):
    assert n-h==x*x+y*y
print(len(rows),D,q,n)
```

Verified output: `6 41600 832/5 20142`. The original ordinary-height integer witness and whole-cofactor exclusions remain unresolved.
