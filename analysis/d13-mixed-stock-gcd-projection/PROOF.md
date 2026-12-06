# One gcd extracts native mixed-stock components, with multiplicities

Let u be a product of divisors u_b of the authentic owner stocks, with multiplicity, and n_b the six primitive orders certified in [#3214](https://github.com/Samsen879/a303656/commit/20a6a2ee0fdcf9dde872c3e5a2a74eb1f6a22c51). For any d with v2(d)=4, gcd(u,3^(d/2)+1) equals the product of exactly those u_b for which n_b divides d.

If n_b divides d, the quotient is odd, so the entire stock M_b divides the half-power sum. If it does not, any shared prime would have order n_b and divide 3^d-1, impossible. This proves the identity with multiplicities. For two distinct orders, start from their lcm and divide by a prime whose valuations differ; the lower valuation survives and the higher one does not. Authentic (30,33) products, for example, can be separated by the exponent 1368. Always recheck the recovered factors against the true stocks and their physical size direction.

For the same-owner shallow native (222241,1), j=1 pair of order 8208, a product belongs to stock 33 exactly when it passes the owner-33 half-power at 4104 and the cofactor-aware gcd in #3214. This tests p^2 membership even if p=q. If u-1=2^s*t with t odd, the authentic product also has 8208 dividing u-1, so 3^(8*t)=-1 modulo u. These are arithmetic conditions, not the original integer-square tests.

A concrete projected native pair at state 20 is p=296728803361 and q=2076089823361, both prime and 1 modulo 16416. The exact product is 616035648955859393116321, lies in the closed interval, matches the archived first address modulo 279072, and gives e=E*u=1 modulo 32. Yet the residue of 3^4104 modulo p is 191472550323, not -1. Thus primality and the smaller set of projected bounds and congruences cannot establish stock ownership.

Use python3 -I -B check.py STOCKS_JSON RECEIPT_JSON with the native stock input from #3214 and the exact receipt from [#3200](https://github.com/Samsen879/a303656/commit/03bb3a387bfc74ae691a19a558b9770d0f2b9a04). This rejects the displayed numeric pair only; it does not close j=1.
