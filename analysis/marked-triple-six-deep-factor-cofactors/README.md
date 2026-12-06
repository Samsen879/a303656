# Reduce the marked deep-factor quotient to six possible magnitudes

Scope: given the original marked chart, v5(p)=ν, 5∤q, and the bounded factor magnitude; all read conditions are simultaneous. The exact quotient excludes the seventh projected cofactor. The six others have true arbitrarily high witnesses, not ordinary height. Follows [#788](https://github.com/Samsen879/a303656/pull/788) and [#793](https://github.com/Samsen879/a303656/pull/793).

The actual quotient cuts the ordinary-scale deep factor down to **six possible magnitudes** in the original chart:
\[
\boxed{|p|/5^\nu\in\{2,12,14,22,46,104\}.}
\]
This holds with all six physical reads, \(v_5(p)=\nu\), \(5\nmid q\), and \(0<|p|\le2\sqrt\delta\). It applies beyond the short strip. The projected read test leaves seven cofactors, but the exact quotient rules out \(32\) through a dyadic obstruction. Each of the six remaining cofactors admits genuine integer triples with the same labels and all six reads at arbitrarily large height. Ordinary-height existence for those six remains open.

### An exact factor test for the six reads

Keep \(H,h_1,h_2,G,\nu\) from the original chart. Set \(\delta=(H-h_1)/G\), \(T=(h_1-h_2)/G\), and \(g=5^\nu\). Write \(A=1+s^2,\ C_s=(T-A)/2,\ V=(q-p)/2\), and let \(a=X+k\). Then
\[
D(k,s)=\delta+(T-A)k+Ak^2=p(p+2V),\qquad
a=C_s-s(p+V)+Ak.
\]
The anchor read is \(a^2+V^2\equiv N\pmod m\), with the original six normalized pairs
\[
(m,N)=(64,16),(27,2),(103,0),(127,73),(131,0),(151,0).
\]
At every such row \(A\) is a unit. For the dyadic row, \(s\) is even because \(T\) is odd and \(C_s\) is integral.

Set \(u=a+sV,\ v=V-sa\). The factor congruence and the anchor read are **equivalent** to
\[
\boxed{(v+p)^2\equiv A(\delta+N)-C_s^2,\qquad
u^2\equiv AN-v^2\pmod m.}
\]
Indeed \(u^2+v^2=A(a^2+V^2)\) and \(Ak+C_s=u+sp\). Substitution in \(A(D-p(p+2V))\) gives \(A(\delta+N)-C_s^2-(v+p)^2\) once the anchor read holds. Conversely, the two squares recover the original residues by
\[
V=(v+su)/A,\qquad a=(u-sv)/A,\qquad k=(u+sp-C_s)/A .
\]
Thus two square-root lookups per row replace a search over three independent residue columns. At each of \(103,131,151\), the zero anchor read forces \(a=V=0\), leaving the univariate condition
\[
(T-A)^2=4A\delta-4p^2\pmod m.
\]

Write \(p=rg\) with \(r>0\). The negative sign gives the same filter by reflecting \((s,p,q,Y,V)\). The original constants give \(138<2\sqrt\delta/g<139\). The two-square test leaves the following counts as rows are imposed on the **same** cofactor. CRT combines the surviving row tuples on the same \((s,k,V)\) at the displayed moduli.

| Rows imposed in order | None | 103 | 131 | 151 | 64 | 27 | 127 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cofactors remaining | 111 | 54 | 22 | 11 | 7 | 7 | 7 |

The seven are \(2,12,14,22,32,46,104\).

### Where the exact quotient makes a difference

The dyadic read forces \(4\mid V\), so \(q\equiv p\bmod8\). If \(32\mid p\), the actual product then forces \(256\mid D\). But
\[
(2Ak+T-A)^2=(T-A)^2-4A\delta+4AD.
\]
At the native \(T,\delta\), for all even \(s\), the middle expression \((T-A)^2-4A\delta\) takes exactly the residues
\[
384,\ 432,\ 768,\ 896,\ 944\pmod{1024}.
\]
None is square modulo \(1024\). This excludes \(32\mid p\) once the actual factor equation is imposed, irrespective of height. In particular, \(r=32\) is a strict native countercontrol to applying only the six projected tests.

For each other cofactor the replay supplies a finite lift that determines the **actual** \(D/p\) modulo the read moduli. At a prime \(\ell\mid p\), it checks \(D\) at the extra depth needed before division. At \(5\), choose \(s\equiv1,\ k\equiv4\pmod5\) and lift \(D\equiv p\bmod5^{\nu+1}\) using \(D_k\equiv3\bmod5\). This makes \(q=D/p\equiv1\bmod5\). CRT joins these prescriptions on \(s,k\). Holding the resulting \(s\) fixed and increasing \(k\) through its class gives actual integral \(q,V,X,Y\) and the three norm coordinates on the same \(n\). The resulting targets grow without bound.

To certify an **ordinary-height** hit, the actual quotient must also pass the exact two-coordinate inequality. With \(Z=A(p+q-2ks)-2sC_s\), that test is
\[
4A\delta<Z^2+4C_s^2\le 4A(2H-h_1)/G.
\]
It follows from \(Z^2+4C_s^2=4A(X^2+Y^2)\). The high constructions do not supply this last step.

### Standalone replay

This uses the original powers only through modular exponentiation. The head witnesses in `heads` include the additional quotient depth. In particular, the \(r=12\) witness divides out the factor of \(3\) before testing its \(27\)-read.

```python
from math import prod

pr = (103,127,131,151)
P = prod(pr)
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M for c,d in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

# |delta / (5**C/G) - 1| < 1/100000, using C and C-U > 100.
assert C-U>100 and 0<K+U<=C
assert 100000*3**100 < 5**100 and 100000 < 5**100
assert 100001*4*5**32 < 100000*139**2*G
assert 99999*4*5**32 > 100000*138**2*G

N = {64:16,27:2,103:0,127:73,131:0,151:0}
physical = {64:(512,128),27:(243,198),103:(103**3,0),
            127:(127**3,127**2),131:(131**3,0),151:(151**3,0)}
assert all(G*N[m]%M == target for m,(M,target) in physical.items())

def gate(m,p):
    d,t = dif(2*m)
    roots = [[] for _ in range(m)]
    for x in range(m):
        roots[x*x%m].append(x)
    out = set()
    for s in range(0,m,2 if m==64 else 1):
        A = 1+s*s
        ai = pow(A,-1,m)
        cs = (t-A)//2 if m==64 else (t-A)*pow(2,-1,m)
        for w in roots[(A*(d+N[m])-cs*cs)%m]:
            v = w-p
            for u in roots[(A*N[m]-v*v)%m]:
                out.add((s,(u+s*p-cs)*ai%m,(v+s*u)*ai%m))
    return out

rs = [r for r in range(1,139) if r%5]
counts = [len(rs)]
for m in (103,131,151,64,27,127):
    rs = [r for r in rs if gate(m,r*pow(5,nu,m)%m)]
    counts.append(len(rs))
assert counts == [111,54,22,11,7,7,7]
assert rs == [2,12,14,22,32,46,104]

d,t = dif(1024)
bad = {((t-1-s*s)**2-4*(1+s*s)*d)%1024 for s in range(0,256,2)}
assert bad == {384,432,768,896,944}
assert bad.isdisjoint({x*x%1024 for x in range(1024)})
rs.remove(32)

heads = {2:((2,0),(0,9)),12:((4,2),(0,16)),14:((2,0),(0,4)),
         22:((2,0),(0,22)),46:((2,0),(0,21)),104:((4,6),(0,6))}
extras = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}

def full(r,m,l,s,k):
    e = 1
    while r%(l*e)==0:
        e *= l
    R = 2*m if l==2 else m
    M = e*R
    d,t = dif(M)
    p = r*pow(5,nu,M)%M
    A = 1+s*s
    F,rem = divmod((d+k*t+k*(k-1)*A)%M,e)
    assert rem==0
    q = F*pow(p//e,-1,R)%R
    if l==2:
        assert (q-p)%2 == (t-A)%2 == 0
        V,cs = (q-p)//2,(t-A)//2
    else:
        i2 = pow(2,-1,m)
        V,cs = (q-p)*i2,(t-A)*i2
    assert ((cs-s*(p+V)+A*k)**2+V*V)%m == N[m]

for r in rs:
    for m,l,(s,k) in zip((64,27),(2,3),heads[r]):
        full(r,m,l,s,k)
    for l in pr:
        s,k,_ = min(gate(l,r*pow(5,nu,l)%l))
        full(r,l,l,s,k)
    if r in extras:
        l,k = extras[r]
        d,t = dif(l)
        assert (d+k*t+k*(k-1))%l==0   # s=0, extra divisor of p

d,t = dif(5)
assert (d,t)==(0,4) and (d+4*t+4*3*2)%5==0
assert (t+7*2)%5==3
print(counts, sorted(bad), rs)
```

Verified output:
```text
[111, 54, 22, 11, 7, 7, 7] [384, 432, 768, 896, 944] [2, 12, 14, 22, 46, 104]
```
