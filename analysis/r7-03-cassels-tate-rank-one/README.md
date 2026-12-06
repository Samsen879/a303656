# Exact Cassels–Tate rank-one certificate over Q(√−11)

This draft proves the rank-one assertion for E₀: y²=x³+(11+37√−11)x. It does not itself prove the original Laurent exclusion or the separate genus-three result.

[SELMER_ELS.md](SELMER_ELS.md) gives the 8/4 Selmer bounds and actual points. [PUSHOUT_PROOF.md](PUSHOUT_PROOF.md) identifies the two covering maps, their respective Jacobians and the exact pushout, and evaluates the pairing at all places. The last section gives the rank-one implication without assuming finiteness of Sha. [MINIMAL_PUSHOUT_LEMMA.md](MINIMAL_PUSHOUT_LEMMA.md) gives an independent divisor-class identification. The background pairing formula is [Tom Fisher, Higher descents on an elliptic curve with a rational 2-torsion point, §§3 and 5](https://arxiv.org/abs/1509.03234).

Exact arithmetic replay, with Python 3 and Node.js:

```sh
python3 -I -B selmer_els.py
python3 -I -B pushout_certificate.py
node independent_rank_audit.mjs
```

The standalone JavaScript check uses a separate basis and independently recovers the mod-32 Selmer arithmetic and explicit local coefficient controls. The mathematical proofs, not a finite computation alone, certify the all-place statements and how the pairing changes the rank bound.
