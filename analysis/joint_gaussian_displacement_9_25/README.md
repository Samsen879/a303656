**Shifts \(9\) and \(25\) admit an exact joint criterion with integer witness recovery.** On the unchanged literal progression, any simultaneous pair has normalized displacement \(q>100{,}000\) after parity alignment. Its squarefree kernel cannot be \(5\), and the two representations cannot share a coordinate in absolute value. These conclusions leave joint representations at larger displacement open.

### Exact joint shape

Let \(t=500Z^4+180Z^2\) on the fixed \(R+Mk\) progression. For this progression, \(64\mid t\) and \(3\mid Z\). Two factorizations separate the scalar requirements:
\[
t+9=9(1+30h^2)(1+150h^2),\quad h=Z/3,
\qquad 5(t+25)=(50Z^2+9)^2+44.
\]
The two factors after removing \(9\) are coprime, so each must itself be a two-square norm if \(t+9\) is one.

Suppose \(t+9=N(a)\) and \(t+25=N(b)\) for Gaussian integers \(a,b\). Their even coordinates are multiples of four. Put the odd coordinates first and choose their signs to agree modulo eight, which is possible since both odd squares are \(9\bmod16\). Set
\[
v=(b-a)/4,\qquad w=(a+b)/2,\qquad q=N(v),\qquad J=\Im(w\bar v).
\]
Then \(w\bar v=2+iJ\). In particular, the exact joint condition is
\[
\boxed{\quad J^2+4=q(t+17-4q),\qquad q>0.\quad}
\]
The gcd of the coordinates of \(v\) divides \(2\), since \(v\cdot w=2\). Both \(q\) and its complementary factor \(t+17-4q\) have **no** prime divisor \(3\bmod4\), because neither can have such a divisor in \(J^2+4\).

This condition has a converse. Given integers \(q,J\) satisfying the box, compute \(g=\gcd_{\mathbb Z[i]}(q,2+iJ)\). At every odd split prime all the valuation of \(2+iJ\) lies on one Gaussian side, since a common rational prime divisor of both sides would divide \(4\). Thus the gcd picks exactly the exponent prescribed by \(q\). At \(2\) it does so as well, since the complementary factor is odd. Consequently \(N(g)=q\), and
\[
v=\bar g,\qquad w=(2+iJ)/g,\qquad a=w-2v,\quad b=w+2v
\]
recover both integer witnesses. This needs one Gaussian gcd once \(q,J\) are given.

### Restrictions on the literal progression

Since \(3\mid a\) coordinatewise and \(N(b)\equiv1\bmod3\), the normalized displacement satisfies \(q\equiv1\bmod3\). This excludes \(q=5r^2\) at **any** height. The alignment also gives
\[
q\equiv1\bmod8,\quad\text{or}\quad q\equiv4\bmod16,\quad\text{or}\quad q\equiv8\bmod32.
\]
Indeed \(v_1\) is even and \(a\cdot v=2(1-q)\). For odd \(q\), reduction modulo four forces \(4\mid v_1\). For even \(q\), write \(v=2v'\). The same equation forces \(v'_1\) odd, giving the two even classes.

The replay applies twelve fixed prime-square tests to \(q(t+9)-4(q-1)^2\). Each uses an actual constant residue on the entire \(R+Mk\) progression. Together they exclude every \(q\le100{,}000\) satisfying the preceding necessary conditions. The enumeration concerns only the displacement, with no scan of progression indices or factorization of \(t+9\) or \(t+25\).

A shared coordinate would leave squares differing by \(16\), hence the remaining coordinates would have magnitudes \(0,4\) or \(3,5\). That would make \(t+9\) or \(t\) square, respectively. The fixed residues \(t+9\equiv3\bmod7\) and \(t\equiv8\bmod13\) exclude both.

The positive control at \(Z=12\) has simultaneous integer coordinates \((1323,2940)\) and \((3163,624)\), with \(q=546841\), \(J=2118417\). At \(Z=24\), shift \(9\) is a true norm while shift \(25\) has valuation one at \(11\). At \(Z=60\) the roles reverse. These are polynomial controls outside the literal progression.


### Replay

Run `python joint_9_25_displacement.py`. The small positive/negative controls are outside the literal progression. The certificate excludes small normalized displacements and a shared coordinate on that progression, not larger displacements or individual norms.
