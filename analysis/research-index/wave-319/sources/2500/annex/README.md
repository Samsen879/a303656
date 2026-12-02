# Variable-slope annex to the d=65 same-q proof

Run `python3 -IB annex/replay_slopes.py` from the proof directory. The original proof and replay at the top level are unchanged.

## Certificate

Use the original Pell index 107, U=(3n+3m,n+3m), G=216*65, L=4G. Take J divisible by 49G and comparable to n. Impose the old phase and P conditions and the extra congruence m+lambda U_y=7 mod 49; here U_y=1 mod 7 and P=1 mod 49G. The progression step becomes 49PG. Consequently 7 exactly divides both a, and their b coordinates are 1 and -1 mod 7. The original full norm, real start, hard cap and two phases remain literal.

In the common original stationary band choose Dplus=5 mod 70 and Dminus=65 mod 70, both of order 1/R. The pair uses ell_+=-h'Dplus and ell_-=h'Dminus. A common reciprocal map on the 7-part is B*=5/B, C*=-4/B*, with the entire aL/7 part fixed. It preserves the actual character exactly when 7 divides h'(5A+4), A=ell/h'. More generally on a complete unshared divisor r, the map B*=k/B is character-preserving on the entire legal fiber iff r divides h'(Ak+4). The character difference on r is h'(Ak+4)(B^(-1)-B/k), and a legal unit B avoiding B^2=k mod each relevant prime can be chosen. E=(4+BC)/a mod L is fixed by preserving the full shared parts. The original 32-point condition still applies, and the raw gcd exclusion is common for all slopes since gcd(a,h'D)<=D gcd(a,h').

The replay checks both phases against the actual hard cap u=q_j at j=-10^31,0,10^31; two varying slopes on each side and one wrong slope; actual h' with and without a factor 7; the h' class gL/5 (mod gL), g=gcd(a,L); and both actual endpoint signs plus a noninteger start. At each physical start it checks K*|S-Delta| small by rational square-root bracketing. The upper and lower atom sign is +1/2 and -1/2 before multiplication by the original weight. The finite Brun weight is 11/75. No original interval is replaced by a smoothed q cut.

