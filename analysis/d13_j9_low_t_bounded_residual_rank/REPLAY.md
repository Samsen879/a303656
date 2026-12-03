# Assemble the pinned native input overlay
Use A303656_Wave451.py from [#3236](https://github.com/Samsen879/a303656/commit/fad8d9ae2b86c030055841e1abd0b5cdedb43775) and A303656_Wave452.py from [#3240](https://github.com/Samsen879/a303656/commit/ea55c492c1e2bb84548fac458593c3899a6df6a5) at the replay input root. Place the exact #3230 A303656_Wave450.py under d13-qp3-j9-composition-pub there. The related [archive stock input](https://github.com/Samsen879/a303656/pull/2691) is named D13_fixed_U_mixed_q_order_caps.zip and the [original signed-cut handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json) is D13_j9_factor33_final/handoff.json relative to that replay input root. A303656_Wave453.txt gives exact SHA-256 pins and the F28, original sign, and scope details.

From this delta directory, with replay input root in ROOT and a 64-bit GMP development installation:

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    bin=$(mktemp)
    trap 'rm -f "$bin"' EXIT
    g++ -O3 -std=c++17 A303656_Wave453_floor.cpp -o "$bin" -lgmpxx -lgmp
    python3 -I -B check_endpoint.py "$ROOT" "$bin" | cmp ROOT_ENDPOINT.txt -
    python3 -I -B A303656_Wave453.py "$ROOT" --direct-control | cmp ROOT_DIRECT.txt -
    python3 -I -B A303656_Wave453.py "$ROOT" --binary "$bin" | cmp ROOT_FULL.txt -

C++ produces exact stock residue products; no cached binaries are needed. The full replay can take several minutes.
