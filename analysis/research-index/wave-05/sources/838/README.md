# Exact all-depth ten-prime veto on the newer protected Pell-29 progression

Scope: the unchanged exponent progression N=R+Mk and the same 47 actual negative tests as [#832](https://github.com/Samsen879/a303656/pull/832) and [#836](https://github.com/Samsen879/a303656/pull/836). The test is on the actual integer t+13=(1+90 W²)(13+450 W²) with W the Pell coordinate at N. The two factors cannot vanish jointly at an odd prime since the second minus five times the first is 8.

For each panel prime p, the verifier checks the exact index period t_p modulo p, the b_p simple roots, and a nonzero first lifting digit of the matrix step. Expanding the period element modulo successive powers of p gives a unit linear coefficient in the first lifting digit. Thus every simple branch k=r+t_p j has exactly one p-adic root j*, and the factor has valuation 1+v_p(j-j*). The depth-two rejection density is (b_p/t_p)(p-1)/p, whereas the all-depth odd rejection density is d_p=(b_p/t_p)p/(p+1) by summing the even values of v_p(j-j*). A possible unresolved root residue has density tending to zero, so these are natural densities, not just CRT heuristics.

The sole common period factor is 11 for 14519 and 15971. Their roots are in disjoint classes modulo 11, so their union has density d_14519+d_15971. Every other pair of prime/period parts is coprime. Finite-level CRT and the vanishing unresolved residue bound therefore give exact union density:

    1 - (1 - d_14519 - d_15971) product_{p != 14519,15971}(1 - d_p).

The full union is about 38.96134669%; fixing the same dependence, depth beyond two adds only about 8.306e-9 in density. The literal k=2892860903774931255358674862447 passes every panel depth-two filter but has exact v_4799(t+13)=3. The verifier checks the actual e=73 boundary at that index by modular exponentiation, not a giant integer expansion.

Separately, a compact certificate table replays 33 new valuation-one witnesses, disjoint from the published panel's 52 depth-two exclusions among k=0,...,127. Thus 85 distinct indices are rigorously excluded. This is a witness ledger, not a claim that the rest survive every prime; no new exclusions below k=32 are supplied by these certificates. No ninth protected positive results from this work, nor does this exclude the whole progression or change the original nine-positive Pell-250 record.

Run `python -I -S check.py`. Both the finite ledger and the exhibited depth-three witness are checked using exact modular arithmetic.
