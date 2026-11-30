# Exclude every protected H91 +25 joint square class below 2126

This is the exact protected #213 Pell-250 progression, with the same nine genuine positives and 47 negative gates. It proves no positive +25 witness in the sixteen admissible square classes \(D<2126\), including a full all-index veto of \(D=14\). It neither proves nor refutes +25 in the larger classes.

## Finite reduction

Use the original \(\beta=39480499+2496966\sqrt{250}\), \(m=R+Mk\), \(k\ge0\), \(Z=[\sqrt{250}]\beta^{2m}\), and \(X=50Z^2+9\). As in #1360, a +25 representation requires a joint square class \(D=2d_1d_2\), with \(d_1,d_2\) positive, odd, squarefree, coprime; \(d_1=1\bmod4\), \(d_2=7\bmod8\), characters \(+1,-1\) at 11, respectively, and every odd factor away from 3 and 11 with \((11/p)=1\). There are integers \(h,K,x\) with \(h^2-DK^2=11\) and \(x^2=X^2-4DK^2\). The literal frozen beta powers give \(3\mid X\). The equality \(x^2+4h^2=X^2+44\) implies that both \(x,h\) are units modulo 3, and hence \(D=2\bmod3\).

Enumerating the stated squarefree factors gives exactly \(D=14,158,254,302,518,542,830,878,1070,1214,1310,1358,1406,1670,1838,1934\) below 2126. For each, the checker verifies an integral positive unit \(\varepsilon=a+b\sqrt D\) of norm one. Reduce any positive real norm-11 solution by a power of that unit into \([\sqrt{11/\varepsilon},\sqrt{11\varepsilon})\). Then \(K^2\le 11(2a-2)/(4D)\). Exhausting this exact bounded interval gives either no seed, or the unique listed positive absolute seed; its negative-sign partner is conjugate and so produces the same square condition by reversing the orbit exponent. No claim of minimality of the chosen unit is needed.

## Original modular checks

For each decisive prime \(p\), \(\beta^{4M}=1\bmod p\), so \(X=([\mathbf 1]\beta^{4R}-1)/10+9\bmod p\) is frozen. Iterate each (unique up to conjugation) companion seed to its first return modulo \(p\). The code cross-checks every step by separate modular powering and keeps only square \(X^2-4DK^2\bmod p\), including zero. A single-prime empty set suffices; for two primes, take the exact congruence intersection.

For \(D=14\), the gate at 19 leaves residues \(0,4,8,9\bmod10\) after reduction from period 20; at 79 it leaves \(1,6\bmod10\). They are disjoint. The corresponding joint exclusions for \(D=1070\) and \(1358\) use (139,167) and (17,37), respectively. The other nonempty seed rows have individual empty gates; \(D=254,1406,1934\) have no integral norm-11 seed. The source and checker print the literal periods and accepted residues. They also directly reverify the original frozen \(e=73\) residue \(4259\cdot4017\bmod4259^2\).

Run the complete standalone proof replay: `python3 -I -S -B verify.py`.
