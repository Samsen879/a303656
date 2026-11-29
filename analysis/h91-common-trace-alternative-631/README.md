**The inert prime \(631\) replaces \(4259\) for the \(e=73\) gate on an infinite rational common-trace family.** The seed is \(Q=[8]P\) on \(E:y^2=x(x-5)(x-10)\), with \(P=(1,6)\). Its trace \(Z\) and both trace square roots are \(631\)-adic units, and
\[
Z\equiv0\pmod{49},\qquad
2t+73\equiv631\cdot414\pmod{631^2}.
\]
In particular, \(v_{631}(2t+73)=1\), so this positive rational number is not a sum of two rational squares.

More precisely, among the multiples \([n]P\), the frozen mod-49 branch and this exact \(631\)-valuation-one certificate hold simultaneously **if and only if**
\[
n\equiv\pm8\pmod{158},
\qquad
n\not\equiv\pm73952\pmod{99698}.
\]
Every such point satisfies the stronger frozen condition \(v_7(t)\ge4\).

### Construction and proof

On the common-trace chart put
\[
s=x/y,\qquad D(x)=5(x^2-20x+50),\qquad
Z=\frac{2y}{D(x)},\quad
A=\frac{1+5s^2}{1-5s^2},\quad
B=\frac{(2x-15)s^2-1}{1-5s^2}.
\]
Substituting the curve equation gives \(A^2=1+125Z^2\) and \(B^2=1+250Z^2\). Define \(t=500Z^4+180Z^2\) and \(H(Z)=2t+73\).

I took the four smallest positive even indices \(2,4,6,8\) and computed the gcd of each reduced \(H\)-numerator with the product of the primes \(3\bmod4\) below 1024. The gcds were \(1,1,1,631\). That bounded discovery step leaves larger factors of the first three numerators undetermined. The certificate itself uses only \(631\). At \([8]P\), the exact reduction modulo \(631^2\) is
\[
(x,y,Z,A,B)\equiv(319741,309360,243764,374961,11731).
\]
The replay constructs the rational point and verifies both square equations before taking residues. For comparison, \([2]P\) also satisfies the frozen branch but gives \(H(Z)\equiv327\pmod{631}\).

At 7,
\[
[2]P=(2401/144,-62279/1728)\equiv(0,0)\pmod{49}.
\]
Since \((0,0)\) is 2-torsion, every even multiple reduces modulo 49 to it or to the identity. The function \(Z\) is regular and zero at both. At \((0,0)\) its denominator is a 7-adic unit. At the identity this follows from \(Z=2s/[5(1-5s^2)]\) with \(s=x/y\). Thus \(49\mid Z\) in the 7-adic sense and \(7^4\mid t\). Odd multiples reduce modulo 7 to \(\pm P\), giving \(Z=\pm2\) and \(t=5\bmod7\).

At \(p=631\), \(P\) has order 158. The only indices in its cyclic group at which \(H(Z)=0\bmod p\) are \(8,71,87,150\bmod158\). Their traces are \(198,198,-198,-198\). At a pole of \(Z\), the numerator \(2y\) is a unit, and the leading term \(1000Z^4\) gives \(v_p(H)<0\). At the identity \(H\equiv73\). The even-index condition therefore leaves only \(n\equiv\pm8\bmod158\).

To resolve the second digit, set \(L=[158]P\) and use the parameter \(u=-x/y\) at the identity. Modulo \(p^2\) the kernel of reduction has additive \(u\)-coordinate. In this kernel, \(u(L)\equiv508p\pmod{p^2}\): the affine computation gives \([79]P\equiv(5,591p)\pmod{p^2}\), and doubling gives \(u(L)\equiv 2(591p)/(-25)\pmod{p^2}\). Translation of a regular function at \([8]P\) is linear in the kernel parameter at this precision. The exact rational computation at \([166]P=[8]P+L\) gives \(H/p\equiv583\bmod p\), compared with \(414\) at \([8]P\). Hence
\[
\frac{H(Z([8+158j]P))}{p}\equiv414+169j\pmod p.
\]
Its only zero is \(j=468\bmod631\), giving \(n=73952\bmod99698\). Since \(H\) is even in \(Z\) and elliptic negation changes the sign of \(Z\), the other excluded class is \(-73952\bmod99698\). The standard formal-group parameter and law used here are documented in the [Sage formal-group reference](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/formal_group.html).

For example, \(n=8+99698k\) gives infinitely many distinct rational targets. The reduction of \(P\) at 631 has order divisible by 79, whereas the good reduction group at 7 has order 8. Injectivity of prime-to-7 torsion under reduction therefore proves \(P\) has infinite order. Each \(t\) has finitely many common-trace points above it. The family proves the two stated gates, with no claim about the other negative gates or integer norm representations.



## Replay

Run `python alternative_631.py`. The certificate concerns the rational common-trace subfamily and the two stated gates, not all 47 gates or an integer representation.
