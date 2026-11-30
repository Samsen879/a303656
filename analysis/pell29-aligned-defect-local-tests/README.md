# Exact 2-adic and 47-adic tests for the aligned Pell defect ratio

Follows [#829](https://github.com/Samsen879/a303656/pull/829). The 47-adic density describes fixed ratios in the named two lifted disks on the newer progression. It is not a probability of integer representability and does not cover index-dependent choices of ratio. The explicit exclusions and matched local controls are independently reproducible.

**The fixed-multiplier conic excludes two infinite families of nonzero defect ratios on the newer protected Pell-29 progression.** The result gives an exact square test at \(2\) and \(47\), including all index lifts at \(47\). It leaves the unrestricted \(+13\) question open.

For \(\ell h\ne0\), put \(r=h/\ell\). The conic requires the following rational number to be a square:
\[
Q_k(r)=13Y^2+9W^2+448WYr+(4453W^2+9Y^2)r^2,
\qquad m=R+Mk.
\]

### Two exact local tests

**At \(2\)**, \(Q_k(r)\) is a square in \(\mathbb Q_2\) exactly when
\[
v_2(r)=1\quad\text{or}\quad v_2(r)\le-2.
\]
Indeed \(Y\) is odd and \(16\mid W\) throughout the progression. After removing the smaller square power of two from the homogeneous form in \(\ell,h\), its two diagonal coefficients are \(5,1\bmod8\), and the cross term vanishes modulo \(8\). Equal valuations give residue \(6\), hence odd valuation. Comparing the two unequal valuations gives the stated criterion by the square-unit test. In particular, this excludes the **moving** family \(r=\eta W/Y\) whenever \(\eta\ne0\) and \(v_2(\eta)\ge-2\), even if \(\eta\) varies with \(k\).

**At \(47\)**, the initial and step residues give \(Y\equiv0,\ W\equiv9\bmod47\). For \(47\)-integral \(r\), the first test is the square character of \(9+4453r^2\). Its two roots \(6,-6\bmod47\) lift respectively to \(1886,1028\bmod47^2\), independently of the index. Thus every ratio in either first-level root disk **outside its named lift** gives valuation one at every index. This excludes infinite families that can still pass the dyadic test, including \(r=6\) and \(r=-6\). Ratios with \(v_{47}(r)<0\) also fail, since \(4453\) is a nonsquare unit modulo \(47\).

For a **fixed** rational \(r\) in either lifted disk, the \(47\)-adic square survivors have natural density \(47/96\). To see the exact index dependence, the progression step has imaginary coefficient of valuation two. The Pell addition formulas give, for a nonzero index difference \(j\),
\[
v_{47}(Y(k+j)-Y(k))=2+v_{47}(j),\qquad
v_{47}(W(k+j)-W(k))=3+v_{47}(j).
\]
Here \(W(k)\) is a unit and \(v_{47}(Y(k))=1\). On the root disks the \(Y\)-derivative of \(Q_k(r)\) is the unit \(448Wr\bmod47\). Consequently \(Q_k(r)/47^2\) preserves the valuation of every index difference and permutes the index residues at every finite depth. Summing the proportions with even valuation and square leading unit gives \(47/96\). The unresolved root class has proportion \(47^{-j}\) at depth \(j\), so the finite counts prove the natural density.

The exact matched control is \(r=1886\). It passes at \(2\) for every index. On the **same protected progression**, \(Q_0(r)/47^2\equiv21\) is a square unit, whereas \(Q_2(r)/47^2\equiv15\) is a nonsquare unit. The first control verifies two local tests. It leaves the rational conic point and integer Gaussian coordinates unproved.

The recovery map is unchanged. An actual conic solution with \(L>0\) and \(U_1=L+\ell W>0\) gives the two scalar squares and \(U_2=13U_1\). Forming \(P_i=U_iY+(S_i+iJ_i)W/2\) gives the rational Gaussian norm certificate \(P_1P_2/[L(3+2i)U_1]\). Gaussian gcd descent would recover integer coordinates and split the two coprime factors. The progression itself was never changed, so the original 47 negative gates still apply. The replay checks the exact \(e=73\) residue. No GitHub writes were made.

```python
from fractions import Fraction

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def pell(n,q):
    def mul(a,b):
        y,w=a
        u,z=b
        return (y*u+29*w*z)%q,(y*z+w*u)%q
    a,g=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def f(y,w,r):
    return 13*y*y+9*w*w+448*w*y*r+(4453*w*w+9*y*y)*r*r

def character(a,p):
    return pow(a%p,(p-1)//2,p)

assert pell(R,16)==pell(M,16)==(1,0)
assert [(5+2**(2*j))%8 for j in (0,1,2)]==[6,1,5]
assert [(1+5*2**(2*j))%8 for j in (1,2)]==[5,1]

p=47
assert pell(R,p**3)==(8789,54764)
assert pell(M,p**3)==(1,16*p*p)
assert 8789%p==0 and 8789%p**2
assert character(4453,p)==p-1
assert [r for r in range(p) if f(0,9,r)%p==0]==[6,41]
y,w=pell(R,p*p)
assert [r for r in range(p*p) if f(y,w,r)%(p*p)==0]==[1028,1886]
for r,res in ((6,1786),(-6,564)):
    assert r%4==2 and f(y,w,r)%(p*p)==res and res%p==0

r=1886
assert r%4==2
assert (448*9*r)%p!=0 and (2*4453*81*r)%p!=0
for k,unit,chi in ((0,21,1),(2,15,46)):
    y,w=pell(R+M*k,p**3)
    assert f(y,w,r)%p**3==unit*p*p and character(unit,p)==chi
assert Fraction(p-1,2*p)/(1-Fraction(1,p*p))==Fraction(47,96)

q=4259**2
assert pell(M,q)==(1,0)
w=pell(R,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
print("47^2 roots 1028, 1886; 1886 passes at k=0 and fails at k=2")
```
