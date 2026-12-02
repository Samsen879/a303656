# Balanced real-quadratic allocation of frozen H91 determinant certificates

The signed norm gap has a canonical real-quadratic allocation. **Every ideal of norm \(W\) in \(\mathbb Z[\sqrt{11}]\) gives exactly one balanced signed determinant certificate.** The balance keeps the certificate inside the original bounded \(D\)-interval, and the generator can be recovered by integer descent from a square divisor and one modular root. On the literal frozen orbit this gives two full-family restrictions: every balanced slope denominator is divisible by \(44{,}791{,}488\), and an explicit infinite union of frozen progressions requires nonprimitive allocations. Neither restriction supplies a tenth positive.

### Allocation inside the original interval

Write \(Z=Z_{E+St}\), \(C=50Z^2+9\), and \(W=100Z^4+36Z^2+5\), so \(25W=C^2+44\). Start with the audited determinant test
\[
H=11D-C>0,\qquad DH-j^2=1,\qquad D\equiv2,\ j\equiv0\pmod5.
\]
Set
\[
A=\frac{22D-C}{5},\qquad B=\frac{2j}{5},\qquad
\beta=A+B\sqrt{11}.
\]
Then \(N(\beta)=W\) and \(\beta\) is totally positive. Conversely, a totally positive norm-\(W\) element gives an integral determinant certificate precisely when \(B\) is even and \(5A+C\equiv0\pmod{11}\). Indeed, \(W\equiv5\pmod8\) then forces \(A\) odd, so \(22\mid5A+C\), and the inverse formulas give the required mod-\(5\) conditions. [Audited determinant criterion](https://github.com/Samsen879/a303656/pull/1911)

Here is an exact allocation and normalization procedure.

1. **Choose \(m^2\mid W\) and a root \(r^2\equiv11\pmod n\), where \(n=W/m^2\).** These data encode the ideal
   \[
   (m)(n,r+\sqrt{11}).
   \]
   They encode every integral ideal of norm \(W\) exactly once. Indeed, \(W\) is odd and prime to \(11\). At a split prime, remove the smaller exponent of the two conjugate ideals into \(m\); the remaining orientation determines the root at that prime power. At an inert prime all of the exponent goes into \(m\).

2. **Recover a totally positive generator by integer descent.** On the basis \(n,r+\sqrt{11}\), the norm divided by \(n\) is an integral binary form of determinant \(-11\). Its values modulo \(11\) are squares, since \(n\) is a nonzero square modulo \(11\). For a form \((a,b,c)\), shear to \(|b|\le |a|/2\). If \(|a|\ge4\), exchanging the two basis vectors moves to the strictly smaller nonzero pivot \(|(b^2-11)/a|\). A pivot of absolute value \(3\) is impossible modulo \(3\). For absolute value \(2\), one of the sum or difference vectors has value \(\pm1\), necessarily \(+1\) by the mod-\(11\) condition. Thus the descent returns an element of norm \(n\), and multiplying by \(m\) gives the generator. For \(|a|\ge7\) each exchange reduces the absolute pivot by at least a factor of four, so there are \(O(\log n)\) exchanges.

3. **Apply the parity correction and balance.** The totally positive units are powers of \(\epsilon=10+3\sqrt{11}\). There is no unit of norm \(-1\) modulo \(11\), and the only possible positive \(\sqrt{11}\)-coefficients for a smaller totally positive unit would be \(1,2\), which give no norm-one units. Multiplication by \(\epsilon\) swaps coefficient parity and flips \(A\bmod11\). Thus exactly one parity of the unit exponent gives even \(B\).

   The required sign of \(A\bmod11\) is the same across **all** allocations after that parity correction. To see this, every split prime \(p\mid W\) has \((p/11)=(-11/p)=1\), from \(C^2\equiv-44\pmod p\). Its two oriented prime ideals have conjugate totally positive generators \(\rho,\bar\rho\) of norm \(p\), by the same descent. Moving one exponent to the opposite orientation multiplies the generator by \(\bar\rho/\rho\), which is \(1\) modulo \(2\) and modulo \(\sqrt{11}\) at the respective local rings. Consequently this move preserves both coefficient parity and \(A\bmod11\). When at least one allocation exists, the two-square theorem and the determinant criterion give a reference allocation with the required sign. All allocations therefore have it.

   There is now a unique power of \(\epsilon^2\) putting the generator in
   \[
   \epsilon^{-1}\sqrt W<\beta<\epsilon\sqrt W.
   \]
   Equality at an endpoint would put \(\sqrt W\) in \(\mathbb Q(\sqrt{11})\), impossible because \(W\equiv5\bmod8\) and \(11\nmid W\). In this interval \(A<10\sqrt W\), so
   \[
   \frac C{11}<D<\frac C2+\frac{20}{\sqrt{C^2+44}+C},
   \qquad D\le\lfloor C/2\rfloor .
   \]
   The \(11\)-step overlap move from the previous result acts by \(\beta\mapsto\epsilon^2\beta\). Thus the ideal is its invariant, and each orbit has just one balanced signed representative.

If the inert valuations of \(W\) are all even, the exact number of balanced signed certificates is \(\prod_{p\ {\rm split}}(v_p(W)+1)\). To recover the actual coordinates, take a Gaussian gcd \(u=\gcd_{\mathbb Z[i]}(D,j+i)\), of norm \(D\), and put \(r_0=\bar u,\ w=(j+i)/u\). The integer pair is the real and imaginary parts of \((2+i)(11r_0^2-w^2)/5\).

### Two consequences on literal frozen phases

**A denominator restriction for every allocation.** The pinned Pell orbit has \(2^7 3^3 7^2 23^2\mid Z\) at every phase. In the balanced representative \(v_2(B)=1\), by \(A^2-11B^2\equiv5\pmod8\). For \(p=3,7,23\), \(5\) is a nonsquare, so reducing the norm equation modulo \(p\mid Z\) shows \(p\nmid B\). Consequently
\[
44{,}791{,}488=2^6 3^3 7^2 23^2\ \mid\ \operatorname{den}(B/Z).
\]
This excludes every rational slope through the origin whose reduced denominator lacks that divisor, at every frozen height. It applies to all ideal orientations and all Gaussian overlaps.

**A whole frozen family that requires a square divisor.** On the previously pinned repaired \(1439\) address, take \(t=1010400+719\cdot1439\,k\). The exact carry is
\[
\frac{W(Z_{E+St})}{1439^2}\equiv757+516k\pmod{1439}.
\]
Thus on every one of the \(1438\) residue classes \(k\not\equiv230\pmod{1439}\), **every** allocation must have \(v_{1439}(m)=1\). Indeed, \(1439\) is inert in the real-quadratic ring and the norm valuation is exactly two. All primitive norm allocations are excluded on this union of frozen progressions. The complementary class requires a higher carry. Existence of an imprimitive allocation still depends on the other primes of \(W\). [Pinned \(1439\) branch](https://github.com/Samsen879/a303656/pull/787)

### Exact controls

The auxiliary positive \(Z=22\) has \(W=3^2\cdot137\cdot19013\). All four allocations were reconstructed. They give \((D,j)=(2522,\pm2985),(5777,\pm15075)\) and four exact pairs of norm \(5W\). The code also checks the literal odd-valuation negative at \(t=205\), the repaired family’s affine carry, and the pinned nine positives, 47 negatives and exact \(e=73\) gate.


For completeness, on every odd prime dividing W with p≠11, the literal identity C²+44=25W implies that −11 is a quadratic residue (the p=5 case also has this directly). Thus (11/p)=(−1/p) on this support, so existence of an ideal of norm W matches the Gaussian norm condition. That equality alone is not a new actual norm witness. The standalone `python3 -I -B verify.py` replays the four auxiliary signed coordinates, frozen uniform denominator, and exact affine 1439 valuation using pinned literal Pell constants without executing archived code. No tenth positive is claimed.
