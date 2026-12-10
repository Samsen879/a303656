# CORE-X134 | Correlations and the positive-proportion hole bound

Base: [X132](https://github.com/Samsen879/a303656/pull/3950). Write K = 1 + floor(log_5(n/4)), S(c,d)=3^c+5^d, and T=2*15^floor(sqrt(K)). Let M be X132's hole count on 0 <= c,d < K.

## Falsifier PP: a uniform positive proportion of holes

On every fixed progression n = a (mod Q), for every sufficiently large K there is a target with this physical K satisfying

    M <= C_Q K^2 / sqrt(log K).

Indeed, set Y=floor(sqrt(K)), and use only the valuation-one masks for primes p <= Y with p = 3 (mod 4) and p not dividing 3Q. Write D for the product of their squares. The interval [4*5^(K-1), 4*5^K) contains every residue class modulo QD for large K, since log(QD) <= log Q + 2Y log Y = o(K). Select one target in that interval per allowed residue modulo QD. Each target has precisely the required physical K, and S <= 2*5^(K-1) throughout the square. Under uniform choice of the CRT coordinates, the expected number of survivors of these masks is exactly

    K^2 product_p (1 - (p-1)/p^2) <<_Q K^2 / sqrt(log K).

Here and below we use the standard Mertens theorem for primes 3 mod 4, sum_{p<=x, p=3 mod 4} 1/p = (1/2) log log x + O(1), and Chebyshev's upper bound for prime counts. The term sum_p 1/p^2 is bounded. Since p <= Y <= T and valuation one is exact, X132's M is at most this survivor count for each target. A minimizing target proves the assertion. On n = 0 (mod 3) the same argument applies just to rows c >= 1, where R is a unit modulo 3. Adding the c=0 row can increase the upper bound by at most K. This demonstrates vanishing hole proportion even with the 3-witness entirely disabled on the tested rows.

The explicit uniform statement PP is: on a fixed progression, there exist delta>0 and K_0 such that every target with K>=K_0 has M>=delta K^2. The construction disproves PP on every fixed progression with a palette growing at every scale, and also disproves a uniform bound c*K^2/(log K)^alpha for alpha<1/2. It does not disprove all lower bounds sufficient for X132.

## Exact pair correlation across the low prime powers

Freeze a K-side exponent square and a set G of its cells with size >= eta*K^2 for fixed eta>0. For the separate 3 treatment one may take c>=1 and the progression n=0 mod 3. Use any set P of inert primes coprime to 3Q, all in (w,T], where w>=3. For each p in P impose its union of exact odd valuation masks with p^e<=T. Put L_p=1+max{e positive odd: p^e<=T}. Choose the target residues independently uniformly modulo p^L_p, keeping n=a modulo Q. Define Z to count the cells of G surviving all these masks in this residue experiment.

Let W_p be the residues of exact qualifying valuations on the ring modulo p^L_p. The single-cell witness probability is alpha_p=|W_p|/p^L_p = sum_{e odd,p^e<=T}(p-1)/p^(e+1) <= 1/p. For cells with sum difference D, their joint witness probability is beta_p(D)=|W_p intersect (W_p+D)|/p^L_p. In particular beta_p(D)=0 if p does not divide D. The ratio of the pair survival probability to the product of the marginal survival probabilities is exactly

    product_{p in P} [1 + (beta_p(D)-alpha_p^2)/(1-alpha_p)^2].

For valuation one alone, beta_p equals 0, (p-2)/p^2, or (p-1)/p^2 according as v_p(D)=0, v_p(D)=1, or p^2 divides D, including D=0. This follows by counting the forbidden top digits in a common class modulo p. The general formula applies to diagonal pairs and to distinct cells with equal sums.

Put b_p=p/(p-1)^2. The ratio is at most product_{p in P}(1+b_p*1_{p|D}). Expand this product and group nonempty terms by their largest prime p. For each such group discard the divisibility constraints at its smaller primes. Averaging over ordered pairs of cells in G, this bounds the relative variance by

    sum_{p in P} b_p product_{q in P,q<p}(1+b_q) F_p,

where F_p is the fraction of ordered pairs with p|D. Fix the first cell and the c coordinate of the second. The admissible d values, if any, lie in one residue class modulo ord_p(5); this order is at least log(p+1)/log 5 since p divides 5^ord-1. Hence F_p <= eta^-1*(log 5/log(p+1)+1/K). This step retains the actual power differences, including coincident sums.

By Mertens, the product over q<p is O(sqrt(log p/log w)), since b_q=1/q+O(1/q^2). Partial summation with Chebyshev gives sum_{p>w} 1/(p sqrt(log p)) << 1/sqrt(log w), and sum_{p<=T} sqrt(log p)/p << sqrt(log T). Consequently

    Var(Z)/(E Z)^2 << eta^-1 [1/log w + sqrt(log T)/(K sqrt(log w))].

This controls pair correlations all the way to the X132 cutoff in the complete CRT residue experiment. It gives concentration for the tail as w grows and uses the exact masks rather than summing their sizes. All pair probabilities can alternatively be obtained by counting allowed target digits: for a pair, subtract the union of two translates of W_p from the full ring. The CRT model does not furnish the same estimate conditional on physical height. In particular the full modulus need not fit in the interval with this K. The valuation-one truncation in PP was chosen precisely so the physical interval contains a full period.

## Remaining threshold

For h=floor(sqrt(K)), X132 gives log H >= ceil(M/(t B(h))) log(T+1), where t=ceil(K/(h+1))^2. Since t ~ K, log(T+1) ~ sqrt(K) log 15, and log n ~ K log 5, the non-ceiled bound divided by log n is asymptotic to (log 15 / log 5) M/(K^(3/2)*B(h)). Thus a uniform M/(K^(3/2)*B(h)) tending to infinity would suffice to force H>n, as corrected in [X138](https://github.com/Samsen879/a303656/pull/3956). PP leaves that bound open. To obtain it by this sieve route still requires control of the low-prime survival count for each actual target, on its own physical grid, or a substitute that uses a height condition directly. This note gives neither a proof of A303656 nor a full-menu counterexample.
