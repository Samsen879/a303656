The frozen H91 orbit gives an exact infinite-depth separation. On one fixed ladder chart, every finite panel of \(161263\)-adic divisibility requirements has an integer solution with **finite even** valuation at \(161263\) and a unit at \(10079\). The nested closed panels have a profinite solution, but no integer solution. Moreover, an effective \(C>0\) gives the height bound \(t+2\ge \exp(k/C)\) for any integer witness at depth \(k\).

### What survives at infinite width

Each modular read of \(W(t)\) has a finite period, so it extends continuously to profinite indices. An exact odd valuation is a congruence cylinder. Therefore, **if prescribed odd-valuation cylinders cover an entire profinite chart, a finite-prime, finite-depth subcover exists** by compactness. Conversely, integer feasibility of every finite panel gives a profinite point avoiding odd valuations, with \(r\)-adic zeros allowed. The condition “finite even valuation” can lose its solution at such a zero.

Triangular lifting gives a constructive statement for ordinary rows. Start from a compatible seed and handle any requested physical prime dividing its modulus before proceeding. Process the remaining ordinary simple-hit rows in increasing prime order. At \(r\), append its base phase period. Earlier rows cannot have fixed an \(r\)-adic digit, since their periods divide \(p\pm1<r\) and their private lifts use only \(p\). If the new phase is a unit, freeze it. At a hit, use two private digits to freeze exact valuation two. The nested charts give a profinite solution with **finite** even valuations on the repaired layer. The bound of two new private digits per row controls local precision; it places no bound on integer representatives. Intrinsically locked rows remain a separate requirement.

### Frozen depth trap and height bound

Put \(p=10079,\ q=161263\). Retain
\[
t\equiv43494\pmod{811\cdot1621},\qquad
t\equiv0\pmod{5039},\qquad t\equiv3013\pmod p.
\]
The \(p\) row stays a unit. Writing \(t=3013+pu\), the \(q\) row has ordinary depth one and normalized slope \(143514\bmod q\). If \(q^k\mid W(t)\), the next digit obeys
\[
\frac{W(t+p q^{k-1}z)}{q^k}
\equiv \frac{W(t)}{q^k}+143514z\pmod q.
\]
There is one digit continuing the zero and another giving exact valuation \(k\). The first zero digits of \(u\), least significant first, are \(130268,112304,30385,61106\).

Thus every finite depth can be met with exact even valuation at or above that depth. The infinite closed intersection has \(W(t)=0\) in \(\mathbb Z_q\), whereas \(W(t)>0\) for every ordinary integer \(t\ge0\). Requiring finite even valuation as well makes the infinite intersection empty even profinitely.

The height bound follows from a fixed-prime logarithmic form. Put \(y=\gamma^{2(E+St)}\), so \(F(y)=10000y^2W(t)\). At a \(q\)-hit, exactly one root \(\alpha\) of \(F\) reduces to \(y\), since \(q\) is outside the discriminant support. The valuation is therefore that of \(\gamma^{2(E+St)}\alpha^{-1}-1\). Apply Yu’s Theorem 1 in the fixed splitting-field compositum containing \(i\). Both bases are algebraic units and the product differs from one since \(W(t)>0\). Taking the maximum over the four roots gives \(v_q(W(t))\le C\log(t+2)\) with an effective constant. This is a fixed-\(q\) bound, with no uniform claim as \(q\) varies. [Kunrui Yu, *p-adic logarithmic forms and group varieties II*, Theorem 1](https://doi.org/10.4064/aa-89-4-337-378)


### Independent replay and scope

`python3 -B verify.py` reconstructs the exact ordinary slope, six zero digits, actual finite even-valuation points on the preserved ladder, and the squarefreeness of F modulo q. The use of Yu fixes one prime and one splitting field; no uniform estimate or numerical constant is asserted. The infinite trap is for this additional fixed-prime divisibility family, not itself a classification of all Gaussian-norm candidates.
