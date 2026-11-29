# Six true positive shifts and 47 permanent negative shifts in the H91 gate
Let F(z)=500z^4+180z^2. For every integer k, the progression z=W+Lk (W,L in the verifier) yields a positive multiple t=F(z) of 28224. The six shifts t+a at a=0,5,17,18,26,29 are two squares. The sixteen required t+d and 31 required 2t+e are all positive non-norms. The t are distinct for k≥0.

The proof is the accompanying exact verifier (run `node verify.js`, Node 18+, no dependencies). It checks the six square identities as polynomials. Each negative jump has either a fixed odd valuation at a prime 3 mod 4, or a fixed 2-adic odd part 3 mod 4. All four nonconstant Taylor coefficients are divisible by enough powers of the relevant prime, so the obstructions are valid for every k, not just at sample points. Since 0<2W<L, |z|≥W.

This is a strict partial result on the gate in [#184](https://github.com/Samsen879/a303656/pull/184). It neither realizes nor disproves the complete 16/43 configuration. At the base point v_587(F(W)+16)=1, so one of the ten remaining positive requirements does not hold there. No prime tuple conjecture is used.
