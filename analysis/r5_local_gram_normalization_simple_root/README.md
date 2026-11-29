# Local normalization and simple-root exclusion in the anchored Gram model

 is excluded

Use the four fixed rows \((a_i,b_i)=(1,9),(5,81),(25,1),(125,729)\), with \(y_i(0)=k_i=(1740,1722,1688,1362)_i\) and \(C(0)=609\). Suppose
\[
y_i^2=(A-a_i)(B-b_i)-C^2
\]
holds in \(\mathbb Q_{11}[t]\), with all \(\deg y_i\le6\).

For a nonconstant tuple, take \(s=\min_{i,j>0}v_{11}(y_{ij})/j\). If \(s\) has reduced denominator \(e>1\), rescaling \(t\) in the totally ramified extension with uniformizer \(\pi^e=11\) gives a nonconstant reduction in \(\mathbb F_{11}[t^e]\). Only weights divisible by \(e\) survive. The three-row recovery of \(A,B,K\) is integral, and \(C\) is integral by Gauss valuation. The anchored formal square root then puts \(\bar C\) in \(\mathbb F_{11}[t^e]\) as well. Replacing \(t^e\) by \(X\) would yield a nonconstant solution with every root of degree at most three.

I excluded that small system by an independent, standard-library enumeration. Modulo \(11\), set \(w=y_0-y_1\), \(u=y_0+y_1-2y_2\), and \(v=y_0+y_1+2y_2\). Then \(uv=2-w^2\), with constants \((9,7,7)\). Since \(2\) is nonsquare, every irreducible factor of \(2-w^2\) has even degree. Under the degree-three cap, \(u,v\) therefore have degree at most two, which also forces \(\deg w\le2\). The replay enumerates all 15 normalized first-three tuples and all \(11^3\) fourth tails for each. Only the constant survives. **The rescaling exponent is therefore integral**, independently of the purported full mod-\(11\) census. This particular normalization argument also works with root cap seven.

A separate factor enumeration with residue root cap four recovered exactly the four named nonconstant classes I–IV, plus the constant, from 1,599 first-three tuples and 28,623 factor splits. This checks the residue labels. It does not exclude their degree-six lifts.

### Exact determinant identities imply polynomial Gram identities

This implication holds over \(\mathbb Q_{11}[t]\) without a degree bound. Let \(P\) be a monic irreducible that stays irreducible after adjoining \(i=\sqrt{-1}\). Then \(-1\) is nonsquare in the residue field at \(P\). If \(P\) occurred to odd order in \(A-a_i\), the identity
\[
(A-a_i)(B-b_i)=C^2+y_i^2
\]
would force positive odd order in \(B-b_i\) as well, and \(C,y_i\) would vanish at \(P\). In row \(j\), the residual equation would read \(y_j^2=(a_i-a_j)(b_i-b_j)\). With \(j=(1,0,0,2)_i\), the cross constants are \(288,288,-192,72800\). Their negatives are nonzero squares in \(\mathbb Q_{11}\), by reduction modulo \(11\) and Hensel’s lemma. This contradicts the choice of \(P\).

Thus each such irreducible has even order in \(A-a_i\). In \(\mathbb Q_{11}(i)[t]\), allocate the factors of \(C+i y_i\) to a divisor whose norm is \(A-a_i\). At an inert factor there is enough multiplicity for half the required exponent. At a split pair the two multiplicities in \(C+i y_i\) sum to at least the required exponent. The nonzero anchor fixes the scalar norm and the first column. Division supplies the second column. This proves the automatic Gram implication for **exact polynomial identities**, including shared and repeated factors. The finite residue controls below remain compatible with the lemma.

### One simple-root test handles both reported families

For integral coefficients in the normalized system, put \(Z_i(X)=11^4 y_i(X/11)\) and \(G(X)=11^8 A(X/11)\). Assume the \(Z_i\) are integral and \(\bar G\) has a nonzero simple root \(x\). The independent recovery using rows \(1,2,3\) is
\[
1128A=-5y_1^2+6y_2^2-y_3^2+93000.
\]
**No separate row-unit test is needed.** If \(Z_1(x),Z_2(x),Z_3(x)\) all vanished modulo \(11\), differentiation of the recovered sum of squares would give \(\bar G'(x)=0\). Choose a row \(i\) where \(Z_i(x)\) is a unit. Since \(G-11^8a_i\) has the same simple root modulo \(11\), Hensel gives an actual \(t_0=X_0/11\) with \(A(t_0)=a_i\) and \(v_{11}(y_i(t_0))=-4\).

If the determinant equations held modulo \(11^{17}\), the row error, of degree at most 24, would have valuation at least \(17-24=-7\) at \(t_0\). At that point it equals \(-C(t_0)^2-y_i(t_0)^2\), which has valuation at most \(-8\) because \(-1\) is nonsquare. This is a contradiction. The proof works for every lift with the same weighted profile.

I checked that each of the 11 parameter choices in **each** reported simple-root family has a nonzero simple root. I also independently obtained a matching native determinant solution modulo \(11^4\) in each family. The audit verifies the gate whenever the profile is present. It does not certify that the report assigned every higher-precision coefficient cell to the correct profile.

| Native control | \(\bar G/X^8\) modulo \(11\) | Simple roots used |
|---|---|---|
| II, parameter \(0\) | \(4+3X+3X^2\) | \(2,8\) |
| IV, parameter \(0\) | \(1+7X^2+7X^3\) | \(4\) |
| Reported IV coefficient ball, parameter \(10\) | \(1+9X+3X^2+5X^3+10X^4\) | \(2,5\) |

All three centers pass the determinant equations modulo \(11^4\). No coefficient lift in any of these balls solves the equations modulo \(11^{17}\). For the reported IV ball I also independently recovered \(v_{11}(A(2/11)-a_i)=-7\) for every row throughout the ball, supplying a second exact exclusion via the automatic Gram lemma. The constant anchor is an exact positive control.


## Exact scope and replay

For the congruence obstruction, use integral polynomial coefficients, root degree at most six, and the reconstructed polynomial C of degree at most twelve. These degree bounds make the determinant residual polynomial of degree at most 24. The separate exact determinant-to-Gram argument has no degree bound. Run `python3 verify.py` for the complete small residue census and the displayed IV simple-root profile. Run `python3 verify_gram_gap.py` for the matching finite determinant point and the independent negative valuation control. The remaining ordinary normalized classes and full degree-twelve closure are not claimed here.
