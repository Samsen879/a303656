**A joint order bound rules out any decomposition of the literal \(W_0\) with a small common period.** Its full prime-power orders have least common multiple greater than \(10^{336}\). The bound includes multiplicities and applies even when short relations can choose different signs at different primes. It leaves the raw norm question open. The exact missing certificate is a **saturated divisor of \(W_0\) congruent to \(3\bmod4\)**.

### Combining the branches

Let \(A=\prod_i p_i^{h_i}\mid W_0\), with distinct \(p_i\), and let \(d_i\) be the exact order of \(\epsilon=19+6\sqrt{10}\) modulo \(p_i^{h_i}\). Write \(\mathcal L_A=\operatorname{lcm}_i d_i\). If \(s\ge1\) and \(\mathcal L_A<(s+1)^2\), then
\[
\boxed{\log_2 A\le 4+18s.}
\]
This charges the whole block to **one** trace norm, rather than bounding each prime-power branch separately.

Indeed, the \(s+1\) residues \(0,E,\ldots,sE\bmod\mathcal L_A\) contain a repeat or a circular gap of size at most \(s\). This gives \(bE\equiv\pm a\bmod\mathcal L_A\) with \(1\le b\le s,\ 0\le a\le s\). The trace norm \(Q_{a,b}\) from the preceding step is consequently divisible by every \(p_i^{h_i}\), hence by \(A\). Its two real factors give \(0<|Q_{a,b}|\le2^{4+18s}\). Both divisibility and the height bound remain valid if the signs differ by branch.

There is also an exact sign-coupling rule, independent of the height argument. For fixed \(b\), choosing signs \(\sigma_i\in\{\pm1\}\) means solving \(a\equiv\sigma_i bE\bmod d_i\). By the generalized CRT, the signs must agree along every edge
\[
i\sim j\quad\Longleftrightarrow\quad \gcd(d_i,d_j)\nmid 2bE.
\]
Every choice constant on the connected components is admissible, and gives one class for \(a\bmod\mathcal L_A\). This identifies the independent sign choices before looking for a short representative.

For the literal \(W_0\), the real trace bound gives \(\log_2 W_0>9E\), and the exact integer comparison \(4+18\cdot10^{168}<9E\) holds. Taking \(s=10^{168}\) gives
\[
\mathcal L_{W_0}\ge(10^{168}+1)^2>10^{336}.
\]
More generally, any coprime block decomposition of \(W_0\) must satisfy
\[
9E<\sum_{\text{blocks }A}\bigl(4+18\lceil\sqrt{\mathcal L_A}\rceil\bigr).
\]
This restricts the joint periods of proposed branch families. It does not restrict Gaussian splitting by itself.

### The remaining parity certificate

A positive odd integer fails the two-square test exactly when it has a divisor \(A\equiv3\bmod4\) with \(\gcd(A,W_0/A)=1\). In one direction the block has an odd number of odd-valuation inert primes, whose valuations survive in the full integer. In the other direction one can take the full power of any inert prime of odd valuation.

A supplied divisor \(A\) can be checked without expanding \(W_0\). With \(D=(t+2)/W_0\), compute \(t+2\bmod DA^2\), divide the residue by \(DA\), and test whether the quotient is coprime to \(A\). This checks precisely whether the complementary block shares a prime with \(A\).

The literal raw \(1319\) block shows why saturation matters: \(1319\equiv3\bmod4\), but its raw valuation is two, and its full block \(1319^2\equiv1\bmod4\) supplies no veto. The oriented and \(4259\) characters do not produce a saturated \(3\bmod4\) block of \(W_0\).

The standalone `check.py` checked the joint sign rule on the removed full powers \(73^2,1319^2\). With \(b=1\), opposite signs give \(a=399320644\) modulo the joint period \(4695531842\), and the resulting trace norm is divisible by \(73^2 1319^2=9271186369\). The original 47 negative gates passed again, including \(e=73\). No new factor or tenth positive is claimed.

Run `python -I -S check.py`. Exact opposite-sign CRT and saturation controls use removed raw prime powers, not new factors of literal W0. The common-period lower bound is unconditional but cannot decide splitting.
