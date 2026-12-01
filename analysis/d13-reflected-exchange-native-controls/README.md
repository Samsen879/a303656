# D=13 reflected hard-prime exchange

Run python3 -B verify_reflected.py after unpacking. It uses the standard
library. It checks the four frozen original inputs, replays the two Q-only
and two P/Q prior controls, checks three new physical reflected witnesses
and two same-sign inert negatives, and checks every ordinary-height slot
of the pure ternary reflection.

The optional search_reflected.py uses NumPy. It exhausts precisely the
four rows of scope.tsv. The first 44 authenticated minus atom capacities
range freely and every one of the remaining 124 atoms has its allocation
complemented relative to the source. The new anchors have v2(a)=1,
vP(a)=vQ(a)=1, and both choices at 73. The two fixed plus divisors are
those of the source witnesses. Its phase interval and every final gate
are evaluated by exact arithmetic.

verify_ratio_barrier.py, also standard library, is a separate same-sign
barrier for the hard-prime and dyadic swap: with a'=13*b*u/v in lowest
terms, max(u,v)<=10^11, and d fixed, no nontrivial candidate satisfying
the exact height band and orientation can divide the required axes.
This count does not restrict any atom split. It is independent of the
bounded reflected stock.

All results retain the original D=13 Gaussian orientation. The three new
positive tags are 1244307355, 3338330203 and 4023907163. Each has exactly
the P and Q rows. The other anchors, plus divisors and atom choices are
outside the reflected census.
