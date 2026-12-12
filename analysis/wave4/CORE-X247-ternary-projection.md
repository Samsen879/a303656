# CORE-X247 — Ternary projection on three physical residuals

This is a partial result for A303656. It gives a signature-changing step, a two-step infinite family, and a sharp obstruction for a class of algebraic integer linear forms. It does not settle the all-target question. The public base is `8f548b4f0b8222cc48808a6609aefc6d57b082e7` on wave4/integration. The P81 comparison is as supplied in the task. No P81 estimate is used. The equal-signature observation in [X53](core-x53-pair-product-obstruction.md) applies to the corrected lengths below. The new step uses an additive identity on the physical lengths.

Write \(N(u)=u\bar u\) and let \(I(R)\) be the product of the primes \(p=3\bmod4\) with odd valuation in the positive integer \(R\). Call these primes inert. The integer \(I(R)\) is our descent invariant, ordered numerically. Unique factorization in the Gaussian integers gives \(R=I(R)N(u)\) for some Gaussian integer \(u\). At an inert prime,
\(v_p(b^2+c^2)=2\min(v_p(b),v_p(c))\) for a nonzero sum, by division and reduction modulo \(p\). A positive integer equal to a sum of two rational squares is therefore an integral Gaussian norm.

## 1. A test on one rectangle

At a prescribed \(n\), take four distinct positive residuals
\[
 T=n-3^c-5^d,\quad P=3^c-3^e,\quad Q=5^d-5^f,\qquad
 A=T+P,\quad B=T+Q,\quad C=T+P+Q.
\]
All exponents are nonnegative. The signed gaps are even and nonzero. The identity \(T=A+B-C\) is essential. A zero residual anywhere already represents \(n\) and needs no step.

Choose coprime positive integers \(r,s\), a positive integer \(h\), and set
\[
 L=r^2+s^2,\quad a=A-s^2h,\quad b=B-r^2h,\quad
 F=P+Q-Lh,\quad M=C-Lh=T+F.
\]
Require \(a,b\ge0\) and \(M>0\). Define
\[
 \lambda=rs h-\frac{r^2P+s^2Q}{2rs},\qquad
 \delta=\frac{r^2P-s^2Q}{2rs}.
\]
The test is that \(\lambda\) is integral and
\[
             ab-\lambda^2=m^2\qquad(m\in\mathbb Z).
 \tag{1}
\]
This is an exact square test on corrected sources. It has no initial representation premise.

**Projection theorem.** The test is equivalent to the existence of a squarefree inert product \(\kappa\) (possibly 1) and \(u,v\in\mathbb Z[i]\) satisfying
\[
 A=\kappa N(u)+s^2h,\qquad
 B=\kappa N(v)+r^2h,\qquad
 C=\kappa N(su-rv)/L+Lh.                              \tag{2}
\]
It gives exactly
\[
 T=\kappa N(ru+sv)/L,\qquad
 \kappa= I(\gcd(a,b))=I(\gcd(T,M))=I(T)=I(M).
 \tag{3}
\]
The integer \(\kappa\) divides both \(\delta\) and \(F\). In particular, when \(\delta\ne0\), it suffices after (1) to check the valuations of \(T\) at the inert primes dividing \(\delta\). When \(\kappa<I(A)\) the move from \(A\) strictly decreases the invariant, and likewise for either other source. When \(\kappa=1\), (3) certifies a genuine norm. For a direct extraction, factor the Gaussian numerator \(ru+sv\) into factors of norms \(L\) and \(T/\kappa\) and retain the latter.

Here the two vectors are
\((\sqrt\kappa\,u,s\sqrt h)\) and \((\sqrt\kappa\,v,-r\sqrt h)\).
Apply the integer matrix with rows \((r,s),(s,-r)\) to them. Their new second coordinates are \(0,L\sqrt h\). The squared lengths of the output vectors are \(LT,LC\). All vector entries before normalization are algebraic integers. Equivalently, \(h=D t^2\) makes each input a ternary form \(\kappa(x^2+y^2)+D z^2\). The two rows cover every real orthogonal mixing up to signs and normalization that cancels two nonzero integer multiples of \(\sqrt D\) in one output. Indeed the cancelling row is forced by their reduced ratio, and the perpendicular row is then fixed up to scale. The claim concerns this common coordinate and plane, with arbitrary Gaussian input directions.

**Proof.** Expanding the two squared lengths gives
\[
   LT=r^2a+s^2b+2rs\lambda,\qquad
   LM=s^2a+r^2b-2rs\lambda.
\]
The transformed off-diagonal entry is
\((rs(a-b)+(s^2-r^2)\lambda)/L=\delta\).
The determinant of the Gram matrix is unchanged by the normalized orthogonal transformation, so
\[
                   ab-\lambda^2=TM-\delta^2.           \tag{4}
\]
Given (2), the first output length follows by addition, \(\lambda=\kappa\Re(\bar u v)\) and one can take \(m=\kappa\Im(\bar u v)\). Conversely (1) makes \(\delta^2\) integral, hence \(\delta\) integral. For \(ab>0\), the norm identity \(ab=N(\lambda+im)\) gives identical inert parity for \(a,b\). Their common product of odd-valuation inert primes is \(k=I(\gcd(a,b))\). At each prime dividing \(k\), both \(\lambda,m\) are divisible by that prime. Thus
\[
       N((\lambda+im)/k)=(a/k)(b/k)
\]
with both factors on the right integral norms. Split the Gaussian integer on the left as \(\bar u v\) with \(N(u)=a/k,\ N(v)=b/k\). Such splitting is always possible. At a split prime allocate the required total exponent from the two conjugate factors in any available proportions, at 2 use \(1+i\), and at an inert prime allocate half the required rational exponent. A unit can be included in the second factor. The same rule justifies the extraction in (3). If one of \(a,b\) vanishes, then \(\lambda=m=0\), take the corresponding vector zero and use \(k=I\) of the other entry. Both cannot vanish since \(T>0\). These choices give (2) with \(\kappa=k\). The identities for \(LT,LM\) give (3) since \(L\) is a norm and \(k\) is a squarefree inert product. Finally, every prime in \(k\) divides both \(T,M\), hence \(F\), and (4) forces it to divide \(\delta,m\). This proves the theorem.

The step can change the signature of the *physical* number because the source coordinates have different additive contributions. A Gaussian norm ratio between the physical source and output would preserve every inert parity. Equal signatures of the corrected entries alone would give no such physical transition without (1) and the third length.

## 2. Two strict steps with independent signatures in both triples

At \(n=10413\), take \(r=s=1\) twice. All the following numbers are at this one target.

| input shifts | \(T\) shift | \(P,Q\) | \(h\) | \(a,b\) | \(\lambda,m\) | \(M\) | \(\kappa\) |
|---|---:|---|---:|---|---|---:|---:|
| 32, 2, 28 | 6 | −26, 4 | 4159 | 6222, 6252 | 4170, 4638 | 2067 | 3 |
| 6, 4, 2 | 8 | 2, 4 | 5205 | 5202, 5204 | 5202, 102 | 1 |

The triples of actual residuals are \((10381,10411,10385)\) and \((10407,10409,10411)\). The corresponding inert products are \((10381,359,2077)\) and \((3,10409,359)\). Each triple has three nonempty, pairwise disjoint supports, so there is no nonempty subproduct with zero signature. Even the product of all three fails. The first output becomes the first source of the second step. The strict descent is
\[
  10381\ \longrightarrow\ 10407\ \longrightarrow\ 10405
  \quad\text{with } I\text{ values }10381>3>1.
\]
Witnesses \((u,v)\) are \((15+43i,-22+40i)\) and \((51+51i,50+52i)\). The final \((u+v)/(1+i)=102+i\) gives \(10413=102^2+1^2+3+5\).

**An infinite family.** Start with \(p=38,\ k=34\) on \(p^2-3k^2=-2024\). Multiply \(p+k\sqrt3\) repeatedly by \((2+\sqrt3)^j\) where \(j=62496\) gives the identity modulo \(90\cdot 7^2\cdot31^2\) in the quadratic ring. Such a \(j\) exists since this unit has inverse \(2-\sqrt3\) in the finite quotient. Both coordinates grow. Put \(x=3k,\ n=x^2+9\). Then \(x\) is even, \(3\mid x\), and
\[
 x^2+3=3(p^2+45^2).
\]
The first source triple is \((x^2-23,x^2+7,x^2-19)\), the second \((x^2+3,x^2+5,x^2+7)\). At \(x=102\) the valuations at 7 of \(x^2-23,x^2+5\) and at 31 of \(x^2-19\) are exactly one. These persist by the chosen modulus. Also \(x^2+7\equiv3\bmod4\) and is prime to 3, so its inert product exceeds 3. The first triple has disjoint inert supports since the pairwise differences are 30, 4 and 26, and no entry is divisible by 3. The second triple consists of pairwise coprime odd numbers. Its first entry has inert product exactly 3. Hence all three sources in each triple have invariant strictly larger than the output's, with independent signatures within each triple.

For explicit certificates keep the shifts in the table. In the first step set
\[
 Z=p+45i,\quad W=20+i(-5-20p)/45,\quad \kappa=3.
\]
The imaginary coordinate of \(W\) is an odd integer since \(p\equiv38\bmod90\). We have \(\Re(Z\bar W)=-5\), so \(\kappa\Re(Z\bar W)=-15=\delta\). For the second step take \(Z=x+i,\ W=-i,\ \kappa=1\), giving \(\delta=-1\). In either step set
\[
 u=(Z+W)/(1-i),\qquad v=(Z-W)/(1-i),\qquad
 h=(T+P+Q-\kappa N(W))/2 .
\]
Both \(Z,W\) have odd norm, giving integral Gaussian coordinates and integral \(h\). In the first step \(T=3N(Z)\) and \((5+20p)/45<p/2\) for \(p\ge38\), so \(h>0\). In the second \(T=x^2+1\) and \(h=(x^2+6)/2\). Expansion gives (2) and the stated outputs. This family demonstrates the two successive changes. Its known parametrization is not a proof that an arbitrary target has suitable heights.

## 3. A sharp obstruction with unrestricted integer slopes

Call \(F=\delta=0\) the degenerate case. Equivalently \(P=s^2h,\ Q=r^2h\), giving \(a=b=M=T\) and \(\lambda=0\). The square test is automatic and the gcd in (3) is \(T\) itself. In any realization \(v=\pm iu\), so this case already needs the desired corrected length as input to the linear forms.

**Counting theorem.** Allow every legal rectangle, arbitrary coprime \(r,s>0\), arbitrary \(\kappa\), and arbitrary choices depending on \(n\). For \(2\le n\le X\), the number of distinct targets passing a nondegenerate test with \(h\) in a given set \(\mathcal H\subset[1,X]\) of integers is
\[
                  O_\epsilon(|\mathcal H| X^\epsilon).
\]
Consequently, with \(h=Dt^2\), \(D\) squarefree and \(1\le D\le Y\le X\), there are \(O_\epsilon(\sqrt{XY}\,X^\epsilon)\) such targets. For any fixed \(\eta>0\), allowing \(D\le X^{1-\eta}\) still misses relative density one in every fixed infinite arithmetic progression. This bounds even successful intermediate moves with nontrivial output signature. A chain needing such a nondegenerate move at the same \(n\) obeys the same bound.

Indeed the integrality of \(\lambda\) gives
\[
                   r\mid Q,\qquad s\mid P
\]
by reducing its numerator modulo \(r,s\) and using coprimality. Thus there are only \(O_\epsilon(X^\epsilon)\) slopes per rectangle by the divisor bound, without any imposed coefficient cutoff. The number of rectangles is \(O((1+\log X)^4)\). Fix the rectangle, slope and \(h\), discarding choices with \(Lh>X\) or nonintegral \(\delta\). By (4)
\[
           (2T+F-2m)(2T+F+2m)=F^2+4\delta^2.
\]
The right side is positive by nondegeneracy and \(O(X^4)\) by the gap and divisor bounds. Each signed factor pair fixes \(T\), hence \(n\). Apply the divisor bound again and absorb the logarithms by taking smaller epsilons. If the corrected third length \(M=0\) is also allowed, it fixes \(T=-F\) directly and adds at most one value per choice. The bound in \(Y\) follows from \(\sum_{D\le Y}\sqrt{X/D}\le2\sqrt{XY}\).

**Sharp for \(D=3\).** Degeneracy would give a positive 5-power gap \(Q=3(rt)^2\). Removing its even valuation at 5 would yield \(5^j-1=3w^2\) for \(j>0\), impossible modulo 5. The following family attains \(\gg\sqrt X\) distinct targets through \(X\), with all three input signatures independent and the output trivial.

Take \(t\equiv20\bmod21,\ t\ge20,\ x=10t-11,\ n=x^2+404\), and use
\[
 (3^c,5^d,3^e,5^f)=(243,125,27,5),\quad
 (P,Q)=(216,120),\quad (r,s,h)=(4,3,3t^2).
\]
Then \(T=x^2+36,\ (A,B,C)=(x^2+252,x^2+156,x^2+372)\). Set
\[
 u=(8t-7)+(18-3t)i,\qquad v=(6t-9)+(4t-14)i.
\]
Directly
\[
 (4u+3v)/5=x+6i,\quad (3u-4v)/5=3+(22-5t)i,
\]
and \(A=N(u)+27t^2,\ B=N(v)+48t^2,\ C=9+(22-5t)^2+75t^2\). Thus (2) holds with \(\kappa=1\) and \(\delta=99\). The output is \(n=x^2+6^2+3^5+5^3\).

Since \(21\mid x\), \(v_7(A)=1\), and \(7\nmid BC\). Both \(B,C\) have 3-valuation one and are \(1\bmod4\), so each has another inert prime of odd valuation. These latter witnesses are private in the triple since the differences are 96, 120 and 216, with 3 the only inert prime among their prime factors. This proves independence. At \(t=20\), \(n=36125,\ \gcd(T,M)=9\), illustrating why the parity of the gcd matters even when it is not one.

**Different squarefree parts.** There is also a small bound if the two cancelled real coordinates are \(\sqrt H,-\sqrt J\) for arbitrary positive integers with \(HJ\) nonsquare. Consider even just the necessary length equations
\[
 A=\kappa N(u)+H,\quad B=\kappa N(v)+J,\quad
 (H+J)T=\kappa N(\sqrt J\,u+\sqrt H\,v).
\]
Rationality forces \(\Re(u\bar v)=0\). Consequently \(JP+HQ=2HJ\), or
\[
                   (2H-P)(2J-Q)=PQ.
\]
This leaves \(O_\epsilon(X^\epsilon)\) possible pairs for each rectangle. Orthogonality gives \((T+P-H)(T+Q-J)=b_0^2\) for an integer \(b_0\), by the squared determinant. With \(E=P-H,\ G=Q-J\) we have \(JE+HG=0\). Unless \(E=G=0\), the factorization
\[
  (2T+E+G-2b_0)(2T+E+G+2b_0)=(E-G)^2>0
\]
leaves \(O_\epsilon(X^\epsilon)\) possibilities in total after summation and adjustment of epsilons. When \(E=G=0\), both corrected lengths already equal \(T\). No inference from a norm over an irrational extension to a Gaussian norm is required in this bound.

## 4. What unrestricted height buys at a fixed target

For any fixed slope first require \(\delta\) and \((r^2P+s^2Q)/(2rs)\) integral. By (4) the exact test with free \(h\) is the existence of an integer \(m\) with
\[
  m^2+\delta^2\equiv TC\pmod{LT},\qquad 0<m^2+\delta^2<TC .
\]
In fact set \(M=(m^2+\delta^2)/T,\ h=(C-M)/L\). The transformed Gram matrix with diagonal \(T,M\) and off-diagonal \(\delta\) is positive semidefinite, so its orthogonal inverse has \(a,b\ge0\). This states the physical size constraint even for signed gaps.

For \(r=s=1\), positive distinct gaps \(P,Q\), and \(\delta^2<T(P+Q)\), define
\[
  B_*(T)=2^{\lceil v_2(T)/2\rceil}
       \prod_{p\mid T,\ p\equiv3\bmod4} p^{\lceil v_p(T)/2\rceil}.
\]
Then some positive integral \(h\) passes (1) **if and only if** \(B_*(T)\mid\delta=(P-Q)/2\). The output can still have nontrivial signature. It is terminal precisely when all inert valuations at primes dividing \(\delta\) are even, given the successful test.

Indeed \(M\equiv T\bmod2\), so one needs
\[
                 m^2+\delta^2\equiv T^2\pmod{2T}.        \tag{5}
\]
At each odd inert prime dividing \(T\) the criterion follows from the minimum valuation formula. At an odd split prime one can choose \(m\) to be \(\delta\) times a square root of \(-1\) modulo the full prime power. Such a root exists modulo the prime and lifts since its doubled value is a unit. At 2 write \(e=v_2(T)\). For \(e=0\) choose parity opposite to \(\delta\). For \(e>0\), (5) requires \(2^{e+1}\mid m^2+\delta^2\). Since the valuation is twice the smaller valuation or one more when both are equal, this requires \(2^{\lceil e/2\rceil}\mid\delta\), and then \(m\equiv\delta\bmod 2^{e+1}\) works locally. CRT now gives \(|m|\le T\). Set
\[
 M=(m^2+\delta^2)/T,\qquad h=(T+P+Q-M)/2 .
\]
Then \(0<M\le T+\delta^2/T<T+P+Q\), so \(h\) is a positive integer. The corrected lengths \((T+M)/2\pm\delta\) are nonnegative since \(TM\ge\delta^2\). Equation (4) proves (1). In particular, on this part of the menu, the exact square test plus the check on the primes of \(\delta\) is sufficient. No partial sieve conclusion is used.

**A supply of actual rectangles.** Suppose \(3^c+5^d\le n/2\) and \(\min(c,d)\ge 5 B_*(T)\). Put \(b_*=B_*(T)\), \(l=\varphi(2b_*)\le 2b_*\). Take \(f=d-l\) and choose \(e\) from \(c-l,c-2l\) to avoid \(P=Q\). Both gaps are divisible by \(2b_*\). Indeed 5 is a unit modulo \(2b_*\), and for 3 one applies Euler's theorem off the 3-part and uses \(e\ge b_*\ge v_3(2b_*)\) on that part. Also \(0<P+Q<T\) gives the size inequality. Thus a physical test exists for every such \(T\), regardless of its signature. This is a conditional construction of inputs for a given output, with no assertion that the output reduces a source invariant.

**Missing inference.** For an arbitrary prescribed target with no zero, one would need to force a physical test with smaller \(I\) from a least positive-menu invariant greater than one, or force a terminal test directly. In the last criterion this means finding a legal rectangle satisfying (5), the size inequality and the residual parity check at the primes of \(\delta\), or supplying a different move where this choice fails. The criterion alone does not force the needed divisibility. In particular, on odd \(T\) with \(|\delta|=1\) it already requires absence of every inert divisor of \(T\). The two families above are represented targets, never full-menu counterexamples.

## 5. Exact replay

Run the single Python 3 block below as written, with assertions enabled. It checks the physical shifts, factors the small residuals by trial division, and verifies the linear forms separately from the Gram test. The last checks compare (5) with a finite search over its exact residue classes at five specified residuals. The asymptotic results are proved above.

```python
from math import gcd

# Check the Pell multiplier without constructing a large target.
modulus = 90*7**2*31**2
def mul(a,b):
    u,v = a
    w,z = b
    return ((u*w+3*v*z) % modulus, (u*z+v*w) % modulus)
y, z, j = (1,0), (2,1), 62496
while j:
    if j % 2:
        y = mul(y,z)
    z = mul(z,z)
    j //= 2
assert y == (1,0) and 38**2-3*34**2 == -2024

def inert(n, ceiling=False):
    assert n > 0
    ans, p = 1, 2
    while p <= n:
        if p*p > n:
            p = n
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if ceiling and (p == 2 or p % 4 == 3):
            ans *= p**((e+1)//2)
        elif not ceiling and p % 4 == 3 and e % 2:
            ans *= p
        p += 1
    return ans

def norm(v):
    return v[0]**2 + v[1]**2

def mix(x, u, y, v):
    return tuple(x*i+y*j for i, j in zip(u, v))

def check(n, exps, r, s, h, u, v, want):
    c, d, e, f = exps
    T, A, B, C = [n-3**i-5**j for i,j in ((c,d),(e,d),(c,f),(e,f))]
    assert min(T,A,B,C) > 0 and len({T,A,B,C}) == 4
    P, Q, L = A-T, B-T, r*r+s*s
    assert A+B == C+T and gcd(r,s) == 1 and Q % r == P % s == 0
    a, b, M = A-s*s*h, B-r*r*h, C-L*h
    k = inert(gcd(a,b))
    assert min(a,b,M,h) > 0 and k == inert(gcd(T,M)) == inert(T)
    assert (a,b) == (k*norm(u),k*norm(v))
    assert L*M == k*norm(mix(s,u,-r,v))
    assert L*T == k*norm(mix(r,u,s,v))
    lam = k*(u[0]*v[0]+u[1]*v[1])
    m = abs(k*(u[0]*v[1]-u[1]*v[0]))
    delta, rem = divmod(r*r*P-s*s*Q,2*r*s)
    assert rem == 0 and delta % k == (M-T) % k == 0
    assert 2*r*s*lam == 2*r*r*s*s*h-r*r*P-s*s*Q
    assert a*b-lam**2 == m**2 == T*M-delta**2
    assert (T,lam,m,M,k) == want
    ia, ib, ic = map(inert,(A,B,C))
    assert min(ia,ib,ic) > k
    assert all(i//gcd(i,j) > 1 for i,j in ((ia,ib*ic),(ib,ia*ic),(ic,ia*ib)))
    print((ia,ib,ic), '->', T, 'kernel', k)

check(10413,(0,1,3,0),1,1,4159,(15,43),(-22,40),(10407,4170,4638,2067,3))
check(10413,(1,1,0,0),1,1,5205,(51,51),(50,52),(10405,5202,102,1,1))
check(36125,(5,3,3,1),4,3,1200,(153,-42),(111,66),(35757,14211,14760,6093,1))

for T,P,Q in [(10,8,4),(8,8,4),(21,8,4),(25,2,4),(9,2,20)]:
    delta = (P-Q)//2
    assert delta**2 < T*(P+Q)
    roots = [m for m in range(-T,T) if (m*m+delta**2-T*T) % (2*T) == 0]
    assert bool(roots) == (delta % inert(T,True) == 0)
    for m in roots:
        M = (m*m+delta**2)//T
        h = (T+P+Q-M)//2
        assert h > 0 and M == T+P+Q-2*h
        assert (T+P-h)*(T+Q-h)-(h-(P+Q)//2)**2 == m*m
print("five congruence checks passed")
```

Expected output

```text
(10381, 359, 2077) -> 10407 kernel 3
(3, 10409, 359) -> 10405 kernel 1
(3997, 35877, 681) -> 35757 kernel 1
five congruence checks passed
```
