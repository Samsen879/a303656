# CORE-X97 — Growing coverage of the small-shift corner

A303656 remains unresolved. This note takes the seven P41 chains, fixed auxiliary patches and representative geometry as supplied in the integration branch's CORE_X94_P41_COMPLEMENT.md. The extension below preserves all eight X94 chains and adds a growing block in the surviving odd-c, d=1 mod 54 region, beginning with the actual shift 32.

## Disjoint witnesses of composite order

Fix k0 >= 2 so that 3^k0 exceeds the base-5 order of every seed other than 3 and the order of every fixed auxiliary prime other than 3. This is a finite condition for fixed eta. For k >= k0 put x=5^(3^(k-1)) and A_k=x^2+x+1. It is 3 mod 4, 1 mod 3 and 1 mod 5. Choose a prime q_k=3 mod 4 with odd exponent e_k in A_k. Since gcd(x-1,A_k) divides 3, the exact base-5 order modulo q_k is 3^k: it divides 3^k but does not divide 3^(k-1). The new primes are distinct and cannot be any original seed or fixed auxiliary prime. Every child in the eight X94 chains has prime base-5 order, so none can ever collide with these primes even as those chains grow.

For each chosen cell (c,d) use a different k and impose n=3^c+5^d+q_k mod q_k^2. The residual has exact valuation 1 at q_k. Equivalently impose B=3^c+5^d+q_k-T mod q_k^2 once T is fixed. The modulus is independent of T. In particular one can assign the first prime to (3,1), where the shift is 32.

## Joint height and actual cells

At each X94 stage let m be the minimum of the eight chain products. The original modulus M0 satisfies log_5 M0 < m/8 + O_eta(1). In X94's greedy schedule each last parent is at most m divided by the seed and first child of its chain. Indeed the pre-extension product was a then-minimum, at most the current m. Earlier parents cost a geometric tail and the resulting coefficient is at most 4*(1/93+1/105+1/741+4/(271*543)+1/(23*47)) < 1/8. The fixed digits, including n=55 mod 81, are included in M0.

Set H=floor((log_3 m)/2) and L=floor(sqrt(H)), and add one witness for each of the L^2 cells
(c,d)=(3+2i,1+54j), 0<=i,j<L.
Use consecutive k starting at k0. Since q_k^2<=A_k^2<5^(2*3^k), the entire added logarithmic cost is less than 3^(k0+H)=O_eta(sqrt(m)). Write M for the joint modulus. Select C and K using the same fixed X94 phase, including K=22 mod 66 and C=1 mod 6, with 2M/delta<T=3^C=O_eta(M), then take the least joint CRT representative B>beta0*T. This gives n=T+B=O_eta(M) and
log_5 n < m/8+O_eta(sqrt(m)).
In particular K+19<m eventually, and the chain cutoffs and representative inequalities still apply on this same n. No old CRT digit is changed.

Moreover M>=m^2 because the moduli of any one chain contain the squared chain product. Thus n>m^2 for the stages under consideration. The largest added shift is at most 3^(3+2L)+5^(1+54L)=exp(O(sqrt(log m)))=o(n). Every added cell is actual and positive eventually and, for a positive P41 cutoff, lies strictly above that cutoff. Odd n still excludes zero everywhere. The construction gives L tending to infinity on unbounded targets. More generally, the same budget can instead be spent on H prescribed distinct labels with maximum exponent O(log m) provided their shifts are independently shown to be o(n). Any fixed finite set satisfies this condition. X94's original twelve column classes and c=1 tower remain in force.

The construction supplies a chosen exact odd inert valuation at each added cell. The complement of this block may still contain norms or further nonnorms. The block grows on the exponent scale sqrt(log m), whereas both full exponent dimensions are of order log n. This does not close the actual menu or force a norm in it.
