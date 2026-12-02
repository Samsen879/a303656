# Exclude rational graphs between the literal H91 residual twists

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `python3 -I -B replay.py`; the standard-library root replay completed with exit code 0.

**The original matching rule fails for every $h$ in a specified literal $w_1$ subfamily.** It forces $-K/3$ to be a nonsquare at $433$. A single block lift removes that obstruction at **every prime dividing $T(k)$** without factoring $T(k)$. The revised representative still fails the residual square test.

### A fixed-$k$ obstruction and a block lift

For the previous representative, $k\equiv353\bmod433$ and $T(k)\equiv391\cdot433\bmod433^2$. Write $t=T(k)$ and $x=u+Mh$. Whenever $x\equiv r\bmod t^2$, the identities $g(r)=t\,g(s)$ and $g(x)=MZ(h)/1331$ give
$
-\frac{K}{3}\equiv \frac{1331J}{81M}\equiv405\pmod{433}.
$
This is a nonsquare. The same obstruction applies to every $k$ in the earlier CRT family with $k\equiv353\bmod433$, for every $h$ using the original matching rule.

Exact valuation matching permits a different lift. Put $x\equiv r+ty\bmod t^2$. Then
$
\frac{g(x)}t\equiv g(s)+y\,g'(r)\pmod{|t|}.
$
Since $\gcd(t,\Delta)=1$, the derivative is invertible modulo $|t|$. Choose
$
y\equiv\frac{-3M/1331-g(s)}{g'(r)}\pmod{|t|}.
$
This gives $-K/3\equiv1\bmod |t|$, preserves the selected roots and exact valuations at every prime of $t$, and retains the other CRT conditions. On the least positive revised representative, the earlier $2473$ veto disappears and the $29$ nonsquare survives. The residual integer is $12\bmod17$, a nonsquare. That is a square-test certificate, rather than an identification of an odd divisor at $17$.

### Obstruction to any rational graph

The residual equation $Z(h)=-3T(k)y^2$ compares the curves $Y_1^2=-3T(k)$ and $Y_2^2=Z(h)$. They are the literal cubic’s twists by $J$ and $11M$, respectively. Their good reductions at $17$ have **23** and **13** points, so the two curves are not $\mathbb Q$-isogenous. [Sutherland’s elliptic-curve notes](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/pages/lecture-notes-and-worksheets/)

Consequently there is no nonconstant rational-function graph $h=f(k)$ with $Z(f(k))/(-3T(k))$ a square in $\mathbb Q(k)$. Such a graph would induce a nonconstant morphism between the two projective elliptic curves and hence an isogeny after translation. The same argument rules out a graph in the reverse direction. This obstruction covers rational graphs of every degree and leaves isolated rational pairs open.


Two nonisogenous literal twists rule out both directions of nonconstant rational-function graph, with independent reduced point counts and a block-lift correction. Isolated rational pairs and global Kummer status remain open. Dependencies: #2424 and #2433.
