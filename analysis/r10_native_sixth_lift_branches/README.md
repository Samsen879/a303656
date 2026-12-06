# Two native sixth-lift branches with identical fifth-layer counts

Use the frozen index-76 chart of the #176/#179 sextic experiment, prime p=11, constants (1740,1722,1688,1362), twist 1, and first-coordinate gauge x[0]=1. The positive and negative branches are both pinned by exact canonical coordinates modulo p³ in the replay.

| Base x mod p³ | number of extensions modulo p⁵ | number of extensions modulo p⁶ |
|---|---:|---:|
| positive branch | p¹⁴ | p¹⁸ |
| negative branch | p¹⁴ | 0 |

For m=p³, on x+mv all nonlinear Taylor terms vanish modulo m², because the frozen evaluator is a polynomial over the p-integral localization (all denominators are units at p). Thus Dv=−F(x)/m modulo m is the exact sixth equation, with columns of D obtained directly by step-m differences of the original evaluator. Reduce the same system modulo p² to count the fifth extensions. The modular row and column Smith procedure is independent of the higher-layer gate; both cases have 25 unit pivots at p², and at p³ have 25 units, 3 pivots 121, and 4 free coordinates.

The positive branch includes an explicitly verified full 32-coordinate root. In the negative branch, in the zero-based original evaluator row indexing, combination 1210 times row 24 plus 363 times row 25 plus row 28 annihilates all 32 step columns mod p³ and has normalized constant 968 mod p³. This gives a direct obstruction to the whole branch, not just a failed trial point. The positive branch also has a left relation with coefficients (605,242,1) and zero constant. Adding p⁵ to only row 28 changes nothing at level five but makes this positive branch fail at level six via that relation.

Run `python3 verify.py` with assertions enabled. The bundled `ramified.py` is the original file from [the #176 freeze](https://github.com/Samsen879/a303656/blob/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient/ramified.py); the verifier replays both branch certificates and computes both counts from raw evaluations. This is not a catalogue-wide sixth-lift count, an infinite lift, or a B2328 identification.
