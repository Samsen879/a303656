# A direct +9 norm obstruction with an actual compatible crossed period

**A new direct \(+9\) obstruction occurs inside a specified literal phase.** The inert prime \(q=1525331\) divides the second normalized factor to odd valuation on an explicit family of literal indices. Its tame period \(127111=79\cdot1609\) links it to the surviving 79-adic digit. One of its root classes matches that digit and gives a new exclusion. All 47 original negative gates, including exact \(e=73\), still hold. [Frozen Pell-250 progression](https://github.com/Samsen879/a303656/pull/213)

### The two factors and the linked phase

On the frozen orbit, \(\beta^R\equiv(1,27)\bmod81\) and \(\beta^M\equiv(1,0)\bmod81\). Thus \(v_3(Z)=3\). With \(u=Z/3\), the exact factorization is
\[
t+9=9AB,\qquad A=30u^2+1,\quad B=150u^2+1.
\]
Both factors are odd, and \(B-5A=-4\) proves they are coprime. An odd valuation in either factor at a prime \(3\bmod4\) excludes every integer two-square representation.

I used the literal index class
\[
k\equiv205\bmod L,\qquad L=18399856533168990907.
\]
Throughout this class, \(v_{79}(A)=2\).

The new prime was found by testing only \(q=c\cdot79\pm1\) candidates, with split type, cyclic subgroup membership, and matching 79 digit as filters. For the certified \(q\), the order of \(\beta^{2M}\bmod q\) is \(h=127111\). Solving the two quadratic equations for \(Z,Y\) and testing orbit membership gives exactly two roots, both in \(B\):

| Root index modulo \(h\) | Index modulo 79 | Compatible with \(k\equiv205\bmod L\) |
|---:|---:|:---:|
| 94678 | 36 | No |
| 111121 | 47 | Yes |

Since \(\gcd(L,h)=79\), the compatible branch is exactly
\[
k=K+Hj,\qquad
K=18160658398237794025414,\qquad H=29605369161868906369363.
\]
On this branch the exact first lift is
\[
\frac{3B}{q}\equiv19790+1115047j\pmod q.
\]
Thus every \(j\not\equiv559528\bmod q\) gives \(v_q(B)=1\), excluding \(t+9\). At \(j=559528\), the literal control gives \(3B\equiv1091454q^2\bmod q^3\), so \(v_q(B)=2\) and \(v_{79}(A)=2\) simultaneously. This is a local survivor.

The unit slope gives a unique root at every deeper level. The linked branch occupies \(1/1609\) of the original \(L\)-class, and its odd-valuation proportion is \(q/(q+1)\). Hence the additional all-depth exclusion has exact relative natural density
\[
\frac{q}{1609(q+1)}=\frac{1525331}{2454259188}.
\]
This measures the direct \(q\)-obstruction. The integer norm status on the complement remains open.

Run `python3 verify.py`. The core enumerates the full tame cycle, checks exact unit slope and overlap with the 79-adic match, and independently verifies every original negative gate. It does not decide norm status on the complement.
