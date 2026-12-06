# Exact shared-norm recovery for the two Pell-29 Gaussian factors

Follows [#801](https://github.com/Samsen879/a303656/pull/801). The equivalence is conditional on the scalar square equations and U₁,U₂>0. The alignment makes the extra norm condition automatic, but does not solve the two scalar equations on a protected index. The mod-3 obstruction applies only to the explicitly given aligned defect class.

**A shared denominator reduces the two Gaussian integrality tests to one norm test.** On the aligned subfamily \(U_2=13U_1\), even that test is automatic. I also found a common-denominator obstruction at \(3\) on the actual newer protected progression: each row can lift separately to every \(3\)-adic depth, but the two rows require different denominator residues. No new protected \(+13\) point was obtained.

### Exact common-denominator recovery

At a single Pell point \((Y,W)\), let \(F_1=Y^2+61W^2\) and \(F_2=13Y^2+73W^2\). Use a shared integer \(L>0\) and integral defects to form
\[
U_i=c_iL+\ell_iW,\quad T_i=e_iL+h_iY,\quad
S_i=-\ell_iY-h_iW,\qquad J_i^2=4U_iT_i-S_i^2.
\]
Assume \(U_i>0\). The square equations force \(S_i,J_i\) both even. Define
\[
P_i=U_iY+\frac{S_i+iJ_i}{2}W .
\]
Then \(N(P_i)=U_i L F_i\). It follows that **\(t+13\) is an integer two-square norm if and only if \(U_1U_2\) is an integer two-square norm**, conditional on the displayed scalar equations. At every prime \(p\equiv3\bmod4\), the two products \(U_1U_2\) and \(F_1F_2\) have the same valuation parity because their product times \(L^2\) is the Gaussian norm \(N(P_1P_2)\).

Recovery is constructive. Given \(N(\rho)=U_1U_2\), the rational Gaussian number \(P_1P_2/(L\rho)\) has norm \(F_1F_2\). To make its coordinates integral, write it as \(z/d\) with the two numerator coordinates and the rational denominator jointly primitive. If \(g=\gcd_{\mathbb Z[i]}(z,d)\), then \(N(g)=d\) and \(g^2\mid z\). Indeed every prime dividing \(d\) splits, and only one Gaussian orientation above it divides \(z\). Thus \(z/g^2\) has the required norm. A second Gaussian gcd with \(F_1\) splits the result into norms \(F_1,F_2\), since those factors are coprime.

In particular, when \(\ell_2=13\ell_1\), take \(\rho=(3+2i)U_1\). The two scalar squares alone suffice for exact coordinate recovery, with no need to factor either factor or certify \(L\) as a norm.

### A common-index obstruction and two controls

On the newer protected progression, \(Y\equiv1,\ W\equiv0\pmod3\). In the aligned chart, suppose \(\ell_1\) is a unit modulo \(3\), and \(h_1,h_2\) are opposite nonzero residues modulo \(3\). Each scalar discriminant reduces to
\[
J_i^2\equiv L^2+h_iL-1\pmod3.
\]
For \(h=1\) the only allowed \(L\) is \(1\bmod3\), and for \(h=-1\) the only allowed \(L\) is \(2\bmod3\). Both individual values give nonzero square discriminants, so each row lifts separately at any fixed index. There is **no common \(L\)**, with no height restriction on the coefficients or denominator. This rules out that defect class at every newer protected index.

- **Exact positive recovery off the protected progression.** At \(m=1\), the aligned branch with \(L=1820^2\), \(\ell_1=\ell_2=0\), and \((h_1,h_2)=(-14796,11466)\) recovers the two Gaussian pairs \((1520,-17199)\) and \((3117,38482)\). Their product is \((666589758,4883357)\). The same \(m=1\) point represents \(t+36\), so it fails the protected pattern.
- **Exact failure control on the older protected progression.** The scalar equations alone can hold with both determinants nonzero. For each row take \(L=W^2,\ U_i=LF_i,\ T_i=(Y^2+1)F_i,\ S_i=-2WYF_i,\ J_i=2WF_i\). The integral defects are \(\ell_i=W(F_i-c_i)\) and \(h_i=Y(F_i+c_i)\). These satisfy both scalar equations identically, but \(U_1U_2\) has odd valuation at \(23\) on the older progression, where \(t+13\equiv9\cdot23\pmod{23^2}\). This exhibits exactly the missing norm condition outside the aligned branch.

Neither exponent progression was modified, so all 47 original negative gates still apply. The standalone replay below checks the named controls and \(e=73\) on both progressions. No GitHub writes were made.

```python
from math import gcd

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
R0 = 64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M0 = 183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440

def mul(a,b,d=-1):
    x,y=a
    u,v=b
    return x*u+d*y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def conj(a):
    return a[0],-a[1]

def div(a,b):
    x,y=mul(a,conj(b))
    n=norm(b)
    assert x%n==y%n==0
    return x//n,y//n

def gg(a,b):
    while b!=(0,0):
        n=norm(b)
        x,y=mul(a,conj(b))
        x,y=mul(b,((2*x+n)//(2*n),(2*y+n)//(2*n)))
        a,b=b,(a[0]-x,a[1]-y)
    return a

def integral(a,d):
    h=gcd(*a,d)
    a,d=(a[0]//h,a[1]//h),d//h
    g=gg(a,(d,0))
    assert norm(g)==d
    return div(a,mul(g,g))

def pell(n,q):
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=tuple(x%q for x in mul(a,g,29))
        g=tuple(x%q for x in mul(g,g,29))
        n//=2
    return a

Y,W=9801,1820
L=W*W
assert Y*Y-29*W*W==1
F=[Y*Y+61*L,13*Y*Y+73*L]
assert gcd(*F)==1
U=[L,13*L]
P=[]
for e,h,s,j,u,f in zip(
    (61,73),(-14796,11466),(13464360,-10434060),
    (2766400,123055660),U,F
):
    T=e*L+h*Y
    assert 2*s==-h*W and s*s+j*j==u*T
    p=(u*Y+s*W,j*W)
    assert norm(p)==u*L*f
    P.append(p)
den=(3*L*U[0],2*L*U[0])
z=integral(mul(mul(*P),conj(den)),norm(den))
x=gg(z,(F[0],0))
assert norm(x)==F[0] and norm(div(z,x))==F[1]
assert norm(z)==40500*W**4+1620*W*W+13
assert 40500*W**4+1620*W*W+36==430672944**2+508808970**2
print(x,div(z,x),z)

assert pell(R,3)==pell(M,3)==(1,0)
def allowed(h):
    return [l for l in range(3) if (l*l+h*l-1)%3 in (0,1)]
assert allowed(1)==[1] and allowed(-1)==[2]

q=23**2
assert pell(M0,q)==(1,0)
y,w=pell(R0,q)
assert (y*y-29*w*w)%q==1 and w%23
for c,e in ((1,61),(13,73)):
    f=c*y*y+e*w*w
    ell=w*(f-c)
    h=y*(f+c)
    l=w*w
    u=c*l+ell*w
    t=e*l+h*y
    s=-(ell*y+h*w)
    assert u==l*f and t==f*(y*y+1)
    assert 4*u*t-s*s==(2*w*f)**2
assert ((1+90*w*w)*(13+450*w*w))%q==9*23

q=4259**2
for r,m in ((R0,M0),(R,M)):
    assert pell(m,q)==(1,0)
    w=pell(r,q)[1]
    assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
```
