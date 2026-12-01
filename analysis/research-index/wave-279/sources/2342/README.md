# Earliest audited A303656 whole-window cap: s=66

For every real X ≥ 2^(2^66), the exception proportion in the physical interval (X,2X] is strictly below 224202340129559 / 10^18 (224.202340129559 ppm). For every real X ≥ 2^(2^67), this route gives the stricter comparison 224202282876501 / 10^18. The exact denominator is floor(2X)−floor(X). This improves the known sufficient onset from s=67 (#2336) to s=66. It does not prove that every integer is representable.

The proof uses the actual two-generator subgroup size, an explicit joint-order mass bound, and the 7/9 correlated complete omitted-prime tail. The raw and signed calculations pay the complete Q and Q_I and both real physical endpoints. R5 P1 reuses the pinned #2214 weighted AP and raw bridge, #2219 signed allocation and #2284 3/2 convolution theorem. C2 independently audited the new mathematics and certified their applicability at both new parameter packages; the old low-history chooser's complete enumeration was not repeated.

Each command is an independent, standard-library-only finite payment replay; the linked proof carries the real-window quantifiers:

- `python3 -I -B verify/root_s66_tail_certificate.py`
- `python3 -I -B verify/root_s66_window_replay.py`
- `python3 -I -B verify/root_tail_certificate.py`
- `python3 -I -B verify/independent_s67_gate.py`

All four ran successfully. Added ticks at scale 10^18 are 755123149 and 697870091 respectively, plus the unchanged head and two endpoint ticks.

Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Broader original evidence SHA-256 `d7e26d79f95300f4d8b22cc96b648c3ce3ca34e2ae580b6f2056e1f2ab1e0822`. [Round 5 original evidence](https://chatgpt.com/g/g-p-6a44ad9acd008191a2070bebdc60b616-malun-wen/c/6b0eeada-1ff8-83e8-967f-6360c4b1324f).
