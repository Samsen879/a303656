# Exact odd-torus restriction on prime factors of literal rank-7 C

**One structured partial-gcd test gives an exact restriction on the prime divisors of literal \(C\).** For every prime \(p\mid C\) with \((39929/p)=-1\), write \(\epsilon=(-1/p)\). Then
\[
\boxed{\quad (C/p)^2\not\equiv1\pmod{(p+\epsilon)/2}.\quad}
\]
Here \(C/p\) inside the congruence is the integer quotient. The restriction holds regardless of \(v_p(C)\). The test produced no proper divisor, so **literal \(C\) remains UNKNOWN**.

### Guaranteed prime detection

Set \(P=39929\). For the frozen conic seed \(y,z\), let \(\delta^2=-P\) and work modulo \(C\). The element
\[
\beta=(y+z\delta)/r
\]
has norm \(-1\), since \(y^2+Pz^2=M\equiv-r^2\pmod C\). For any odd exponent \(E\), write \(\beta^E=a+b\delta\). The four-factor test between \((1,0)\) and \((a,b)\) has labels
\[
b,\quad a,\quad Pzb-ya,\quad za+yb.
\]

For any prime \(p\mid C\) with \((P/p)=-1\), put \(m=(p+\epsilon)/2\). This is odd. **If \(m\mid E\), a specific label is guaranteed to vanish:**

- If \(p\equiv1\bmod4\), the \(-P\) algebra is a field and \(\beta^{p+1}=-1\). Thus \((\beta^E)^2=-1\). Both roots of \(-1\) lie in the base field, so \(p\mid b\).
- If \(p\equiv3\bmod4\), the \(-P\) algebra is split. Since \(p-1=2m\), the components of \(\beta^E\) are each \(\pm1\). Their product is \(-1\), so \(p\mid a\).

This coverage uses the exact norm sign and does not depend on the unknown order of the seed. A hit in \(b\) supplies a Gaussian root of \(-1\) on that support. A hit in \(a\) supplies a root of \(-P\).

I took \(E\) to be the odd part of \(C^2-1\). Because \(p\equiv-\epsilon\bmod m\), the condition \(m\mid E\) is exactly \((C/p)^2\equiv1\bmod m\). The single exponentiation used 2,497 modular quadratic multiplications and returned **\((1,1,1,1)\)** for the four gcds. This proves the boxed restriction. It also excludes either axis hit for **every odd divisor of \(E\)**, since both axes are preserved by odd powers.

The restriction has nonempty scope: \((P/C)=-1\), so at least one prime with \((P/p)=-1\) occurs to odd valuation. The test leaves open whether such a prime is Gaussian-split or Gaussian-inert.


Run `python3 -I -B verify.py` for the exact certificate. A separate arbitrary-integer 2×2 matrix implementation independently reproduced the four gcds. This is a prime-support restriction, not a factor of C or a sum-of-two-squares verdict. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Dependency on the collision decoder: #2343.
