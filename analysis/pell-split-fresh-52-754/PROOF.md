# Reflection and fresh odd valuations for split Pell shifts

Use T=[[4,3],[5,4]], (u_j,v_j)=T^j(1,1), n_j=70u_j²+4. Then 5u_j²−3v_j²=2, gcd(u_j,v_j)=1, and n_j increases without bound on j≥0.

**Theorem.** Let s>32 be integral and 15(s−4)(s−32) a square. For every progression e+k·Z≥0 with e≥0 and k≥1, and every finite forbidden set of primes, some infinite subprogression has a positive residual n_j−s with one fixed odd valuation at a prime p≡3 mod 4 outside that set.

To prove it, put c=gcd(3(s−4),5(s−32)). The two coprime quotients are squares b² and a², respectively. Set L_j=bv_j−au_j, R_j=bv_j+au_j. The Pell identity gives 2(n_j−s)=cL_jR_j. Any common prime factor of L_j and R_j divides 2ab, since otherwise it would divide both u_j and v_j.

Advance to the first E on the progression with n_E>s, so both factors are positive on the tail. Choose r in [−k,−1] congruent to E mod k and t=−r−1≥0. Since T⁻¹(1,1)=(1,−1) and conjugating T by diag(1,−1) gives T⁻¹, (u_r,v_r)=(u_t,−v_t). Thus L_r=−R_t=−d with d>0. Let F be the product of the distinct primes dividing 2abcd or in the forbidden set and put Q=4dF. The matrix T is invertible mod Q. Let h=ord_Q(T^k) and j=E+kℓ where ℓ is the least nonnegative residue of (r−E)/k mod h. This copies T^r mod Q. Hence L_j/d is a positive integer congruent to −1 mod 4F. It has some prime p≡3 mod 4 to an odd exponent, necessarily p∤F. That valuation is unchanged in n_j−s since p divides neither d, c, 2 nor the complementary factor R_j. Replacing the step by its lcm with the order of T mod p^(v_p(n_j−s)+1) preserves the exact valuation, progression, and positivity.

For the two original shifts:
- n_j−52=2(6v_j−5u_j)(6v_j+5u_j), with 52=3³+5²;
- n_j−754=5(15v_j−19u_j)(15v_j+19u_j), with 754=3⁶+5².

The same test holds for shift 34, as already studied in [#3536 at 836925f](https://github.com/Samsen879/a303656/commit/836925fcd701228b11ccfadc9731c90cf5fc2ea4). For a fixed modulus, any joint failure of shifts 2,6,10 on a complete matrix return gives three positive residuals with odd inert-prime valuations, by the two-squares criterion. Lock the complete return and these valuations, then apply the theorem in sequence to 34,52,754, retaining earlier locks and taking disjoint new witnesses if desired. Joint failure on a complete return is therefore equivalent for the two menus {2,6,10} and {2,6,10,34,52,754}. No assertion is made that every return has this property or that every modulus admits such a return. Neither the complete split-label classification nor the full representation conjecture is resolved.

Run `python3 -I -O -B replay.py` for exact finite controls. The unbounded quantifier is supplied by the proof above.
