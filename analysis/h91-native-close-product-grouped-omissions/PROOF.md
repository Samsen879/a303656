# One resultant covers nine simultaneous stock omission pairs

Extends #2601. Both original literal blocks and the true cap are kept.

**Two close stock products give an exact grouped exclusion and a fibre count.** Set $P=13\cdot61=793$ and $R=17\cdot47=799$. In both literal blocks and every ninth slice, one resultant per ordered choice $(s,t)=(P,R),(R,P)$ rules out all nine pairs of nontrivial omission divisors drawn from $s$ and $t$. The four gcd checks passed at the original signed cap.

### Grouped certificate

For any offsets with $sk_1+tk_2\equiv1\pmod d$, the two displacements
$
U=(xy)^{18}/G^{k_1},\qquad V=x^{-18}/G^{k_2}
$
cannot simultaneously have orders dividing $h_1\mid s$ and $h_2\mid t$. The offsets are $(133,-132)$ for $(793,799)$, and reversed for the other ordering.

Such a pair would give $U^s=V^t=1$ through the common cap. Hence $Z^{18}=G$ for $Z=x^{s-t}y^s$. With the original signed half-power $H$, the quotient $Z/H$ has ninth power 1. Its $3d$-th power is $\omega^{2s-t-1}=1$, so its cube is 1 through that cap. This fixes $\operatorname{tr}(Z^3)=C=-D_{1728}(38)$.

At the assigned trace, the single resultant is
$
C^2-XYC+X^2+Y^2-4,\qquad
X=D_{3m|s-t|}(T),\quad Y=D_{33s}(-356-T).
$
Its integral norm is coprime to the complete literal signed period in all four rows. The widths are **815,888** and **822,061** bits. The proof uses the assigned trace in the forward implication and does not infer an assignment from a scalar norm hit.

### Geometric consequence

The same certificate excludes the **entire affine stripe**
$
2((s-t)A+sB)=1\pmod d
$
for each ordering. For fixed primitive $A$, the $s$-stripe removes exactly $\varphi(s)$ primitive $B$-values when $2(s-t)A=1$ at every stock prime dividing $s$ and differs from 1 at every other stock prime. Otherwise it removes zero.

The two fibre sizes are **720** and **736**. Both can apply at the same $A$, removing **1,456** values except at the one intersection fibre, which loses 1,455. The total number of excluded primitive records is
$
\sum_{s\in\{793,799\}}\varphi(s)\prod_{q\nmid s}(q-2)-1.
$
The product ranges over stock primes. This is an exact exclusion in the stock coordinates and gives no distribution estimate for actual primes.

At native $p=8566145281$, auxiliary folds $x^{67},y^{43}$ preserve the original cube orientation and give displacement orders 29 and 37. Native weights $1363,1369$ combine the offsets $228,-227$ to 1. The line holds at signed depth one, with first nonzero higher digit $7875097313$. The unpowered units fail both tests at the same prime. The native folds differ from the literal full-block folds. The nine positives, 47 negative gates, and literal $e=73$ replayed. **$H_B$ remains unknown.**



Replay: `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-grouped-check`; then `python3 -I -B native.py --emit | /tmp/a303656-h91-grouped-check`. The small `python3 -B fibres.py` check independently confirms the literal stock fibre sizes and intersection. The archived native auxiliary control in the text is not a claim about literal full-block raw order.
