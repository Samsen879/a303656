# A native certificate excluding +13 at the first newer protected index

This tests the actual target, rather than a fixed aligned/conic subfamily. The odd valuation is unconditional at k=0, while the explicit first even-valuation lift passes only this particular place. The entire newer progression is not excluded. Follows [#829](https://github.com/Samsen879/a303656/pull/829) and [#830](https://github.com/Samsen879/a303656/pull/830).

**The first index \(k=0\) of the newer protected Pell-29 progression is ruled out for \(+13\).** This is an obstruction to the actual integer \(t+13\), so it rules out every defect ratio and every rational point on its equivalent conic.

Let \(F_1=1+90W^2\) and \(F_2=13+450W^2\), so \(t+13=F_1F_2\). At \(m=R\), the single place \(p=19207\equiv3\bmod4\) gives
\[
W\equiv46140948\pmod{p^2},\qquad
F_1\equiv9122p\pmod{p^2},\qquad F_2\equiv8\pmod p.
\]
Thus \(v_p(t+13)=1\). A prime \(3\bmod4\) has even valuation in every nonzero rational two-square norm. The conic is already insoluble over \(\mathbb Q_{19207}\), so no other place is needed for this obstruction. The replay independently verifies all 47 original negative gates on the unchanged progression, including \(2t+73\equiv4259\cdot4017\pmod{4259^2}\).

### Exactly where this obstruction persists

The progression step has order \(291\) modulo \(p\). In that complete cycle, \(F_2\) is always a unit and \(F_1\) vanishes only at \(k\equiv0,159\bmod291\). Write \(k=b+291j\) on those two branches. The step through \(291\) indices is \((1,4551p)\bmod p^2\) in Pell coordinates. The resulting first lifts are
\[
\begin{array}{c|r|r}
b & F_1/p\bmod p & \text{unique }j\bmod p\text{ with }p^2\mid F_1\\ \hline
0 &9122+3030j&3775\\
159&12583+16177j&13766
\end{array}
\]
Both slopes are units. Binomial lifting of the step shows that for distinct \(j,j'\) in either branch, the imaginary coefficient of the step between them has valuation \(1+v_p(j-j')\). Pell addition and the fact that \(Y,W\) are units on both branches give the same valuation for the difference of their \(F_1\) values. Hence each branch has one root in \(\mathbb Z_p\), with \(v_p(F_1)=1+v_p(j-j_*)\). The first exceptional lift on the \(b=0\) branch, \(k=1098525\), has **exact valuation two**. It passes this place’s norm test and remains undecided as an integer \(+13\) witness.

Discovery used a bounded filter at \(p<20000\), requiring both \(W^2=-c/s\) and \(Y^2=1-29c/s\) to be nonzero squares for \(F_i=c+sW^2\). The standalone verifier needs only the resulting prime and its exact 291-phase cycle. No GitHub writes were made.

```python
from math import isqrt

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,q):
    y,w=a
    u,z=b
    return (y*u+29*w*z)%q,(y*z+w*u)%q

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def factors(k,q):
    w=pell(R+M*k,q)[1]
    return (1+90*w*w)%q,(13+450*w*w)%q

p=19207
q=p*p
assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
assert pell(R,q)==(142151833,46140948)
assert factors(0,q)==(9122*p,138213580)
assert 138213580%p==8
assert (9122*p*138213580)%q==294923485

T=291
assert pell(M*T,q)==(1,4551*p)
assert all(pell(M*(T//d),p)!=(1,0) for d in (3,97))
a,step=pell(R,p),pell(M,p)
roots=[]
for k in range(T):
    y,w=a
    assert (13+450*w*w)%p
    if (1+90*w*w)%p==0:
        b=factors(k,q)[0]//p
        s=180*y*w*4551%p
        j=-b*pow(s,-1,p)%p
        assert factors(k+T*j,q)[0]==0
        roots.append((k,b,s,j))
    a=mul(a,step,p)
assert roots==[(0,9122,3030,3775),(159,12583,16177,13766)]
assert factors(T*3775,p**3)[0]==5241*p*p
print("k=0 veto:",p,9122,8)
print("tame branches and first Hensel lifts:",roots)

rows=((2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
assigned={(c,e) for c,e,_ in rows}
assert len(forms)==47 and len(assigned)==27 and assigned<=forms
for c,e,p in rows:
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q=p*p
    assert pell(M,q)==(1,0)
    w=pell(R,q)[1]
    v=(c*(40500*w**4+1620*w*w)+e)%q
    assert v and v%p==0
    if e==73:
        assert v==4259*4017
assert pell(R,4)[1]==0 and pell(M,4)==(1,0)
assert 40500*4**4%64==1620*4**2%64==0
assert 40500%81==1620%81==0
for p in (7,11):
    assert pell(R,p*p)==pell(M,p*p)==(1,0)
for c,e in forms-assigned:
    j=(abs(e)&-abs(e)).bit_length()-1
    assert (j<=4 and e//2**j%4==3 or
            e%3==0 and e%9!=0 or e%27==0 and e%81!=0 or
            any(e%p==0 and e%(p*p)!=0 for p in (7,11)))
print("47 negatives and exact e=73 verified")
```
