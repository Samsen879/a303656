# Conditional CRT separator union bounds and a literal activated-window obstruction

This supplements the fixed 68 common-parent certificate in [#356](https://github.com/Samsen879/a303656/pull/356), without changing the certified row set. Positive periodic mass does not force a survivor in every prescribed-n activation window.

## Separator-conditioned union

Fix a literal separator state sigma with mass mu_sigma. After it is fixed, suppose a live guard H and bad-event groups E_j use disjoint private CRT coordinates. If h_sigma is the conditional live mass and b_j,sigma are upper bounds for the group hit unions, then the unconditional charge inside H is at most sum_sigma mu_sigma*h_sigma*(1-product_j(1-b_j,sigma)). With exact probabilities this is equality. The CRT product is used inside each fixed cell, never after averaging over them. If a further guard removes points from H, the expression remains an upper bound.

For rows 11/151 surviving, and bad groups 131,491, and the original joint 5/29 event, the separator is (x mod 35,y mod 35). Their private sizes are respectively 25,169,49,841. In the sign group, mod 25 forces at most one bad parity on one x mod 5 stripe; use the opposite parity for the simultaneous mod-841 hit. Disjoint x mod 9 restrictions are unaffected. Fix literal moduli (11,151,25,841) targets (10,0,12,592). Exact enumeration of all 131*491 reader targets gives joint cap 556113/58836505, attained at (2,16), smaller than the sum of individual joined caps by 4241/210130375. A genuine fixture shows naive conditioning only on the averaged guard undercharges the joint union by 152264211/88291530315625. Neither sign nor the deeper q=5 guard is dropped.

## True positive and negative activated windows

The two target integers share residues (4,16,10,0,42,12,592) at (7,19,11,151,163,25,841), and the periodic ledger supports both with the exact margin 159624310/10^12 (maximal union charge on the remaining pair at that state). At n=63731127280392992509737, the coordinates (x,y)=(8,1) yield the verified sum 246733988675^2+53417844482^2+3^17+5^18; its remainder avoids all 8,059 frozen moduli and all row moduli in the five-million catalogue. At n=179915173791462, positive activation in the selected late phase forces y=1 and 0<=x<=14. Every one of the thirteen allowed positions with x!=4 mod 9 has an explicit inert valuation one at a frozen row. So no activated survivor exists in this constrained parent, while the excluded x=4 gives the true representation 686375^2+13252523^2+3^9+5^18. This is not a counterexample to the original conjecture.

In one fully lifted periodic separator cell, survivor count G and distinct window count W in a universe M force exactly the count-only lower bound max(0,G+W-M). Parity has to be lifted before using it. A uniform, very large height bound still follows from the full axis periods P=W.P/32 and Q=W.N/64, using 0<=x<P and 1<=y<=Q and n>3^(2P-1)+5^(18Q+17); it guarantees a positive remainder passing the finite panel, not an integer norm. The strict fixture is why this threshold cannot be replaced simply by positive periodic margin.

Assemble the #356 frozen source stack and run `python3 separator76_inline.py`. The replay verifies exact target counts, both original integer fixtures and the axis LCMs.
