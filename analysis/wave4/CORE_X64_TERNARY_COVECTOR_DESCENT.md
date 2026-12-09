# CORE-X64 — Exact ternary covector descent at dyadic and 3-primary square factors

Let \(Q(x,y,u)=x^2+y^2+3u^2\), and fix a legal \(d\) on \(n\equiv1\pmod{12}\). Write \(m=n-5^d>0\) and \(m=T^2h\), with \(h\) squarefree. Every represented row has odd \(c\), since an even \(c\) would give a two-square residual congruent to \(3\bmod4\). With \(c=2i+1\), the required ternary point is \((a,b,3^i)\). Its two-square residual is \(1\bmod4\), so zero is excluded on this progression. The target \(m=0\), if included in the exponent menu, has no legal \(c\).

## Sufficiency at every square factor

Suppose \(Q(v)=h\) for an integral vector \(v=(x,y,u)\), and \(3\alpha^2+3\beta^2+\gamma^2=T^2\). Set \(w=(3\alpha,3\beta,\gamma)\) and \(L=\alpha x+\beta y+\gamma u\). For the bilinear form \(B\) of \(Q\), we have \(Q(w)=Q(Te_3)\) and \(B(v,w)=3L\). The rational reflection in \(w-Te_3\) sends \(w\) to \(Te_3\). If \(w=Te_3\), use the identity. Hence the image of \(Tv\) is a rational vector with last coordinate \(L\), and \(T^2h-3L^2\) is a sum of two rational squares.

A nonnegative integer that is a sum of two rational squares is a sum of two integral squares. For a positive integer this follows by clearing denominators and observing that every prime \(p\equiv3\bmod4\) has even valuation in the numerator sum of squares and in the denominator square. Zero is immediate. In particular \(|L|=3^i\) suffices for the original row at \(c=2i+1\).

## Necessity when \(T=2^s3^k\)

Start with a represented point \((A,B,Z)\) of norm \(T^2h\), with \(Z=3^i\). Whenever its norm is divisible by 9, reduction modulo 3 forces \(3\mid A,B\), and reduction modulo 9 then forces \(3\mid Z\). Divide all coordinates by 3 and repeat \(k\) times.

When its norm is divisible by 4 and \(Z\) is even, reduction modulo 4 forces all coordinates even. Use the lift \(2I\). If \(Z\) is odd, exactly one of \(A,B\) is odd. Permute the first two coordinates to make \(A\) odd, and choose its sign to have \(A\equiv Z\bmod4\). The inverse point is
\[
\left(\frac{A+3Z}{4},\frac B2,\frac{Z-A}{4}\right).
\]
It is integral. The forward map \((x,y,u)\mapsto(x-3u,2y,x+u)\) multiplies \(Q\) by 4. Undo the signed permutation in the lift and repeat for each factor 4.

Compose these lifts, including the scalar 3 lifts, into an integral matrix \(M\) with \(Q(Mv)=T^2Q(v)\). Its last row \((\alpha,\beta,\gamma)\) obeys the dual norm equation, by taking the bottom diagonal entry in \(M D^{-1}M^{\mathsf t}=T^2D^{-1}\), where \(D=\operatorname{diag}(1,1,3)\). The last coordinate is exactly \(3^i\). This gives an equivalence for each \(i\) individually and requires no orbit transitivity.

## A growing failure of unpinned core existence

For each even \(d\ge0\) and every \(k\ge0\), take
\[
n=5^d+948\cdot9^k,\qquad n-5^d=(2\cdot3^k)^2\cdot237.
\]
Here \(237=3\cdot79=3^2+15^2+3\), and \(n\equiv1\bmod12\). Every legal odd \(c<2k+1\) gives residual of valuation \(c\) at 3. Every legal odd \(c>2k+1\) gives valuation \(2k+1\). At equality the residual is \(945\cdot9^k\), of valuation \(2k+3\). Thus the entire \(c\)-row for this \(d\) fails despite the represented squarefree core, for arbitrarily large \(T\). The same obstruction at \(k=0\) holds throughout the positive offset class \(n-5^d\equiv30\bmod81\) within \(n\equiv1\bmod12\). The calculation concerns a single \(d\). At \(n=949\), for instance, the \(d=0\) row fails and the \(d=1,c=1\) row works with \(a=29,b=10\).

The open point for general targets is to select a genuine \(d\) and obtain a power coordinate rather than merely a ternary core point. The equivalence above supplies no such selection.

## Narrow correction to #3881

The full physical menu section of [#3881](https://github.com/Samsen879/a303656/pull/3881) incorrectly forces the parity of \(d\) from \(n\bmod24\). For odd \(c\), \(3^c\equiv3\bmod8\), and \(5^d\bmod8\) is 1 or 5 according to the parity of \(d\). For either \(n\equiv1\) or \(13\bmod24\), the two parities give residues 1 and 5 in some order, both allowed for two squares. The equations \(37=5^2+2^2+3+5\) and \(49=6^2+3^2+3+1\) contradict the asserted parity in each class. The odd-\(c\) and zero-residual conclusions modulo 4 still hold.
