# Exact one-branch pairing obstruction to separate-root Kummer survival

**The mixed signature is impossible whenever the frozen enlarged coset meets at most one of the two \(Z^2\)-branches.** The reason is specific to the frozen exponents: the index-seven test is constant on all enlarged-coset roots in a branch, even when the index-five test varies. This covers, in particular, every good prime in the #1445 regime with \((3036/p)=-1\). I did not verify a mixed witness in the remaining two-branch regime. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/blob/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane/verify.py)

## The pairing identity

Use #1445’s notation \(B=2M,\ a=\varepsilon^{2R},\ n=p-1,\ d=\gcd(n,B)\), and \(G=G_p\). Assume \(p\equiv3\bmod4\), the Pell field splits modulo \(p\), \(35d\mid n\), and \(\varepsilon\in G^{35}\). The frozen integers satisfy \(v_7(B)=1\) and \(7\mid2R\). In particular \(v_7(d)=1\) and \(a\in G^{49}\).

For a determinant root \(\xi=U+Z\theta\) in \(aG^d\), put \(y=\xi/a\). Roots with the same \(Z^2\) lie among \(\xi,-\xi,\xi^{-1},-\xi^{-1}\), by the Pell equation. Their quotients by \(a\) therefore lie among
\[
y,\quad -y,\quad a^{-2}y^{-1},\quad -a^{-2}y^{-1}.
\]
Whenever two of these quotients belong to \(G^d\), the relevant multiplier \(-1\), \(a^{-2}\), or \(-a^{-2}\) belongs to \(G^d\) as well as \(G^{49}\). But
\[
G^d\cap G^{49}=G^{7d}.
\]
The index-seven test is therefore invariant under each pairing operation within the enlarged coset.

If there is only one represented branch and any root passes seven, then **every** enlarged-coset root passes seven. A root passing five is then a common root in \(aG^{35d}\). A convenient sufficient condition for one branch is \((3036/p)=-1\), since the two possible values \(U^2=-44\pm10\sqrt{-11}\) have product \(3036\). The pairing argument also applies when both field branches exist and just one meets the enlarged coset.

There is a further necessary test in the two-branch case. A mixed signature requires a cross-branch quotient \(r=\xi_1/\xi_2\) in \(G^d\setminus G^{7d}\). Its trace is \(r+r^{-1}=2(U_1U_2-250Z_1Z_2)\), where \((U_1U_2)^2=3036\) and \((250Z_1Z_2)^2=3125\). Eliminating the trace gives
\[
r^8-49284r^6+28166r^4-49284r^2+1=0.
\]
Thus even with two represented branches, one can rule out the mixed signature if every root of this octic in \(G^d\) belongs to \(G^{7d}\). This is a necessary quotient test. It leaves the existence of a genuine mixed signature in the remaining regime open.

## Native controls

At \(p=3486631751\), the enlarged coset contains both members of the inverse pair with \(U=2531070251\), \(Z=\pm968402860\). Their seventh-test values are \(2206019065\) and \(3341040820\), inverse nonidentity elements. At \(p=69555585751\), both field branches exist, with \(Z^2=31943567577,62652029044\), but only the first meets the enlarged coset. Its sole root passes seven and fails five.

I replayed both controls using the [pinned verifier directory](https://github.com/Samsen879/a303656/tree/97e535952ed09c24a4bb191fce80ea26f3c8bb20/analysis/h91-pell250-square-direction-plane).


`verify.py` reproduces both native controls and the quotient-octic constant. Genuine mixed two-branch case remains open.
