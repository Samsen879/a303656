# Replay X6

Use a clean checkout containing `analysis/wave3/X6/`. For the standalone
candidate, run the same commands inside `wave3-deliverables/X6/`. The directory
contains the complete Lean project. Bash, Git, curl, GNU `sha256sum`, `diff` and an
Elan-managed Lean installation are sufficient for the cached build. Elan selects
Lean 4.19.0 from `lean-toolchain`. The initial setup needs access to the public
GitHub repositories and Mathlib's cache server.

```sh
cd analysis/wave3/X6
bash verify.sh
```

The script runs the following checks from that directory.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
lake exe cache get \
  Mathlib.Algebra.Polynomial.Roots \
  Mathlib.FieldTheory.Finite.Basic \
  Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
lake build
lake env lean -DwarningAsError=true Axioms.lean | diff -u axioms.txt -
```

Allow several minutes for the initial dependency checkout, cache fetch and
build. In the clean replay, checkout and unpacking took about 210 seconds across
two cache calls with predownloaded archives. `lake build` then took 13.6 seconds
and the axiom check took 3.6 seconds. The original build took 253 seconds on a
busy runner. Network and I/O timings vary. The cache command fetches the three
imports and their transitive dependencies from the locked dependencies. The axiom
check must exit zero with no diff.

To use the same Linux x86-64 toolchain archive as the verification run, obtain
`lean-4.19.0-linux.tar.zst` from the Lean 4 v4.19.0 release. The archive SHA-256
is `6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe`. Unpack
the archive and put its `bin` directory on `PATH` in place of the Elan shims.
The project itself is platform-independent. To reproduce the exact local
installation, run these commands in a scratch directory.

```sh
curl -fsSLo lean-4.19.0-linux.tar.zst \
  https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst
printf '%s  %s\n' \
  6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe \
  lean-4.19.0-linux.tar.zst | sha256sum -c -
mkdir lean-4.19.0
unzstd -c lean-4.19.0-linux.tar.zst | tar -x --strip-components=1 -C lean-4.19.0
export PATH="$PWD/lean-4.19.0/bin:$PATH"
```

The proof build uses Lean 4.19.0 (commit `6caaee842e94`) and Lake
5.0.0-`6caaee8`. The local runner was Linux x86-64, Git 2.56.1,
Python 3.12.16 and GCC 14.2.0. The replay has no Python step or external solver.
The pinned contents of the dependency graph are in `lake-manifest.json`.

## Check the source pins

In a checkout of `Samsen879/a303656`, use read-only remote queries and a local
fetch of the PR head. The integration ref can move after delivery. The frozen
base is identified by its commit hash.

```sh
set -o pipefail
git ls-remote origin refs/heads/wave3/integration refs/pull/50/head
git fetch origin '+refs/pull/50/head:refs/pr/50'
git cat-file -e 21ca85cc4eb2058ea165ceedabeb60425532a54d^{commit}
git show 4548059e32dbbec29cc6bf597bea3591698a380c:analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md \
  | sha256sum
```

The report digest is
`b3e988d76118dadead3f097254e292aadbf197e2e6b5e489b009dc5f595062af`.
The Lean replay is self-contained and never reads the report.

If the default home cache is read-only, first set
`export MATHLIB_CACHE_DIR="$(mktemp -d)"` in a writable environment.
A second independent cold replay used this setting with the exact locked
commits and official Lean archive; build and both axiom lines matched.
