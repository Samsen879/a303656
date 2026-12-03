# R8-03 factor-free native H91 support and specialization gates

Keeps the original H91 frozen exponent progression and the nine positive, forty-seven negative and e=73 controls. Proves a reusable exact support/transfer statement, a specialization-kernel obstruction that prevents inferring original integer exclusion from a function-field non-norm, and two actual closed Möbius function families c=11/12 and c=48/49. The surviving c=85/86 has genuine complete local tests at 31 and 37; its global root / two-square-class gate is open. No tenth original integer norm has been found or ruled out by these function-field statements.

Original archive: `A303656_R8_03_replay.zip`, SHA-256 `3666f47109ea424993ecb6ef43c1b18b84d720d6bfef9b4597d020b96b733bb0`; declared frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The full archive's 26 offline exact checks and source pins cold-replayed. This draft retains the portable proof boundary and focused controls; the full archive additionally contains the original sources and low-prime closure replay.

Run `sha256sum -c SHA256SUMS`, then:
```sh
python3 -I -B specialization_replay.py
python3 -I -B factor_free_transfer.py
python3 -I -B asymmetric_criterion_replay.py
python3 -I -B mobius_native_replay.py
python3 -I -B next_native_replay.py
```
