# Independent audit of the positive Epstein height argument

The argument in agent_raw/EPSTEIN_HEIGHT_AP.md passes the independent
arithmetic, spectral, and numerical audit below. It supplies a genuine
congruence-weighted AP theorem; it does not use a congruence Hecke
eigenvalue estimate.

The upper triangular Hermite set [[a,b],[0,d]], ad=h, 0<=b<d is exactly
the set of index-h row sublattices, once each. For every nonzero integer
vector (u,v), an SL2(Z) right transformation takes it to (0,gcd(u,v))
and permutes those lattices. It belongs to the displayed row lattice
exactly when d divides its content, with d possible b. This verifies
the precise containing-lattice count sigma(gcd(u,v,h)), including
all multiplicities and both vector signs.

For E_s(z)=sum' (Im z)^s/|cz+d|^(2s), the direct substitution z=Hi
gives h^s times the row-lattice Epstein sum. Positivity permits
reordering, with no convergence issue for s>1. Hence

    sum_H E_s(Hi)=h^s sigma_(1-2s)(h) E_s(i).

At the reduced height v_H, exactly the two vectors (0,+/-1) supply
2v_H^s. The max-norm shells have 8m vectors, proving
E_s(i)<=8zeta(2s-1). At s=11/10, both the zeta factor and divisor
factor are at most6, so sum v_H^(11/10)<=144h^(11/10).
The power-mean exponents 6/11 and5/11 therefore give

    sum_H sqrt(v_H)<20h^(23/22)log(2Y).

All factors and exponents agree independently with the manuscript.
The reduced orbit bound uses y>=sqrt3/2 and
(9+6/y+3y)/y<=11+6sqrt3<24. Normality of the principal congruence
group conjugates its diagonal heat kernel at gHi to that at the
reduced point; it does not change the weights or the coset count.
The off-diagonal Cauchy--Schwarz estimate may thus use sqrt(v_H)
for each original Hermite point. The arithmetic main term remains
the original exact content/Smith coefficient.

The final h exponent is 23/22-3/4=13/44. The two displayed power
exponents, smoothing width, and 10^33 constant satisfy their stated
inequalities with room. In particular the all-real weighted AP
theorem with h<=Y^(4/5) is proved by the supplied argument.

## An optional quantified extension of the same proof

The calculation is uniform in any fixed s>1. In general,

    sum_H sqrt(v_H)
      <=[4(1+1/(2s-2))^2]^(1/(2s))
           h^(3/2-1/(2s)) sigma_-1(h)^(1-1/(2s)).

Take s=1001/1000. Since 1+1/(2s-2)=501, the leading constant is
less than1002, and consequently

    sum_H sqrt(v_H)<2048h^(2003/2002)log(2Y).

The new spectral h exponent is 1003/4004. Take delta=Y^(-1/4096),
h<=Y^(99/100), and log(2Y)<=16384Y^(1/16384). Then

    3/4+(1003/4004)(99/100)+2/4096+2/16384 <8191/8192,
    1-1/4096+1/16384 <8191/8192.

The direct pre-log coefficient is below10^27; multiplying by16384^2
and adding the boundary coefficient keeps it below10^37. Thus the
same proof also gives, for EVERY M>=1,Y>=2,0<=x<=Y and integer
1<=h<=Y^(99/100), and EVERY M-periodic W in [0,B],

    |S_W(x,h;t)-K_W(h;t)x|
          <=10^37(2M)^4 B Y^(8191/8192).

After both actual real endpoints, 10^39(2M)^4 B X^(-1/8192)
is a sufficient normalized payment. This extension only changes
the explicitly permitted shift range and spectral remainder. The
actual exponent rectangle, prefix, diagonal, low moments, tail,
and integer denominator must still be recalculated separately.
