# D=13 fixed-U qp3 j=11 non-s=1 batch

**61 original signed windows are excluded**. The saved batch has
876 paired fixed clips and 158,240,103 terminal addresses in the excluded
whole windows. Every exclusion has whole-window stock gcd 1.
The timed plan, paired traversal and merge took 519.15 seconds.
The conservative combined RSS upper bound is 269.95 MiB
from the coordinator cap and the worker-plus-child peaks or caps.
The host did not expose the live process-tree sampler.

Both s=17 windows are complete. Their terminal counts are
52,578,481 at sign 1 and 52,575,316 at sign 17. All original
nonempty non-s=1 windows now have a certificate in this run
or the pinned prior evidence. The two s=1 signs remain open.

## Frozen scope and evidence

The fixed main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The selection was frozen before the worker scans. It contains all
61 nonempty non-s=1 windows still open in the pinned rank and
exclusion ledger. The two nonempty completed benchmark controls and
the four completed windows of the earlier resumable run are outside
this manifest. The workers used the pinned original height endpoints,
all thirteen square gates, and the certified per-window stock covers.

The 61 rows are split into 436 and 440 clips on two workers pinned to
distinct allowed CPUs. Each exact clip receipt binds both byte streams
and its per-mask numeric atoms before it can be atomically committed.
The smaller windows run first so that a deadline can leave an honest
complete-window ledger. A complete window receives a gcd only after
the merger accounts for every clip and agrees with the frozen exact
whole-window rank and per-mask counts.

The bounded-worker wrapper pins j11_batch.py and changes scheduling
order and the process limits. Both C++ kernels are the pinned source
from the earlier planner. The two workers and their synchronous
native children are each capped at 112 MiB of address space. The
coordinator has an effective 40 MiB cap and the maximum concurrent
allowance of these five processes is 488 MiB. The scheduler stops
starting new work at its measured wall deadline and kills incomplete
jobs before merging.

The package contains the separate plan, scheduling split, compact
whole-window results, exact source, with earlier source trees pinned below.
It omits the regenerable raw clip spools, detailed merged atoms and
per-clip logs. The compact receipt commits each exact whole-window
record, its folded clip commitment and the raw merged ledger. If a
record is incomplete, the missing half-open clip ranges and null
whole-window gcd are part of the committed record.

## Verify or regenerate

Use LP64 Linux, Python 3.10 or newer, C++17, and GMP headers.
Use -mpopcnt on x86 with native popcount, or omit it for portability. The source inputs are the exact [j11 budget tree](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover) and the [native j12 source tree](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window). The public directory adapter reproduces the sealed archive format; it does not modify rank or physical arithmetic.

    sha256sum -c SHA256SUMS
    budget=/absolute/path/to/analysis/d13-j11-quotient-wheel-support-cover
    native=/absolute/path/to/analysis/d13-complete-j12-dual-window
    (cd "$budget" && sha256sum -c SHA256SUMS)
    (cd "$native" && sha256sum -c SHA256SUMS)
    python3 -IB check_compact.py --budget "$budget" \
      --plan plan.json --selection selection.json --compact compact.json
    c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
    c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
    c++ -O3 -mpopcnt -std=c++17 "$budget/quotient_wheel.cpp" -lgmpxx -lgmp -o wheel

Use the following to run the frozen two-worker schedule on a
comparably provisioned host. Use a fresh output directory for this scheduler. To resume a prior
partial run, invoke the bounded worker directly on its existing plan
and spools, then merge into a fresh report path.

    timeout -k 5 710 python3 -IB schedule.py \
      --budget "$budget" --native "$native" \
      --legacy ./legacy --packed ./packed --wheel ./wheel \
      --out replay --expected compact.json

For a slower host or a partial receipt, print the exact completed
shard ranges of the receipt and run smaller jobs using the same plan.
Each range is an independent argument to the resumable worker. The
range is half-open in clip indices and always retains the original
closed endpoints of the clips.

    python3 -IB check_compact.py --budget "$budget" \
      --plan plan.json --selection selection.json --compact compact.json \
      --ranges 0
    timeout 240 python3 -IB bounded_worker.py \
      --budget "$budget" run plan.json local_spool \
      --native "$native" --legacy ./legacy --packed ./packed --wheel ./wheel \
      --seconds 220 --shard S:SIGN:FIRST:STOP

After those jobs finish, independently fold the generated spools
against the packaged compact receipt, with no native engine needed.

    python3 -IB check_compact.py --budget "$budget" \
      --plan plan.json --selection selection.json --compact compact.json \
      --spools replay/spool_0 replay/spool_1

The frozen rank/source ZIP has SHA-256
0acab91312e4fb7a5622a459c51ac16b94ededa2d67779c8326d502444733008.
The previous four-window merged receipt was used solely to verify
the disjoint keys at selection and had SHA-256
c99d4247c43151a766bbbb475e97054fd49cd6026b005763425907d077372e45.
It is unnecessary to regenerate the new result.
