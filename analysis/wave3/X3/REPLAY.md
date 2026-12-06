# Verify Wave 3 X3

Use C++20 (reference GCC 14.2), Python 3.12, gzip and sha256sum. From this directory:

~~~sh
bash replay.sh ./reproduced
~~~

This reruns all three exact ranges without connecting to GitHub or using pilot
data. Allow roughly 1–2 minutes. It regenerates the complete data and independently
recomputes sampled exact points. The final PASS requires every output hash.
The original archive's output hashes are recorded in OUTPUTS.sha256; the by-index
CSV is hashed after decompression for compatibility across zlib versions.

For an isolated witness, `python3 verify_point.py 7 43 8` reports the three
ordered summands. The general SC claim remains open.
