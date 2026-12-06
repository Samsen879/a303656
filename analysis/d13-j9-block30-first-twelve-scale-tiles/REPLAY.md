# Public replay from the compact source package

Extract this bundle into a fresh directory. The arithmetic verifier
requires Python 3 and the bundled compact exact modulus commitment
and numeric receipts. It verifies the exact congruence order on that
modulus, the five carry-in receipts, all scalar seam products, the
numeric primary and four-class residues, unit gcds, and exact interval
coverage. It takes the signed bounds and projection commitment from
the authenticated predecessor, rather than reopening raw stock or
projection archives. The two expected outputs were checked using both
this standalone verifier and the complete upstream source chain.

```bash
sha256sum -c SHA256SUMS
python3 -IB public.py tile-*.json | cmp fold.json -
omit=()
for i in {0..11}; do
  if [ "$i" -ne 5 ]; then omit+=("tile-$i.json"); fi
done
python3 -IB public.py "${omit[@]}" | cmp omit-5.json -
```

To independently regenerate fresh numeric products under the same
memory cap, use C++17, GMP and Linux prlimit. Make a fresh memory
observation before admission on a different host. The memory-only
probe performs no factor products. The recorded admission estimate
adds 206595928 bytes of object, packed-output and framework reserves
to 1024 times the observed probe VmPeak in KiB. It must fit below
368 MiB, leaving at least 16 MiB under the 384 MiB process cap.
The conservative estimate is for admission. The prlimit hard cap
continues to apply to each actual process.

```bash
c++ -O3 -std=c++17 memory.cpp -lgmpxx -lgmp -o memory
timeout -k 1 25 prlimit --as=402653184:402653184 -- ./memory
c++ -O3 -std=c++17 progression_seams.cpp -lgmpxx -lgmp -o progression_seams

# Regenerate the primary and all four class products of the first new tile.
timeout -k 5 900 python3 -IB public.py --binary ./progression_seams tile-0.json

# Regenerate all twelve new tiles serially after a successful host calibration.
timeout -k 5 900 python3 -IB public.py --binary ./progression_seams tile-*.json | cmp fold.json -
```

The production driver has a separate dynamic admission and memory-pressure
stop based on actual tile measurements. To replay its complete signed
scope, place this package in D13_j9_factor30_twelve in the original input
directory with the preceding pinned source ZIPs and their unpacked
directories. The paths are declared in inputs.sh.

```bash
stage=D13_j9_factor30_twelve
source "$stage/inputs.sh"
python3 -IB "$stage/twelve.py" fold "${args[@]}" --receipts "$stage"/tile-*.json | cmp "$stage/fold.json" -
```

The published block-31 commitment and original factor cover are indexed
by repository PRs #2957 and #2968. This package contains neither of the
large stock or projection archives. The portable arithmetic replay above
requires no other downloads.
