# Four fixed-square classes under the original D13 quotient

Use u=p*q, E as in the exact signed state191, Q=N/E, and let a=g*Q, b=13*H*E. For a genuine quotient e=E*u dividing N the original trace is T=a/u-b*u. Its difference from the fixed trace square satisfies the integral identity

    u^2*(T^2-(a-b)^2) = (u-1)*(u+1)*(b*u-a)*(b*u+a).

At an odd prime not dividing 2*a*b*(a^2-b^2)*Delta_-*Delta_+, the four classes u=1,-1,a/b,-a/b are distinct. The literal lower and upper radicands in each class must have the same two quadratic characters as the fixed Delta_±. A negative character excludes that entire native class. Two positive unit characters give only separate local square lifts, not a global integer solution. The last two classes do not require order reuse.

On the original receiver, a and b are coprime, M33 divides Q and is coprime to Q/M33, and M33 is coprime to b. For any true stock product u dividing M33, a±b*u=u*(g*k±b), with the remaining stock coprime to the latter factor. Hence gcd(M33,a±bu)=u, preserving multiplicity and the literal quotient. This is not a replacement for actual membership when u is only a projection.

At 37 the genuine coefficients give a/b=17, and both fixed radicands equal 6, a nonsquare. This excludes both extra classes 17 and 20. At the native order label 292021, the extra classes 202116 and 89905 fail the upper square and are distinct from the reuse classes ±1. The two original prime projections in check.py retain both signed physical roles and all four earlier Jacobi signs +1, but fail the new mod-37 check. They are not true stock divisors; no whole phase is retired.

Run python3 -I -B check.py AXES_JSON with the byte-pinned source in [#3238](https://github.com/Samsen879/a303656/pull/3238). base_controls.py is its byte-identical published arithmetic replay.
