# CORE-X125 — First-power and divisor-chain height bounds

A303656 remains open in this work. This note treats two specified extensions of [X122](https://github.com/Samsen879/a303656/pull/3944), which uses a positive lift of the first-power modulus and then takes the resulting target as the least representative of the exact modulus.

## A physical antichain

Let n be sufficiently large. Put D = floor(log_5(n/4)), C = floor(log_3(n/4)), and let c0 be the least positive integer with 3^(c0-1) > D. Use c0 ≤ c ≤ C and 0 ≤ d ≤ D. All residuals R = n - 3^c - 5^d lie in [n/2,n). The K = (C-c0+1)(D+1) sums are distinct. A collision with different c and d gives a 3-power difference of valuation min(c,c') ≥ c0. For δ = |d-d'|, the 5-power difference has valuation 0 for odd δ and 1+v_3(δ/2) for even δ, by lifting for 25. Both are less than c0. With either exponent unchanged a collision forces equality of both labels. The residuals therefore form a divisibility antichain, since any strict multiple of one is at least n. Also K ~ (log n)^2/(log 3 log 5).

## Positive lifts and exact moduli

Suppose each witness prime is used only on one divisibility chain of residuals that it certifies. Private assignment is the singleton case. Full coverage requires at least K distinct inert primes. This only counts one odd valuation per cell. In cells with R ≡ 1 mod 4 the number of odd inert valuations is even by factoring R modulo 4, so any second witness there need not be included in the certificate.

Let P be the product of the prescribed distinct primes. Then P > (K+1)! by ordering the primes, and log P ≥ (2/(log 3 log 5)+o(1))(log n)^2 log log n by Stirling. The normalized first-power CRT representative r in [0,P) satisfies n = r+kP. Any positive lift k ≥ 1 is impossible for large n, irrespective of the rule for choosing second digits. If a full certificate in this class occurs at all, it must occur at k=0. Any progression modulus H preserving the prescribed exact positive odd valuations is divisible by P², since each prime with prescribed valuation e requires p^(e+1) to divide the step. Thus n = H^o(1) is necessary, far below the X122 square-root scale. This argument permits a possible exceptional small first-power residue.

## Least representatives with anchor gaps in divisor chains

Specify auxiliary integers t, all different from n. Require every selected prime p at its cell sum s to be sourced from an anchor t with p | (s-t). This abstracts a scheme using common offsets, with one CRT commitment per cell. Suppose the positive gaps |n-t| are covered by w divisibility chains, with maxima M_1,...,M_w. Since p | (n-s) and p | (s-t), it follows that p | (n-t), hence p divides a chain maximum. Consequently P divides lcm(M_1,...,M_w) and

    sum log M_j ≥ log P > log((K+1)!).

If all gaps are at most n^B for fixed B > 0, this requires
w ≥ (2/(B log 3 log 5)+o(1)) log n log log n.
This obstruction applies directly at the least first-power representative and includes any number of anchors in a single divisor chain. If the anchors are legal sums, a purported counterexample automatically has t ≠ n, since t = n would give the zero representation. Legal positive anchor gaps are below n, so B=1 suffices.

The witness-chain restriction can be relaxed: if a prime serves up to b chains, it serves at most b cells in the physical antichain. In the preceding inequalities replace K by ceil(K/b) when counting primes. Arbitrary shared primes and unrestricted prime sourcing are outside this argument.

## Checks

A separate count assigns each selected prime to one chain maximum. A maximum up to n^B has O_B(log n/log log n) distinct prime factors, by the factorial lower bound on the product of its ordered prime factors. Counting assigned primes gives the same Ω_B(log n log log n) chain requirement without a global lcm or a CRT lift. Python and JavaScript integer calculations checked the rectangle at n=10^4, 10^12, 10^36. They independently returned K=25,340,3570 and the corresponding necessary B=1 chain counts 7,60,310 from n^w>(K+1)!. One check used distinct power sums and the other sorted and checked adjacent residuals for the antichain. These are checks of the height bounds, with no target search.
