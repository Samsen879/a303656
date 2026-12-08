# CORE-X32 — A pointwise barrier on every fixed progression

[#3859](https://github.com/Samsen879/a303656/pull/3859) gives a uniform survival theorem for panels with enough order digits. [#3862](https://github.com/Samsen879/a303656/pull/3862) gives positive-fraction survival for almost all targets when the growing low-prime range is incorporated into the target modulus. A fixed target progression cannot give positive-fraction survival through the entire growing range.

Fix any modulus (M), class (amod M), and (delta>0). For (nge 2), count all pairs (c,dge0) with (3^c+5^dle n). Let (S(n)) count the pairs that escape odd valuations at every inert prime up to ((log n)^delta), treating a zero residual as a survivor. Then
[
rac{S(n)}{#{(c,d):3^c+5^dle n}}longrightarrow 0
]
in relative density on the progression. More precisely, for every fixed (epsilon>0), the proportion with ratio at least (epsilon) tends to zero in each interval ([X,2X)) on that progression. The same statements hold for distinct shifts and when the denominator and numerator are restricted to shifts with residual locally admissible at 2 and 3.

## Finite bound

Let (T) count progression targets in ([X,2X)). Put
[
z=lfloor(log X)^{min(delta,1/2)}floor,quad
P={p:3<ple z, pequiv3mod4, p
mid M},quad D=prod_{pin P}p^2.
]
For a fixed shift (s), exactly (p-1) of the (p^2) target residues satisfy (n-sequiv0mod p) and (n-s
otequiv0mod p^2). On a positive residual this certifies valuation one. Equality (n=s) never triggers this test. Since (D) is coprime to (M), each block of (D) successive progression terms samples all residue classes modulo (D). By CRT the exact surviving proportion in each block, for this shift, is
[
B(z)=prod_{pin P}(1-1/p+1/p^2).
]
The remaining incomplete block contributes at most (D) terms. If (H_X) counts exponent pairs with shift below (2X), summation gives
[
rac1Tsum_{substack{Xle n<2X\ nequiv amod M}} S(n)
le H_Xigl(B(z)+D/Tigr).
]
Each legal shift is in the summation range, and all tested primes lie below the requested cutoff for every target in the interval. The same upper bound works for distinct shifts or any subset of pairs chosen after the target is known.

We have (H_X=O((log X)^2)), and (Dle z^{2z}=X^{o(1)}), while (Tge X/M-1). Also (B(z)	o0), since the sum of reciprocals of primes (3mod4) diverges. For an elementary verification, for real (t>1) the Euler products give (logzeta(t)-log L(t,chi_4)=2sum_{pequiv3mod4}p^{-t}+O(1)), with bounded error as (tdownarrow1) by summability of (p^{-2}). The alternating series for (L(t,chi_4)) lies between (1-3^{-t}) and (1), while (zeta(t)ge1/(t-1)). Removing the finitely many primes dividing (3M) preserves divergence.

## Denominators on the physical menu

For each target choose (c_0in{1,2}) and (d_0in{0,ldots,7}) as in #3859. In detail, the parity of (d_0) can make (5^{d_0}
e nmod3). With parity fixed, (5^{d_0}) ranges over four lifts of one residue modulo 8 to residues modulo 32, since (5^2=25) has order four modulo 32. Varying (c_0) between 1 and 2 changes the residual by 6 modulo 8, so one choice gives a residue in ({0,1,2,4,5}mod8). Choose the lift making the residual one of (8,1,2,4,5mod32), respectively. This makes the residual a unit at 3 with dyadic odd part (1mod4) and dyadic valuation at most three, so it is locally admissible at 2 and 3.

Use all pairs in these two classes modulo 8 with both exponents in ([h,2h]), where (h=lfloorlog X/(4log5)floor). Both congruence tests persist, using (3^8equiv5^8equiv1mod32), and all shifts are at most (2sqrt X<X) for large (X). There are (gg(log X)^2) such pairs uniformly in the target.

These pairs give distinct shifts. A collision of distinct pairs would, on ordering (c<c'), force (d>d') and
[
c=v_3(5^{d-d'}-1)=1+v_3(d-d').
]
The last identity holds because (d-d') is positive and even, (v_3(25-1)=1), and raising a number congruent to 1 modulo 3 to the third power increases the valuation of its difference from 1 by one. The latter follows by factoring the difference of cubes. Raising to a power coprime to 3 preserves the valuation by the geometric sum formula. Thus (cle1+log_3 h<h) for large (h), a contradiction. Even if some of these shifts also have other exponent pairs, the chosen family already supplies the required number of distinct locally admissible shifts.

In all cases the denominator is at least (C(log X)^2) for some absolute (C>0). Dividing the finite bound by this denominator and applying Markov's inequality gives an exceptional proportion (O((B(z)+D/T)/epsilon)). In particular every sufficiently large dyadic interval contains a genuine target in the prescribed progression with surviving fraction (O(B(z)+D/T)). The estimate applies to all legal shifts of each selected target, including the boundary near (n).

## Scope

The rejection test uses exact odd valuations, and may leave additional shifts that fail by higher odd valuations. The result precludes a lower bound by a fixed positive fraction of the full menu or of the shifts locally admissible at 2 and 3. It leaves open a positive absolute count, a vanishing surviving fraction with a useful lower bound, and a positive fraction relative to a target-dependent subset of vanishing relative size. It gives no counterexample to A303656. The proof uses a CRT modulus to average over actual targets within the fixed progression and does not impose the tested primes on that progression. In #3862 the divisibility hypothesis on the growing low range removes the very primes that contribute the divergent sum here.
