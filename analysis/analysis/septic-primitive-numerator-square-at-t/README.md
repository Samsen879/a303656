# Force the literal primitive septic numerator at t to be a square

**For the literal target, the primitive numerator satisfies \(P(t)=s^2\) over the integers.** Here \(S\) is the monic rational septic support, \(D>0\) is its least coefficient denominator, and \(P=DS\). The square condition holds at **every prime**, including \(2\) and the primes dividing \(G(t)J(0)\). It uses a simple \(G\)-branch away from \(t\), so it requires no factorization of that bad-prime product.

The replay gives two irreducible supports that pass the same positive signed panel at \(23,31,47\), with the same square denominator. One has \(P(t)=s^2\). The other has \(P(t)=5s^2\), which is a sum of two squares and fails the new criterion. **The original \(T\) and \(C\) remain UNKNOWN.**

### A simple branch removes the bad-prime support

Suppose \(\bar G\) has a root \(\bar\gamma\) over \(\overline{\mathbb F}_p\) that is simple in \(\bar H\). It lifts to a \(G\)-root \(\gamma\) in an unramified field \(E/\mathbb Q_p\). Factor \(S=AB\) over \(\mathbb Q_p\), with \(A\) containing the negative-valuation roots and \(B\) the integral ones.

The earlier forced \(G\)-word says that \(-S(\gamma)/S(t)\) is square in the \(G\)-field. On completing at this branch, it follows that
\[
v_E\!\left(B(\gamma)/B(t)\right)\equiv0\pmod2,
\]
because \(A(\gamma)/A(t)\) is a principal unit. This only uses its valuation, so it applies at \(2\) as well.

For each root \(\alpha\) of \(B\) reducing to \(\bar\gamma\), simplicity gives \(H(\alpha)=(\alpha-\gamma)\) times a unit. The ordinate forces the integer-normalized valuation of \(\alpha-\gamma\) to be even in \(E(\alpha)\). Taking norms over the support factors shows that \(v_E(B(\gamma))\) is even. Hence \(v_p(B(t))\) is even, since \(E\) is unramified. Finally,
\[
v_p(P(t))=v_p(B(t)).
\]
Indeed, the constant term of \(A\) attains its minimum coefficient valuation, which is also \(v_p(A(t))\), and the monic integral \(B\) has coefficient content zero. The power of \(p\) in \(D\) cancels \(v_p(A(t))\).

**The literal \(G\) supplies such a branch at every prime.** Write \(A_G=G(0)\). For \(p>7\):

- If \(p\nmid A_G\), a multiple root must satisfy \(X^7=20/27\) and \(X^{20}=27A_G/7\). The exponents are coprime, so there is at most one such root. It is at most double because it is a simple root of \(G'\). At least 25 roots of \(\bar G\) are simple, and \((X-\bar t)\bar J(X-t)\) can cover at most seven.
- If \(p\mid A_G\), then \(\bar G=X^{20}(X^7-1)\). Its seven nonzero roots are simple. To cover them all would require \(t^7\equiv1\pmod p\), since the sextic can cover at most six. The literal gcd is \(\gcd(A_G,t^7-1)=3\).

The replay checks a simple \(G\)-branch directly at \(2,3,5,7\). Thus \(v_p(P(t))\) is even at every prime. Also \(P(t)>0\): \(H(x)<0\) for \(x>t\), so every real support root is below \(t\), and nonreal pairs contribute positively to \(P(t)\).

An actionable integral form of the restriction is
\[
P(X)=s^2+(X-t)Q(X),\qquad Q\in\mathbb Z[X],\quad \deg Q=6.
\]
The original field words now require \(-P(\gamma)\) and \(\sigma P(\beta)\) themselves to be squares in the respective fields, without a variable denominator at \(t\).


### Replay

Run `python3 -B replay.py` with SymPy. Every prime has a suitable simple G branch. The signed original word and a local ordinate force P(t) a positive integer square, even at 2/bad primes. Exact equal-denominator controls distinguish s² from 5s². Original T/C open.
