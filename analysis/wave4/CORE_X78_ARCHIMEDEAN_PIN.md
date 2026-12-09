# CORE-X78 — Local solubility above the exact power-coordinate pinning threshold

Use \(F(a,t,b)=a^2-ab+b^2+t^2\), \(z=a-b\), and \(x=a+b\). Then \(4F=x^2+4t^2+3z^2\). The plus cross-term convention is obtained by replacing \(b\) with \(-b\). Whenever \(n\equiv1\bmod12\), set \(m=n-5^d>0\). The radius for \(z\) on \(4F=m\) is \(H=\sqrt{m/3}\), attained on the real ellipsoid. For a legal pin \(u=3^i\le H\), the interval \([-H,H]\) forces \(z=u\) from \(z\equiv u\bmod q\) exactly when \(q>H+u\), if using the interval and congruence alone and demanding the signed pin. If \(q\le H+u\), then \(u-q\) is a second integer in the interval. Thus the exact signed threshold is of square-root size even with the sharp radius. Physical choice of \(d\) cannot ensure \(m=o(n)\) uniformly: take \(n\equiv1\bmod12\) in \([2\cdot5^D,2\cdot5^D+11]\) for \(D\ge2\). Every physical \(d\) has \(5^d\le5^D\) and \(m\ge n/2\).

## Infinite failure of local-to-global existence at the pinning level

Take any integer \(s\equiv1\bmod9\), \(t=s^2-235\), and \(n=1+4(t^2+237)\). At \(d=0\), put \(m=n-1\). We have \(9\mid t\), \(m\equiv57\bmod81\), and \(n\equiv1\bmod12\). There is an unpinned integral point, since \(m=30^2+4t^2+3\cdot4^2\), corresponding to \(a=17,b=13\).

For every legal pin \(u=3^i\), and every \(q=2^j5^\ell>H+u\), the affine condition \(F=m/4,\ z\equiv u\bmod q\) is soluble over every \(\mathbb Z_p\). At \(p=2\), \(R=m-3u^2\equiv1\bmod4\). Choose \(2t'\) equal to 0 or 2 so that \(R-4t'^2\equiv1\bmod8\), take its odd 2-adic square root \(x\), and set \(z=u\). At \(p=5\), take \(\iota^2=-1\) in \(\mathbb Z_5\) and solve \(x+2\iota t'=1,\ x-2\iota t'=R\), again with \(z=u\). In both cases \((a,b)=((x+u)/2,(x-u)/2)\) is integral over the relevant local ring. At all other primes the unpinned integral point works because \(q\) is a unit. The exact pinned slice also has a real point whenever the pin is legal.

An integer in the affine lattice would have \(z=u\) by the radius bound. For \(i=0\), the residual \(R=m-3\) has exact \(v_3(R)=3\), since it is \(54\bmod81\). For \(i\ge1\), \(v_3(R)=1\), since \(m\equiv3\bmod9\). Every such residual is positive and cannot be a sum of two squares. Even \(c\) at this \(d\) gives residual \(3\bmod4\), and equality to zero is impossible since \(4\mid m\). Hence the entire \(d=0\) row fails. The valuation mechanism is the one used at a single row in [#3896](https://github.com/Samsen879/a303656/pull/3896). Here it gives a failure in the precise affine lattice at arbitrarily large pinning levels, with genuine local points even at every prime outside the level.

## Direct construction at a different physical exponent

The same targets all have the identity
\[
n=(2t-1)^2+(2s)^2+3+5,
\]
obtained from \(s^2=t+235\). This gives a pointwise construction on the entire specified family and shows why a failure of the affine existence theorem at one physical exponent leaves exponent selection essential. The family does not settle exponent selection on all \(n\equiv1\bmod12\).
