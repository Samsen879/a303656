# Recover actual slope prime 92737 and require a new incoming order

Exact batch rational-reconstruction gcd isolates a real outgoing norm-92737 prime in the accepted five-row slope X, not in fixed Xi. Every height-valid same-slope move needs a genuine incoming prime whose order does not divide the scoped scalar; exact enlarged bounded branches empty. Root exact replay passed, no sixth genuine row.

I recovered a new prime factor on the accepted five-row slope. **\(92737\) divides the outgoing trace factor \(X\) exactly once and does not divide the incoming factor \(Y\).** Its Gaussian factors on the two oriented directions are \(-289+96i\) and \(289+96i\). No sixth row was verified.

### How the factor was recovered

For the accepted trace \(XY=M\), write a proposed same-slope exchange as
\[
X'=Xa/b,\qquad Y'=Yb/a,\qquad (a,b)=1.
\]
The six base rows and the original heads give CRT classes for \(a/b\). Searching their continued-fraction reconstructions and taking batch gcds with the **literal** \(X,Y\) recovered \(92737\) from this address for the branch adding row \(956353\).

\[
\begin{aligned}
N&=267693434114019453312,\\
r&=22206515082113635201,\\
(a,b)&=(530820533305921,92737),\\
a/b&\equiv r\pmod N,\qquad 2ab<N.
\end{aligned}
\]

The fraction is outside the ordinary-height interval. Its denominator gives an actual factor by \(\gcd(X,b)=92737\). In both six-row reconstruction batches, every reconstructed numerator was coprime to \(Y\). The two stripped residuals of the distinct fixed-\(\Xi\) chart have residues \(88842,88473\bmod92737\), so this discovery belongs to the accepted slope.

### An all-size obstruction on that slope

The prime has \(\operatorname{ord}_{92737}(3)=1656\), and independently
\[
\gcd(X,\Phi_{1656}(3))=92737,\qquad \gcd(Y,\Phi_{1656}(3))=1.
\]
For \(D=\operatorname{lcm}(139536,1656,1002)=535957776\), the exact reads are
\[
\gcd(X,3^D-1)=5\cdot13\cdot41\cdot8017\cdot92737,\qquad
\gcd(Y,3^D-1)=1.
\]

Consequently **every nonidentity ordinary-height integer exchange on the accepted slope, with \(U'\equiv2\bmod3\), requires an incoming prime \(p\mid Y\) with \(\operatorname{ord}_p(3)\nmid D\)**. This holds without a bound on the transfer denominator or prime-power depth.

To see this, orient \(X'\) as the factor prime to 3. The head makes \(X'\equiv1\bmod3\), so \(a,b\) are prime to 3. An integer exchange requires \(a\mid Y\) and \(b\mid X\). Put \(V=\lfloor\sqrt{2B^2+25}\rfloor\) and \(L,H=V\mp\lfloor\sqrt{V^2-M}\rfloor\). The real interval forces \(L\le Xa/b\le H\). The exact inequalities \(2L>X\) and \(H<5X\) exclude \(a=1<b\) and \(b=1<a\), respectively. For the latter, every prime of \(Y\) other than 3 is at least 5. Indeed \(M=(m^2+n^2)((S/m)^2+(A/n)^2)\) is odd, and an inert prime in either Gaussian norm must divide both components. The first pair is primitive and \(\gcd(A,S)\) is a power of 3. Thus \(a>1\), and the gcd with \(3^D-1\) proves the order restriction.

I also ran the six-row reconstruction with \(b=h b_0\) for \(h=92737\) and \(h=8017\cdot92737\), covering \(2ab_0<N\) in each branch. The numbers passing the ordinary-height and full prime-square row checks were \(3008,3012\) for \(956353\) and \(3085,3098\) for \(5301533\). **None satisfied both integer divisibilities.**

### Standalone replay

Run with Python 3.10 or later. The optional `--harvest` argument also repeats the batch-gcd discovery. The default run independently verifies the new factor, both Gaussian orientations, the original five-row target and coordinates, the clock obstruction, and the anchored six-row counts.

Run `python3 -I -B check.py` in this directory.

The reconstruction is complete in the stated range by Legendre’s criterion. If \(a\equiv r b_0\pmod N\), then \(k=(r b_0-a)/N\) satisfies \(|r/N-k/b_0|=a/(N b_0)<1/(2b_0^2)\). Reducedness follows from \((a,b)=1\). The unresolved step is finding an actual receiving factor of \(Y\) outside the certified order class that balances a true outgoing divisor and preserves the physical reads.
