**There is an exact limit to what cyclotomic Fourier refinements can distinguish, even if \(N\) is allowed to reach \(10n\).** On the frozen H91 orbit, I found two different prime ideals, over **3041 and 4561**, that remain in the same block at every refinement order where both primes are good. At \(t=0\), the original square congruence admits opposite signs at those two components. No single Fourier assignment, or combination of block labels from several refinement orders, can encode that local choice without an exception.

### The exact partition at a fixed height

Let \(n=E+St\), \(M=10n\), \(\eta=19+6\sqrt{10}\), and \(K=\mathbb Q(\sqrt{10})\). Consider the prime ideals \(\mathfrak p\mid(\eta^M-1)\) whose residue characteristic is prime to \(10M\). Write \(r_{\mathfrak p}\) for the order of \(\eta\bmod\mathfrak p\).

The complete address of \(\mathfrak p\) is its order \(r_{\mathfrak p}\), together with one extra sign label when \(40\mid r_{\mathfrak p}\). That label is the factor containing \(\eta^{r_{\mathfrak p}/40}\bmod\mathfrak p\) among
\[
f_\pm(T)=T^8+5T^6+7T^4+5T^2+1
 \ \pm\sqrt{10}(T^7+2T^5+2T^3+T).
\]
For any finite set of these prime ideals with \(c\) distinct complete addresses, the number of sign patterns realizable by the Fourier construction is **exactly \(2^c\)**. In particular,
\[
c\le \tau(M)+\tau(M/40)
\]
on the frozen orbit. The same bound applies if the order and all block labels may depend on \(t\), or if several refinements are combined.

**Proof.** The cyclotomic intersection formula gives \(K\subseteq\mathbb Q(\zeta_r)\) exactly when \(40\mid r\). To see the conductor directly, write \(\sqrt{10}=\sqrt2\sqrt5\) using \(\zeta_8+\zeta_8^{-1}\) and \(1+2(\zeta_5+\zeta_5^{-1})\). The automorphism 17 modulo 40 fixes \(\zeta_8\) and negates \(\sqrt5\). The automorphism 21 fixes \(\zeta_{20}\) and negates \(\sqrt2\). Every proper divisor of 40 divides 8 or 20, so no proper divisor contains \(K\). Thus \(\Phi_r\) has one orbit over \(K\) when \(40\nmid r\), and two when \(40\mid r\). The map \(\zeta_r\mapsto\zeta_r^{r/40}\) distinguishes those two orbits because its restriction retains the action on \(\sqrt{10}\).

At refinement order \(N\mid M\), the variable is \(\eta^k\) for \(k=M/N\), and the reduced order is \(d=r/\gcd(r,k)\). When \(40\mid d\), its orientation is determined by the old orientation because
\[
(\eta^k)^{d/40}
  =(\eta^{r/40})^{k/\gcd(r,k)}.
\]
The exponent on the right is a unit modulo 40, so it applies the same permutation of the two labels at every component with that complete address. When \(40\nmid d\), the order alone determines the block. Hence each refinement coarsens the complete partition. Conversely, \(N=M\) realizes the complete partition itself. The Fourier polynomial \(NJ-(T^N-1)TJ'\) takes the assigned value \(N^2\epsilon\) modulo the **square** of each factor. The derivative supplies the carry while retaining the same sign on all components with the same address.

### Frozen obstruction and replay

For the selected components over 3041 and 4561, the complete address is \((760,+)\). The common order divides both \(10E\) and \(10S\). Both primes stay good throughout the frozen orbit except at \(t\equiv2682\bmod3041\) and \(t\equiv1980\bmod4561\), respectively. The square-modulus controls below use \(t=0\), where both valuations are exactly one.

For the anchored data \((a,b,H)=(56,325,43192)\), prescribing \(+G\) at the first component and \(-G\) at the second is locally consistent. Both are roots of the original congruence, the signs are distinct because \(G\) is a unit, and CRT combines these two components. Any Fourier prescription must instead agree at the pair. Its least possible correction modulus **on this pair alone** is 3041. This shows a strict limitation of the representation tool. The signs of a hypothetical integer square remain undetermined.

I reran the nine positive identities, 47 protected negative checks, and the \(e=73\) control. This standalone checker reproduces the new frozen arithmetic and tests all 760 power residues, which covers the power map for every refinement order on this pair.

Run `python3 -I -B check.py` and `python3 -I -B h91_crossphase.py`. Root exact controls passed; independent proof audit pending. Builds on #1967 for the carry.
