# Exact primitive-menu max–min and a stronger moving-label lower bound

For \(k\ge5,c\ge1,d\ge0\), take adjacent actual labels \(3^c+5^d,3^{c+1}+5^{d+1}\), orient the difference \(D\) so that \(D\equiv6\bmod16\), and put \(Q=27\,2^k,\ r=\lceil k/2\rceil,\ h=r+1,\ m=2^h\). A menu must serve every joint local class; serving a class here means producing an actual target in that class, not every prescribed integer in it.

For each allowed binary type \(T\) and each of the four mod-9 conditions \(E\) below, let \(M_{T,E}\) be the least norm \(A=u^2+v^2\) with \(\gcd(u,v)=1\), both odd, \(H=(A+D)/2\) of type \(T\), and \(A\bmod9\in E\). The optimal squared maximum norm is \(F_k(D)=\max_{T,E}M_{T,E}\) and the minimum menu size is \(4(r-1)\). Let \(Z_h\) be the maximum, over \(a\bmod9m\) with \(a\equiv10\bmod16\) and \(3\nmid a\), of the least primitive norm congruent to \(a\). Then \(\max_{\mathrm{actual}} F_k(D)=\max(386,Z_h)\), equal to \(Z_h\) for \(k\ge7\). The elementary construction below gives a moving-label length lower bound \(\Omega(Q^{1/4}\sqrt{\log Q})\) in the real common-target window. It does not improve the lower bound for a single globally fixed label pair.

## Exact menu and finite exceptions

Set \(r=\lceil k/2\rceil\), \(h=r+1\), \(m=2^h\), and \(Q=27\,2^k\). For the oriented adjacent difference \(D\), one has \(D\equiv6\pmod{16}\) and \(3\nmid D\) when \(c\ge1\). For a primitive displacement \(s=(u,v)\), write \(A=u^2+v^2\) and \(H=(A+D)/2\). Both coordinates must be odd. A public class \(B=N-L_*\pmod Q\) is served exactly when \(AB-H^2\) is square modulo \(2^{k+1}\) and modulo \(27\). The extra binary bit is necessary because \(v_2(A)=1\). For sufficiency, use a square root \(w\) to recover the two coordinates with numerators \(uH-vw,vH+uw\) and denominator \(A\). The numerators are even at \(2\), and \(A\) is a unit at \(3\). A Bézout vector for \(s\) then lets CRT combine the two local line parameters into an integer point. [Public displacement-menu setup, #96](https://github.com/Samsen879/a303656/pull/96)

The binary types are \(v_2(H)=j\) for \(2\le j<r\) and \(v_2(H)\ge r\). They are individually forced by \(B=2^{2j}\) and \(B=0\). For sufficiency, \(B=10\bmod16\) accepts every type. An even nonzero valuation \(2j\ge4\) accepts type \(j\). For an odd valuation \(2j+1\ge3\), put \(n=k-2j-1\). When \(n\le2\) the infinite type works. When \(n=3\), type \(r-1\) leaves normalized determinant \(0\) or \(4\bmod8\), both finite squares. When \(n\ge4\), the infinite type and type \(j+2\) toggle the normalized unit between \(1\) and \(5\bmod8\), so one works.

At \(3\), the nine classes with \(B\equiv-D\bmod3\) accept either unit \(A\bmod3\). For \(B=9b\bmod27\), one needs \(A=-D\bmod3\), after which the normalized square test is
\[
4Ab-\bigl((A+D)/3\bigr)^2\in\{0,1\}\pmod3.
\]
The three values of \(b\) force or accept the two sets \(\{-D\}\) and \(\{-D\pm3\}\bmod9\). Applying the same test after swapping the labels gives \(\{D\}\) and \(\{D\pm3\}\). Pairing the forcing classes by CRT gives \(4(r-1)\) mandatory disjoint cells. Taking a least-norm point in each cell covers every public class. This proves both the max–min formula and the exact menu cardinality.

The joint zero class requires \(A=-D\bmod9m\). Every admissible address \(a=10\bmod16,\ 3\nmid a\) is realized as \(-D\) by actual even \(c\): choose \(d\bmod6\) for the mod-\(9\) condition, then solve
\[
9^{c/2}=-a/2-2\cdot5^d\pmod{2^{h-1}}.
\]
The right side is \(1\bmod8\), and \(9\) generates that subgroup by \(v_2(9^{2^t}-1)=3+t\). Every cell except \(j=2\) contains a full address of this form. The six \(j=2\) addresses modulo \(144\) have minima \(2,34,50,82,386,130\). The actual label \((c,d)=(2,2)\) forces \(386\) in one cell. Hence
\[
\max_{\rm actual}F_k(D)=\max(386,Z_h).
\]
The exact values \(Z_4=122\) and \(Z_5=554\), together with monotonicity under refinement, give the asserted endpoint \(k=7\). At that endpoint, the actual difference \(D=118\) has fixed-label bottleneck \(442\), zero-class minimum \(170\), and global maximum \(554\). The \(c\ge1\) hypothesis matters. At \(c=0,d=4\), the two labels \(626,3128\) share \(N=88826\), but both residuals are divisible by \(3\), forcing both coordinates in every representation to be divisible by \(3\).

### Elementary moving-label obstruction

For \(h\ge8\), put \(J=\lfloor h/8\rfloor\) and \(E=\operatorname{lcm}(3,7,\ldots,4J-1)\). The elementary bound \(\operatorname{lcm}(1,\ldots,M)\le4^{M-1}\) gives \(16E\le m\). One proof is to divide the LCM at \(M\) by the LCM at \(\lceil M/2\rceil\). The quotient divides the central binomial coefficient by the prime-power valuation formula. For odd \(M\) the two equal central coefficients bound either one by \(2^{M-1}\), which makes the induction work at both parities.

Choose \(0<a<16E\) with \(a=10\bmod16\) and \(a=3m/4\bmod E\). For each \(0\le j<J\), the number \(4j+3\) has a prime divisor \(p\equiv3\bmod4\), and
\[
a+jm\equiv(m/4)(4j+3)\pmod p.
\]
Such a prime dividing a two-square norm divides both coordinates. Thus these \(J\) terms cannot be primitive norms. Choose any unit refinement modulo \(9\) and realize it by the actual-label argument above. For every \(k\ge13\) this produces actual labels whose joint zero class needs \(A>m\lfloor h/8\rfloor\). Taking square roots gives the claimed lower bound. The argument permits the labels to move with \(k\) and only excludes primitive norms in the first \(J\) terms.

The original height windows can also be kept. For each fixed \(k\), take \(d\) arbitrarily large in its chosen class modulo \(6\), and choose the required even \(c\) within \([0.45d,0.55d]\) using its fixed binary period. Fix a primitive point in the chosen address. With \(X=5^{2d+2}\), the line minimum divided by \(X\) tends to \(4/(25A)\le2/25\). The subline with parameter step \(Q\) stays in the joint zero class and has fixed spatial step for this \(k\), so its first point above \(X\) lies below \(2X\) for all sufficiently large \(d\). Both original \(3\)- and \(5\)-height windows hold by the strict exponent inequalities. This produces actual common targets, with no prescribed-target conclusion.


### Native and exhaustive finite controls

```python
from math import gcd, isqrt

P = sorted({u*u+v*v for u in range(1, 24, 2) for v in range(1, u+1, 2)
            if gcd(u,v)==1 and u*u+v*v<=554})
mn = lambda q,a: next(A for A in P if A%q==a%q)
assert [mn(144,a) for a in (2,34,50,82,98,130)] == [2,34,50,82,386,130]

def F(k,D):
    r = (k+1)//2
    E = [(a%9,) for a in (-D,D)] + [((a-3)%9,(a+3)%9) for a in (-D,D)]
    T = [(1<<(j+1),1<<(j+2)) for j in range(2,r)] + [(0,1<<(r+1))]
    return max(next(A for A in P if (A+D)%q==b and A%9 in e)
               for b,q in T for e in E)

for k,z,w in [(5,122,386),(6,122,386),(7,554,554),(8,554,554)]:
    m = 1 << ((k+1)//2+1)
    a = {x for x in range(10,9*m,16) if x%3}
    ds = {(2*pow(3,c,9*m)+4*pow(5,d,9*m))%(9*m)
          for c in range(2,m//8+1,2) for d in range(6)}
    assert {(-D)%(9*m) for D in ds} == a
    assert max(mn(9*m,x) for x in a)==z and max(F(k,D) for D in ds)==w
assert F(7,118)==442 and mn(288,-118)==170

# h=8, m=256. The first blocked term is 42; the next is 3^2+17^2.
c,d,Q,A = 32,53,27*2**13,298
assert 42%3==0 and mn(256,42)==A==3**2+17**2
L,U = 3**c+5**d,3**(c+1)+5**(d+1)
assert (A+U-L)%(9*256)==0
H,X = (A+U-L)//2,5**(2*d+2)
t = (isqrt(A*(X-L)-H*H)+105*H)//(A*Q)+1
x,y = 6*H-17*Q*t,-H+3*Q*t
N = L+x*x+y*y
assert N==U+(x-3)**2+(y-17)**2 and (N-L)%Q==0 and X<N<2*X
for e,f in ((c,d),(c+1,d+1)):
    assert 3**(4*e)<=X<=3**(8*e) and 5**(2*f)<=X<=5**(3*f)
```
