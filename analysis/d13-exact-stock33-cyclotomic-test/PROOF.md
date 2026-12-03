# Exact cofactor-aware divisibility for the original block 33

Let x=3^72, Y=x^19, Q=x^2-x+1, K=34226703361 and M the actual owner-33 stock from the signed D13 source. For every positive integer u, u divides M if and only if K*u divides Y^2-Y+1 and gcd(K*u,Q)=1. This does not require u or K to be prime.

Write f(X)=X^2-X+1. The polynomial identity f(X^19)=f(X)*Phi_114(X) follows from the orders of the roots. Here Phi_114(3^72)=Phi_8208(3)=K*M, confirmed against the exact native stock. For a root z of f, z^19=z and z^18=1. Differentiating the identity and evaluating at z gives Phi_114(z)=19, so Phi_114(X) is 19 modulo f(X). Since x=1 modulo 19, Q=1 modulo 19; consequently Q and Phi_114(x) are coprime. Now cancel the exact factor Q in f(Y)=Q*K*M under the stated coprimality test.

The true owner-30 stock divides Y+1, which is coprime to f(Y) since 3 divides Y. The authentic stock values themselves are exact counterexamples to transferring the wrong owner's certificate. In particular, the whole owner-30 stock satisfies Y^3=-1 modulo itself, thus passes the half-power sign at 4104, but is coprime to the true owner-33 stock.

For native prime p at or above 296728550909, test equivalently that the multiplicative order of 3 modulo p is exactly 8208. Such p divides neither K nor 8208, so distinct cyclotomic factors have disjoint roots. This says nothing about the native signed phase or physical height. The two original square checks on the literal quotient are still required.

Run the exact scalar controls with python3 -I -B check.py. The optional sole argument is the byte-pinned stocks.json from the native input overlay described in [#3203](https://github.com/Samsen879/a303656/pull/3203).
