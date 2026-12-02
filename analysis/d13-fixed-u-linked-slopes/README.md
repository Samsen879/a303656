# Offline replay

Unpack this archive in a new directory. Run

```sh
sha256sum -c SHA256SUMS
python3 -B verify_linked_slopes_13adic.py
```

The four frozen input files are byte-for-byte copies from
`D13_fixed_U_double_circle_middle.zip` with SHA-256
`77a522447f43023a17037072d6ce236bfe4fc7f7e658fe981091d8b24ed2cea2`. The verifier separately pins their individual hashes.

Final receipt: `b43bf9352120e14bd2f8d9b78ab3068c6005498da0f20c9688596a861883a9b3`.
