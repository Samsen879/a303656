# An adaptive D=13 determinant-interval exclusion

Frozen base 21ca85cc4eb2058ea165ceedabeb60425532a54d. Concatenate the three readable source parts, verify SHA-256 `585c3b6d1bec725e6226b3a4692c7b953098cb65ce4c3d30389b2a1dea1f9363`, then run with no inputs or downloads:

```sh
cat replay-part-1.txt replay-part-2.txt replay-part-3.txt > replay.py
python3 -I -B replay.py
```

 Argument `prior` only replays earlier controls and `union` runs the new finite result.

Let B and V be the original native values defined in the replay. Write r=|169ad−st| for determinant magnitude and rmax=floor(sqrt((13V)^2−(13B)^2)). Start at floor(7rmax/8)+1 and take exactly 2^18·3^12 consecutive magnitudes. Retain exactly the four intervals for the deployed order v3(ad): [12,13], [16,17], [45202,45204], [45206,45207]. All four earlier control centers are outside this range. Within this specific interval and these four order bands, the full original D=13 search has **no survivors**. Nothing is asserted outside the supplied ranges.

The necessary square tests are r²+676AS=(169ad+st)² and 676U²−4M=(P−Q)², with M=(13B)²+r² and the original marked/inert conditions where used for a modular prefilter. The verifier separately regenerates the projected positions, verifies coverage of each nonempty tree child, rejects over-budget or omitted-child certificates, and checks *actual* order after inverse reconstruction rather than reading the folded alias as exact. The independent direct index oracle also has no off-center position passing the tail discriminants. The finite replay does not claim to have formalized this entire tree in Lean.

| case | exact folded magnitudes | verified leaves | discriminant/height square roots | full-panel survivors |
|---|---:|---:|---:|---:|
| Off-center | 29,127 / 361 | 6,711 / 185 | 0 / 0 | 0 |
| 1694572635 | 343 / 2 | 179 / 2 | 1 / 1 | 1 |
| 337744603 | 341 / 3 | 176 / 3 | 1 / 1 | 1 |

The off-center tree uses 1,048 nodes and 19,061 cheap checks. Dropping an entire folded band is rejected. The two positives are existing #2339 fixtures with both literal signed Gaussian outputs, both heads, 49 exact marked cells and 42 inert conditions, not new witnesses. They have opposite determinant signs. Their independently supplied reflected order intervals are separately rejected after exact reconstruction.

Related: #1912, #2339, #2412, #2416, #2419.
