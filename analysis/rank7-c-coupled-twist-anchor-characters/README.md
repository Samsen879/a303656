The literal width-two twist gives a new coupled squareclass test. **For every rational point normalized as below, an actual divisor \(K\) of the 401-bit anchor block must satisfy two independent character conditions with the shared \(C\)-class \(h\).** In particular, with \(h=1\), assigning the entire anchor block to either norm factor is impossible. I also obtained an all-prime local criterion for one explicit surviving test class. **Literal \(C\) and the genus-16 target remain UNKNOWN.**

### Coupled character test

Put \(P=39929\), \(T=PC\), \(M=T-\lfloor\sqrt T\rfloor^2\). The literal arithmetic gives
\[
M=3\cdot1327\cdot2287\cdot W,\qquad \operatorname{bits}(W)=401,
\qquad \gcd(W,3\cdot1327\cdot2287)=1.
\]
Here \(1327\) and \(2287\) are prime. The replay verifies that \(W\) is composite and leaves it unfactored.

For a rational point write \(x=X/Z\) in lowest terms and let \(s_1,s_2\) be the signed squarefree classes of \(X^2-TZ^2\) and \(X^2-4TZ^2\). Their product has class \(M\). The involution \(x\mapsto 2T/x\) changes the first class to \([-T s_2]\). Since \(v_P(T)=1\), it toggles \(P\) in the shared class. Every rational point can therefore be normalized so that \(P\) is omitted. In this normalization write
\[
s_1=\varepsilon\,3^j d h,\qquad s_2=\varepsilon\,3^{1-j} e h,
\qquad de=\operatorname{sf}(M/3),\qquad h\mid\operatorname{sf}(C),
\]
where \(\operatorname{sf}\) denotes the squarefree kernel and \(j\in\{0,1\}\). The gcd of the two primitive norm factors divides \(3T\). At an even-depth prime of \(T\), their minimum valuation is even, so it cannot contribute to \(h\).

For \(l\in\{1327,2287\}\) define
\[
\psi_l(k)=\left(\frac{k}{3}\right)\left(\frac{k}{P}\right)
          \left(\frac{k}{l}\right).
\]
Let \(K\mid\operatorname{sf}(W)\) consist of the primes assigned to the opposite factor from \(2287\). Then every normalized rational point satisfies
\[
\boxed{\qquad \bigl(\psi_{1327}(Kh),\,\psi_{2287}(Kh)\bigr)=(-1,-1).\qquad}
\]

To prove this, at \(3\) both primitive factors must vanish modulo \(3\), their difference has valuation one, and exactly one factor has valuation one. Its unit is \(+1\) for the first factor or \(-1\) for the second. At \(P\), omission forces both factors to be units congruent to \(X^2\). Using the verified literal symbols of \(M/3\), these two places determine
\[
\varepsilon=(d/3)(h/3),\qquad (-1)^j=(d/P)(h/P).
\]
At \(l=1327,2287\) the factor opposite \(l\) has unit class \(-3T\) if \(l\mid d\), and \(3T\) if \(l\mid e\). The anchor makes \(T\) square modulo \(l\), and both \(l\) are \(7\bmod12\). Substitution gives \(\psi_l(d_{\rm opp}h)=-1\), where \(d_{\rm opp}\) is the anchor support opposite \(l\). The exact symbols are
\[
\psi_{1327}(2287)=-1,\qquad \psi_{2287}(1327)=+1,\qquad
(\psi_{1327}(W),\psi_{2287}(W))=(-1,+1).
\]
If the two primes are on opposite sides, the row at \(1327\) uses \(2287\,\operatorname{sf}(W)/K\). The two minus signs cancel, giving the same row as if they were on the same side.

In particular, \(h=1\) requires a **proper nontrivial** \(K\) with word \((-1,-1)\). Its complement has word \((+1,-1)\). Thus both sides must contain odd-valuation primes of \(W\) with negative \(\psi_{2287}\). The whole-block symbol alone cannot supply those primes.

### Exact remaining test for one class

The candidate \(h=\operatorname{sf}(C), K=1, d=1\) gives \([s_1]=[-3C]\) and \([s_2]=[-(M/3)C]\). Its simultaneous cover is everywhere locally soluble **exactly when** both conditions hold:

- Every odd-valuation prime \(l\mid C\) satisfies \((-1/l)=(3P/l)=+1\).
- Every odd-valuation prime \(l\mid M\), \(l\ne3\), satisfies \((-P/l)=+1\).

At an odd-depth prime of \(C\), both norm factors must have odd valuation, which forces \(2v_l(x)>v_l(T)\). Their unit classes then agree with those at \(x=0\), giving the first condition. At an odd-depth prime of \(M\) away from \(3\), the second factor must be odd-depth and \(x\) lies near \(2\sqrt T\) or \(-2\sqrt T\). The first factor has unit class \(3T\), yielding the second condition. A sufficiently close point to the simple root realizes the required second class.

At all other primes \(l\ge5\) apart from \(P\), any even coefficient valuations can be removed by square rescaling. With unit coefficients the two diagonal quadrics have smooth genus-one reduction, so a finite-field point exists and lifts. At \(2,3,P\) the replay gives explicit local abscissae. Over \(\mathbb R\), \(x=0\) works. [Hasse bound](https://math.mit.edu/classes/18.783/2025/LectureNotes7.pdf)

The aggregate symbols \((3P/C)\) and \((-P/W)\) are both \(+1\). Verifying the primewise conditions on the unresolved parts of \(C\) and \(W\) remains open. Passing this test would establish local solvability for this class, with rational realizability still a separate condition.

### Portable replay


Independent root finite replay: `python3 -I -B check.py`.
