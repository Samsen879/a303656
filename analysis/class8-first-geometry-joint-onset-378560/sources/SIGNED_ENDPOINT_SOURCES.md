# Plain-source replay

Run `python3 -B signed_endpoint_verify.py` from this directory with
Python 3.10 or later. The standard-library verifier checks the
pinned sources, the exact finite signed controls, the standalone
adjacent comparison and the joint support-and-comparison boundary.
Its stdout is `ROOT_REPLAY.txt`.

The predecessor manifest SHA-256 is
`316f6a9b0de8e25f93884d01bd0f6ea5458d62d8fd29afbb9590367500b4223e`.
Its proof, exact replay, notes, manifest and originals of the two
active updated helpers are in `sources/` with prefix `PROJECTED_`.
Other inherited files keep their pinned bytes. The new math is in
`signed_endpoint.py` and its exact checker is
`signed_endpoint_verify.py`. Verify the sealed tree with
`sha256sum -c SHA256SUMS`.
