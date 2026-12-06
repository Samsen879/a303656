# Extract a second Pell split and characterize simultaneous failure by ordinary principality

For the uniform positive-Pell branch a second gcd on cb mod C can still give a proper factor. Both exact extraction routes fail iff the literal norm-1185 ideal is ordinarily principal, equivalent to a displayed explicit binary norm-form equation. Three distinct exact controls replayed. No literal principality, factor or C/T decision.

**The uniform midpoint has a second factor test.** If it gives \(Ca^2-Nb^2=1\), use the residue \(cb\bmod C\), where \(c=2370\). This is a square root of \(1\), and its two sign blocks can split \(C\) even when the fundamental unit’s real coefficient is \(-1\bmod C\). The previous cycle replay already computes \(b\bmod C\), so the additional work is two gcds.

I also proved that, for the literal input, **both Pell factor tests fail exactly when the norm-\(1185\) ideal \(J\) is principal in the ordinary class group**. This is a stronger condition than principality of \(J^2\) in the narrow class group. I have not decided ordinary principality or recovered a literal factor. **\(C\) and \(T\) remain UNKNOWN.**

### Exact descent for the remaining branch

Put \(k=c/2=1185\), \(D=CN\), \(\theta=\sqrt D\), and \(w=(1+\theta)/2\). The ordinary principality test is the explicit binary form equation
\[
F(v,j)=k v^2+C vj+Ck j^2=\pm1.
\]
Indeed, \(J=(k,(C+\theta)/2)=(1185,w-16)\), and \(kv+j(C+\theta)/2\) has norm \(kF(v,j)\). It generates \(J\) exactly when \(F(v,j)=\pm1\).

Suppose the uniform branch holds and the second factor test is also trivial. Choose signs so \(ca\equiv-1\bmod N\) and \(cb\equiv-1\bmod C\). Set
\[
g=\gcd(ca-1,cb-1),\qquad u=(ca-1)/g,\quad v=(cb-1)/g .
\]
Then \(g,u,v\) are units modulo \(c\), and \(u\equiv v\bmod c\). Write \(A=Cu^2-Nv^2\) and \(B=Cu-Nv\). Substitution gives \(gA=-2B\), and the identity \(B(u+v)-A=c^2uv\) yields
\[
A(a+b)=-2cuv .
\]
By the chosen signs, \(v\) is coprime to \(C\) and \(u\) is coprime to \(N\). Thus \(A\) is coprime to \(CN\), and primitivity gives \(\gcd(A,uv)=1\). Consequently \(A\mid2c\). Also \(c\mid A\) and \(A\equiv4\bmod8\), so \(A=\pm2c\). Substituting \(u=v+cj\) gives \(F(v,j)=\pm1\), with \(v,j\) both odd.

Conversely, an ordinary generator \(\gamma\) of \(J\) can always be given the required parity. The known generator \(\alpha=(M+\theta)/2\) of \(J^4\), where \(M=(C+N)/2\), reduces to \(1+w\) in \(\mathbb Z[w]/2\simeq\mathbb F_4\). Replace \(\gamma\) by \(\gamma^9/\alpha^2\). It still generates \(J\), and its residue is \(1+w\), so its coordinates \(v,j\) in the form above are odd. For \(S=F(v,j)=\pm1\), put
\[
u=v+cj,\qquad g=-S(Cj+cv),\qquad
a=\frac{1+gu}{c},\qquad b=\frac{1+gv}{c}.
\]
The form equation modulo \(k\), together with the odd parities, gives integrality. Substitution proves \(Ca^2-Nb^2=1\) and \(ca\equiv-1\bmod N,\ cb\equiv-1\bmod C\).

Finally, all integral generators \(Nb+a\theta\) of norm \(-N\) generate the same ramified ideal. Their ratios are norm-one units. In the uniform branch these units change \(cb\bmod C\) only by a global sign, so the second split is independent of the generator. This makes the ordinary-principality criterion an exact test of failure for the two Pell extractions, while leaving the two-square question separate.

### Standalone replay

The control \(1769\) has a uniform Pell unit but its relative generator splits \(1769=29\cdot61\). The control \(161\) has nontrivial \(k=5\), an ordinary generator, and a trivial second split. The final control exercises the parity correction.

Run `python3 -I -B check.py` in this directory.
