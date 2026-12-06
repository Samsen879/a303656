# Minimal all-depth norm-squareclass lemma for the original B+ equation

## Statement

Let
\[
H=\mathbf Q(s),\quad s^2=-11,\quad
\alpha=-178+40s,\quad A=\alpha+2,\quad B=\alpha-2.
\]
Suppose
\[
\theta=11t^2\ne0,\quad t\in H,\qquad
c=\frac{\alpha}{2}-\frac{A\theta+B/\theta}{4}\in\mathbf Q.
\]
Define the **positive** rational norm root
\[
m=\sqrt{N_{H/\mathbf Q}(\theta)}=11N_{H/\mathbf Q}(t)>0.
\]
Then
\[
\boxed{m\in\mathbf Q_{>0}^{\,2}\ \cup\ 11\mathbf Q_{>0}^{\,2}.}
\]

There is no denominator or height bound on \(c,t,\theta\). The proof uses neither a finite prime panel, the earlier dyadic/split-3/split-23 gates, nor a class-number calculation.

## Valuation conventions

At every prime above a rational \(p\ne11\),
\(k=v_{\mathfrak p}(\theta)\) is even, since 11 is a local unit and \(\theta=11t^2\).

* At an inert prime, \(v_p(m)=k\).
* At a split prime with valuations \(k_1,k_2\),
  \(v_p(m)=(k_1+k_2)/2\).
* At the ramified prime above 11,
  \(v_{11}(m)=v_s(\theta)/2\); its parity is not restricted here.

The prime 2 is inert, so its norm parity is already even. No dyadic Laurent analysis is needed for this lemma.

The coefficient norms are
\[
NA=2^6\cdot3\cdot11\cdot23,\qquad NB=2^4\cdot5^5.
\]
Thus the only special split primes are 3, 5, and 23. At 3 and 23 the valuations of \(A\) are \((1,0)\), while \(B\) is a unit at both primes. At 5, \(A\) is a unit and the valuations of \(B\) are \((1,4)\), as follows from
\[
B=4\pi^4\bar\pi,\qquad \pi=(3+s)/2,\qquad N\pi=5.
\]

## Good split primes

Here \(A,B,4\) are units, and \(\alpha/2\) is integral. If \(c\) is integral, either pole of \(\theta\) would produce a unique negative valuation, so \(k_1=k_2=0\).

If \(v_p(c)=-n<0\), then at each prime one of the two original terms is uniquely dominant and \(|k_i|=n\). Since both \(k_i\) are even, \(n\) is even. The possibilities for \(v_p(m)\) are \(-n,0,n\), all even.

## Split primes 3 and 23

Label the active prime by \(v(A)=1\), and the other by \(v(A)=0\).

If \(c\) is integral, the active prime requires \(-1\le k_1\le0\), hence \(k_1=0\) by evenness. At the other prime \(k_2=0\).

If \(v_p(c)=-n<0\), the unit-coefficient prime gives \(k_2=\pm n\), so \(n\) is even. At the active prime:

* \(k_1<0\) would give \(1+k_1=-n\), hence \(k_1=-n-1\), odd and impossible.
* Therefore \(k_1=n>0\).

Consequently \(v_p(m)=0\) or \(n\), again even. This argument does not need to exclude integral \(c\) at 3 or poles at 23.

## Split prime 5: the sole exceptional residue check

At the low-depth prime \(v(B)=1\), integral \(c\) requires \(k_1=0\). At the high-depth prime \(v(B)=4\), integral \(c\) allows only
\[
k_2\in\{0,2,4\}.
\]
The middle possibility \(k_2=2\) must be removed.

At both places,
\[
\alpha/2\equiv1\pmod5,\qquad A/4\equiv1\pmod5.
\]
At the low-depth place, \(\theta=11t^2\) is a unit square modulo 5, so
\[
c\equiv1-\theta\in\{0,2\}\pmod5.
\]
At the high-depth place with \(k_2=2\), both nonconstant terms have positive depth two, and therefore \(c\equiv1\pmod5\). This contradicts the same rational \(c\).

Thus for integral \(c\), one may conservatively retain \(k_2=0\) or 4, giving \(v_5(m)=0\) or 2. **The high-depth \(k_2=4\) branch is not dropped:** it is harmless for the parity conclusion, whether or not a stronger gate later excludes it.

For a pole \(v_5(c)=-n<0\), the high-depth place has
\(k_2=-n\) or \(k_2=4+n\), so \(n\) is even. At the low-depth place, a positive \(k_1\) would give \(k_1=1+n\), odd and impossible. Hence \(k_1=-n\). The possible norm valuations are
\[
v_5(m)=-n\quad\text{or}\quad2,
\]
both even. This handles every pole depth, not a finite range.

## Conclusion and units

Every rational prime other than 11 has even valuation in \(m\). As \(m>0\), its rational unit sign is \(+1\). Unique factorization of positive rational numbers therefore gives \(m=11^\epsilon q^2\), with \(\epsilon\in\{0,1\}\) and \(q>0\) rational. Negative 11-adic valuations are allowed in this statement and are absorbed in \(q\).

No unexplained field unit is suppressed: the assertion is about the positive rational number \(11N(t)\). The original signed descended root \(V\) and the original quartic sign \(w=\pm\sqrt{\cdots}\) are not identified with \(m\) and are not discarded.

## Exact replay

    python3 -I -B norm_class_lemma.py

The replay checks the coefficient factorization, residue-field constants and the sole finite exceptional check at 5. The all-depth valuation proof above supplies the infinite quantifiers.

