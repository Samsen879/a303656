# #693 chart 9 → 10: where the signed translation stops

**Fixed scope.** Native index 76, q=4, alpha=10, beta=1, twist one, x0=1,
labels (1740,1722,1688,1362), prime p=11. All row numbers are zero-based.
The two chart addresses are (841,1347,73,1336,124,9,9) and
(878,1414,76,1401,130,10,9). The 32-coordinate parent is checked against
the literal #345 ledger. This test uses the carry-7 branch, with source
root (10,1,0,0) and target (10,0,0,0).

## Coefficient identity at reduced precision

Let H_j be the six polynomial rows after the 25 unit equations and the
two chart pivots in original rows 26 and 27. They represent the remaining
original rows divided by p^7, modulo p^4. Work in affine chart coordinates
Y_j(w)+p e eta with w=(w0,w1,w2,w3), e=(0,1,0,0,0),
Y_9(0)=(0,4,0,0,0), Y_10(0)=(0,2,0,0,0), and common tangent columns
(1,0,0,0,0), (0,10,1,0,0), (0,5,0,1,0), (0,5,0,0,1).

Substitute these affine forms into the two H_j over Z/p^4. The replay
multiplies the formal polynomials and then divides coefficients by the
indicated exact powers. It does not infer an identity from the signed
root table. Over F_11, for delta=(0,-1,0,0), this gives

\[
\begin{aligned}
(H_{10,15}/p)(w+\delta,\eta)&=(H_{9,15}/p)(w,\eta),\\
(H_{10,28}/p^3)(w+\delta,\eta)&=(H_{9,28}/p^3)(w,\eta),\\
(H_{10,14}/p)(w+\delta,\eta)&=(H_{9,14}/p)(w,\eta)+D(w),\\
D(w)&=1+7w_0+10w_1+7w_2+5w_3.
\end{aligned}
\]

The first two expressions are independent of eta. The row-28 identity
has 31 terms of degree at most three. Rows 29,30,31 vanish at this
precision. In row 14 the common coefficient of eta is
M(w)=8+2w0+2w1+4w2+9w3. Thus the localized substitution
eta' = eta - D(w)/M(w) transports the row-14 gate on M≠0.
At w=(7,0,0,0), M=0 but D=6, so keeping the horizontal map fixed,
no everywhere-defined normal substitution can give the row-14
coefficient identity. In the literal original equations at those
paired off-root coordinates and eta=0, row 14 reads 3*p^8 and
9*p^8 modulo p^9, and row 15 reads 2*p^8 on both.

At the checked paired root the two-dimensional lower tangent plane
has directions (3,6,1,0) and (5,7,0,1). Coefficient restriction gives
row-15 gate 0, row-28 carry 7, M=8 and D=4 as constants on that plane.
The corresponding eta correction takes 3 to 8. Transplanting eta=3
to chart 10 leaves exactly original row 14 equal to 4*p^8 modulo p^9.

## Higher restoration and original-coordinate counterexamples

The chart-specific five-coordinate inputs
(857,10277,1024,0,0) and (626,7350,726,0,0)
restore to original 32-tuples for which every original equation vanishes
modulo p^10. Both have exactly row 28 equal to 7*p^10 modulo p^11.
The replay compares the packet restoration with a direct digitwise
solution of the original two remaining unit pivots.

Apply the horizontal shift and first normal correction to the source
while retaining its later correction digits. The resulting chart-10
input is (857,10320,1023,0,0). Its original rows 14 and 15 each equal
8*p^9 modulo p^10. Later correction digits therefore have to change
even after the valid first-normal shear.

There is also a literal-coordinate failure. Fix the additive
32-coordinate translation by requiring it to carry the native source
tangent origin to the native target origin. Advance one step in the
first free tangent direction (3,6,1,0). The independently restored
solutions on both charts still have carry 7 in row 28. Applying the
fixed translation to the advanced source instead gives original row 3
equal to 9*p^5 modulo p^6, with all rows zero modulo p^5.

These tests settle the root/carry coefficient comparison on the named
pair and reject three specific lift transfers: identical first-normal
digits, later digits left unchanged after the first shear, and a fixed
translation in the original 32 coordinates. An identity after a more
general chart-specific change of higher digits remains open. No other
chart, entire census, or arbitrary lift family is inferred.

## Exact replay

Run from this directory with the seven public inputs staged at the
relative paths in PINS.json:

    python3 -I -B verify.py STAGED_ROOT

The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d. The
compilers are sourced at #322 and #334, the original evaluator and
initial lifting at #217, the parent ledger at #345. The script uses
their definitions for the two chosen charts and performs new coefficient,
digitwise restoration and original-row checks. It reruns neither
#3391's ten-node experiment nor the 1,452-entry signed table join.
