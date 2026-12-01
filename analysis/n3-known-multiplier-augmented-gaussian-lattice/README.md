The known multiplier \(D=25000^2\cdot49\cdot39929=1222825625000000\) reduces the exact Gaussian lattice test to **at most one candidate per profile as soon as \(Dk>4L\)**. This lowers the previous uniqueness threshold \(k>4L\) by a factor of \(D\), and it requires no factorization of \(C\) or \(L\).

I tested the literal assignment with only \(37\) on the \(Y=W+U\) side among the four split primes, all of \(3\cdot1627\) on the \(X=W-U\) side, and exponents \((58,12,7,2)\) on \((37,41,67362697,P)\). The resulting \(k\) has 862 bits and passes the signed size and initial residue gates. The augmented test rejects **all 352 profiles**. The original lattice contains at least **3,655,744 points of squared norm at most \(L\) per orientation** at this same tuple. This reduces the work for a supplied tuple. It leaves the uniform exponent ceiling and the status of literal \(C\) and genus-16 \(T\) open.

### Exact reduction

Write \(n=DC\), \(L=n+r\), \(X=d k_X\), \(Y=e k_Y\), with \(de=r\), \(k_Xk_Y=k\), and positive coprime odd \(X,Y\). Take \(g_X,g_Y\in\mathbb Z[i]\) with norms \(k_X,k_Y\), choosing one orientation for each split prime. Put \(g=g_X\overline{g_Y}\). A primitive bridge point gives \(W+iV=g\lambda\) with \(N(\lambda)=L\). Each prime of \(k\) occupies one orientation because \(p\mid W,V\) would force \(p\mid U\).

Every Gaussian integer of norm \(nk\) is divisible by one of the 22 profiles
\[
\delta=7(1+i)^6(2+i)^j(2-i)^{10-j}(173\pm100i),
\qquad 0\le j\le10 .
\]
Indeed \(N(\delta)=D\) and \(\gcd(Ck,D)=1\). The three choices in the formula come from the inert prime \(7\), the ramified prime \(2\), and the distributions at the split primes \(5\) and \(39929\).

Set \(B=g\lambda\). The necessary congruences are
\[
B\equiv X+Y\pmod{\bar g},\qquad B\equiv X\pmod\delta.
\]
The first follows from \(B+\bar B=X+Y\). The second follows because \(B-X=U+iV\) has norm \(nk\). All inversions needed to solve for \(\lambda\) are valid. The resulting coset has Gaussian modulus \(\bar g\delta\), of norm \(Dk\). Rounding the real and imaginary parts of a representative divided by this modulus gives a least-norm member. If \(Dk>4L\), the norm-\(L\) disk contains at most one member of the coset.

**The norm test is sufficient in this range.** Suppose the least member has norm \(L\) and \((X+Y)^2\le4Lk\). Put \(\Delta=2\Re B-X-Y\). The first congruence and its conjugate give \(k\mid\Delta\). Also \(g_Xg_Y\delta\mid B-X\). Here \(g_X\) divides both \(B\) and \(X\), while the first congruence gives \(B-X\equiv Y\equiv0\bmod g_Y\). Consequently
\[
Dk\mid N(B-X)=nk-X\Delta .
\]
As \(\gcd(X,D)=1\), we get \(Dk\mid\Delta\). But \(|\Delta|\le4\sqrt{Lk}<Dk\) for \(D\ge4\) and \(Dk>4L\). Thus \(\Delta=0\), and \((U,V,W)=((Y-X)/2,\Im B,\Re B)\) is a primitive bridge point. The coprimality of \(X,Y\) gives primitivity. Gaussian conjugation pairs the profiles, so a decision implementation can test 176 representatives. The replay tests all 352.

The positive control uses \(n=49,r=3,L=52,k=5,X=1,Y=15\). It lies between the two uniqueness thresholds and returns \((U,V,W)=(7,14,8)\).



Run `python3 verify.py`. All 352 literal profiles are tested with authenticated factorization premises. The earlier modulus-only method is #2180; the augmented modulus uses only the known multiplier, not a factorization of C or L, and does not change the exponent ceiling #2183.
