**Any hypothetical single covering prime for the fixed H91 escape has coindex \((r-(10/r))/\operatorname{ord}_r(B)>128\).** A separate branchwise identity now isolates the literal Pell phase from the exceptional lift, without forming an order-content integer. The earlier 450 certified orders remain unchanged.

The coindex cutoff is distinct from any cutoff on prime size.

### Exact branch identity

Keep \(Z(n)=A^{2j_*}B^{2n}\) and \(P(X)=X^4+356X^3+49286X^2+356X+1\). Suppose the **actual** \(Z(n)\bmod r\) is a root at a good prime. Let \(\rho\) be its simple Hensel lift, \(m=\operatorname{ord}_r(B)\), and \(s=v_r(B^m-1)\). Set \(k=m/\gcd(m,2n)\) and \(\tau=\rho A^{-2j_*}\). In the local quadratic algebra,
\[
\boxed{(r^s,V(j_*,n))=(r^s,\tau^k-1)=(r^s,\operatorname{Cyc}_k(\tau)).}
\]

Indeed, \(P(Z(n))\) differs from \(V\) by a unit, and the simple root makes \(P(Z(n))\) a unit times \(Z(n)-\rho\). Also \(\tau\equiv B^{2n}\pmod r\), which has exact order \(k\), and \((B^{2n})^k\equiv1\pmod{r^s}\). Raising the difference to the \(k\)-th power preserves it up to a unit because \(r\nmid k\). The cyclotomic factors belonging to proper divisors of \(k\) are units at this residue.

For \(m\mid2T\), the branch and truncated depth are constant throughout \(n\equiv n_e\pmod T\), which contains the coarse escape family. At a genuine depth-two prime, once the literal phase selects \(\rho\), **nonzero \(\tau^k-1\bmod r^2\)** is exactly the strict odd-depth condition. Equivalently, using the first norm-one logarithm \(L_r(U)=(U^{r-(10/r)}-1)/r\bmod r\), the condition is \(2j_*L_r(A)\ne L_r(\rho)\) because the exceptional lift gives \(L_r(B)=0\).

Both original \(j=99\) controls replay. Writing their unchanged exponents as \(n=b+199t\) gives the derived clock \(C=B^{199}\) of depth two. At \(k=99\), the two values of \((\rho/(A^{198}B^{2b}))^{99}\bmod199^2\) are \((1,131\cdot199)\) and \((1,0)\), matching exact \(V\)-valuations one and two. This calibrates the identity on actual Pell coordinates using a derived clock at the ordinary prime \(199\).

### Finite coindex certificate

The replay enumerates candidate **integers** \(r=k_0m+\chi\), with \(k_0\le128\), \(m\) in the necessary order domains, and \(\chi=(10/r)\). It applies the required parity, fifth-power, and reciprocity conditions and removes only previously protected primes or certified composites. It then computes the literal \(25V\bmod r\) and \(B^m\bmod r^2\) by modular powering.

| Stage | Candidate pairs |
|---|---:|
| After elementary filters | 40,177 |
| Also satisfy \(B^m=1\bmod r\) | 1,559 |
| Also give the literal root \(V=0\bmod r\) | 0 |
| Also give first-lift zero \(B^m=1\bmod r^2\) | 0 |

The two zero counts were checked separately. This is a complete **coindex** exclusion through 128, not a prime-height sieve. Larger coindices and rational \(w_1\) remain open.



Independent replay: python3 -I -B replay_coindex.py and python3 -I -B witnesses.py. The former exhausts candidate integers directly and filters only by proved necessary conditions and certified compositeness. Its zero literal-root result in the filtered modular set is sufficient without primality testing every survivor.
