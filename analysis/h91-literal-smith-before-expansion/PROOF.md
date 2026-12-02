The literal \(m=5\) full-top intersection reduces exactly to one scalar gcd, with the assigned spectral roots and every prime-power cap intact. I verified a concrete obstruction to computing that gcd by progression CRT. **The literal block remains unresolved.**

### Exact intersection before expansion

Keep the frozen \(E,S\), and write \(d=S/(657\cdot275\gcd(E,S))\), \(Q=10368\), and \(P=\Psi_{Qd}(38)\). The signed Pell descent identifies \(P\) as the full physical \(t=d\) factor at its original depth.

In \(A=\mathbb Z[T]/(T^2+356T+49284)\), set
\[
f=\Psi_{45d}(T),\qquad j=\Psi_{99d}(-356-T).
\]
Let \(s_1\mid s_2\) be the Smith invariants of the two-row matrix with columns \(f,Tf,j,Tj\) in the basis \(1,T\). The exact result is
\[
\boxed{\gcd(P,s_1)=1,\qquad \Delta_5=\gcd(P,s_2).}
\]

The Pell axis contributes a scalar because \(\Phi_{Qd}(X)=X^{\varphi(Qd)/2}P\) in \(\mathbb Z[X]/(X^2-38X+1)\), where \(X\) is a unit. Tensoring its quotient with \(A/(f,j)\) gives \((\mathbb Z/\Delta_5)^2\). At a prime of \(P\), the two distinct spectral orders can match together at only one trace root. The conjugation in \(j\) enforces the assignment, and the local quotient takes the minimum of the physical and the two spectral depths. The same formula with \(45d\) replaced by \(225d\) applies to the \(m=25\) block.

### What the CRT comparison establishes

Every prime of \(\Delta_m\) is \(1\bmod B_m\), where \(B_m=20736\cdot11md\). On the **actual frozen inputs**, I verified
\[
P\equiv R_{45d}\equiv R_{225d}\equiv R_{99d}\equiv1
\pmod{B_{25}},\qquad R_n=\operatorname{Res}(F,\Psi_n).
\]
Thus the progression residues are compatible with the entire smaller spectral norm surviving. If an independent argument proves \(\Delta_5<R_{45d}\), the same congruence would give \(\Delta_5\le R_{45d}/(B_5+1)\). The CRT test supplies no such strict inequality.

For the stock primes \(q\mid d\), deleting \(q\) from each conductor leaves an order greater than \(q^4\). The corresponding primitive read is therefore a unit in the relevant residue field of degree at most four. The cyclotomic reduction raises that unit’s scalar value or norm to the \((q-1)\)-st power. For \(256,81,25,11\), the replay groups the Möbius product by a Dickson cycle of length at most 128. It uses \(O(89L)\) updates on \(O(89)\)-bit weights for cycle length \(L\). 

**Cost.** With a supplied \(b\)-bit modulus, exact folded deletion takes \(O(\log d(1+\log\omega(d)))\) fixed-rank modular operations and a constant number of \(b\)-bit gcds. An expanded Smith implementation starts with a physical generator exceeding \(2^{766}\) bits. Even expanding the smaller assigned spectral row first requires a coefficient exceeding \(2^{760}\) bits in the fixed basis \(1,T\). The rank reduction leaves the global scalar gcd to be evaluated.



Root arithmetic replay of the literal CRT residues: python3 -I -B native_crt.py. No actual literal block is evaluated and the full gcd stays open.
