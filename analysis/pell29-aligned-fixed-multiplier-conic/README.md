# A fixed-multiplier ternary conic equivalent to the protected Pell-29 +13 norm gate

Follows [#805](https://github.com/Samsen879/a303656/pull/805). This is a pointwise equivalence and explicit recovery map, not a new +13 witness. The two coordinate-axis exclusions apply to the newer protected progression. The finite positive is the literal off-pattern control.

**A fixed-multiplier subfamily of the aligned equations is pointwise equivalent to the original \(+13\) norm problem.** It gives a ternary conic with an exact recovery map, and excludes two entire defect subfamilies on the newer protected progression. It does not yet give a protected \(+13\) witness.

### Eliminate the common denominator

Write \(F_1=Y^2+61W^2\), \(F_2=13Y^2+73W^2\), and \(C=F_1F_2=t+13\). In the common-denominator equations take
\[
(\ell_1,\ell_2)=(\ell,13\ell),\qquad
(h_1,h_2)=(61h,73h).
\]
Then \(U_1=L+\ell W,\ U_2=13U_1,\ T_i=e_i(L+hY)\), and \(S_i=-\ell_iY-h_iW\). Eliminating the common product \((L+\ell W)(L+hY)\) from \(J_i^2=4U_iT_i-S_i^2\) gives
\[
(61J_2)^2-57889J_1^2
=-570960\left(\ell^2Y^2-\frac{57889}{169}h^2W^2\right).
\]
The identity \(6344^2-57889\cdot28^2=-570960\cdot9\) gives a fixed multiplier. Its coefficients are
\[
J_1=\frac{28\ell Y+488hW}{3},\qquad
J_2=\frac{6344\ell Y+28\cdot4453hW}{183}.
\]
With these substitutions, the two remaining scalar equations are equivalent to
\[
9(2L+\ell W+hY)^2
=A\ell^2+448WY\ell h+(4453W^2+9Y^2)h^2,\qquad
A=13Y^2+9W^2.
\]

### Exact scope of the conic

Completing the square gives
\[
A X^2=(A\ell+224WYh)^2+C(3h)^2,\qquad X=3(2L+\ell W+hY).
\]
The conic has a rational point **if and only if** \(C\) is a two-square norm. The identities behind the converse are
\[
13C=(A+224W^2)^2+A(20W)^2,\qquad
A=(3W)^2+13Y^2,\qquad 13=3^2+2^2.
\]
At each place, these give Hilbert symbols \((-A,13C)=(-13,A)=(-1,13)=1\). By symmetry and bilinearity,
\[
(A,-C)=(-1,C).
\]
Hasse–Minkowski therefore transfers rational solubility of the two-square norm conic to the displayed fixed-multiplier conic. If this conic has a rational point, its rational points are dense in its real locus by line parametrization. The real branch near \(h=0,\ell>0\) has points with \(L>0\) and \(L+\ell W>0\). Choose a rational point there and clear the common denominators. Thus the equivalence also holds for integral scalar data with the signs required for Gaussian recovery. [Milne, *Class Field Theory*, Ch. VIII §§3, 6](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

Two entire subfamilies fail on the **newer** protected progression:

- If \(h=0\), a nonzero solution requires \(A\) to be a rational square. Here \(4\mid W\) and \(Y\) is odd, so \(A\equiv5\pmod8\).
- If \(\ell=0\), a nonzero solution requires \(4453W^2+9Y^2\) to be a rational square. The progression has \((Y,W)\equiv(0,9)\pmod{47}\), giving the nonsquare residue \(15\).

For any actual solution, form \(P_i=U_iY+(S_i+iJ_i)W/2\). The rational Gaussian number \(P_1P_2/[L(3+2i)U_1]\) has norm \(C\). Gaussian gcd descent makes its coordinates integral, and a gcd with \(F_1\) splits it into the two coprime norms. At \(m=1\) the replay recovers \((-17199,1520)\) and \((-3117,-38482)\), with product \((112101923,657114078)\). That same index represents \(t+36\), so it fails the protected pattern. The older protected progression gives an exact negative control for the entire conic, since \(v_{23}(C)=1\) there.

The original 47 negative gates remain applicable on both unchanged progressions. The replay checks \(e=73\) on both. No GitHub writes were made.

```python
from math import gcd

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
R0=64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M0=183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440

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
F=[Y*Y+61*W*W,13*Y*Y+73*W*W]
C=F[0]*F[1]
A=13*Y*Y+9*W*W
assert Y*Y-29*W*W==1
assert 6344**2-57889*28**2==-570960*9
assert 13*C==(A+224*W*W)**2+A*(20*W)**2
assert A*(4453*W*W+9*Y*Y)-(224*W*Y)**2==9*C

L,l,h=4800066150525,1046981430,-393411204
j1,r1=divmod(28*l*Y+488*h*W,3)
j2,r2=divmod(6344*l*Y+28*4453*h*W,183)
assert r1==r2==0
U=L+l*W
assert L>0 and U>0
P=[]
for c,e,j,f in zip((1,13),(61,73),(j1,j2),F):
    s=-c*l*Y-e*h*W
    assert j*j==4*c*U*e*(L+h*Y)-s*s and s%2==j%2==0
    p=(c*U*Y+(s//2)*W,(j//2)*W)
    assert norm(p)==c*U*L*f
    P.append(p)
den=(3*L*U,2*L*U)
z=integral(mul(mul(*P),conj(den)),norm(den))
f=gg(z,(F[0],0))
g=div(z,f)
assert norm(f)==F[0] and norm(g)==F[1] and norm(z)==C
print(f,g,z)
assert 40500*W**4+1620*W*W+36==430672944**2+508808970**2

assert pell(R,16)[1]%4==0 and pell(M,16)==(1,0)
assert pell(R,47)==(0,9) and pell(M,47)==(1,0)
assert pow(4453*81%47,23,47)==46
q=23**2
assert pell(M0,q)==(1,0)
y,w=pell(R0,q)
assert ((y*y+61*w*w)*(13*y*y+73*w*w))%q==9*23
q=4259**2
for r,m in ((R0,M0),(R,M)):
    assert pell(m,q)==(1,0)
    w=pell(r,q)[1]
    assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
```
