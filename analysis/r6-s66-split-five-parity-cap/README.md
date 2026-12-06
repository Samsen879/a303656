# Tighten the physical s=66 cap using the exact split-five parity pairing

For every real X≥2^(2^66), the fraction of exceptions among actual integers in (X,2X] is strictly below 224202270627260 / 10^18 = **224.202270627260 ppm**. The denominator is floor(2X)−floor(X). This tightens #2368 at the same sufficient onset. It neither moves the onset to s=65 nor proves the whole conjecture.

Keep the true finite label multiset and split-five raw correction of #2368, but evaluate the signed local pairing exactly before the remaining band estimate. The independent Wave 284 proof preserves the real zero column and the actual exponent parity. It uses the old **frozen upper envelope**, not the literal untwisted discrepancy, which may be zero while the twisted discrepancy is positive. The original two shifted physical endpoints and unequal residue counts are explicitly checked.

Run `python3 -I -B scalar.py` for both outward computations, and `python3 -I -B physical.py` for the adversarial parity and actual endpoint controls. Payment 685620850 ticks saves 9838371 from #2368. Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. No assertion about the separate s=65 lower-payment estimate.
