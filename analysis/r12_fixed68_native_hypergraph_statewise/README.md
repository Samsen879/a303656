# Fixed 68-row common parent: exact legal hypergraphs and statewise domains

Use the same S67 from [#331](https://github.com/Samsen879/a303656/pull/331) plus row 223. The replay certifies 4,785 of the 4,788 native cases (36 phases, each with all 133 row-7/19 target pairs). All 133 pass in 35 phases. At phase (1,0), 130 pass and the only unresolved cases are n=34,109,130 modulo 133. For each passing case and every assignment of the other row targets, there exists one common CRT parent with the inherited panel, all 68 added rows, and the original joint 5/29 event; no bound on exponent height relative to a prescribed n follows. The fixed-68 claim is not all-phase. Restrictions x!=4 modulo 9 are maintained in phase (1,0) and (1,9).

## Finite target hypergraph

The row-7 target forbids at most one class r mod 3; the row-19 target forbids at most one residue j mod 9. The 18 maximal pairs j!=r mod 3 suffice because every other pattern's forbidden set is contained in one of these. Every maximal pair can be realized by CRT. A positive-margin legal domain gives a hyperedge containing all pairs it avoids. The replay additionally tests every one of the 133 actual target pairs.

In phase (1,14), the tested column family is all 54 triples meeting exactly two mod-3 classes and the nine translates of (1,2,4,5). The three r-parts have 7,8,8 positive columns; exact rational primal and dual vectors yield fractional optima 3,5/2,5/2. Any two positive domains intersect in each part, so their two complementary hyperedges cannot cover it. The three four-point domains in each part cover it. Thus the tested family has fractional optimum 8 and integer optimum 9, with the nine-domain certificate reaching at least 50,969,914,185 units of 10^-12.

## Statewise selection versus fixed mixtures

In any guard state s let M_sD be a valid uniform lower margin for domain D. A positive min_s max_D M_sD certifies all states: the actual targets select the state, then the selected legal domain puts every event on one common parent. A fixed mixture instead has to use one law at every state. Any dual distribution y over states proves an upper bound max_D sum_s y_s M_sD for every fixed mixture of tested columns. The comparison never averages the actual joint sign event across incompatible states: both use the inherited normalized 87/(5*203^2) charge and the actual unread-block discount for each packing.

At n=41 mod 133 in phase (1,0), the two domains (0,1,6),(0,6,7) give statewise worst margin 98,257,688. An exact two-state dual nevertheless excludes every fixed mixture of the 31 uniform columns. At n=118 the two legal domains (1,3,6),(3,6,7) are each negative under a uniform test; their half mixture is positive with margin 132436859/2, and the exact optimal restricted fixed-mixture margin is also replayed. A further statewise choice gives margin 1,460,641,404. Neither optimum concerns arbitrary nonuniform laws evaluated by a different ledger.

The three unresolved residues have literal common-state controls, including shared actual targets on rows 31 and 271, which still give nonpositive maxima over the legal uniform columns. The separate integer witnesses represent the target assignments, not global counterexamples to actual survival. All inherited and new coverage checks are evaluated separately before claiming the 4,785 tally.

## Replay

Assemble the frozen CRT dependencies through the six-domain result in [#341](https://github.com/Samsen879/a303656/pull/341) and the linked earlier source stack. Place these three scripts alongside and run `python3 cert74.py`. The inherited histogram implementation uses a C++17 compiler. The exact covering and dual arithmetic uses the Python standard library and no solver.
