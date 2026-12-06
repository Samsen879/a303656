# An exact joint 79/83 valuation gate in the genuine nine-positive Pell family

Keep the original exact parameters R,M and unit beta from [#213](https://github.com/Samsen879/a303656/pull/213), and write beta^(R+Mk)=y+w sqrt(250), Z=2wy, t_k=500Z^4+180Z². Then the set of nonnegative k for which both v_79(t_k+9) and v_83(t_k+9) are even has natural density 39/3280. Thus actual H91 (16,43) indices in this family have upper natural density at most 39/3280. This is a local necessary condition on k, not an assertion that any such k has all missing positive norms or that the associated large t have a corresponding density.

## Portable lifting step and exact residue data

Work in the integral quadratic ring over Z_79, set g=beta^M, and let F(k)=t_k+9. We verify g=1 mod p for p=79 and F(k)=p(34+6k) mod p². Write g=1+p u in that ring. For every j>=0, the binomial theorem gives g^(p^j)=1+p^(j+1)u mod p^(j+2) (p odd). The coefficient of the first variation of F in this direction is constant mod p because g^k=1 mod p for every integer k. The j=0 difference verified modulo p² is p*6. Taylor expansion of the polynomial in y,w therefore gives
```
F(k+i*p^j)-F(k) = 6*i*p^(j+1) mod p^(j+2).
```
It holds for every integer k and next digit i. Consequently F/p lifts each residue bijectively at every new digit; it defines an isometric bijection Z_p→Z_p. Its unique root kappa has residues 47,3839,272202 modulo p,p²,p³. For any k modulo any depth the valuation is 1+v_p(k-kappa). The even-valuation possibilities have v_p(k-kappa) odd, yielding density sum_{j>=0}(1-1/p)p^(-2j-1)=1/(p+1)=1/80. For natural density in the original integer k, first sum finite levels and bound the remaining probability by the single high power residue class; then send the level to infinity.

At q=83 the exact power g has period 41 in the same quadratic ring mod q². Among these 41 classes, exactly k=3 and 31 have odd obstruction, with F(k)=83*51 and 83*14 mod q² respectively. All other classes are units. Because 41 is coprime to every power of 79, the finite residue calculations factor exactly by CRT. The same geometric tail bound passes to the limit, giving (39/41)*(1/80)=39/3280.

For exact controls, k=3839 passes the first 79 residue but still has v_79=3; k=272202 has v_79=4 but v_83=1. These remain in the genuine #213 family (hence retain all original negative and nine positive controls). They do not show whether the joint local gate suffices; it is only necessary.

Copy [frozen #213's verify_nine.py](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py) as base_213.py and run `python3 verify.py` with assertions enabled. The finite tests verify both literal local controls and the new data needed for the proof at arbitrary depth.
