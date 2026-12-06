# Independent native #693 audit

Use the immutable base files from #217 and exact #345 plane input specified in the proof and Python blob pins. Put public #678, #683 and #686 producer scripts in a separate source directory under the respective names 678-replay.py, 683-replay.py and 686-replay.py. The proof gives exact heads, inputs and scope. No raw external data or other branches are required.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B A303656_Wave467_replay.py --base "$BASE" --plane "$PLANE" --sources "$SOURCES" --fresh-kernel | cmp ROOT_REPLAY.txt -

The fresh option independently regenerates the bounded ten-parent terminal and verifies the supplied stdout; without it, only the original-equation gate and bounded witness/fibre checks are replayed. Neither mode regenerates the full historical merge or all last-eleven extinction work.
