# X47: canonical carry and growing interior survivors

Use PR #3874. For odd U>=19 put H=133^U times the product of inert primes in [7,U] other than 7 and 19, B=12*3^U, a=1+8*3^U. Brackets denote least nonnegative residues. The canonical target is n=Hk with k=[a/H]_B (division by units in residue rings). Since k is a unit, n>=H>=133^U.

## Carry

A prime on a symbol indicates U+2. Let g=H'/H, equal to 133^2 times U+2 if U+2 is an inert prime, and 133^2 otherwise. All required inverses exist. The two digits are
```
r = [(k + 4*3^U/H)/g]_B
j = [((a'-H'r)/B)/H']_9
k' = r+Bj
A' = (H'k'-1)/3^(U+2).
```
The first formula uses a'-a congruent to 4*3^U modulo B and gives H'r congruent to a' modulo B. The division by B in the second line is exact as an integer. That line enforces H'k' congruent to a' modulo 9B=B'. Since 0<=k'<B' and k' is a unit, this is the canonical transition. There is no free carry digit.

## Rows independent of the carry

For I take (c,d)=(ell,ell) over primes U<ell<=2U. For II take (c,d)=(7ell,6ell) over primes U/6<ell<=U/2 with ell congruent to 1 modulo 3. The primes exceed 3. In I both exponents are odd, so R is a 3-adic unit. In II, t=1+v_3(d/2)=2 and c>t, so v_3(R)=2 by LTE. Both have R congruent to 1 modulo 4. The shifts are at most 9^U+25^U and (3^(7/2))^U+125^U respectively, both strictly below 133^U for U>=19 by checking the ratios at 19 and using monotonicity. All rows are therefore strictly legal at the very same n.

Write S=x^ell+y^ell with (x,y)=(3,5) or (3^7,5^6). The respective sums x+y are 8 and 4*61*73. For inert p in [7,U], x,y,x+y are units. If p divides S, the order of x/y modulo p is exactly 2ell, since its ell-th power is -1 and its order is not 2. In I this requires p>U. In II write p=1+2ell*m. Inertness forces m odd. For m=1 the expression is divisible by 3 and exceeds 3. For m>=3 it exceeds U. Since p divides n, it cannot divide R. This includes the enhanced 7 and 19 scales for every carry.

The prime number theorem and its fixed arithmetic-progression version modulo 3 give asymptotically U/log U and U/(6 log U) such rows respectively. Within each family the shift strictly increases with ell. Any obstruction to a row in either family must involve an inert prime above U with odd valuation. An actual norm is not inferred.

## Endpoints

The full menu uses c,d>=0 and 3^c+5^d<=n. Its residuals are odd since the shifts are even and n is odd. Thus zero is excluded. Even c gives R congruent to 3 modulo 4. For odd c and d=0, v_3(R)=min(c,U), including c=U since A is 8 modulo 12. For positive even d set t=1+v_3(d/2). For c!=t and t<U the valuation is min(c,t). The tie c=t has exact valuation t+v_3(A*3^(U-t)-1-(5^d-1)/3^t). The height bound from #3874 ensures t<U throughout the legal menu for all sufficiently large U. In the two constructed families the c=t tie does not arise.

Exact integer checks for odd U from 19 through 399 verified the carry against direct inversion and checked all constructed rows for positivity, mod 4, valuation at 3 and nondivisibility by inert primes in [7,U].
