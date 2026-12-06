# Prove a mixed-quartic genus-one route beyond constant-norm Pell

**Mixed linear-in-\(Z\) charts have a genus-one reduction, even when the constant-norm Pell method fails.** I verified a protected family
\[
D_{u,w}=50(Z+u)^2+2w^2,\qquad u>0,
\]
whose two parameters can grow with the target. Its Gaussian coordinates are primitive, it passes the four local square tests, and its mixed quartic is smooth. The genus-one bound gives an explicit exclusion at sufficiently late protected heights. It does not reach the first protected height.

### Exact boundary of the constant-norm method

For \(D=aZ^2+bZ+c\), put \(N=a(200+11a)\), \(H=100+11a\), and \(Q_0=Hc+18a-5000b^2/N\). Matching the top three coefficients of \(F=D(200Z^2+36+11D)-16\) gives
\[
F=\frac{(NZ^2+HbZ+Q_0)^2}{N}+R_1Z+R_0,
\]
where
\[
R_1=\frac{2b}{N}\left(1800a-10000c+\frac{5000Hb^2}{N}\right).
\]
For \(b\ne0\), completion to a quadratic square plus a **constant** is therefore possible exactly when
\[
c=\frac{9a}{50}+\frac{Hb^2}{2N}.
\]

For \(D_{u,w}\), the coefficients are \(a=50,\ b=100u,\ c=50u^2+2w^2\). The constant-remainder criterion would require
\[
6w^2-27=110u^2,
\]
which is impossible by parity. Thus every nonzero integer shift in this family genuinely leaves a linear norm remainder.

### Genus-one reduction and a height-dependent exclusion

More generally, if \(D=(az^2+bz+c)/d\) with integer coefficients and \(d>0\), the square test becomes
\[
(dC)^2=f(z),\qquad
f(z)=(az^2+bz+c)\bigl((200d+11a)z^2+11bz+36d+11c\bigr)-16d^2.
\]
This is an exact reduction for integer \(D,C\). If \(f\) has degree four and is squarefree, its smooth projective model has genus one. With \(H_f\) the maximum of \(1\) and the absolute coefficients of \(f\), the explicit integral-point bound over \(\mathbb Q\) gives
\[
\log Z\le16^{54272}H_f^{12800}
\]
for any integer solution at \(z=Z>1\). [Bérczes–Evertse–Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168)

For the protected family, use
\[
w_0=2552059,\qquad m=1276000,\qquad c_*=mw_0,\qquad
w=w_0^{\,1+448000r},\qquad u\in c_*\mathbb Z_{>0}.
\]
On \(k=K+6513005139480Tn\), the pair \(5(Z+u)\pm w\) is primitive, \(D\equiv2\bmod40\), and \(F/100\) has unit-square residues \(1,1,3,1\) modulo \(8,5,11,29\). The congruences follow from \(u\equiv0\bmod c_*\), \(w\equiv w_0\bmod m\), and \(\gcd(5Z,w_0)=1\).

**The whole family has good reduction at \(11\).** Its quartic reduces to \(z^4+5z^2+3\). The constant is nonzero and the discriminant of the quadratic in \(z^2\) is \(2\bmod11\), so all four roots are simple. The Pell polynomial \(250z^2+1\) has \(z^2=4\) at its roots modulo \(11\), where the quartic takes the nonzero value \(6\). Thus the branch sets are disjoint. The actual simultaneous Pell-and-square problem is a genus-three fiber product, since the degree-four cover of the \(z\)-line has six branch points of inertia two. The genus-one bound already suffices for exclusion.

For an explicit moving range, set
\[
V_Z=\frac1{1000}\left(\frac{\log Z}{16^{54272}}\right)^{1/51200}.
\]
Whenever \(0<u,w\le V_Z\), the coefficient bound
\(H_f<10^6(1+u+w)^4\) makes \(16^{54272}H_f^{12800}<\log Z\), excluding an integer square. Once \(V_Z\ge\max(c_*,w_0)\), this gives at least
\[
\left\lfloor\frac{V_Z}{c_*}\right\rfloor
\left(1+\left\lfloor
\frac{\log(V_Z/w_0)}{448000\log w_0}
\right\rfloor\right)
\]
distinct supported exclusions at each protected target. Distinct \(u\)'s separate the norms by more than the entire \(2w^2\) variation, since \(2V_Z^2<Z\) in this range. This is an effective growing class, with a very late onset.

### Exact control

I checked \(u=c_*=3256427284000\) at the finite exact Pell half-index \(6\). It has primitive coordinates, passes all four local tests, has nonzero linear remainder, and gives an exact nonsquare \(F\). That finite control is separate from the protected orbit and from the late-height bound. I also replayed all nine positive identities and 47 negative blocks and verified \(e73\). [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

```python
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R,M,K,T,pell = (s[x] for x in ("R","M","K","T","powring"))
w,m,J = 2552059,1276000,6513005139480
u = m*w
assert pell(2*M*T*J,u) == (1,0) and pow(w,448000,m) == 1

def check(z):
    x,y = 5*(z+u)+w, 5*(z+u)-w
    D = x*x+y*y
    F = D*(200*z*z+36+11*D)-16
    v,r = divmod(F,100)
    assert gcd(x,y) == 1 and D%40 == 2 and r == 0
    assert [v%p for p in (8,5,11,29)] == [1,1,3,1]
    return F

check(pell(2*(R+M*K),u)[1])
q = 4259**2
z = pell(2*(R+M*K),q)[1]
assert (2*(500*z**4+180*z*z)+73)%q == 4259*4017

e = 2*w*w
N,B,C = 37500,1300*e+1800,11*e*e+36*e-16
assert [v%11 for v in (N,B,C,B*B-4*N*C)] == [1,5,3,2]
assert (4**2+5*4+3)%11 == 6

y,z = 1,0
for _ in range(12):
    y,z = 39480499*y+250*2496966*z,2496966*y+39480499*z
assert y*y-250*z*z == 1
F = check(z)
a,b,c = 50,100*u,50*u*u+2*w*w
H,N = 100+11*a,a*(200+11*a)
Q0 = H*c+18*a-Q(5000*b*b,N)
R1 = 2*b*(Q(1800*a-10000*c,N)+Q(5000*H*b*b,N*N))
R0 = 11*c*c+36*c-16-Q0*Q0/N
assert R1 != 0 and F == (N*z*z+H*b*z+Q0)**2/N+R1*z+R0
assert isqrt(F)**2 != F
```

No tenth protected integer-coordinate positive was found. The mixed charts below the effective cutoff remain a separate finite-height problem.
