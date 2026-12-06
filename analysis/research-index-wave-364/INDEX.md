# A303656 theorem index, Wave 364

Frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
Published #787 predecessor 92cbc829fb5eb88adaf74e267c6c582bba410749
(tree 99f4d705925c8eb168ce25cb8ca101416146d855). Wave 363 seal
54bf75df8af67e90900b5491d55a0e6c06f61519 is independently replayed
locally and held from publication. This delta carries no archive contents.

Priority chains #367, #356, #693 and #765 through #774 retain their
existing attribution and scope. The global whole-window exception-density
frontier from Wave 362 stays in force. Historical #2384 at
75c52451f57643be7a2be85b3c7004308b422262 concerns every real
X >= 2^(2^65) with denominator floor(2X)-floor(X), and has separate
strict split-5 and split-17 caps of 224.202272783652 and
224.202242748242 ppm. The class-8 rows below have a different denominator
and give support lower bounds on that class. The pointwise conjecture
remains open.

## Class-8 physical cuts

The same statement holds separately on the two exact integer cuts
(0, floor(X)] and (floor(X), floor(2X)] of every allowed real X.
For a cut (L,U], every moment divides by W=U-L. The final support
fraction divides by J=floor((U-8)/60)-floor((L-8)/60), the exact number
of integers congruent to 8 mod 60 in that cut. There is one label for
each eligible exponent pair (c,d) with 3^c+5^d <= U. The positivity of
the frozen weights makes the weighted and unweighted support identical.

| Source | Onset for each cut | Strict support within 8 mod 60 | Audit status |
|---|---|---:|---|
| #2872 | X >= 2^(2^26) | >86.83625866% | Cold receipt and independent repeat ledger |
| #2877 | X >= 2^(2^24) | >86.82621425% | Cold receipt and independent directed phase ledger |
| #2877 | X >= 2^(2^25) | >86.86138903% | Same certificate, later and tighter |

At q=23, #2877 gives >86.75693721%. Its ledger does not clear 86.8%
at that block. The corresponding #2872 q=25 control gives
>86.77778083% and misses 86.8% even after setting its repeat charge to
zero. In #2877 the first-moment change alone, with #2872's q=25
weighted second-moment cap, gives >86.82118303%.

### Independent controls and arithmetic

* #2872 separates ordered self-pairs, fully cycling repeats, and
  transient repeats. Ordering a distinct pair by its 3-exponent forces
  the 5-exponents into reverse order. The literal equality gives
  c=v3(5^(d-d')-1), d'=v5(3^(c'-c)-1). For nontransient labels it forces
  c'-c divisible by 4 and d-d' even, so their two phase tags coincide.
  A fixed (d-d',d') forces at most one label pair. The two labels of
  shift 28 instead carry distinct tags 28 and 52. All 60 even residue
  marks were recomputed from canonical lattice points through 65536,
  rather than using the producer's divisor sieve. At q=26 their total
  weighted physical-repeat allowance is in
  [92614315,92614316] times 10^-18. The repeat replacement is separate
  from the inherited artificial equal-shift subtraction.
* #2877 re-enumerates the 5-by-3 head/cycle table from squares modulo
  60. The (0,1) head has actual shift 6 and phase tag 86, and its
  local norm density is four times the eventual one. Independent
  occupancy counts give both signed linear deviations and all eight
  mixed remainders. Physical availability uses (s-L)_+/W <= s/U
  on each eligible original label. It is an equality on the initial
  cut and is verified with its exact dyadic endpoints on the other.
* The phasewise order and harmonic sums use the actual top three
  adverse rows, real head endpoints, and finite mass 1/8+11/B.
  In the weighted q=24 ledger the order and harmonic bounds are
  respectively [2714176070,2714176071] and
  [622093956845,622093956846] times 10^-18. The weighted first
  lower endpoint is [5726853884420968,5726853884420969] at the
  same scale. The resulting support and positive relative-quotient
  margins were recomputed for q=23, 24 and 25. The denominator
  conversion keeps J <= W/60+1 and 60/W <= 2^-40 in the theorem range.
* The native small controls enumerate actual class-8 integers and
  canonical square pairs on both cuts for X=377/4, 755/4 and 241/2.
  They retain the zero atom and both labels at shift 28. They check the
  exact square drop and the positive mark reduction for every eligible
  shift. For all-real-X transfer, B=floor(log2 U) lies in its stated
  block on each cut. The repeat costs decrease within a block and
  across starts, since the affine norm marks grow by at most two when
  B doubles. The first-moment costs have positive inverse powers of B.
  The near-tail logarithmic numerator grows by at most two across
  starts, which the inverse powers of B absorb. This gives the uniform
  range from the stated block starts.

The bounded audit reuses the pinned primitive pair kernel, fixed
4096 prefix, old analytic norm-correlation and unequal-shift bounds,
order envelopes, and signed-prefix linear certificate. It does not
rederive those antecedent analytic estimates. The new contraction,
repeat, first-moment and phasewise ledger arithmetic is independently
evaluated from these inputs. Both pinned producer scripts completed
and matched their recorded stdout byte for byte.

## Source and dependency edges

* #2872 head 791c2179d873012f0897474d6e3143ec61c7c3b4 uses the
  signed-prefix #2870 head a77c3732dce5ee3b8bf9ace1d168bac2449497f3,
  the adaptive #2866 head 1b0e8c8d9dd549ef8e788d0ab3f311f106181411,
  and directed-repeat input with exact reference SHA-256
  6993f46a034fb3cc22bcba3ee3d27151877d8a2432342db0ef4f7de6e2b88f8d.
  The copied signed-prefix proof and replay match the local antecedent
  with manifest SHA-256
  b3e1a879554d87a1c1e3ec4a198eaca84425b1c0e5ac508a077db17b4a5e5662.
  The inherited directed-repeat implementation matches its pinned
  input bytes.
* #2877 head c12f476fa2e8f32dd8d866915b1a5b2b3dedbf26 depends on #2872
  and the same antecedents. The included predecessor proof, receipt,
  and manifest are byte-identical to #2872.
* #2875 head 1fa7f9cde2aa5ff1bddb3bb7207b7ca3857dda59 uses the original
  D13 fixed-U j=10 sign (1,17) route after the earlier #2861, #2865
  and #2869 stages and the exact pinned fourth archived stage. The
  separate bounded seam replay verified five external archive pins,
  sixteen opening/closing receipt hashes, and seven exact seams in
  index and exponent. It verifies eight stored ranges totaling
  [0,5360) with 937281189 terminal records. The final measured stage
  contributes 97927673 records. The covered-product gcd is recorded
  as 1. The whole gcd is null and [5360,16001) remains open. Omitting
  clip 4800 leaves the extra gap [4800,4801). The seam review did not
  authenticate every interior receipt or recompute the covered-product
  gcd. There was no native engine run. The native ledger remains
  68 nonempty exclusions, five empty, and one nonempty open.

Immutable commit IDs, Git blobs and SHA-256 source hashes appear in
source-pins.txt. The direct #2870 and #2866 proof and receipt
readbacks appear in antecedent-pins.txt. Arithmetic and seam receipts are replay.txt and
seam.txt. The scripts take existing source directories and optional
external archive storage as inputs. They do not create archives.

Local use (Python 3.11 or later, assertions enabled):

    python3 -IB replay.py /path/to/wave364-input
    python3 -IB seam.py /path/to/wave364-input/2875 /path/to/existing/archives

The input directory has the commit-pinned files in subdirectories
2872, 2877 and 2875, omitting the first two Git path components in
source-pins.txt. There were no GitHub writes and no CI changes.
