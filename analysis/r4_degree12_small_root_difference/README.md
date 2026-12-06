# Exclude the small root-difference branch at degree twelve

Use the fixed even-quartic four-label anchor of [#117](https://github.com/Samsen879/a303656/pull/117) and [#140](https://github.com/Samsen879/a303656/pull/140). Write the polynomial Gram matrix as `(A,C; C,B)`, with anchor `(450,609,7578)`, and its determinant as `K=AB-C^2`. For labels `(a_i,b_i)=(1,9),(5,81),(25,1),(125,729)`, let
`y_i^2=K-b_i A-a_i B+a_i b_i`.
Use positive anchor signs `(1740,1722,1688)` for the first three roots and allow either sign of 1362 for the fourth.

**Result.** There is no nonconstant genuine real-positive degree-twelve Gram path over the rationals with all four determinant roots of degree at most six and `deg(y_1-y_2)<=3`. The exclusion uses only necessary determinant conditions and does not assume that passing those conditions would yield Gaussian norm columns. It says nothing about the root-difference degrees 4, 5, or 6, or about arbitrary target integers.

## Reduction

Set
```
P = B-4A = (y_1^2-y_2^2)/20-19
J = K-101A = (5y_1^2-y_2^2)/4-500
U = 2A+(P-101)/4
V_- = 80(U-C),  V_+ = 80(U+C).
```
Expansion gives the exact identity
```
V_- V_+ = ((y_1+y_2)^2+1600)((y_1-y_2)^2+1600).
```
Their respective constants are 136820 and 234260. The leading degree-twelve Gram matrix is positive semidefinite and nonzero, so its weighted diagonal sum `4A+B` has degree twelve. Since `V_-+V_+=40(4A+B-101)`, at least one factor has degree twelve. The product has degree at most eighteen. Hence at least one of the factors has degree at most six.

Rescale the parameter in the ramified extension with uniformizer pi, `pi^60=11`, using the minimum valuation divided by coefficient degree among all nonconstant root coefficients. This makes the root tuple integral with a nonconstant reduction. The determinant equations in rows 1,2,3 recover A,B,K by an invertible linear system over the 11-adic integers; C is integral by the polynomial Gauss valuation applied to `C^2=AB-K`. The anchored constants and smaller-factor degree bound survive reduction, with no assertion about lifting.

## Exhaustive residue gate

Modulo 11, set `T=y_1-y_2` and `Y=y_2`. The cofactor identity becomes
```
(y_0-(Y-T))(y_0+(Y-T))=1-2T^2.
```
Enumerate every `T` of degree at most three with constant 1 up to nonzero parameter scaling. Every resulting first-three tuple is recovered by enumerating the full polynomial divisor list with the required constant 9 for the first factor. There are 499 first-three tuples under this enumeration. Then factor the exact expression for `V_- V_+` and try every divisor with the fixed constant for `V_-`. The two factors recover U,C and thus A,B,K. Recover the last root with both signs and check all determinant equations. The only nonconstant completions have two factor degrees 8 and 10, so cannot be reductions of the bounded branch. The two constant signed completions are calibration controls and do not meet the nonconstant reduction condition.

Run `python3 verify.py` without optimization. No external packages or cached candidates are used.
