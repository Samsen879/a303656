# Pins and plain-file replay

The frozen-score arithmetic and the explicit physical budgets
come from the local **a303656-adaptive-onset.zip**, SHA-256
**cf1993b1ee2622ff87c2018c16c3096a88594782807fab842024231657ca8c0c**.
The copies in **sources/ADAPTIVE_INPUT.md** and
**sources/ADAPTIVE_REPLAY.txt** are text. The renamed
**adaptive_input.py** preserves the exact bytes of its verifier.
All other inherited Python modules preserve their bytes as well.
Only **signed_prefix.py** and **verify.py** are new analysis code.

**SHA256SUMS** lists the plain files. The cold replay uses an
isolated Python process from a clean directory containing those
files and compares stdout byte for byte with **ROOT_REPLAY.txt**.
Run **python3 -B verify.py** and **sha256sum -c SHA256SUMS**.
