# Exact auxiliary norm-square split classification for the literal cofactor

**The original rank-7 cofactor \(C\) remains UNKNOWN.** The known root \(2370\) of \(-M\bmod C\), where \(M=C-2370^2\), gives an exact test that needs no second root as input. I proved that the test is complete at norm \(C^2\) and that it cannot produce a proper split for the literal \(C\). More generally, every proper oriented block in the auxiliary order has a class of order divisible by an odd prime. Thus an auxiliary class-group certificate using only powers of two cannot expose a proper block.

### One known root and a norm certificate

Let \(u\ge2\) be even, \(M>2u^2\) be prime with \(M\equiv1\pmod4\), and \(n=M+u^2\). Write \(\theta=\sqrt{-M}\). The exact identity \(N(u+\theta)=n\) gives the root \(u\bmod n\).

Given a primitive norm certificate
\[
x^2+My^2=n^2,\qquad \gcd(x,y,n)=1,
\]
compute \(d=\gcd(n,x-uy)\). At every \(p^e\parallel n\), the two factors \(x-uy\) and \(x+uy\) cannot both be divisible by \(p\). Their product is divisible by \(p^e\). Consequently \(d\) is saturated, and a proper \(d\) gives the ambiguous form \([d,0,n/d]\) of discriminant \(-4n\), swapping the endpoints if needed. A sign \(d\equiv3\pmod4\) certifies odd inert support.

**A proper split comes from this certificate exactly when \(M+2u^2\) is a square.** To see this, take \(x,y\ge0\). Reduction modulo the prime \(M\) gives \(x\equiv\pm u^2\bmod M\), and \(x\le n\). This leaves exactly three candidates:

| \(x\) | \(y^2\) | Outcome |
|---:|---:|---|
| \(u^2\) | \(M+2u^2\) | If \(y=s\) is integral, \(n=(s-u)(s+u)\) is a proper saturated split |
| \(M-u^2\) | \(4u^2\) | The known full orientation, up to conjugation |
| \(M+u^2\) | \(0\) | Nonprimitive |

The first row is primitive since \(\gcd(u,n)=1\). Its two factors are positive, coprime, and greater than one. For literal \(C\), \(M\equiv5\pmod8\), so \(M+2u^2\equiv5\pmod8\). That rules out the only proper-split row. I independently reran `primecertisvalid` on the frozen certificate and checked that its certified integer is exactly this \(M\). [Frozen \(M\) primality certificate](https://raw.githubusercontent.com/Samsen879/a303656/be9f280ca12a218554c8fdfa7d69ccb66cf95207/analysis/rank7-prime-real-disc-2370/M_ecpp.json)

### Consequence for the auxiliary class group

For a proper saturated split \(n=de\), put \(J_d=(d,\theta-u)\) in \(\mathbb Z[\theta]\), and define \(J_e\) likewise. The product \(J_dJ_e=(\theta-u)\) is principal, so the mixed ideal \(I=J_d\overline{J_e}\) has class \([I]=[J_d]^2\). If \([J_d]^4=1\), a generator of \(I^2\) supplies a primitive norm-\(n^2\) certificate with that proper split. Primitivity follows because \(I\) uses just one orientation over each \(p\mid n\), and its generator has opposite choices on the two blocks. The literal calculation therefore rules out \([J_d]^4=1\) for every proper \(d\).

For this prime \(M\), the ambiguous-form classification gives only one nonidentity order-two class in discriminant \(-4M\), the dyadic class. It has no square root. If it did, representing that square root by an integral ideal of odd norm \(a\) would give a principal product of norm \(2a^2\), hence \(x^2+My^2=2a^2\). Modulo eight the right side is \(2\), which the left side cannot attain for \(M\equiv5\pmod8\). An odd-norm representative exists because a primitive form takes an odd value on one of \((1,0),(0,1),(1,1)\). Thus the auxiliary class group has 2-primary part of order exactly two, and every proper \([J_d]\) has a nontrivial odd-order component. This conclusion concerns the auxiliary order of discriminant \(-4M\). It gives no sign for the unknown blocks of \(C\).

### Replay


Run `python -I -B verify.py`. The stated M primality comes from the pinned #1178 certificate, root verified in the earlier chain. The tests exclude only this auxiliary 2-primary route, not arbitrary raw Gaussian norms.
