# X05 · R1 HEAD-DATA staging

At $N=45045$, the 389-bit gcd is completely factored into 41 distinct
primes. Exactly 30 are inert. The independent checker rebuilds the gcd,
certifies the prime factors by trial division, verifies both multiplicative
orders, and directly enumerates the four parity fibres for each inert prime.
The completeness argument is that both orders divide $N$ exactly when the
inert prime divides the gcd. The checker also rejects a missing prime, an
inflated order, and a composite factor with the same factor product.

The four strict cutoffs $H_p<Y$ for $Y=512,2048,16384,32768$ have 108, 349, 2216,
and 4161 entries respectively. These lists use the ACP catalogue at the
pinned commit. The replay checks its product gcd, factorization, inert orders,
and each filtered list. The 65536 extension requires an A6 request.

The $10^7$ census uses the X00 Part 1 period rows. Reaggregating every row
with $1/H_p$ and $1/p$ reproduces the exact X00 top-prime table. The X05
mass tables use exact maximum fibre densities for the 9,005 primes up to
$p=200000$ and the crude upper bound $1/H_p$ for the remaining 323,392. These are finite hybrid
measurements. The profile contains exact rational $M_c(k)$ and $kM_c(k)$
for top-prime and top-prime-power order. The aggregate JSON intervals use
integer endpoints with common denominator $10^{24}$. Tail thresholds use
strict $k>K$. Each nonzero joint count uses $2^j\le H_p<2^{j+1}$.

For exact weights the generator reuses ACP integer convolution or direct
counts. When both cosets are full quadratic-character classes, it uses the
character sum. For signs $a,b$ and $z\ne0$, the count is
$(p-2-(a+b)\chi(z)+ab)/4$. At zero it is $(p-1)/2$ for opposite signs
and zero for equal signs. This also keeps all ACP packed convolution calls
within the coefficient limit. The checker independently enumerates all
pairs for the head and for rounds `top=3` and `top_pp=9`.

The 10⁸ and 10⁹ rows and the cutoff stability comparison remain pending
validation of X00 Part 2.
