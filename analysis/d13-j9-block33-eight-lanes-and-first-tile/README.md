# Block 33, exact signed lane reduction and one bounded tile

## Remaining branch and original quotient

The two authenticated whole-branch receipts each have gcd 1. Block 30
removes the (30,31) allocation. The sole remaining allocation has a
smaller factor x in block 33 and larger cofactor y in block 31. The
block-31 exclusion gives y >= 373968869179217 because it excludes its
entire earlier factor progression. These are receipt authentications,
with no repeat product calculation for either closed block.

The literal denominator remains e = F*x*y with
F = 44207255603145529268429377537. The original quotient is k = N/e.
Replay reconstructs N exactly as

    N = (3^69768 + 1)/(2*H)
    H = Phi_15504(3) * (Phi_139536(3)/5302369).

The two exact divisions and the original N digest are checked.
F, the block-31 stock M31, and the block-33 stock M33 are pairwise
coprime, and F*M31*M33 divides N. Thus true stock divisors x | M33
and y | M31 give the exact original quotient
(N/(F*M31*M33)) * (M31/y) * (M33/x), with integer division at
every step. The original height box and signed phase are retained
through the pre-existing inclusive e bounds and signed u progression
u = e/F. No square or quotient condition is discarded for an actual
candidate.

The integral-quotient control reconstructs a genuine original
N/e within the e height interval at a different phase. The previous
block-33 relaxed upper endpoint supplies a nonintegral quotient
control: its projected pair has a nonzero exact remainder in N/e.
The replay records both controls.

## Eight necessary progressions

The original height and projection put x in the preceding inclusive
hull [296728557121,373968173576449], with x = 1 modulo 16416. The
original signed u phase has stride 32*3^19, and u = 5 modulo 27.
Because x = 1 modulo 27, y must be 5 modulo 27. Joining this with
y = 56849 modulo 93024 gives

    y = 242897 modulo 279072,   y >= 373968869365265.

Since the surviving block-31 cofactor is 1 modulo 17, the original
u gate modulo 17 reads the residue of x directly. It leaves

    x modulo 17 in {2,3,4,5,12,13,14,15}.

At 19 both factors are 1, which passes the original gate. Combining
the x order condition with the eight classes yields eight disjoint
progressions, each with step 279072. The replay computes their
inclusive endpoints with ceilings at the lower bound and floors
at the upper bound, respecting the new lower cofactor and its
rounded upper bound. Their exact union contains 10711829063
addresses, removing 12050807696 from the old hull. These are
necessary factor addresses. Stock divisibility and the remaining
original phase and square checks still apply.

## Single measured tile

The only numerical tile was [0,67108864) on the x = 2 modulo 17
lane. Its inclusive factor endpoints are 296728557121 and
19024933172257. Its complete product has gcd 1 with block 33.
The degree-8192 primary matched all four disjoint degree-4096
retile products, and direct scalar products matched both endpoint
groups of every evaluation. Retiling uses the same exact
interpolation engine under a different partition.

A memory-only probe exercised the 26 degree-8192 multiplication
shapes on dense synthetic data, with no factor evaluations. Its
measured peak virtual memory was 124204 KiB. The admission estimate
adds padded live coefficient storage, an extra packed product and
48 MiB of framework reserve. It totaled 282837504 bytes, under the
384 MiB address-space cap with a reserved 16 MiB margin.

The primary took 3.020 seconds. The five serial arithmetic calls
took 7.879 seconds in total and peaked at 141264 KiB engine RSS.
They ran inside the shared 900-second guard. No degree-32768 or
other block-33 tile, closed block, or native clip was evaluated.

10644720199 addresses remain in the necessary block-33 lane cover.
Its whole-branch gcd is null and the original signed window is open.

- CRT and quotient scope SHA-256
  461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e
- Tile receipt SHA-256
  99f1a075f3649ba6f17c7832062958d057c70e69a42c76aa8eab67cfcfa334ef
- Tile numeric product SHA-256
  276f612a3845dccc72d5e49b1e51d1bc79592bb7a73df0615385ca833d039c7b

See REPLAY.md for the raw-archive-free verification commands.
