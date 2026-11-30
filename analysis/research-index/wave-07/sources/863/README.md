There are **infinitely many distinct second fundamental coefficients \(b\)** compatible with the same six native mark projections. For each such \(b\), infinitely many primitive norms \(B=a^2+1\) have fundamental negative-Pell coefficients \((1,b)\) for \((B,5B)\), yet \(1+s^2=5^mB\) has no integer solution at any \(m>0\). The coefficients can also introduce prime divisors outside any prescribed finite set.

### Congruence-preserving transfer

Fix a modulus \(M\) and an integer \(a_*>0\). Suppose \(c,b>0\) satisfy
\[
c^2-5(a_*^2+1)b^2=-1.
\]
Put \(\eta=9+4\sqrt5\) and let \(J\) be its order modulo \(Mb\) in \((\mathbb Z/Mb\mathbb Z)[\sqrt5]^\times\). This order exists because \(\eta\) has norm \(1\). Define
\[
c_j+ba_j\sqrt5=(c+ba_*\sqrt5)\eta^{Jj},\qquad j\ge0.
\]
The congruence modulo \(Mb\) gives \(a_j\in\mathbb Z\) and \(a_j\equiv a_*\pmod M\). Taking norms gives
\[
c_j^2-5(a_j^2+1)b^2=-1.
\]
Also \(a_j\ge9^j a_*\). Consequently \(b<20(a_j^2+1)-3\) for all sufficiently large \(j\). The coefficient of the cube of a fundamental negative-Pell unit \(u+v\sqrt D\) is \(v(4Dv^2-3)\ge4D-3\), and every nonfundamental positive norm-\(-1\) unit is an odd power of exponent at least three. Thus \(b\) is fundamental for \(D=5(a_j^2+1)\) whenever \(D\) is nonsquare and the displayed inequality holds.

This gives an exact characterization in a fixed residue class where \(5(a^2+1)\) is always nonsquare. A positive \(b\) occurs as the second fundamental coefficient somewhere in the class if and only if the equation \(c^2-5(a^2+1)b^2=-1\) has a positive integral seed in that class. A single seed gives infinitely many occurrences. Fundamentality at the seed is unnecessary.

### Native application

Take \(L=64\cdot27\cdot103\cdot127\cdot131\cdot151\), \(M=10L\), and use the earlier marked seed
\[
c_*+13a_*\sqrt5=(408+182\sqrt5)(9+4\sqrt5)^{3990}.
\]
Set \(D_*=5(a_*^2+1)\). For every positive odd \(h\), define
\[
c_h+b_h\sqrt{D_*}=(c_*+13\sqrt{D_*})^h.
\]
Each pair \((c_h,b_h)\) is a seed for the transfer above. The \(b_h\) are strictly increasing multiples of \(13\). Already at \(h=3\),
\[
b_3=13(4D_*13^2-3),\qquad \gcd(b_3/13,65)=1.
\]
More generally, given any finite set \(F\) of primes, put \(Q=\prod_{\ell\in F}\ell\). Choose arbitrarily large odd \(h\equiv1\) modulo the order of \(c_*+13\sqrt{D_*}\) modulo \(13Q\). Then \(b_h/13\equiv1\pmod Q\), and \(b_h/13>1\) has a prime divisor outside \(F\).

Every transferred \(a_j\) is even, is \(4\bmod5\), and has \(a_j^2+1\equiv201369819077\pmod L\). Therefore the same formal depth \(146496\), factor \(2\cdot5^\nu\), and six mark projections work for **every** \(h,j\). The global exclusion holds once \(b_h\) is fundamental:

- At odd depth, the required coefficient in the negative Pell equation for \(5B\) is a power of \(5\). All its actual coefficients are multiples of \(b_h\), hence of \(13\).
- At positive even depth, the fundamental unit for \(B=a_j^2+1\) is \(a_j+\sqrt B\). Modulo \(5\), its ratio to its conjugate has order \(3\), since the ratio has norm \(1\) and trace \(-1\) in \(\mathbb F_{25}\). A coefficient divisible by \(5\) therefore comes from an exponent divisible by \(3\), and is divisible by the cube coefficient \(4a_j^2+1\). This divisor is \(1\bmod16\). Any power of \(5\) congruent to \(1\bmod16\) is a square, whereas \(4a_j^2+1\) lies strictly between consecutive squares.

The transfer preserves the literal finite reads and uses no bound on the orbit’s height. It excludes these residual norm families from the integer pole equation. Other residual norms and the ordinary-height target problem remain open.

### Standalone replay

The replay checks the original six quotient reads and the new \(h=3\) seed. The finite-unit argument above supplies the period for the transferred orbit without computing that period or expanding its terms.


Run `python -I -S check.py`. Here a≡4 mod 5 gives v_5(5(a²+1))=1, so the second parameter is nonsquare throughout the transfer. The finite six-mark controls preserve the common CRT residue, not an integer pole direction.
