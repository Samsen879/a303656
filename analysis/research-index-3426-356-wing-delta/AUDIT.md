# Independent index delta: the #356 finite-wing attachment

[DEPENDENCIES.json](DEPENDENCIES.json) pins the frozen main, exact
proofs and short re-verification routes. It records #3426 as a
completed dependency composition for the 121 original fixed q=4
charts of #693. The public proof, verifier and receipt were authenticated
by Git blob. The eleven polynomial lines, signed-root census and
earlier chart controls were outside this run. The #3411 fixed-shift
obstruction concerns a different quantifier from the #3426 bijection
after re-solving unit pivots.

## Selected historical edge

[#356](https://github.com/Samsen879/a303656/blob/20b4b6ceca75cec0750a76140e3c2dfe3e7bf745/analysis/r12_global_fixed68_fibre_discounts/README.md)
inherits the common-parent finite-wing attachment from
[#239](https://github.com/Samsen879/a303656/blob/c89bbda84d9a7e1b7b16e2dff4fc7e80ec05e21a/analysis/r12_joint_frontier_348437/README.md)
through the fixed-period packings and the fixed-67 upgrade. The edge
requires that the newly enforced rows still depend only on the full
frozen \(P_0,Q_0\) reads. A change of any later high wing digit then
preserves the chosen parent and the new constraints.

The replay computes the exact orders of 9 and \(5^{18}\) on the
authenticated fixed panel, modulo \(p\) for inert rows and \(p^2\)
for split rows. All 68 pairs divide \(P_0,Q_0\), including new
row 223 with \((111,37)\). The 5/29 pair has periods \((10,1)\)
modulo 25 and \((406,203)\) modulo 841, with the 5-term at 5 zero
for \(y\ge1\). Preserving the full periodic reads preserves
the selected joint sign event. Three split rows, 53, 89 and 101,
have even clocks. At phase \((0,0)\), \(y=Q_0\), shifting \(x=0\)
by \(P_0\) gives label 2 at \(89^2\) again. Shifting by the odd part
of \(P_0\) gives label 3862. Keeping only odd reads would lose a
real row of the final panel.

## Why the release depth is needed

Write \(Y=5\,000\,000\) and \(M=2213\). For a requested wing row
let \(q\) be the largest prime dividing either true axis period and
let \(e\) be its largest depth on the two axes. The eligibility
restriction is \(q>101,\ p<2q^{e+1}\). For \(q\le M\), #239
releases bridge rows starting at \(h(q)=\min\{e\ge1:2q^{e+1}>Y\}\).
\(P_0,Q_0\) are independently checked to be 101-smooth, so these
releases preserve the full frozen parent.

A retained row of main index \(q'>q\) with \(q'\ne p\) cannot read
\(q^{h(q)}\): \(2q'q^{h(q)}\mid p-1\) would imply \(p>Y\).
Treat \(q'=p\) on a physical split row separately. Then \(p\le M\)
in the retained bridge, and reading the lower prime power would
require \(2q^{h(q)}\mid p-1\). This is impossible because
\(2q^{h(q)}\ge2\cdot103^2>M\) for \(h(q)\ge2\), while
\(2q^{h(q)}>\sqrt{2Y}>M\) for \(h(q)=1\). A row of smaller main
index cannot read \(q\); the same-main-index release removes
conflicting readers. The retained bridge has no main index \(q>M\).

Restore the released and requested rows in increasing \((q,e)\).
Every released row satisfies \(p\le Y<2q^{e+1}\), so fits the
same cohort count as a requested row. Away from the physical row
\(p=q\), the candidates are \(p=1+2tq^e\) with \(1\le t<q\).
If a physical split \(p=q\) row is present it has depth one,
and one of \(t=1,2\) yields a multiple of 3. Thus the total in a
cohort is strictly below \(q\). Select \(y\) first for rows reading
its fresh digit alone and then \(x\) for the remaining rows. By
exact order, each relevant row excludes at most one choice of
the varying digit at its already assigned target. Once a row is
restored, later chosen digits preserve its label.

## New native boundary control

At \(q=163,\ h(q)=2\), the replay verifies:

| Inert prime | True axis orders | Main index and depth |
|---|---:|---:|
| 54443 | \((27221,27221)\) | \((167,1)\), retained |
| 478243 | \((26569,26569)\) | \((163,2)\), released |
| 6854803 | \((3427401,1142467)\) | \((163,2)\), qualified above \(Y\) |

The retained row reads \(163^1\). For the phase-\((0,0)\) named
fibre, use \(x=u\,s_x,\ s_x=27221P_0\), and \(y=27221Q_0\).
These preserve the retained row and the lower coordinates.
For targets \((19185,396183,4473752,0)\) on
\((54443,478243,6854803,223)\), digit 0 hits the released row,
digit 1 hits the requested row, and digit 2 avoids all four.
The premature step \(s_x/163\) hits the retained row at its
exact forbidden value 19185. The targets are literal reductions
of \(15195687787525180943\) at the four moduli.

The native replay concerns these four rows and one phase. The
full parent selection and positive 4,788-corner ledger are
inherited. The historical theorem quantifies over each of the
36 phases, each independently assigned target vector and every
finite eligible additional wing set. It chooses one common
parent after those targets are given. The original 12 holes,
unrestricted larger wings, an infinite simultaneous witness,
prescribed-n exponent height and actual two-square representation
remain open in this certificate.

## Re-verification

Stage the three files named in DEPENDENCIES.json as scope.json,
support.py and frontier.py, then run

    python3 -I -B verify.py STAGED_INPUTS

The verifier authenticates the immutable Git blobs, reads the frozen
constants without executing a producer program, and independently
evaluates the compact modular controls. The original catalogue,
restoration groups and corner census are outside this replay.
