# A 2-adic invariant excludes the full H91 old-seed fiber orbit

Let M(k)=(k^4−18k²−44)/100 and Z(k,r)=(r+M(k)/r)/(2k) for nonzero rationals k,r. Allow any replacement by nonzero rational coordinates with the same exact Z, as well as the map T given by s=(25r²−11)/k, r'=(4s⁴+198s²−1331)/(3025r), k'=(25r'²−11)/s. Starting from Z in 2 Z_2, the map T is defined and keeps Z in 2 Z_2. A finite word with j applications of T changes Z by 4j mod 8. There is no word-length or rational denominator limit.

**Valuation reduction.** Write u=v2(k), v=v2(r). For u<0, v2(M)=4u−2 and its normalized odd unit is 1 mod 4. If v differs from 2u−1 the numerator's valuation is at most 2u−2; at equality it is exactly 2u, as the two normalized units sum to 2 mod 4 after multiplication by the unit of r. Neither case yields even integral Z. For u=0, v2(M)=−2 and its unit is 3 mod 8; the off-equality case has negative valuation, and equality v=−1 gives v2(Z)=0. For u≥2, v2(M)=0 and its unit is 1 mod 4. The numerator has valuation negative when v≠0 and exactly 1 when v=0. This leaves only u=1; here M is an odd unit, so v=0 is necessary.

**One step.** At u=1,v=0, r,s,r' are units with r'≡−r mod 8. Both k and k' are nonzero, and v2(r−r')=1. Put H=(r+r')/s. The supplied symbolic replay independently verifies the identity
```
Z(k,r)-Z(k',r')=s(r-r') Xi/(8·11^4)
Xi=(3025 H²−6s²−297)²−5(2s²+99)²+5324.
```
It reduces the numerator modulo the stated exact r*r' relation. Then H is 0 mod 8, the bracketed quantities are 1 and 5 mod 16, and Xi is 16 mod 32. Thus the difference has valuation exactly 2. Induction gives the finite-word theorem.

**Application.** The actual integer norm seed k=925661038,r=44299 has Z=89522465495867681358 ≡2 mod 4. The exact norm identity is checked. For (X_n,Z_n) from (39480499+2496966√250)^n the generator is (3,2) mod 4 and its square is (1,0), so all even indices have Z_n≡0 mod 4. Consequently no such finite word reaches either sign of an even-index Pell input from this seed, including the frozen orbit with even E,S. The tenth H91 positive remains open and other seeds are not excluded. No change to the original nine positives, 47 negatives or e=73.

Replay with `python3 -I check.py` and SymPy. The sampled rational checks are controls, not the basis of the all-word proof.
