# Exact single-integer A303656 certificate checker

Certifies a true original representation, a properly labeled restricted negative check, or an original counterexample only when the complete set of original exponent pairs is reconstructed and fully covered. The two representations of shift 28 retain their individual labels. Zero residual is a success. Inert odd valuations must use recursively certified prime bases; the checker does not trust pseudoprimes, approximate logs, or caller-specified menu bounds. No original counterexample is supplied or claimed.

The generator verifies eight original positive or restricted negative examples and rejects fourteen adversarial variants, including a strict-prefix false counterexample and a pseudoprime substitution. The Python checker uses explicit rejection paths under optimization.

Sources: R8-05 archive SHA-256 bcdf58befb9064301e2ecdb3804e82eb9e29747fc969227c6e2888cf893bce25, frozen repository baseline 21ca85cc4eb2058ea165ceedabeb60425532a54d. Run `sha256sum -c SHA256SUMS` then `python3 -B -O make_certificates.py` from a throwaway copy; it regenerates the eight JSON example files and its receipt. The finite-height DAG and unbounded conjecture are separate from this checker.
