# CORE-X59 — Simultaneous boundary-axis obstruction

Use the moving interval of #3887 with the choice d=k. Let c be even, let d=floor(log_5(3^c)) be odd and at least 5, and write T=3^c and P=5^d. Require 9/25<P/T<23/50. There are infinitely many such c. Indeed, the even multiples of log_5(3) are dense modulo 2 by irrational rotation, and the conditions on d and on P/T specify a nonempty open subinterval of (1,2) modulo 2.

For each such corner admit **every** integer r in 0<r<=P/4 satisfying
```
r = 3 (mod 4)
r = 3 (mod 9)
r+4P/5 = 7 (mod 49)
r+T-3 = 11 (mod 121).
```
These give exactly one class modulo M=4*9*49*121=213444 by CRT, with P/(4M)+O(1) admitted offsets. Put n=T+P+r and S(i,j)=n-3^i-5^j.

**Claim.** Every residual on either boundary axis i=c or j=d fails the two-squares criterion. In the complete physical menu no representation can use a residual strictly below H=r+2T/3+4P/5. Moreover, at least 29/42-O(1/c+1/d) of all legal rows are obstructed, uniformly in admitted r.

## Physical menu and cutoff

The legal pairs are exactly 0<=i<=c and 0<=j<=d. Their largest shift is T+P<n, and the next powers 3T and 5P both exceed n: use n<=T+5P/4 and P/T>9/25 for the latter. Every residual is positive. The endpoint r=0 outside the progression gives the exact zero residual at (c,d).

For even i one has S(i,j)=3 mod 4, since c is even and all powers of 5 are 1 mod 4. This blocks the entire 5-axis tail at i=c and every other even i, including i=0. For j=d and i>=2, S(i,d)=r mod 9, giving v_3=1. At (1,d) the imposed congruence gives v_11=1. The two closest rows (c,d) and (c,d-1) also have v_3=1 and v_7=1, respectively. The two-squares obstructions follow from the elementary inert-prime criterion and the list of squares modulo 4.

After removing the two axes the coordinatewise largest pair is uniquely (c-1,d-1), with residual exactly H. Thus the failure of the two complete axes excludes all residuals below H. The gap H-r is linear in n, and the cutoff allows equality at H.

## Interior coverage

For i>=2 and j congruent to d modulo 2, the three possible classes of j modulo 6 give all three values of 5^j modulo 9 with the prescribed sign modulo 3. Consequently S(i,j)=r+P-5^j modulo 9 runs through 0,3,6. Exactly two of these j classes give v_3=1 for every i>=2. Counting them only at odd i, and adding all even i, yields 2/3-O(1/c+1/d) of the full rectangle.

To obtain a disjoint set of exact v_7=1 rows, take i odd and j even. Here d odd ensures j has the opposite parity from d. The sets {3,5,6} and {1,2,4} of values of 3^i and 5^j modulo 7 in these parities have sumset all of Z/7. There exist a in {1,3,5} and b in {0,2,4} with 3^a+5^b=n modulo 7. For any j=b modulo 6, vary i=a+6t through the seven classes of t modulo 7. Since 3^6=1+42 modulo 49, the seven powers run through all lifts of 3^a modulo 7, each once modulo 49. Exactly six of these classes have v_7(S(i,j))=1. The density contributed by this chosen (a,b) is 6/(42*6)=1/42, up to O(1/c+1/d) boundary errors. Together the disjoint sets give the claimed bound.

## Check and scope

Exact integer enumeration checked the full menu and cutoff for both admitted offsets at (c,d)=(14,9) and the first two and last two offsets at (52,35) and (58,39). The least positive CRT representatives are 155055, 198687 and 205203, respectively. The check included exponent-zero rows and the six-out-of-seven 7-adic lift calculation.

This gives a simultaneous obstruction over a complete progression of offsets in a linear-width moving interval. A representation anywhere on this progression must come from an interior row of residual at least H. The remaining interior valuations are unresolved, so this proves neither a whole-menu counterexample nor a representation theorem for the progression.
