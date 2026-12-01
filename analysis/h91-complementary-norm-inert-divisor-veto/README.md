# The complementary norm tests common inert divisibility

**The complementary norm excludes an infinite family that passes the previous square sieve, even though its complementary norm is itself a perfect square.** It also eliminates two of the five previous candidates below \(300\). I corrected the height bound using the literal \(Z_2\) and replayed the pinned nine positives, 47 negatives, and exact \(e=73\) gate. No tenth witness was found.

### The complementary norm must have the right common divisors

Keep the frozen progression \(t=957018684+3030034285770047j\), \(j\ge0\), and write
\[
C=50Z^2+9,\qquad W=DU,\qquad D=1439^2\cdot2017.
\]
A centered root \(r^2=11+hU\) gives the exact identity
\[
C^2+4r^2=U K,\qquad K=25D+4h.
\]
Since \(25W=C^2+44\) and \(C\) is odd and prime to \(11\) on this orbit, \(\gcd(C,U)=1\). Put \(g=\gcd(C,r)\). Then \(g^2\mid K\), and the primitive Gaussian integer \((C+2ri)/g\) has odd norm \(UK/g^2\). Every prime in this primitive norm is split. In particular, for each \(p\equiv3\pmod4\),
\[
v_p(K)=2v_p(g)\le 2v_p(C).
\]
Thus the inert part of \(K\) must be a square **whose square root divides \(C\)**. Being a sum of two squares alone misses this condition.

This also restricts which inert primes can appear. For \(p\ne3,11\), if an inert prime divides \(K\), then it divides \(C\). The two identities \(C=9+2(5Z)^2\) and \(5C=X^2+44\) give \((-2/p)=(-11/p)=1\). Together with \(p\equiv3\pmod4\), they restrict such primes to \(p\bmod88\in\{3,27,59,67,75\}\). At \(3\), the frozen divisibility \(27\mid Z\) gives \(v_3(C)=2\), so \(v_3(K)\in\{0,2,4\}\). At \(11\), \(C\equiv9\pmod{11}\) gives \(11\nmid K\).

### An exact represented family excluded at every frozen height

Take
\[
\begin{aligned}
v&=305222152339849221+642008767121326080\,m,\quad m\ge0,\\
h&=\frac{121v^2-25D}{4}.
\end{aligned}
\]
Every member has \(K=(11v)^2\), passes all four previous square tests, and satisfies \(hD\equiv3\pmod5\). Thus the previous square-leading exclusion does not apply. The square tests follow from
\[
v\equiv5,9,1,1,1
\quad\text{modulo}\quad
2^{18},3^6,7^4,23^4,5
\]
respectively. The complementary-norm condition excludes every member because \(11\mid K\) and \(11\nmid C\). The first member is inside the centered multiplier bound throughout the progression. Each fixed member enters that bound at sufficiently large frozen height.

For smaller controls, the previous sieve admitted \(h=142\) and \(262\):

- At \(h=142\), \(K=110407^2+303688^2\) and \(v_{11}(K)=2\). This is a represented norm with forbidden common divisibility.
- At \(h=262\), \(K=17\cdot46727\cdot131447\), with \(46727\equiv3\pmod4\) a prime of valuation one.

The corrected height comparison is
\[
Z_2=2X_1Z_1=197162927332068,\qquad
50Z_1^2+9<275D^2<50Z_2^2+9.
\]
All the frozen indices here exceed \(2\), so the previous square-leading exclusion still holds.

### Offline replay

The auxiliary positive at \(Z=22\), with \(D=1233,\ U=19013,\ h=2390,\ r=6741\), verifies the new factorization directly:
\[
24209+13482i=(97+98i)(193-56i).
\]
The factors have norms \(U\) and \(K\), respectively. The original pair \((348,-10821)\) has norm \(5W\). The replay also checks the literal frozen negative at \(t=205\).


Run `python3 -I -B verify.py`. This standalone replay reconstructs the frozen arithmetic from the literal Pell constants without executing archived code. The family passes the earlier square sieve in #2078 and even has a square complement, but cannot supply the required Gaussian product because the inert square factor does not divide C. No actual positive tenth witness or unbounded all-family exclusion is claimed.