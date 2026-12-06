# Frozen H91 partial-depth synchronization and exact Boolean corrections

Partition panel rows according to which authenticated threshold periods divide the chosen width W. Each synchronized row p has selected depth c_p≥1; the endpoint valuations clipped at c_p are identical. Let G be the common OR of clipped odd parities. At either endpoint use U for the exact OR across unsynchronized rows and S for the exact OR across synchronized rows. Its actual failure is U+(1−U)S; if S is provisionally replaced by G the failure is U+(1−U)G.

For the entering/exiting update convention of [#3114](https://github.com/Samsen879/a303656/pull/3114), the outgoing-minus-incoming baseline is (1−G)(U_out−U_in). The endpoint correction to failure is (1−U)(S−G). Subtract the entering correction from the outgoing correction. An endpoint where no synchronized row hits threshold c_p+1 has S=G. Thus only the union of the actual next-layer classes on either side can require corrections. The identity handles both overlapping synchronized rows and independent vetoes in the unsynchronized group. It is not a sum of independent prime-count differences.

The executable uses pinned [#3107](https://github.com/Samsen879/a303656/pull/3107) and [#3120](https://github.com/Samsen879/a303656/pull/3120) code. At W=2000000001619537 the actual synchronization depths are 2 for prime 823 and 1 for prime 6163; the other 101 rows are unsynchronized. The actual 6163 valuation change 1→2 may restore entry, or leave the net count unchanged when an unsynchronized 4519 veto is present. A third native control has both higher-layer changes simultaneously. Old width 2·10^15+1 has no synchronized rows and is not sped up by the identity.

On a newly tested 4,096-step interval, 684 different unsynchronized endpoint deltas lose 28 to the common veto and gain one via a high-layer repair. The remaining 657 literal changes net −3. Every step agrees with the original complete boundary comparator. This small mixed implementation is slower than the direct comparator in measured wall time; it establishes an exact split and the scope of possible future savings, not an observed speedup.

```sh
set -o pipefail
sha256sum -c SHA256SUMS.txt
python3 -I -B h91_mixed_synchronization.py | sed '/^seconds mixed /d' | cmp ROOT_REPLAY.txt -
```
