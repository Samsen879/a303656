# Offline replay and source pins

Run Python 3.10 or later with assertions enabled.

    python -B verify_positive_cover.py /path/to/common/parent

The parent contains the preceding local source folders alongside
this folder and defaults to this folder's parent. The entry
point checks a303656-joint-signed-rows and its manifest SHA-256
cfa6a027e02530ca808e95db0104928b2ebef79c6f3c9e36c3245acb607febc7.
Its auditor checks every underlying source manifest.
The program reads the signed boundary coefficients at their
directed upper endpoints from the pinned replay. It computes
the positive layer covers, native marked profiles and original
direct support arithmetic independently. All code uses the
Python standard library. ROOT_REPLAY.txt is the isolated
entry-point output.
