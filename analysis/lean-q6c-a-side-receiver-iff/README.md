# Exact A-side reconstruction at the original receiver

The Lean 4.28.0 Std theorem `receiver_roots_iff_frameAt` works at a
given exact trace T and a given signed pair L,M. It keeps T positive,
L in the closed window with L negative, M positive, and M+L positive.
It requires both exact squares and the four integer divisions

- a = (M-L)/26 and b = (M+L)/2
- x = (3L+2T)/26 and y = (3T-2L)/26

The result gives positive a,b, ab=A, the original signs, and
U = B + 2(x²+y²). Conversely those factors and receiver equations
give the same signed roots and literal divisions.
`aSide_admissible_iff` gives the existential version at a fixed trace.

`receiver_roots_iff_axisAt` takes the additional exact S-side input
d,t > 0, dt=S, T=t-13d, and the closed t and V cuts, where V=t+13d.
With B=A+S and gap=S-A, it gives the original four corner norms
U-B, U-gap, U+gap, U+B. The proof uses the two orthogonal edge directions
(3,-2) and (2,3). It leaves stock/source classification and the original
head, marker and inert predicates external. The S-side data are supplied
to the theorem, with their positivity and cuts retained.

The kernel reuses unchanged `TwoRadicand.lean` from
`Q6cTwoRadicand-Std.zip` (SHA-256
`97febb793cd328ef2c0cc431adcec67725767007ff48f353a5e18335e2b8e010`).

## Controls

- A non-native exact example uses (A,S,B,gap,U) = (3,15,18,12,22),
  T=2 and (L,M)=(-10,16). Lean reconstructs (a,b,d,t,x,y) =
  (1,3,1,15,-1,1), with doubled norms (4,10,34,40).
  The closed lower L endpoint and upper t endpoint pass. Moving the
  lower L endpoint excludes the original L.
- A second toy uses T=24, with exact S-side factors (1,37) and both
  original A-side squares. The receiver coordinate numerator
  3L+2T=18 fails division by 26.
- The independent native negative is circle control (22) of
  [#3337 at 8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a](https://raw.githubusercontent.com/Samsen879/a303656/8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a/analysis/q6c-native-divisor-circle-stock-inverse/SHA256SUMS.txt).
  Its published half angle is (-173798,340019). Lean checks its exact
  rotated coordinates, original lower square, orientation, closed
  L cut, and both receiver-coordinate divisions. The A-side upper
  radicand and S-side auxiliary radicand are both 6 modulo 11.
  Thus this native negative meets the circle conditions and has
  neither an A-side frame nor an exact S-side.

## Replay
Run `sh replay.sh` for the reusable theorem and exact toys, or `sh replay.sh /path/to/compact-f34-dir /path/to/D13_fixed_U_mixed_q_order_caps.zip` for the archived circle control. The compact dependency is [#3353](https://github.com/Samsen879/a303656/pull/3353); both Lean data files are regenerated and hash-pinned before compiling. Source/byte provenance is checked by Python; Lean checks the exact arithmetic and audits 13 or 18 new declarations respectively.
