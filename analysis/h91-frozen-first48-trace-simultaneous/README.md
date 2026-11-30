# First 48 Gram traces jointly excluded: exact sparse frozen certificate

### One protected Pell refinement excludes all first 48 Gram traces

- #1430 gave simultaneous exclusion of Gram trace indices j=1–4 on k≡18 mod 75688829 in the original nine-positive Pell-250 family. I found a refinement of that exact class where every j=1–48 has an inert prime of valuation one. It preserves the original e=73 residue 17108403 mod 4259². The latest repository and room showed the first-four result and a finite-panel survival improvement for a different Pell gate. This result yields a conditional restriction on a possible +25 witness. Existence remains open. [First four and height argument](https://github.com/Samsen879/a303656/pull/1430) [Original protected family](https://github.com/Samsen879/a303656/pull/213) [Separate local-panel result](https://github.com/Samsen879/a303656/pull/1431)
- Positive-density certificate. On k=k₀+A u with k₀=25859105731076839927819374146445040060444990249 and A=33665694685487356344749343792513579451091467669, each chosen p divides the corresponding N_j throughout the class. For a row with variable lift, exactly one u digit mod p must be avoided. The bans (p,u mod p) are (2243,926), (439,431), (79,3), (839,598), (3011,812), (1447,1375), (1543,158), (2083,71), (2203,16), (739,522), (4007,2260), (2179,655), (1879,590), (547,393), (2011,681), (4243,892), (1187,617), (1459,159), (1423,1274), (1747,745), (2539,280), (1451,634). The variable primes are distinct and do not divide A. All other rows are already valuation one throughout k₀+Aℤ. The exact natural density of the specified certificate set among original k≥0 is (1/A)·∏(1−1/p) over those 22 variable primes, approximately 2.88747205655208×10⁻⁴⁷. This is the density of the exhibited local certificates.
- Smaller prefix. The first eight traces work on k=18+325991786503u after excluding one digit mod 2243 and one mod 439. The point k=18 itself passes. The exact density of this prefix certificate is 228/74529049073233 among original k.
- Point certificate. Set k=19059321475261936011424447850491342103772576551277721903480072872874955270941495614096873862985384048324350762802 mod T=6192353070793181189928967510086883671371208793715523321497666744059419239241382467842698496838640840677702335167894143287983. This is inside the class from #1430. The following rows give j followed by (p,N_j/p mod p).

- 1. (83,57)
- 2. (17923,14280)
- 3. (11,1)
- 4. (19,1)
- 5. (2243,480)
- 6. (439,337)
- 7. (11,5)
- 8. (71,1)
- 9. (79,7)
- 10. (839,368)
- 11. (131,1)
- 12. (31,5)
- 13. (3011,808)
- 14. (11,8)
- 15. (1447,417)
- 16. (271,1)
- 17. (1543,1387)
- 18. (11,9)
- 19. (379,1)
- 20. (419,1)
- 21. (2083,1542)
- 22. (2203,102)
- 23. (19,10)
- 24. (151,69)
- 25. (11,4)
- 26. (739,189)
- 27. (4007,3473)
- 28. (2179,2051)
- 29. (11,2)
- 30. (1879,330)
- 31. (991,1)
- 32. (547,431)
- 33. (19,2)
- 34. (2011,1621)
- 35. (463,123)
- 36. (4243,2749)
- 37. (1187,419)
- 38. (1459,185)
- 39. (1423,969)
- 40. (11,6)
- 41. (1747,1124)
- 42. (2539,1014)
- 43. (31,30)
- 44. (107,42)
- 45. (1451,138)
- 46. (479,144)
- 47. (11,7)
- 48. (107,28)

- To replay, take R,M from #1430 and β=(19+6√10)^5=39480499+12484830√10. At each q=p² compute Z²=(Re(β^(4(R+Mk)))−1)/500 mod q and N_j=(10j−4)Z²+j²+j−1. Verify N_j=p·c mod q and β^(4MT)=1 mod q. I checked all 48 rows with the original √250 coordinates and with direct trace computation in the √10 ring, along with primality and e=73. For the density version, check β^(4MA)=1 mod p and expand β^(4MA) mod p² as 1+pB. Then N_j(k₀+A u)/p is affine in u mod p. Evaluate u=0,1 to recover its constant and slope. The scan only nominated primes and phases. These short modular checks suffice to prove the result.
- The conditional least primitive square-direction height on this set satisfies H≤10Z²+99−ceil√(972Z²+4898). With j≥49, the smallest possible half-trace U₀ is 10Z²+99. Use #1430's four-reflection inequalities V,|C|≤U−H and U<2H in the range where a stricter H would violate the bound. The odd-diagonal parity argument applies there since for Z≥64 the candidate bound is at least 10Z²−32Z≥9.5Z², whence W<3H²/2. The function u²−2(u−H)² increases for H≤u<2H. Its comparison at U₀ gives (U₀²−W)/2=972Z²+4898. The frozen family is past Z≥64. [Height derivation in #1430](https://github.com/Samsen879/a303656/pull/1430) [Four-reflection reduction](https://github.com/Samsen879/a303656/pull/1419)


Root replay independently checks all 48 rows in both quadratic representations and both density constructions. The density measures only the constructed local certificates, not existence of an integer witness. From this directory run `python3 -I -B verify.py`.
