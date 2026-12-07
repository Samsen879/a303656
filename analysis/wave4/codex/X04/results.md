# UNK3 results

| Original encoding | Labels | CP-SAT model variables / constraints | Original CP-SAT replay | CaDiCaL / Kissat on CRT CNF | Certified finite verdict |
|---|---:|---:|---|---|---|
| Base 2, N=630 | 19 | 1,916 / 649 | UNKNOWN, 60 s limit | UNSAT / UNSAT | UNSAT |
| Base 2, N=6930 | 31 | 4,853 / 6,961 | UNKNOWN, 60 s limit | UNSAT / UNSAT | UNSAT |
| α-line, N=3465 | 28 | 5,024 / 3,493 | UNKNOWN, 120 s limit | UNSAT / UNSAT | UNSAT |

The independently audited instances and the CaDiCaL proofs replay through
`drat-trim` and a separate `lrat-check` executable. CaDiCaL with only
translation anchors reached its 120-second limit on all three instances.
Kissat independently returned UNSAT on the CRT formulas. The attached proofs
are CaDiCaL's. Original and alternate run statistics are in [logs](logs).

## Provenance and scope

- Starting integration commit `52259f511eb1e1323778904c00b9b1cd2ab67e4b`.
- Producer `4548059e32dbbec29cc6bf597bea3591698a380c`, path
  `analysis/acp_wave2_2026_11_16/source/acp_packet/`, `REPORT.md` §3.5,
  `run_all.sh` step 9, `src/toy_1d.py`, and the pinned certificates and log
  in [inputs.sha256](inputs.sha256).
- Replay `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`, path
  `analysis/wave3/X2/`, C3 records in `README.md`, `REPLAY.md`,
  `results.csv`, and the unpacked requirements and one-dimensional
  certificate. The producer and X2 JSON files are byte identical.
- Base 2 varies the exponent of 2 with the other summand fixed at 1.
  The ordered pool comes from the inclusive sieve through 3,000,000,
  restricted to `p % 4 == 3` and `2^N = 1 mod p`. Prime 3 is present
  under this toy filter. A label can choose any one class modulo
  `ord_p(2)` or abstain.
- The α-line varies `a` within a parity class with `b` fixed. For example
  take `c=(0,0), b=0`, giving `9^a + 1 mod p`. At each prime, changing
  parity or the fixed coordinate permutes the fibre targets while preserving
  the available residue classes. The ordered pool uses only rows of the
  producer's `weights_B32768.json` satisfying `h3 | 3465`, with period
  `h3 = ord_p(9)`. The instance does not extend the pinned catalogue.
- Both encodings require coverage of every integer cell `0,...,N-1`.
  Exact ordered labels and deterministic CP-SAT protobuf digests are in
  [instances](instances). The producer's historical α-line log at 1,200 s
  and X2's quick replay at 120 s both report UNKNOWN. X04 replayed the quick
  limit with the original solver and its two workers. The X04 Python patch
  version is 3.12.14, versus 3.12.16 in X2.

## Translation to DIMACS

The pinned X00 toolkit has no CNF encoder. The plain CNF uses the producer's
Boolean variable order and clause for each cell. It replaces each
`AddAtMostOne` with one negative binary clause per unordered pair, an exact
expansion with no auxiliary variables. The translation anchors tested with
CaDiCaL fix the residue selected by each specified prime to zero. One may
fill any unused anchor first, then translate all residues by a single
integer using the Chinese remainder theorem, since the anchor orders are
pairwise coprime. The tested anchors, by prime label, were
`19 31 127`, `19 31 127 23`, and `19 11 547 23`, respectively.

## CRT symmetry proof

Write `N = product(q^e)` and identify cells with their CRT coordinates.
For a label of order `m | N`, choosing residue `r mod m` constrains its
coordinate at `q` to the low `v_q(m)` digits of `r`. Any permutation of
the children at a node of the low-digit-first `q`-ary tree permutes
coordinate values and preserves the equivalence relations modulo all
powers of `q`, while permuting their classes. Apply the same permutation to
all label classes and cells. Their incidence relation and the cover
condition are preserved.

Order labels by `(m,p)`. For each `q`, process the tree top-down. At each
node, among labels with residues reaching its children, rename children
in the order of the first label using each child. Place unused children
after the used ones. Permutations at descendants leave every established
ancestor digit intact. This produces a valid representative in which
an occurrence of digit `j>0` at a node has an earlier occurrence of digit
`j-1` at that node. The argument works with abstaining labels by skipping
them. Independent CRT recombination gives each label an allowed residue
modulo its original order. Conversely a cover of the CRT formula
satisfies every original clause, all of which are included verbatim.

The added atoms are exactly disjunctions of original residue variables
meeting the named prefix. Each first-use clause is the implication above.
One earlier candidate CNF included a same-label literal in those
disjunctions. The independent clause checker detected that discrepancy.
The final encoder, formulas and proofs were regenerated with only earlier
labels. The verifier checks the plain encoding, the entire appended CRT
formula, and that each adjacent digit-swap generator preserves the residue
partitions for the actual periods.

## Controls and review

The independent verifier checks the frozen N=24 all-odd witness by modular
exponentiation. Removing its last class, duplicating a prime label, and
substituting an invalid prime each correctly fail. The proof replay
also rejects an empty DRAT file. No verdict for the three targets is
inferred from a solver timeout. No other target was solved.

The symmetry argument is supplied for the protocol's referee review of
the reduction. Independent certificate replay is complete. The UNK3
registry and formal referee status are left to Wave 4 integration.
