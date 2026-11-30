**The all-split model survives the joint test at literal \(b=0\).** For every finite set of rational congruence tests with modulus coprime to \(W_0\), a single Gaussian split prime can match \(W_0\)’s residue, the negative oriented sign, and the two native square conditions for \(Y,Z\). It can also realize **any** prescribed class in the Hilbert class field of \(\mathbb Q(i,\sqrt{71})\), simultaneously. This leaves \(W_0\)’s actual two-square status open. The missing information is whether such primes divide the literal residual, which requires the exact frozen Pell exponent condition.

### The joint compatibility result

Put \(s=\sqrt{71}\), \(F=\mathbb Q(i,s)\), and let \(H\) be the Hilbert class field of \(F\). At an oriented prime of \(F\), the three relevant radicands are
\[
s,\qquad u=-44-5s,\qquad v=\frac{-45-5s}{250}.
\]
At a prime divisor of the literal residual the orientation is \(s\mapsto-(Y^2+44)/5\). Thus \(u\) and \(v\) reduce to \(Y^2\) and \(Z^2\). The previous reciprocity result gives aggregate sign \(-1\) for \(s\). The all-split model therefore needs the signs \((-,+,+)\) at a single oriented prime.

**The three signs are independent over every cyclotomic field containing \(F\).** To see this, consider a nonempty product \(\gamma=s^e u^f v^g\) with exponents in \(\{0,1\}\). Under \(s\mapsto-s\), the squareclass of \(\gamma^\sigma/\gamma\) over \(F\) is \(161^f10^g\). This follows from \(N(u)=161\), \(N(v)=1/250\), and \(-1\in F^{\times2}\). If \(f\) or \(g\) is nonzero, the rational class is nonsquare in \(F\), as seen at 7 or 5. Hence \(F(\sqrt\gamma)/\mathbb Q\) is nonnormal and cannot lie in a cyclotomic field. For the remaining product \(s\), the extension is the nonabelian splitting field of \(x^4-71\). This proves the claimed independence.

**All unramified abelian information over \(F\) can be included.** For \(E=\mathbb Q(s)\), the Minkowski bound is less than 9. The prime 3 is inert, and primes over 2, 5, and 7 are principal, as witnessed by norms \(2,5,-7\) of \(59+7s,17+2s,8+s\). Thus the ordinary class number is one. There is no unit of norm \(-1\), by reduction modulo 71, so the narrow class group has order two. Its class field is \(F\), since \(E(i)/E\) is unramified at odd primes and split at 2 by \(-71\equiv1\bmod8\).

It follows that \([H:F]\) is odd. Otherwise an unramified quadratic extension of \(F\) would have a finite 2-group normal closure over \(E\), unramified at every finite prime. Its abelianization would have order at most two by the narrow class-field calculation. A finite 2-group with cyclic abelianization is cyclic, which would force the whole closure to have degree at most two over \(E\), a contradiction. Also \(H\cap A=F\) for any cyclotomic field \(A\supset F\), since a larger intersection would be abelian over \(E\) and unramified at the finite primes. This uses the ordinary and narrow versions of Artin reciprocity.

Now fix any modulus \(n\) coprime to \(W_0\). Enlarge \(\mathbb Q(\zeta_n)\) to a cyclotomic field \(A\) containing \(F,\sqrt{10},\sqrt{161}\). The residue \(W_0\bmod n\) extends to an automorphism of \(A\) fixing \(F\), because \(W_0\equiv1\bmod4\) and \((W_0/71)=1\). By \(H\cap A=F\), choose its restriction to \(H\) arbitrarily in \(\operatorname{Gal}(H/F)\). The extension \(AH/A\) has odd degree, so the three independent squareclasses stay independent over \(AH\). We can therefore choose the lift with signs \((-,+,+)\). The resulting field is normal over \(\mathbb Q\), since the conjugate radicands differ by squares once \(\sqrt{10},\sqrt{161},i\) are present. Chebotarev realizes this lift at an oriented prime above infinitely many rational primes. Every such prime splits in \(F\), hence is a Gaussian split prime. [Chebotarev theorem, Lagarias–Montgomery–Odlyzko](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf?sequence=1)

This scope covers all rational unit congruences simultaneously for each finite modulus and all unramified abelian characters of \(F\). It does not impose arbitrary ramified Gaussian ray-class data or membership at the prescribed exponent in the Pell subgroup.

### Literal replay

At \(b=0\), the unchanged cofactor satisfies
\[
W_0\equiv50438881902789\pmod{68071821960380},
\qquad
W_0\bmod(4,71,4259,69911)=(1,16,2493,58073).
\]
In particular the negative \(4259\)-character is retained, and \(69911\) is a unit. The original verifier passed all 47 negative gates again, with \(2t+73\equiv4017\cdot4259\bmod4259^2\). No prime scan was used.


Run `python -I -S check.py` for exact literal residue and class-number controls. The Chebotarev primes match every finite collection of specified rational congruences and the unramified class constraint, not the frozen orbit's divisibility relation at one exact exponent. No norm or actual divisibility is certified.
