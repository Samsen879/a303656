# Exclude the actual uniform shifted-sign stock pattern in both H91 blocks

**A grouped resultant excludes a new stock-support pattern in both literal blocks and all three signed slices.** The excluded pattern can occur with unshifted word order $d$ or $d/13$, so it lies outside the bounded-order exclusion.

For the selected slice word $W=x^uy^\epsilon$, with $(u,\epsilon)=(1,-1),(2,1),(4,-1)$, put $G=G_0^9$. At every genuine full-block prime, **each** of $W^{18}/G$ and $W^{18}G$ must have an order divisible by some stock prime other than 13. Equivalently, if $x^9=G^A,\ y^9=G^B$, neither uniform sign is possible in
$
2(uA+\epsilon B)\equiv\pm1\pmod{d/13}.
$
The digit at 13 is unrestricted. The theorem leaves mixed signs across stock coordinates and the pure support of $W$ open.

### Common certificate

Set $h=13$ and $H=-\lambda^{576}$. At the original cap, $H^2=G_0$, $H^{9d}=1$, and $H^{3d}=\omega$, the original primitive cube. If $W^{18}/G^k$ has order dividing $h$ for $k=\pm1$, then $U=W/H^k$ satisfies $U^{9h}=1$ through that cap, and $(U^{3h})^{d/h}=\omega^{-k}$. Thus $U^{3h}$ is primitive cubic.

With $Z=\operatorname{tr}(W^{3h})$ and $C=-D_{1728h}(38)$, this gives
$
Z^2+CZ+C^2-3=0.
$
The same $C$ handles both signs. At the actual assigned trace, $Z$ also satisfies $Z^2-PZ+Q=0$, where
$
X=D_{3hum}(T),\quad Y=D_{33h}(-356-T),\quad P=XY,\quad Q=X^2+Y^2-4.
$
The resultant is $L^2+PLB+QB^2$, with $L=C^2-3-Q$ and $B=C+P$. All six integral norms have **942,936 bits** and gcd **1** with the complete literal signed period. The bit cap stayed at $2^{20}$. This excludes an assigned signed hit already modulo $p$; no conclusion about the assignment is drawn from a scalar norm hit.

The formal records $A=2,\ B=\epsilon(1/2-2u)$ have order $d$ and survive the six earlier affine tests, which all fail at coordinate 41. Changing only $B$ at 13 to $-2\epsilon u$ gives order $d/13$ with the same properties.

At native $p=8566145281$, the actual sector-7 word $W$ has order 1073. The auxiliary comparison $W^6$ gives a $+1$ displacement of exact order 29 and a cubic hit at physical depth one. Its $-1$ displacement fails at the same prime while the common cubic still vanishes. The native folds differ from the literal full-block folds. The nine positives, 47 negative gates, and literal $e=73$ replayed. **$H_B$ remains unknown.**



Replay: `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-twist-check`; then `python3 -I -B native.py --emit | /tmp/a303656-h91-twist-check`. This portable compact replay checks all six literal norm gcds and the actual byte-normalized input. The text reports separate native controls, not replayed by this exact compact driver. No claim about mixed signs or full H_B.
