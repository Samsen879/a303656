# j=10 fixed-U D=13 qp3 initial whole-window batch

This is a separate predeclared batch from the sealed j=10 plan. It
ran the endpoint-safe packed bitset together with the standard
eight-gate quotient emitter. The already completed (1326817,17)
window is outside the plan. The fixed main is
21ca85cc4eb2058ea165ceedabeb60425532a54d.

| Window (s, sign) | Complete clips | Terminal addresses | Certified cover blocks | Whole gcd |
|---|---:|---:|---|---:|
| (149873,17) | 2 | 262,082 | 30, 33 | 1 |
| (443713,1) | 1 | 88,097 | all six | 1 |
| (693617,17) | 1 | 70,730 | 29, 32 | 1 |
| (1260097,1) | 1 | 2,178 | 31 | 1 |
| (1260097,17) | 1 | 2,221 | 31 | 1 |
| (1268081,1) | 1 | 2,831 | 31 | 1 |
| (1268081,17) | 1 | 2,808 | 31 | 1 |
| (1326817,1) | 1 | 2,144 | 31 | 1 |

All nine whole-window clips agreed byte for byte and in their
numeric per-mask products. Their total is 433,091 terminal addresses.
Four reference-only clips are the first and last native clips of
each s=1 sign at j=10. The sign-1 control counts are 174,495 and
68,019. The sign-17 control counts are 174,378 and 67,458. The
separate scalar tests certify the packed implementation at 28
full- and partial-word length and mask cases.

The real seven-row anchors 1694572635 and 337744603 and the literal
in-height nonsquare were replayed by the original native setup.
The timed freeze, compilation, native execution, and fold took
22 seconds. The conservative combined worker and active native
child RSS bound was 101.15 MiB. Each had a hard address-space cap
of 224 MiB, and native workers ran one at a time.

## Exact coverage and stock interpretation

The frozen plan binds the exact entire-window row, mask counts,
stock cover, and expected number of clips. For a whole window, the
offline fold independently requires all clip indices and checks
adjacent inclusive native, u, and e endpoints. It checks the work
counts and every mask count against the sealed rank, multiplies
the clip residues, and compares with the per-mask product fold.
An incomplete window is open with a null whole-window gcd.

The unit gcd is against each window's certified stock cover. The
native setup verifies the exact orders of all six stock blocks and
rederives the eligible singleton and pair graph. Every true residual
divisor must meet the indicated cover. For (443713,1) the cover
contains the full 35,505-bit stock. The (149873,17) result crosses
an actual clip boundary with adjacent physical endpoints.

The separately documented engine dependencies and packed regression
tests are in ENGINE_DEPENDENCIES.md.

## Rebuild or fold the exact public evidence

Use LP64 Linux, Python 3.10+, C++17 and GMP headers. Keep the exact
[rank tree](https://github.com/Samsen879/a303656/tree/ddecf297e474751b93560f7aebbfab7305feca23/analysis/d13-j10-cached-quotient-band-rank-and-budget),
[j11 budget tree](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover),
[native j12 tree](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window),
and [sealed j11 result](https://github.com/Samsen879/a303656/blob/9ee605ce163fca79b21d8bb7ec344e42651f529c/analysis/d13-j11-close-both-s1-signs/merged.json).
Set `ranked`, `budget`, `native` and `sealed` to those directory/file paths.

    sha256sum -c SHA256SUMS
    python3 -IB j10_batch.py fold --archive "$ranked" --budget "$budget" --out evidence
    c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
    c++ -O3 -std=c++17 "$ranked/band_worker.cpp" -lgmpxx -lgmp -o bands
    python3 -IB j10_batch.py freeze --archive "$ranked" --budget "$budget" --out replay
    timeout -k 4 700 python3 -IB j10_batch.py run \
      --archive "$ranked" --out replay --native-source "$native" \
      --packed-source "$native/packed_binary.cpp" --band-source "$ranked/band_worker.cpp" \
      --budget "$budget" --antecedent "$sealed" --legacy ./legacy --packed ./packed --bands ./bands
    cmp evidence/result.json replay/result.json
    cmp evidence/packed_scalar_controls.json replay/packed_scalar_controls.json

The offline fold authenticates every receipt against the same plan.
The public directory adapter checks exact hashes and retains the
historical archive identifier; it does not change the plan or result.

The previous j=11 closure receipt is read as a pinned antecedent.
The native execution path is the declared j=10 batch.

## Pins

    j=10 rank SHA-256   0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52
    Batch plan SHA-256  87399f164b892281f3042c840aebf236413b489c647ca78dc24b94b63034be0c
    Result SHA-256      05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242
