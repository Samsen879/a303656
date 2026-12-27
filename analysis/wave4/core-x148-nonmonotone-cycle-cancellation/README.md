# CORE-X148 · Nonmonotone cancellation in a connected cycle

Continuation of [CORE-X145](https://github.com/Samsen879/a303656/pull/3963).

## A connected five-row cancellation

Take row exponents (0,1,2,3,5) and the two column-exponent lists
(5,0,3,1,2) and (3,5,1,2,0) in that row order. Both matchings use the same five columns. Following an edge of the first matching and then an edge of the second in reverse gives row orbit (0,1,5,3,2,0). Thus the support is one ten-cell alternating cycle. Every cell has positive residual for n > 3128.

Let X and Y be the corresponding products. Their offset lists are

    3126, 4, 134, 32, 268
    126, 3128, 14, 52, 244

The coefficient of n^4 agrees because the row and column sets agree. The difference of the n^3 coefficients is minus the difference of the matching scores sum(3^c 5^d). Indeed the sum of offsets is fixed and the difference of the sums of squared offsets is twice the score difference. Both scores here are 10463. Multiplying gives

    X - Y = 17883840 n^2 - 3005136000 n + 55640348160.

With g = gcd(X,Y), the real lower endpoint for the X145 parameter h is

    (sqrt(X)-sqrt(Y))^2/g = (X-Y)^2/[g (sqrt(X)+sqrt(Y))^2].

This is O(1/n), since both products grow as n^5 and g >= 1. For all sufficiently large n the endpoint is strictly between 0 and 1. The least integer meeting it and the X145 parity constraint is then 1 or 2. This conclusion concerns the geometric lower endpoint.

## Exact square obstruction on a progression

For every n > 3128 with n = 43 mod 49, the cell with offset 134 has exact 7-adic valuation 1. The ten offsets modulo 7 in matching order are (4,4,1,4,2) and (0,6,0,3,6). Since n = 1 mod 7, the product of the other nine cells has valuation zero. Thus v_7(XY) = 1 and the normalized product XY/g^2 also has valuation 1. The X145 square condition has no solution for this cycle on the progression, even though the real lower endpoint tends to zero.

## Full-menu obstruction to cancelling with a strictly isolated smallest-row anchor

For any two different matchings on the same rows and columns, write their score difference as sum_c 3^c(5^{p(c)}-5^{q(c)}). Let c0 be the smallest row at which they differ. If the n^(m-2) coefficient cancels, the score difference vanishes by the squared-offset calculation above. After division by 3^c0, reduction modulo 3 forces p(c0) and q(c0) to have the same parity. The two changed cells in that row therefore have congruent residuals modulo 3.

Consequently, whenever one of those two cells has residual divisible by 3, it cannot be a strictly inert-prime-isolated anchor in that cycle. In particular, fix row 0 and any even column d, and take n = 2 mod 3 with n > 1+5^d. Any positive alternating cycle in the full physical menu through this anchor has smallest row 0. It either has nonzero score difference or shares the inert prime 3 between the anchor and another cycle cell. This applies to every length and every matching order. For the weaker X145 isolation condition, if the next changed row is at least c0+2, the same argument works modulo 9. When the anchor has exact valuation 1 at 3, the other smallest-row cell then has valuation 1 as well. This last observation by itself gives no parity claim about the product of all the other cells.

The orbit, polynomial and prime obstruction were checked by exact arithmetic. The polynomial was expanded both by symbolic multiplication and by an independent integer coefficient recurrence. The full-menu assertion follows directly by reduction at the smallest changed row. A303656 remains unresolved.
