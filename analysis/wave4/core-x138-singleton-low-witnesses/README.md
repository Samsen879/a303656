# CORE-X138 | Singleton low witnesses at physical height

Use the notation of [X132](https://github.com/Samsen879/a303656/pull/3950), with `K = 1 + floor(log_5(n/4))`, `h = floor(sqrt(K))`, and `T = 2*15^h`. Logs without a base are natural.

## The height threshold

X132 gives `log H >= ceil(M/(t B(h))) log(T+1)`, where `t = ceil(K/(h+1))^2`. As K grows, `t ~ K`, `log(T+1) ~ sqrt(K) log 15`, and `log n ~ K log 5`. Consequently the non-ceiled lower bound divided by `log n` is asymptotic to
```text
(log 15 / log 5) M / (K^(3/2) B(h)).
```
The ceiling adds at most `O(K^(-1/2))` to the normalized bound. The sufficient divergence condition for this application is therefore `M/(K^(3/2) B(h)) -> infinity`. A fixed lower limit greater than `log 5 / log 15` also suffices. The smaller denominator stated in [X134](https://github.com/Samsen879/a303656/pull/3951) measures the scale of the lower bound on `log H` itself. Even a proof of divergence at that smaller denominator would need another argument to force H greater than n.

## A collision-free short window fully covered by low witnesses

Fix any progression `n = a mod Q` with Q positive. For every sufficiently large K, there exists n of physical side K in the progression and an s-by-s rectangular exponent window of size `s^2 = Theta(K/log K)`. Every cell of the window has an exact valuation-one inert prime below T. Each assigned prime divides precisely one residual in the entire physical K-by-K square. All window residuals lie in `[n-W,n)` with `W = exp(O(s+log K))`. For the assignment alone let H be its least preserving step. Then `n < H`, and n is the least positive representative modulo H of its actual lifted class. On the progression `n = 0 mod 3` every window residual is also prime to 3.

Write `X = 4*5^(K-1)` and `S(c,d) = 3^c+5^d`. Form the product of absolute nonzero differences of distinct sums in the full physical square. There are at most `K^4` factors, each at most `2*5^(K-1)`. The log of the product is `O(K^5)`. This discards at most `O(K^5)` distinct primes, and every remaining prime distinguishes distinct sum values throughout the square.

For a sufficiently large fixed constant A, X134's Mertens estimate gives
```text
sum_{K^8 < p <= K^A, p = 3 mod 4} 1/p >= 1
```
for large K. Indeed the sum is `(1/2) log(A/8)+O(1)` with an absolute bounded error. Thus the interval contains at least `K^8` such primes. Remove the primes dividing the difference product or Q. From those remaining take successive distinct primes until their number is a square `s^2` and their product P first satisfies `P >= X^(2/3)` among square counts. Since the log of each selected prime lies in `[8 log K, A log K]`, this occurs at `s^2 = Theta(K/log K)`. The final batch has `2s-1` primes and adds at most `(2s-1) A log K = o(K)` to `log P`. Thus `P <= X^(3/4)` eventually. Every selected prime is below T.

Use the window `L <= c,d < L+s`, with `L = 2 + floor(log_3 K)`. Every sum there is unique in the full square. A duplicate sharing one coordinate shares both. Otherwise the gap equality at 3 gives `min(c,c') = v_3(5^j-1)` for `j=|d-d'|<K`. This valuation is less than L by X135's lifting formula, so `c'<L`. Since `c>c'`, equality of the sums forces `d<d'`. The gap equality at 5 now gives `d=v_5(3^(c-c')-1)`, which is either zero or `1+v_5(c-c')`, by X132's lifting formula. This is also less than L, a contradiction. Take `W = 2*5^(L+s)`.

Assign one selected prime to each window cell. CRT modulo `QP` imposes the fixed progression and `n = S(c,d) mod p` at the assigned cell. There are `N = 4X/(QP)+O(1)` consecutive step indices in `[X,5X)`. For each p, the step QP has exact p-valuation one, so the indices that give valuation at least two form exactly one residue class modulo p. The number excluded is at most `N sum_p 1/p + s^2 = o(N)`, since `N >>_Q X^(1/4)` and `p > K^8`. Any surviving index supplies exact valuation one. The difference product ensures no other cell in the physical square is divisible by that assigned prime. By X132's exact lifting argument, the least preserving step for the assignments is `H=P^2`. Since `P^2 >= X^(4/3) > 5X`, the resulting n is its actual class's least positive representative. The progression can also be incorporated in the step by multiplying by Q.

## Scope and check

The construction refutes the claim that sufficiently short physical windows of this size must contain a hole because witness primes have little or no reuse. The selected windows are fully covered even with zero reuse at the assigned primes in the entire physical square. The construction spends only `Theta(K/log K)` assignments and provides no upper bound at the requested threshold on the hole count over the whole square. It does not settle A303656 or the high-power least-representative case.

The fixed-data verifier reconstructs one short-window control by direct residual division across the entire physical square. It does not perform CRT or generate primes for the construction. The control uses a window with lower corner (6,0), independently found and directly verified.
